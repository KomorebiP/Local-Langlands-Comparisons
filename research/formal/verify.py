"""Build and independently replay the eighteen proof modules with Lean 4.24.0."""
import sys, re, argparse, subprocess, os, hashlib, json, tempfile, shutil
from pathlib import Path

modules = ['ArithmeticCuts','Moments','Reconstruction','Middle','Transfer','Contact','Multiplicity','Digit','ReverseSum','Quarter','High','Defect','Scalar','Generation','ProbeWords','LongProbes','Fifth','OrbitLift']
root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--bin',type=Path,help='Lean 4.24.0 bin directory containing lean and lake')
parser.add_argument('--out',type=Path,default=root/'replay',help='output directory for new evidence')
parser.add_argument('--clean',action='store_true',help='build in a fresh temporary copy, without .lake')
parser.add_argument('--record',action='store_true',help='author operation to refresh reference logs after a clean build')
args=parser.parse_args()
source=root
reference=source/'audit'
out=reference if args.record else args.out.resolve()
if args.record and not args.clean:
    parser.error('--record requires --clean')
if out==reference and not args.record:
    parser.error('Choose a different output directory to retain the reference logs')
scratch=None
if args.clean:
    scratch=tempfile.TemporaryDirectory(prefix='recip-lean-')
    root=Path(scratch.name)
    for item in [*source.glob('*.lean'), source/'lakefile.toml', source/'lake-manifest.json', source/'lean-toolchain']:
        shutil.copyfile(item,root/item.name)
    if (root/'.lake').exists(): raise RuntimeError('Nonempty Lake cache')
out.mkdir(parents=True,exist_ok=True)
env=dict(os.environ, LEAN_NUM_THREADS='2')
if args.bin:
    env['PATH']=str(args.bin.resolve())+os.pathsep+env['PATH']

def command(tool,*args):
    t=str(args_bin/tool) if args_bin else tool
    p=subprocess.run([t,*args],cwd=root,env=env,stdout=subprocess.PIPE,
                     stderr=subprocess.STDOUT,timeout=240)
    s=p.stdout.decode('utf-8','replace').replace('\r\n','\n')
    if p.returncode or re.search(r'(?i)(sorryAx|warning:|error:|uncaught exception)',s):
        sys.stderr.buffer.write(s.encode())
        raise RuntimeError('Build or audit failed')
    return s

args_bin=args.bin.resolve() if args.bin else None
ver=command('lean','--version').strip()
if 'version 4.24.0,' not in ver: raise ValueError(ver)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
meta={'lean':ver,'modules':{}}
library=sorted(f.stem for f in root.glob('*.lean') if f.stem not in ('KernelCheck','ReciprocalCuts'))
if library!=sorted(modules):raise ValueError('Module inventory changed')
imports=re.findall(r'^import (\w+)$',(root/'ReciprocalCuts.lean').read_text(encoding='utf8'),re.M)
if sorted(imports)!=library:raise ValueError('Unexpected library entry point')
for mod in modules:
    p=root/(mod+'.lean')
    src=p.read_text(encoding='utf8')
    if re.search(r'\b(sorry|admit|axiom|unsafe|partial|native_decide|implemented_by)\b',src):
        raise ValueError('Review forbidden declaration in '+mod)
    meta['modules'][mod]={'sha256':digest(p),
        'explicit_theorems':len(re.findall(r'^(?:private )?theorem ',src,re.M)),
        'named_reports':len(re.findall(r'^#print axioms ',src,re.M))}
# Bound the number of concurrent compiler processes even when Lake starts
# independent targets eagerly. The final library build checks all targets.
if args.clean:
    for i in range(0,len(modules),3):
        command('lake','build',*('+'+m for m in modules[i:i+3]))
build=command('lake','build')
if scratch: build=build.replace(str(root),'.')
if 'Build completed successfully' not in build:raise ValueError(build)
(out/'lake.log').write_bytes(build.encode())
replay=command('lake','env','lean','-j2','--run','KernelCheck.lean',*modules)
if 'Kernel replay passed' not in replay:raise ValueError(replay)
for mod in modules:
    if mod+': ' not in replay:raise ValueError(mod)
(out/'kernel.log').write_bytes((ver+'\n'+replay).encode())
meta['explicit_theorems']=sum(c['explicit_theorems'] for c in meta['modules'].values())
meta['named_reports']=sum(c['named_reports'] for c in meta['modules'].values())
meta['status']='compiled and replayed'
meta['checker_sha256']=digest(root/'KernelCheck.lean')
meta['support_sha256']={n:digest(root/n) for n in ['ReciprocalCuts.lean','lakefile.toml','lean-toolchain']}
m=re.search(r'Kernel replay passed for (\d+) constants including (\d+) theorem constants\.',replay)
if not m: raise ValueError('Missing replay counts')
meta['constants'],meta['theorem_constants']=map(int,m.groups())
meta['omitted_companions']=sorted(re.findall(r'Omitting compiler companion ([^\s]+)',replay))
if not args.record:
    ref=json.loads((reference/'results.json').read_text(encoding='utf8'))
    if {k:v for k,v in ref.items() if k!='lean'}!={k:v for k,v in meta.items() if k!='lean'}:
        raise ValueError('Proof files, module inventory or kernel replay differ from release')
    print('The reference source digests and replay counts match.')
(out/'results.json').write_bytes((json.dumps(meta,indent=2)+'\n').encode())
print(ver)
print(replay)
print(meta['explicit_theorems'],'explicit theorem declarations (including private helpers)')
if scratch: scratch.cleanup()
