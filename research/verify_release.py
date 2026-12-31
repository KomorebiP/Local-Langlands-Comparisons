"""Check the distributed preprint from an extracted copy. Python 3.12."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse, hashlib, json, os, re, shutil, subprocess, sys

ROOT = Path(__file__).resolve().parent

def require(test, message):
    if not test:
        raise RuntimeError(message)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory():
    paths=set()
    for row in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
        value, name = row.split('  ',1)
        f=(ROOT/name).resolve()
        require(f.is_relative_to(ROOT) and name not in paths, 'Bad inventory entry '+name)
        require(digest(f)==value, 'Digest changed for '+name)
        paths.add(name)
    for d in ('verification','even-verification'):
        m=json.loads((ROOT/d/'manifest.json').read_bytes())
        for item in m['input_artifacts']+m['outputs']:
            require(item['path'] in paths and digest(ROOT/item['path'])==item['sha256'],
                    'Recorded calculation changed in '+d)
    print('SHA-256 inventory verified for',len(paths),'files.',flush=True)

def run(cwd, args, bin_dir=None):
    env=dict(os.environ, PYTHONUTF8='1', LEAN_NUM_THREADS='2')
    if bin_dir:
        env['PATH']=str(bin_dir.resolve())+os.pathsep+env['PATH']
    p=subprocess.run(args,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    text=p.stdout.decode('utf8','replace').replace('\r\n','\n')
    if p.returncode:
        raise RuntimeError(text)
    return text

def paper(src,dist,folder,render):
    log=run(src.parent,['tectonic','--keep-logs','--outdir',str(folder),src.name])
    notes=(folder/(src.stem+'.log')).read_text(encoding='utf8')
    issue=re.search(r'(?im)^.*(?:overfull|underfull|undefined references|warning:|missing character).*$',
                    notes+'\n'+log)
    if issue: raise RuntimeError(issue.group(0))
    pdf=folder/src.with_suffix('.pdf').name
    require(pdf.is_file(),'No PDF for '+src.name)
    if render:
        import pymupdf
        with pymupdf.open(dist) as ref, pymupdf.open(pdf) as new:
            require(len(ref)==len(new),'Page count changed in '+pdf.name)
            for i,pg in enumerate(ref):
                require(pg.get_text()==new[i].get_text() and
                        pg.get_pixmap().samples==new[i].get_pixmap().samples,
                        f'{pdf.name} differs at page {i+1}')
            print(pdf.name, len(ref),'pages matched in text and pixels.',flush=True)
    else:
        print('Rebuilt',pdf.name,flush=True)

def verify():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--main-bin', type=Path, help='Lean 4.24.0 bin directory')
    p.add_argument('--companion-bin',type=Path,help='Lean 4.34.1 bin directory')
    p.add_argument('--render',action='store_true',help='compare page text and pixels using PyMuPDF')
    p.add_argument('--inventory-only',action='store_true',help='only check the file digests')
    args=p.parse_args()
    inventory()
    if args.inventory_only: return
    py=[sys.executable,'-B']
    comp=ROOT/'companion'
    print(run(comp,py+['check_files.py']).strip(),flush=True)
    jobs={'check.py':'verification/stdout.txt','even_check.py':'even-verification/stdout.txt'}
    jobs.update({name+'_check.py':name+'-verification.json'
                 for name in ['digit','quarter','gauss','probe']})
    for script, expected in jobs.items():
        data=run(ROOT,py+[script])
        require(json.loads(data)==json.loads((ROOT/expected).read_bytes()),'Mismatch in '+script)
        print(script,'matched.',flush=True)
    with TemporaryDirectory(prefix='local-factors-') as t:
        tmp=Path(t)
        paper(ROOT/'paper/ReciprocalCuts.tex',ROOT/'output/pdf/ReciprocalCuts.pdf',tmp,args.render)
        paper(comp/'publication/tex/Binary-Local-Factors.tex',
              comp/'output/pdf/Binary-Local-Factors.pdf',tmp,args.render)
        paper(ROOT/'output/LocalLanglandsFigures.tex',ROOT/'output/pdf/LocalLanglandsFigures.pdf',tmp,args.render)
        print('Rebuilding main project and replaying declarations...',flush=True)
        cmd=py+['verify.py','--clean','--out',str(tmp/'audit')]
        if args.main_bin: cmd.extend(['--bin',str(args.main_bin.resolve())])
        out=run(ROOT/'formal',cmd,args.main_bin)
        require('The reference source digests and replay counts match.' in out, out)
        print(out.strip(),flush=True)
        print('Rebuilding companion project and checking tables...',flush=True)
        pub=tmp/'publication'
        shutil.copytree(comp/'publication',pub,ignore=shutil.ignore_patterns('.lake','__pycache__'))
        out=run(pub,py+['verify.py','--clean'],args.companion_bin)
        require('350 public theorems checked across 23 modules.' in out,out)
        print(out[out.index('350 public theorems checked'):].strip(),flush=True)
    print('All requested checks passed.',flush=True)

if __name__=='__main__':
    verify()
