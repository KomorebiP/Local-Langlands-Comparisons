"""Assemble the collected edition with local page labels and resolved PDF destinations."""
import re, sys
from pathlib import Path
import pymupdf as pdf

ROOT=Path(__file__).resolve().parents[1]
PARTS=[
    ("", "Contents and reader’s guide","collection/Introduction.pdf",2),
    ("I","Reciprocal cuts and joint moments","output/pdf/ReciprocalCuts.pdf",88),
    ("II","Normalized twists of local constants","companion/output/pdf/Binary-Local-Factors.pdf",49),
    ("III","Rank-eight comparisons and a Fourier identity","output/pdf/LowerLayers.pdf",21),
    ("IV","A split rank change at unequal slopes","output/pdf/RankChange.pdf",12),
    ("A","Local Langlands in 21 figures","output/pdf/LocalLanglandsFigures.pdf",21)]
TITLE="Local Langlands comparisons for general linear groups"
def assemble(target):
    if not __debug__: raise RuntimeError("Enable assertions")
    target=Path(target).resolve()
    assert target not in {(ROOT/p).resolve() for _,_,p,_ in PARTS}
    book=pdf.open()
    src=[pdf.open(ROOT/p) for _,_,p,_ in PARTS]
    off,labels,outline,links=[],[],[],[]
    def dest(j,d):
        n=d['page']
        assert 0<=n<len(src[j])
        pt=pdf.Point(d.get('to',(0,0)))
        if 'nameddest' in d or 'kind' not in d:
            pt=pt*src[j][n].transformation_matrix
        return dict(kind=pdf.LINK_GOTO,page=off[j]+n,to=pdf.Point(0,max(0,pt.y-7)),zoom=0.0)
    def jump(pg,rect,d):
        links.append((pg,dict(d,**{'from':rect})))
    for j,(code,title,_,count) in enumerate(PARTS):
        origin=src[j]
        assert len(origin)==count
        offset=len(book)
        off.append(offset)
        labels.append(dict(startpage=offset,prefix=code+'-' if code else '',style='D' if code else 'r',firstpagenum=1))
        book.insert_pdf(origin,links=False,annots=False)
        headline=(code+'. ' if code else '')+title
        outline.append([1,headline,offset+1,0])
        if j==0: outline.append([2,'Reading the results together',2,0])
        for level,text,num,detail in origin.get_toc(False):
            d=dest(j,detail)
            assert d['page']==offset+num-1
            outline.append([level+1,text,num+offset,d])
        for p in origin:
            for ln in p.get_links():
                if ln['kind']==pdf.LINK_URI:
                    assert ln['uri'].startswith(('https://','http://'))
                    d=dict(kind=pdf.LINK_URI,uri=ln['uri'])
                else:
                    assert ln['kind'] in (pdf.LINK_NAMED,pdf.LINK_GOTO)
                    d=dest(j,ln)
                jump(offset+p.number,ln['from'],d)
    # The same TeX anchor may occur in several papers. Resolve it within its own paper.
    for j,(_,title,_,_) in enumerate(PARTS[1:],1):
        rr=src[0][0].search_for(title)
        assert len(rr)==1,(title,rr)
        y=rr[0].y0
        jump(0,pdf.Rect(73,y-2,539,y+43),dict(kind=1,page=off[j],to=pdf.Point(0,0)))
    for name,j,key in [('I, Cor. 19.1',1,'19.1'),('III, Cor. 1.2',3,'1.2'),
                       ('III, Prop. 7.1',3,'7.1'),('Theorem 1.1',4,'1.1'),
                       ('Theorem 5.2',4,'5.2'),('Corollary 6.2',4,'6.2'),
                       ('Theorem 7.1',4,'7.1'),('7.2 removes',4,'7.2')]:
        rects=src[0][1].search_for(name)
        assert len(rects)==1,(name,rects)
        jump(1,rects[0],dest(j,src[j].resolve_names()['theorem.'+key]))
    for k,pg in enumerate(src[5]):
        j,i=(1,k+1) if k<13 else (2,k-12)
        anchor=src[j].resolve_names()['figure.'+str(i)]
        start=pg.get_text().splitlines()[:4]
        assert 'p. '+str(anchor['page']+1) in start,(start,anchor)
        jump(off[5]+k,pdf.Rect(15,0,345,40),dest(j,anchor))
    for n,ln in links:
        book[n].insert_link(ln)
    book.set_toc(outline,collapse=1)
    book.set_page_labels(labels)
    book.set_metadata(dict(title=TITLE,author="Komorebi P.",subject="Reciprocal cuts, rank change and binary ramification",
                           keywords="local Langlands correspondence, local factors, ramification, Fourier transform",
                           creator="LaTeX and PyMuPDF"))
    book.xref_set_key(book.pdf_catalog(),'PageMode','/UseOutlines')
    book.xref_set_key(book.pdf_catalog(),'ViewerPreferences','<< /DisplayDocTitle true >>')
    book.save(target,garbage=3,deflate=True)
    book.close()
    with pdf.open(target) as check:
        assert len(check)==sum(r[3] for r in PARTS)==193
        assert len(check.get_toc())==len(outline)
        expected={i:[] for i in range(len(check))}
        for p,ln in links: expected[p].append(ln)
        for j,origin in enumerate(src):
            for p in origin:
                n=off[j]+p.number
                q=check[n]
                assert q.get_text()==p.get_text(),n
                assert q.get_pixmap().samples==p.get_pixmap().samples,n
                act=q.get_links()
                assert len(act)==len(expected[n]),(n,len(act),len(expected[n]))
                for a,b in zip(act,expected[n]):
                    assert a['kind']==b['kind'] and a.get('uri')==b.get('uri'),(a,b)
                    if b['kind']==pdf.LINK_GOTO:
                        assert a['page']==b['page'] and abs(a['to'].y-b['to'].y)<0.1,(a,b)
        for row,orig in zip(check.get_toc(),outline):
            assert row==orig[:3],(row,orig[:3])
        for i in range(1,6):
            assert check[off[i]].get_label()==PARTS[i][0]+'-1'
        print(len(check),'pages match their source text and rendering.',flush=True)
        print(len(links),'links and',len(outline),'bookmarks verified, with page labels for each paper.',flush=True)
    for x in src:x.close()

if __name__=='__main__':
    assemble(sys.argv[1] if len(sys.argv)>1 else ROOT/'LocalLanglands.pdf')
