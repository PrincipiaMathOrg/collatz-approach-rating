"""Replay n-c450b99a16. A failure must show up on the specified odd pair.
Proof target: obtain the implication from 8w-3 to 8w-1 for the designated w at
every remaining least failure m. The source table is necessary, not a proof of this target.
No enumeration of individual trajectories. Intersect with the two fixed P041 products.
"""
import csv,json,math,collections
from pathlib import Path
p=json.loads(Path('First-failure.json').read_text('utf-8-sig'))
base=2**23
masks=[int(s,16) for s in p['masks']]
assert base*2187==int(p['period'])
def count_mod(a,b):
 # m=a*t+b. Split congruences through the binary and ternary factors.
 a2=a&-a;a3=a//a2
 assert base%a2==0 and 2187%a3==0
 totals=[sum((msk>>i)&1 for i in range(b%a3,2187,a3)) for msk in masks]
 return sum(base//max(a2,d)*totals[j] for d,r,j in p['blocks'] if (r-b)%min(d,a2)==0)
def until(form,i):
 d,c=form
 for j in range(i):
  assert d>0 and not d%2
  if c%2:d,c=3*d,3*c+1
  d//=2;c//=2
 return d,c
sheets=[
(12,3,3,1,9,2,0,0,3,0),
(24,7,3,1,24,5,0,0,0,0),
(48,19,0,0,27,11,4,0,0,0),
(96,43,0,0,81,37,5,0,0,0),
(192,91,27,13,144,67,3,0,0,1),
(384,187,0,0,243,119,7,0,0,0),
(768,379,0,0,729,361,8,0,0,0),
(1536,763,243,121,1296,643,6,0,0,1),
(3072,1531,0,0,2187,1091,10,0,0,0),
(9216,3067,98304,32731,8192,2727,10,18,7,2),
(9216,6139,196608,131002,5832,3886,10,19,16,0),
(9216,9211,0,0,8192,8187,0,3,0,0)]
def check():
 out=[];seen=set()
 for a,b,c,d,g,h,i,j,l,r in sheets:
  assert a%12==0 and b%12 in {3,7} and 9216%a==0 and 0<=b<a and g<=a and 0<h<b
  for q in range(b,9216,a):
   assert q not in seen
   seen.add(q)
  n=count_mod(a,b)
  if not c:
   assert until((a,b),i)==until((g,h),j)
   assert n==0
  else:
   assert d>0 and c%3==0 and d%3==1
   fail=(2*a,2*b+1) if a==12 else (a,b)
   assert until(fail,i)==until((8*c,8*d-1),j)
   assert until((8*c,8*d-3),l)==until((g,h),r)
   assert until((8*c,8*d-3),3)==(3*c,3*d-1)
   assert until((8*c,8*d-1),3)==(27*c,27*d-1)
   if b in (3067,6139):assert 3*c<=64*a and 3*d<=64*b+110
   else:assert 4*c<=a and 4*d<=b+1
  out.append((a,b,c or '',d or '',g,h,'2m+1' if a==12 else 'm',i,j,l if c else '',r if c else '',n))
 assert seen=={t for t in range(9216) if t%12 in (3,7)}
 assert sum(row[-1] for row in out)==177130623
 with open('Odd-neighbor.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['m slope','m offset','w slope','w offset','smaller slope','smaller offset','failing arm','arm clock','8w−1 clock or smaller clock if w absent','8w−3 clock','smaller clock if w present','P041 residual addresses'])
  w.writerows(out)
 print('All identities passed',[(q[1],q[-1]) for q in out])
if __name__=='__main__':check()
