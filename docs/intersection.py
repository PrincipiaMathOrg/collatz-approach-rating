"""Replay Kolpakov's P049 affine descent and intersect P052 at m = 6v+1.
Use Python 3.10+ from this directory, with local/middle-mask.bin.gz.
Supply either the original P049 file (requires PyMuPDF) or the embedded Ordinary-descent.zip as argv[1].
Input files are data. No embedded scripts are run. Do not use python -O.
"""
import sys,io,hashlib,zipfile,json,math,gzip,csv
from pathlib import Path
from collections import defaultdict,Counter
from functools import lru_cache
def sha(x):return hashlib.sha256(x).hexdigest()
path=Path(sys.argv[1] if len(sys.argv)>1 else 'corpus/pdf/fda830ff5c7d4cc6fdf817376f8887b6.pdf')
if path.suffix.lower()=='.zip':data=path.read_bytes()
else:
 import fitz
 assert sha(path.read_bytes())=='95844996325bd266324a43a2b16c57b78888afe440bc3d304b1205f940fda0cb'
 with fitz.open(path) as p:data=p.embfile_get('Ordinary-descent.zip')
with zipfile.ZipFile(io.BytesIO(data)) as z:
 ordinary=z.read('ORDINARY.jsonl')
 charts=z.read('CHARTS.jsonl')
assert sha(ordinary)=='c6cb882fc5100613db67cf1c5f39caa5ed5b54b867de5f3773da1c66e285f360'
assert sha(charts)=='f92da27b4e86f0c852d9ae00d6d66c8d5a047eabc58ea0d985817089b3d66821'
maskraw=gzip.decompress(Path('local/middle-mask.bin.gz').read_bytes())
assert sha(maskraw)=='1ff57bea9ac7d509ed41fe24fe233a4e193010baeb916e6d33f9878a66da24b4'
def step(a,b,h):
 assert 0<=h<=23
 for _ in range(h):
  assert a%2==0
  if b%2:a,b=3*a//2,(3*b+1)//2
  else:a,b=a//2,b//2
 return a,b
def audit(raw,chart=False):
 out=set()
 for l in raw.splitlines():
  a,b,c,d,i,j=json.loads(l)
  if chart:
   assert 0<b<a and b%2 and a%2==0
   x,y=6*a,6*b+1
  else:
   assert 2<=b<=a+1
   x,y=a,b
  assert 0<c<=x and 0<d<y and step(x,y,i)==step(c,d,j)
  out.add((a,b%a))
 return out
O=audit(ordinary);C=audit(charts,True)
assert len(O)==8474 and len(C)==10261
def pull(rows,h,k):
 # Pull each address back by x=h*t+k, t nonnegative and x in domain.
 pairs=set()
 for a,b in rows:
  g=math.gcd(h,a)
  if (b-k)%g:continue
  q=a//g
  pairs.add((q,(((b-k)//g)*pow(h//g,-1,q))%q))
 return pairs
@lru_cache(None)
def tritmask(T,a,b):
 return (((1<<T)-1)//((1<<a)-1))<<b
def split(rows,B,T):
 # Keys are nodes in the low-to-high binary tree. Values mark excluded trits.
 nod=defaultdict(int);branch=set()
 for a,b in rows:
  assert (B*T)%a==0
  i=(a&-a);j=a//i
  x=i+(b%i)
  nod[x]|=tritmask(T,j,b%j)
  # Dropping the most significant address bit drops the last chosen low-order bit.
  y=i//2
  while y:
   branch.add(y+(b%y));y//=2
 return nod,branch
def count(rows,B,T):
 nd,splitset=split(rows,B,T)
 def rec(a,b,allow):
  k=a+b;allow &= ~nd.get(k,0)
  if not allow:return 0
  if k not in splitset:return (B//a)*allow.bit_count()
  return rec(2*a,b,allow)+rec(2*a,b+a,allow)
 return rec(1,0,(1<<T)-1)
N=2**23*3**7
assert count(O,2**23,3**7)==181078896
for h,k in [(24,7),(96,91),(96,27),(24,15)]:
 print('remaining m',k,'mod',h,count(pull(O,h,k),2**23//(h&-h),729),'of',N//h)
assert sum(count(pull(O,h,k),2**23//(h&-h),729) for h,k in [(24,7),(96,91),(96,27),(24,15)])==181078896
B,T=2**18,729
ch=pull(C,2,1);o=pull(O,12,7)
assert count(ch,B,T)==8716996
assert count(ch|o,8*B,T)==count(o,8*B,T)
mask=[int.from_bytes(maskraw[92*i:92*i+92],'little') for i in range(B)]
assert sum(r.bit_count() for r in mask)==34823243 and all(0<=m<1<<T for m in mask)
# The binary index equals k for v=2k+1, but published trits are v, not k.
translated={w:sum(((w>>((2*r+1)%729))&1)<<r for r in range(729)) for w in set(mask)}
a,b=split(ch,B,T);c,d=split(o,8*B,T)
rows={};sums=Counter();high=Counter()
def f(i,j,C1,O1):
 k=i+j
 C1&=~a.get(k,0);O1&=~c.get(k,0)
 if i<B:
  f(i*2,j,C1,O1);f(i*2,j+i,C1,O1)
  return
 def expand(bn,t,first):
  if bn==8*B or bn+t not in d:return [(t,first,8*B//bn)]
  return expand(bn*2,t,first&~c.get(2*bn+t,0))+expand(bn*2,t+bn,first&~c.get(3*bn+t,0))
 w=translated[mask[j]];sums['CHARTS']+=C1.bit_count();sums['CHARTS + P052']+=(C1&w).bit_count()
 base=proj=0
 for t,view,mult in expand(i,j,O1):
  assert view&~C1==0
  sums['ORDINARY']+=view.bit_count()*mult
  sums['ORDINARY + P052']+=(view&w).bit_count()*mult
  base|=view;proj|=view&w
  if view&w:
   for r in range(t,B*8,B*8//mult):
    rows[r]=view&w
    high[(2*r+1)%16]+=(view&w).bit_count()
 sums['ORDINARY projection']+=base.bit_count()
 sums['joint projection']+=proj.bit_count()
f(1,0,(1<<T)-1,(1<<T)-1)
print(sums,high,len(rows),len(set(rows.values())))
assert sums['CHARTS']==8716996 and sums['ORDINARY']==count(o,8*B,T) and sums['ORDINARY + P052']==sum(m.bit_count() for m in rows.values())
res=bytearray()
for ix in sorted(rows):res+=ix.to_bytes(3,'little')+rows[ix].to_bytes(92,'little')
print('raw size',len(res),'SHA256',sha(res))
Path('intersection-mask.bin.gz').write_bytes(gzip.compress(res,compresslevel=6,mtime=0))
