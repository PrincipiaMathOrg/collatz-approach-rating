"""Link IDs to their printed tables using the final pagination. Run after print_atlas.py."""
from guide import read,txt
from pathlib import Path
import csv,json,fitz
def print_index():
    out={}
    for filename,slot,table,key in [
       ('All-statements','sufficient_page','All-Z.csv','id'),
       ('Quantitative','estimate_page','Estimates.csv','id'),
       ('Collatz-review','review_page','Ratings.csv','key')]:
        meta=json.loads(txt(Path('tmp/pdfs')/(filename+'-map.json')))
        pages=meta['ids']
        rows=read(table)
        with fitz.open('output/pdf/'+filename+'.pdf') as doc:
            assert len(doc)==meta['pages']
            text={n+1:page.get_text() for n,page in enumerate(doc)}
        assert {x[key] for x in rows}==pages.keys()
        for x in rows:
            code=x[key]
            assert code in text[pages[code]]
            if slot=='estimate_page':assert code in out
            item=out.setdefault(code,dict(id=code,title=x['title']))
            item[slot]=pages[code]
    with open('Print-locations.csv','w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=['id','sufficient_page','estimate_page','review_page','title'])
        wr.writeheader()
        wr.writerows(out.values())
    print('Print index',len(out),'IDs',sum(len(r)-2 for r in out.values()),'page links')
if __name__=='__main__':print_index()
