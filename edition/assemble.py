"""Build the expanded reading copy from the four-paper volume and three later works.
Run with Python 3.12 and PyMuPDF. The PDF is written to the supplied *new* path.
"""
from pathlib import Path
import sys
import pymupdf as pdf

ROOT = Path(__file__).resolve().parents[1]
TITLE = 'Local Langlands comparisons for general linear groups'
PARTS = [
    ('', 'Four papers and the figure atlas', 'Reciprocal cuts, normalized twists, Fourier identities and rank change.', 'publication/LocalLanglands.pdf', 193),
    ('V', 'Short tests and a Fourier reduction', 'Direct comparisons in binary rank eight.', 'Direct', 12),
    ('VI', 'Restriction and stability', 'The binary rank-eight correspondence and tests of arbitrary conductor.', 'Extension', 14),
    ('VII', 'Inducing towers at Swan nine', 'Four probes, two inducing fields and the product identities.', 'Swan-Nine-Towers', 83)]
INK, SEA, GRAY = (.08,.15,.26), (.02,.39,.38), (.22,.28,.34)
def assemble(target):
    if not __debug__ or target.exists():
        raise SystemExit('Enable assertions and give a new output file.')
    book = pdf.open()
    cover = book.new_page(width=612,height=792)
    def text(x,y,s,size=11,font='helv',color=INK):
        assert x + pdf.get_text_length(s,fontname=font,fontsize=size) < 564, s
        cover.insert_text((x,y),s,fontname=font,fontsize=size,color=color)
    def rule(y,color=(.80,.84,.86),width=.65):
        cover.draw_line((55,y),(557,y),width=width,color=color)
    rule(49,SEA,2.4)
    text(55,73,'KOMOREBI  P.',10,'hebo',SEA)
    text(366,73,'COLLECTED PREPRINTS    /    1.1.0',10,'hebo',SEA)
    text(54,127,'Local Langlands comparisons',35,'Times-Roman')
    text(54,167,'for general linear groups',35,'Times-Roman')
    text(55,199,'Reciprocal cuts, rank change and binary ramification',15,'Times-Italic',GRAY)
    text(55,247,'CONTENTS',10,'hebo',SEA)
    text(495,247,'PDF PAGE',9,'hebo',SEA)
    links, outline, labels = [], [[1,'Expanded edition',1,0]], [dict(startpage=0,prefix='Guide')]
    docs = []
    for j,(part,title,desc,stem,count) in enumerate(PARTS):
        f = ROOT / ('binary/output/pdf/Binary-Local-Factors-'+stem+'.pdf' if part else stem)
        doc = pdf.open(f)
        docs.append(doc)
        assert len(doc) == count
        off = 1 + sum(map(len,docs[:-1]))
        y = 260 + j*69
        rule(y)
        text(55,y+27,part or 'I-IV',12,'hebo',SEA)
        text(102,y+27,title,17,'Times-Roman')
        text(102,y+46,desc,10,'helv',GRAY)
        text(528,y+27,str(off+1),13,'hebo',SEA)
        links.append((0,dict(kind=1,page=off,to=pdf.Point(0,0),**{'from':pdf.Rect(54,y+1,558,y+67)})))
        outline.append([1,(part+'. ' if part else '')+title,off+1,0])
        if part:
            labels.append(dict(startpage=off,prefix=part+'-',style='D',firstpagenum=1))
        else:
            labels.extend(dict(r,startpage=r['startpage']+off) for r in doc.get_page_labels())
        def jump(detail):
            n = detail['page']
            assert 0 <= n < count
            point = pdf.Point(detail.get('to',(0,0)))
            if 'nameddest' in detail:
                point = point * doc[n].transformation_matrix
                point = pdf.Point(0,max(0,point.y-7))
            return dict(kind=1,page=n+off,to=point,zoom=0.0)
        for level,name,page,detail in doc.get_toc(False):
            d = jump(detail)
            assert d['page'] == off+page-1
            outline.append([level+1,name,page+off,d])
        for page in doc:
            for ln in page.get_links():
                assert ln['kind'] in (1,2,4)
                d = dict(kind=2,uri=ln['uri']) if ln['kind']==2 else jump(ln)
                links.append((off+page.number, dict(d, **{'from':ln['from']})))
    rule(536)
    text(55,571,'READING THE SWAN-NINE ARGUMENT',10,'hebo',SEA)
    for i,(section,desc) in enumerate([('15.4','Why the translation obstruction applies to only 32 labels.'),
                                       ('16.','How the quartic and weak inducing fields arise.'),
                                       ('17.','How the product identities cover the last 114 comparisons.')]):
        y = 600 + i*23
        text(55,y,'§ '+section.rstrip('.'),11,'hebo',INK)
        text(116,y,desc,11,'helv',GRAY)
        item = next(row for row in outline if row[2]>off and row[1].startswith(section))
        text(529,y,str(item[2]),11,'hebo',SEA)
        links.append((0,dict(item[3],**{'from':pdf.Rect(53,y-15,558,y+4)})))
    text(55,692,'Each paper retains its own numbering. The supplement gives the scope of the Lean proofs,',10,'helv',GRAY)
    text(55,707,'the finite computations and the inputs used in the written arguments.',10,'helv',GRAY)
    rule(729,SEA)
    text(55,750,'RESEARCH DRAFT     /     30 DECEMBER 2026',9,'hebo',SEA)
    text(497,750,'303 PAGES',9,'hebo',SEA)
    for doc in docs:
        book.insert_pdf(doc,links=False,annots=False)
    for i,link in links:
        book[i].insert_link(link)
    book.set_page_labels(labels)
    book.set_toc(outline,collapse=2)
    book.set_metadata(dict(title=TITLE,author='Komorebi P.',subject='Expanded edition with inducing towers at Swan nine',creator='LaTeX and PyMuPDF'))
    book.xref_set_key(book.pdf_catalog(),'PageMode','/UseOutlines')
    book.save(target,garbage=3,deflate=True,no_new_id=True)
    book.close()
    with pdf.open(target) as out:
        assert len(out)==303
        assert out.get_toc()==[row[:3] for row in outline]
        n=1
        for doc in docs:
            for page in doc:
                copy=out[n]
                assert page.get_text()==copy.get_text(),n
                assert page.get_pixmap().samples==copy.get_pixmap().samples,n
                n+=1
        for p in out:
            expected=[ln for n,ln in links if n==p.number]
            actual=p.get_links()
            assert len(expected)==len(actual),p.number
            for a,e in zip(actual,expected):
                assert a['kind']==e['kind'] and a.get('uri')==e.get('uri')
                if e['kind']==1:
                    assert a['page']==e['page'] and abs(a['to'].y-e['to'].y)<.11,(a,e)
        print(len(out),'pages,',len(outline),'bookmarks and',len(links),'links. All source pages match in text and rendering.')

if __name__=='__main__':
    assemble(Path(sys.argv[1]))
