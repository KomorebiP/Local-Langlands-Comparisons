"""Export self-contained TeX files and verify their rendered content with Tectonic."""
from pathlib import Path
import tempfile, sys, re, subprocess, hashlib
import pymupdf as pdf
ROOT=Path(__file__).resolve().parents[1]
sources=[
('paper/ReciprocalCuts.tex','output/pdf/ReciprocalCuts.pdf'),
('companion/publication/tex/Binary-Local-Factors.tex','companion/output/pdf/Binary-Local-Factors.pdf'),
('closure/LowerLayers.tex','output/pdf/LowerLayers.pdf'),
('closure/RankChange.tex','output/pdf/RankChange.pdf'),
('output/LocalLanglandsFigures.tex','output/pdf/LocalLanglandsFigures.pdf'),
('collection/Introduction.tex','collection/Introduction.pdf')]
def flatten(path,base):
    text=path.read_text(encoding='utf-8-sig')
    def repl(m):
        sub=(base/m[1]).with_suffix('.tex').resolve()
        assert sub.is_relative_to(base) and sub.is_file()
        return flatten(sub,base).rstrip('\n')
    return re.sub(r'(?m)^[ \t]*\\input\{([^}]+)\}[ \t]*$', repl, text)
def export(dist):
    if not __debug__:raise RuntimeError("Enable assertions")
    dist.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        test=Path(t)
        for source,printed in sources:
            f=ROOT/source
            text=flatten(f,f.parent)
            assert r'\input{' not in text
            if f.stem=='ReciprocalCuts':
                text=(ROOT/'output/ReciprocalCuts.tex').read_text(encoding='utf-8-sig')
            single=dist/f.name
            single.write_text(text,encoding='utf8',newline='\n')
            trial=test/f.name
            trial.write_bytes(single.read_bytes())
            res=subprocess.run(['tectonic','--keep-logs',f.name],cwd=test,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            output=res.stdout.decode('utf-8','replace')
            if res.returncode:raise ValueError(output)
            log=trial.with_suffix('.log').read_text(encoding='utf8')
            err=re.search(r'(?im)^.*(?:overfull|underfull|undefined references|undefined on input|multiply defined|warning:|missing character).*$',log+'\n'+output)
            if err:raise ValueError(err[0])
            with pdf.open(ROOT/printed) as a, pdf.open(trial.with_suffix('.pdf')) as b:
                assert len(a)==len(b) and a.get_toc()==b.get_toc(),printed
                for i,p in enumerate(a):
                    assert p.get_text()==b[i].get_text(),(printed,i+1,'text')
                    assert p.get_pixmap().samples==b[i].get_pixmap().samples,(printed,i+1,'render')
                    assert len(p.get_links())==len(b[i].get_links())
                print(f.name,len(a),'pages matched in text and pixels. Bookmarks and link counts match.',flush=True)
if __name__=='__main__':
    export(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'standalone')
