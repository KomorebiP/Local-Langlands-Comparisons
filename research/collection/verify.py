"""Run the two original verifiers and check the collected edition from the archive root."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,hashlib,os,subprocess,sys

ROOT=Path(__file__).resolve().parents[1]
def inventory():
    rows=(ROOT/'COLLECTION-SHA256.txt').read_text(encoding='utf-8').splitlines()
    seen=set()
    for line in rows:
        val,rel=line.split('  ',1)
        p=(ROOT/rel).resolve()
        if not p.is_relative_to(ROOT) or p in seen or hashlib.sha256(p.read_bytes()).hexdigest()!=val:
            raise RuntimeError('Inventory mismatch for '+rel)
        seen.add(p)
    print('Collection inventory verified for',len(seen),'files.',flush=True)

def main():
    if not __debug__: raise RuntimeError('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--main-bin',type=Path,help='Lean 4.24.0 bin directory')
    parser.add_argument('--companion-bin',type=Path,help='Lean 4.34.1 bin directory')
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--inventory-only',action='store_true',help='Check file hashes only')
    mode.add_argument('--edition-only',action='store_true',help='Check the editorial assembly and individual TeX files without the Lean and numerical builds')
    args=parser.parse_args()
    inventory()
    if args.inventory_only:return
    py=[sys.executable,'-B']
    with TemporaryDirectory(prefix='ll-volume-') as tmp:
        work=Path(tmp)
        if not args.edition_only:
            flags=[]
            env=dict(os.environ,PYTHONUTF8='1')
            if args.main_bin:
                flags+=['--main-bin',str(args.main_bin.resolve())]
                env['PATH']=str(args.main_bin.resolve())+os.pathsep+env['PATH']
            if args.companion_bin:
                flags+=['--companion-bin',str(args.companion_bin.resolve())]
            subprocess.run(py+['verify_release.py','--render',*flags],cwd=ROOT,check=True)
            subprocess.run(py+['closure/verify_extension.py','--pdf'],cwd=ROOT,env=env,check=True)
            for name in ('s7_checks','s7q_checks'):
                out=subprocess.check_output(py+[name+'.py'],cwd=ROOT/'companion/supplement',env=env)
                if out.decode('utf8').splitlines()!=(ROOT/'collection'/f'{name}.log').read_text(encoding='utf8').splitlines():
                    raise RuntimeError('Historical check changed for '+name)
                print(name,'matched the recorded lines.',flush=True)
        from papers import export
        from assemble import assemble
        export(work/'standalone')
        for f in (work/'standalone').glob('*.tex'):
            assert f.read_bytes()==(ROOT/'standalone'/f.name).read_bytes(),f.name
        assemble(work/'LocalLanglands.pdf')
        inventory()
        print('Selected collection checks passed.',flush=True)

if __name__=='__main__': main()
