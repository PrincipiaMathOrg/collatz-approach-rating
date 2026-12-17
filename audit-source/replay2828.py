"""Read only the P496 arithmetic tables. Replay signed membership and affine drops.
Target is the original guarded Q(P,B). Existing cheaper siblings are available
if the central issuer survives, or if no issuer survives. No other conclusion
is inferred from a failed upper bound test. Only the published 13 levels replayed.
"""
import json,math,hashlib,csv
from pathlib import Path
from extras import fetch,row
def value(idx):return json.loads(fetch('P496',row('P496')['attachments'][idx]['name']))
def write(name,cols,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(cols);w.writerows(rows)
def read(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig')))
s=read('Sparse-18822')
r=[list(map(int,list(x.values())[1:5])) for x in s]
comp=value(99)['q2828']['compatible']
bx,dx=r[2828][2:]
hit=[]
def af(n,d,h):
 for _ in range(h):
  assert d%2==0
  if n%2:n,d=3*n+1,3*d
  n//=2;d//=2
 return n,d
for i,(a,l,b,d) in enumerate(r):
 g=math.gcd(d,dx)
 if (b-bx)%g:continue
 mo=d//g
 u=((b-bx)//g*pow(dx//g,-1,mo))%mo
 while bx+dx*u<b:u+=mo
 t=(bx+dx*u-b)//d
 assert b+d*t==bx+dx*u and t>=0
 hit.append([i,u,mo,t,dx//g,a+l*t,l*(dx//g)])
assert hit==[x[:7] for x in comp] and len(hit)==23
for i,u,mo,t,slope,base,step,h in comp:
 if i==2828 or h is None:continue
 a,b=af(base,step,h)
 assert 0<a<base and b<=step and h<=base.bit_length()
print('Intersections and drops',len(comp),sum(type(x[-1])==int for x in comp))
published=value(95)
D=1<<13
all_allowed=[]
evidence=[]
def first_drop(a,b):
 # A uniform decrease when point value and affine slope satisfy the strict/weak pair.
 x,y=a,b
 for k in range(1,a.bit_length()+1):
  if y%2:return None
  if x%2:x,y=3*x+1,3*y
  x//=2;y//=2
  if x<a and y<=b:return k
 return None
for i,u,mo,t,slope,base,step,h in comp:
 if h is not None:continue
 ev=next(e for e in published['physical_rows'] if e['request']==i)
 assert ev['parameter']==[u,mo] and ev['depth']==13
 # Rebuild the receipt partition independently, then match its record hash.
 leaves=[];mask=[False]*D
 stack=[(0,1)]
 while stack:
  j,m=stack.pop()
  delta=first_drop(base+j*step,m*step)
  if delta is not None:
   leaves.append((j,m,delta))
   for k in range(j,D,m):
    assert not mask[k]
    mask[k]=True
   evidence.append([i,u,mo,j,m,delta,base+j*step,step*m])
  elif m<D:stack.extend([(j+m,m*2),(j,m*2)])
 assert len(leaves)==ev['affine_certificates'] and ev['bought_classes']==sum(mask)
 assert hashlib.sha256(json.dumps(leaves,separators=(',',':')).encode()).hexdigest()==ev['ordered_leaf_hash']
 for j,bought in enumerate(mask):
  if not bought:
   for q in range(59049//mo):
    a=u+mo*(j+q*D)
    all_allowed.append((a,a%59049,i,j,(a-a%59049)//59049,a%16384))
 print('Replayed',i,len(leaves),sum(mask),D-sum(mask),'u=0 mod 8192 among survivors?',not mask[(-u*pow(mo,-1,D))%D])
long=59049*D
assert len(set(z[0] for z in all_allowed))==len(all_allowed)==published['remaining_classes']==21542
assert long==published['common_modulus']
assert all(0<=v<long and v%59049==res for v,res,*rest in all_allowed)
write('2828-binary-leaves','Issuer|u origin|u stride|w residue|w modulus|Uniform drop time|Issuer source constant|Issuer source slope'.split('|'),evidence)
normalized=[]
for rx in sorted(all_allowed):
 u=rx[0]
 b=bx+dx*u;d=dx*long
 lo=af(b,d,35);hi=af(9*b-1,9*d,35)
 assert lo[1]%2==hi[1]%2==1 and lo!=hi
 assert lo==af(15968380+14348907*u,14348907*long,13)
 assert hi==af(1293438203+1162261467*u,1162261467*long,13)
 normalized.append([*rx,*lo,*hi,'unequal slopes' if lo[1]!=hi[1] else 'equal slopes, different constants'])
assert sum(z[-1]=='unequal slopes' for z in normalized)==20549
write('2828-binary-remainder','u mod 483729408|u mod 59049|Issuer|Issuer parameter w mod 8192|t mod 8192 in u=r+59049t|Representative u mod 16384, first of two lifts|T^35 lower constant|T^35 lower slope|T^35 upper constant|T^35 upper slope|Nonidentity check'.split('|'),normalized)
base=read('2828-classes')
S=1<<136
q=read('Sparse-checks')[2828];assert int(q['Cofactor stride'])==S and int(q['Cofactor start t'])==0
data=[]
for x in base:
 a=int(x['u residue r'])
 t=(-a*pow(59049,-1,S))%S
 u=a+59049*t
 assert u%S==0 and u%59049==a and 0<u<59049*S
 m=[l[0] for l in all_allowed if l[1]==a]
 data.append([a,len(m),D-len(m),t,S,u,59049*S,'yes' if u%long in m else 'no'])
write('2828-refinement',['u mod 59049','Possible remaining lifts of 8192','Lifts excluded by P496','P485 t residue','t modulus','P485 u residue','u modulus','Still present in P496 upper set'],data)
print('Cofactors',len(all_allowed),long,'percentage',100*(1-len(all_allowed)/long))
print([x[:3]+x[-1:] for x in data])
