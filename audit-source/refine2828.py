"""Cross-reference the published progression proofs on the P496 cofactor upper set.
All intersections are computed by prefix inclusion and CRT, never by sampling.
"""
from replay2828 import *
from fractions import Fraction as Q
from collections import defaultdict
import re
K=196609
def hosted(name):
 fn='Collatz/Community/Ledger/OneFamilySparse2828'+name+'.lean'
 tx=Path('corpus/lean',fn).read_text(encoding='utf-8-sig')
 m=next(z for z in json.load(open('corpus/lean-late.json',encoding='utf-8'))['files'] if z['path']==fn)
 assert m['sorries']==0 and hashlib.sha256(tx.encode()).hexdigest()==m['sha']
 return tx
additional=json.loads(fetch('P223',row('P223')['attachments'][12]['name']))
assert (additional['u_residue'],additional['u_modulus'])==(12655,16384)
# Derive the death of issuer 7461 on this specific intersection.
q7461=next(x for x in additional['dropped'] if x['row']==7461)
a,v,b,d=r[7461]
r0,s0=additional['buyer']
assert (r0,s0)==(bx+dx*12655,dx*16384)
assert b+d*q7461['t0']>=r0 and (b+d*q7461['t0']-r0)%s0==0
assert q7461['t_stride']==s0//math.gcd(d,s0) and 0<=q7461['t0']<q7461['t_stride']
n=a+v*q7461['t0'];delta=v*q7461['t_stride']
ah,bh=af(n,delta,q7461['k'])
assert ah<n and bh<=delta and q7461['k']<=n.bit_length()
print('P223',q7461['k'])
rules=[];binary=[];ternary=[];mixed=[]
def record(src,u,d,domain='both',proof='hosted statement'):
 assert 0<=u<d,(src,u,d)
 rules.append([src,u,d,domain,proof])
 if src=='OrdinaryTrits':mixed.append((u,d))
 elif d&(d-1)==0:binary.append((u,d,domain))
 else:ternary.append((u,d))
record('P223',12655,16384,'52333 only','Replayed drop 7461 and P496 incidence')
record('P485',0,1<<136,'both','Replayed two forward paths and lift')
s=hosted('ValuationMergers')
vals=re.findall(r'⟨(\d+),(\d+),(\d+),(\d+),(\d+)⟩',s)
for p in vals:
 h,unit,bits,a,k=map(int,p);d=1<<(h+bits)
 assert af(bx+dx*a,dx*d,k)==af(9*(bx+dx*a)-1,9*dx*d,k)
 record('ValuationMergers',a,d,'both','Replayed ordinary identity')
s=hosted('ExceptionalPorts')
ports=re.findall(r'⟨(true|false),(\d+),(\d+),⟨([\d,]+)⟩,⟨([\d,]+)⟩⟩',s)
for side,rem,h,lo,hi in ports:
 a,d=(52333,59049) if side=='true' else (5958,6561)
 u=a+int(rem)*d;du=d*3**int(h)
 B=bx+dx*u;D0=dx*du
 for part,base,stride in [(lo,B,D0),(hi,9*B-1,9*D0)]:
  clock,y,l,k=map(int,part.split(','))
  assert 0<y*K<=B and K*l<=D0 and af(base,stride,clock)==af(y,l,k)
 record('ExceptionalPorts',u,du,'both','Replayed both affordable port identities')
s=hosted('PairedCentres')
pc=re.findall(r'below : TriplingAgreementBelowWith V P \(buyer \((52333|5958)\+(59049|6561)\*\((\d+)\+3\^(\d+)\*j\)\)\)',s)
for aa,dd,z,h in pc:
 record('PairedCentres',int(aa)+int(dd)*int(z),int(dd)*3**int(h))
s=hosted('OrdinaryTrits')
ords=re.findall(r'⟨(\d+),(\d+),(\d+),(\d+),(\d+),(\d+)⟩',s)
for part in ords:
 a,h,b,d,p,q=map(int,part)
 u=273969519+(1<<29)*a;du=(1<<29)*3**(8+h)
 B=bx+u*dx;S0=dx*du
 assert 0<b*K<B and K*d<=S0 and af(B,S0,p)==af(b,d,q)
 record('OrdinaryTrits',u,du,'both','Replayed lower port, uses hosted upper port')
print('Published',len(vals),len(ports),len(pc),len(ords))
assert [len(vals),len(ports),len(pc),len(ords)]==[37,52,5,29]
write('2828-subfamilies','Source|u first|u modulus|Apply within P496 remaining classes|Verification'.split('|'),rules)
def prefix_union(items):
 lane=[]
 for a,d in sorted(set(items),key=lambda p:p[1]):
  for x,y in lane:
   assert d%y==0
   if a%y==x:break
  else:lane.append((a,d))
 return lane
def measure(rays):return sum((Q(1,n) for a,n in rays),Q(0))
# Split by the ten disjoint mod 59049 residues. Use uniform conditional measures.
result=[]
for a in sorted(set(z[1] for z in all_allowed)):
 bits={v%D for v,k,*_ in all_allowed if a==k}
 start=Q(len(bits),D)
 use=[(x,y) for x,y,dom in binary if dom=='both' or a==52333]
 assert all(n%D==0 for x,n in use)
 char=prefix_union([(x,y) for x,y in use if x%D in bits])
 remain=start-measure(char)
 # Conditional measure on u mod 59049.
 def trits(tup):
  assert all(n%59049==0 for _,n in tup)
  return [(x//59049,n//59049) for x,n in tup if x%59049==a]
 loose=trits(ternary)
 sig=prefix_union(loose)
 together=prefix_union(loose+trits([(x%(n>>29),n>>29) for x,n in mixed]))
 # Every mixed address has the same binary residue. Intersect it with live prefixes.
 h0=273969519;h1=1<<29
 assert all(z%h1==h0 and d%h1==0 and (d//h1)%2==1 for z,d in mixed)
 if h0%D not in bits:both=Q(0)
 else:
  both=Q(1,h1)
  for x,y in char:
   if (x-h0)%min(y,h1)==0:both-=Q(1,max(y,h1))
 assert 0<=both<=remain
 after=remain*(1-measure(sig))-both*(measure(together)-measure(sig))
 assert 0<after<=remain<=start
 result.append([a,len(bits),str(start),str(start-remain),str(remain-after),str(after),format(float(after)*100,'.10f')])
write('2828-upper-bounds','u mod 59049|P496 lifts of 8192|P496 upper share|Additional binary share removed|Additional ternary or mixed share removed|Residual upper share|Percentage of this class still possible'.split('|'),result)
bound=sum(Q(t[5]) for t in result)/59049
print('Combined upper',str(bound),float(bound)*100,'paid at least',100*(1-float(bound)))
print('Per class',[(r[0],r[-1]) for r in result])
