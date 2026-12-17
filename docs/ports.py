"""Read P041 fixed contacts, certify each and produce a compressed list of all open m classes.
Needs intersection.py, local/middle-mask.bin.gz and the paper artifacts.
python -B ports.py [Ordinary-descent.zip Common-first-omission.zip]
"""
from intersection import *
path=Path(sys.argv[2] if len(sys.argv)>2 else 'corpus/pdf/4af12b39060755084b78775925ee12eb.pdf')
if path.suffix.lower()=='.zip':data=path.read_bytes()
else:
 import fitz
 assert sha(path.read_bytes())=='3579f2b472ceb8d243624b28ad4839a5b4bdd43bf8053cb129d3d0d78a4005a6'
 with fitz.open(path) as p:data=p.embfile_get('Common-first-omission.zip')
with zipfile.ZipFile(io.BytesIO(data)) as z:entries=z.read('ordinary/ROWS.jsonl')
assert sha(entries)=='439d8f33db5bfa7b6f32bb66d67ec41d5cc52a6d7ff305a02ac17c807a5d7fcf'
A=set();gates=Counter()
for line in entries.splitlines():
 d,r,s,y,q,h,idx,i,j=json.loads(line)
 assert 2<=r<=d+1 and s==-1 and 0<y<r and 0<q<=d and 0<=h<4
 c,k=((1,0),(2,1),(3,1),(3,2))[h]
 assert step(c*d,c*r+k,i)==step(q,y,j)
 A.add((d,r%d));gates[h]+=1
assert sum(gates.values())==20453 and O<=A
print(gates)
B2,T2=2**23,3**7
assert count(A,B2,T2)==177130623
parts=[(24,7),(96,91),(96,27),(24,15)]
counts=[]
for h,k in parts:
 x=count(pull(A,h,k),B2//(h&-h),T2//3)
 prev=count(pull(O,h,k),B2//(h&-h),T2//3)
 counts.append((h,k,N//h,prev,x,prev-x));print(counts[-1])
assert sum(v[4] for v in counts)==177130623
with open('First-failure.csv','w',newline='',encoding='utf-8-sig') as f:
 out=csv.writer(f);out.writerow(['m modulus','m residue','Total in branch','Open after P049','Open after P041 fixed contacts','Further removals']);out.writerows(counts)
marks,branches=split(A,B2,T2)
records=[];catalog={}
def leaves(d,r,w):
 w&=~marks.get(d+r,0)
 if not w:return
 if (d+r) in branches:
  leaves(d*2,r,w);leaves(d*2,r+d,w)
 else:
  records.append([d,r,catalog.setdefault(w,len(catalog))])
leaves(1,0,(1<<T2)-1)
assert sum((B2//d)*list(catalog)[c].bit_count() for d,r,c in records)==177130623
print(len(records),'blocks',len(catalog),'different 3-adic masks')
with open('First-failure.json','w',encoding='utf-8') as out:
 json.dump(dict(period=N,rule="For m≥2 a class is open iff there exists [d,r,j] in blocks with m % d = r and the bit (m % 2187) set in the little-endian bit numbering of the hexadecimal integer masks[j].",masks=[hex(w) for w in catalog],blocks=records),out,separators=(',',':'),ensure_ascii=False)
