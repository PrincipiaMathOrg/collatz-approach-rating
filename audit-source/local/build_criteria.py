"""Produce local_criteria.csv from reviewed records. No project code is run."""
from pathlib import Path
import csv,collections
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
FIELDS=['id','scope','kind','origin','title','statement','dependencies','obstruction','assessment','source','line']
def read():
    ids=set()
    for f in sorted(OUT.glob('[0-9][0-9]_*.psv')):
        for i,s in enumerate(f.read_text('utf-8-sig').splitlines(),1):
            if not s.strip() or s.startswith('#'):continue
            left=s.split('|',5)
            right=left.pop().rsplit('|',5)
            row=left+right
            assert len(row)==len(FIELDS) and all(row), (f,i,row)
            row[5]=row[5].replace('|','∣')
            assert row[0] not in ids, (f,i,row)
            assert row[1] in ['full','cycle','escape','branch'],(f,i,row)
            assert row[2] in ['bound','structural'],(f,i,row)
            assert row[3] in ['explicit','implicit'],(f,i,row)
            ids.add(row[0]);src=row[-2]
            if not src.startswith(('output/','tmp/','collatz/','AGENTS.md')):src='collatz/'+src
            if not (ROOT/src).is_file():src+='.md'
            p=ROOT/src
            assert p.is_file(),(f,i,row[0],src)
            content=p.read_text('utf-8-sig').splitlines()
            line=int(row[-1])
            assert 1<=line<=len(content) and content[line-1].strip(),(f,i,row[0],src,line)
            row[-2]=src
            assert not any((';' in c or ': ' in c) for c in row[4:9]),(f,i,row[0],'punctuation')
            assert not any(c.startswith(('=','+','-','@')) for c in row),(f,i,row)
            yield row
def main():
    rows=list(read())
    with (OUT/'local_criteria.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(FIELDS);w.writerows(rows)
    for i in [1,2,3,8]: print(FIELDS[i],dict(collections.Counter(row[i] for row in rows)))
    print('Total',len(rows))
if __name__=='__main__':main()
