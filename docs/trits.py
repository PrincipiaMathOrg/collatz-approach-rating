"""Replay P827's two ternary tables without running attached code.
Run from the audit directory with Python 3.10+ and either the PDF (PyMuPDF)
or its embedded Original-inverse-trits.zip supplied as argv[1].
"""
import csv,hashlib,io,json,re,sys,zipfile
from collections import Counter
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
path=Path(sys.argv[1] if len(sys.argv)>1 else 'corpus/pdf/2836b5bce3f51814bd571e89c5f8001e.pdf')
if path.suffix.lower()=='.zip':raw=path.read_bytes()
else:
 import fitz
 assert sha(path.read_bytes())=='5fd29310b07cd3e924f1566cd595e56abe8c53885af632ee46a314a7a446f80d'
 with fitz.open(path) as f:raw=f.embfile_get(0)
assert sha(raw)=='6243963d9f01c0835ea10505d7ac5e6751b51448ffcc07e4ce19622d934f627d'
with zipfile.ZipFile(io.BytesIO(raw)) as bundle:
 for line in bundle.read('RELEASE.sha256').decode().splitlines():
  h,name=line.split(maxsplit=1);assert sha(bundle.read(name))==h
 gates=json.loads(bundle.read('named_wallets/GATES.json'))
 selector=bundle.read('original_even_grade_seeds/Row314CompFiveSelector.lean').decode('utf8')
 sources=bundle.read('named_wallets/SOURCES.zip')
 files=[json.loads(bundle.read(n)) for n in ['GRANTS.json','ALL-HEADERS.json']]
source=zipfile.ZipFile(io.BytesIO(sources))
cap,=re.findall(r'(?m)^abbrev cap : ℕ := (\d+)\s*$',selector)
K=int(cap)+1
assert K.bit_length()==329
def orbit(x,j):
 for _ in range(j):x=(3*x+1)//2 if x&1 else x//2
 return x
def verify(x,u,h,t,v):
 # Since 2^h divides u, each bit is fixed through h. Recompute the affine
 # response from the number of odd inputs on x, then test a further lift.
 assert u>0 and u%(1<<h)==0
 n=x;o=0
 for _ in range(h):
  o+=n%2;n=(3*n+1)//2 if n%2 else n//2
 assert n==t and 3**o*u==v*(1<<h)
 assert orbit(x+u,h)==t+v and orbit(x+37*u,h)==t+37*v
 return o
used=set();all_rows={};stats=[]
for label,table in zip(['GRANTS','ALL-HEADERS'],files):
 got=set();fees=Counter();named=set();prefix=set();exponents=[];clocks=[]
 for k,r in enumerate(table):
  w=gates[r['gate']];name=r['name'];base,stride,fee=[w[n] for n in ('first','step','fee')]
  ns,alias=name.rsplit('.',1);file=w['module']+'.lean'
  lean=source.read(file)
  assert sha(lean)==w['src_sha256'] and not w['sorry'] and w['theorem']==name
  assert set(w['axioms'])=={'propext','Classical.choice','Quot.sound'} and fee in {1,2**30}
  if name not in used:
   s=' '.join(lean.decode('utf8').split())
   term=f'({base} + {stride} * k)'
   assert 'namespace '+ns in s and f'theorem {alias} (k : ℕ) : stock {term} = '+('2^30 * ' if fee!=1 else '')+term+' :=' in s
   used.add(name)
  b,v,c,u,h,e,i,j=(r[n] for n in ('buyer','buyer_stride','donor','donor_stride','clock','trits','wallet_index','wallet_index_stride'))
  assert i>=0 and j>0 and c==base+stride*i and u==stride*j
  assert b%9==c%9==1 and u%9==0 and 0<b<v==3**e and c>0
  assert b>K*fee*c and v>K*fee*u
  assert verify(c,u,h,b,v)==verify(9*c-1,9*u,h,9*b-1,9*v)
  assert all((b-a)%min(v,d) for a,d in got)
  got.add((b,v));fees[fee]+=1;named.add(name);prefix.add(b%2187);clocks.append(h);exponents.append(e)
  key=(b,v)
  if key in all_rows:all_rows[key][0]+=' + '+label
  else:all_rows[key]=[label,b%2187,((b-82)//9*pow(64,-1,243))%243,b,e,name,h,c,u,fee,file,w['src_sha256']]
 stats.append((label,len(got),len(named),dict(fees),len(prefix),min(exponents),max(exponents),min(clocks),max(clocks)))
 if label=='ALL-HEADERS':
  assert prefix==set(range(1,2187,9))
 else:assert len({b%(3**15) for b,v in got})==4
print(stats)
assert len(all_rows)==398 and len(used)==138 and [len(t) for t in files]==[156,243]
keys=list(all_rows)
for idx,(a,v) in enumerate(keys):
 assert all((a-b)%min(v,d) for b,d in keys[:idx])
assert len({x[2] for x in all_rows.values()})==243
with open('Original-trits.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['P827 table','b mod 2187','u mod 243 for b=82+576u','b residue','Exponent e in 3^e','Named theorem','Clock','Donor','Donor stride','Fee','Source in named_wallets/SOURCES.zip','Source hash'])
 w.writerows(sorted(all_rows.values(),key=lambda r:(r[1],r[4],r[3])))
print(len(keys),'disjoint progressions')
