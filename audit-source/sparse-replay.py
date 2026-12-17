"""Audit P485's supplied certificates without executing attached code.
The obligation is StepOn Residual4 at V. At a listed b, ordinary paths to
1 or to z with 196609*z<=b suffice under Below by the original interval.
Verify this exact subfamily only, plus the claimed positive lift classes.
No proof of a uniform statement outside those classes follows.
"""
import sys
sys.path.insert(0,'local')
from sparse_audit import *
K=196609
def forward(y):
 return (3*y+1)//2 if y%2 else y//2
def arm(b,k,h):
 y=k*b-(k==9)
 odds=0
 for _ in range(h):
  assert y>max(1,b//K)
  odds+=y%2
  y=forward(y)
 assert 0<y<=max(1,b//K)
 z=y
 first=h
 for more in range(390):
  if k*K*3**odds<1<<h:break
  assert b<K
  odds+=y%2
  h+=1;y=forward(y)
 assert k*K*3**odds<1<<h
 return first,z,h,y,odds
def verify(b,h1,h2):
 x=arm(b,1,h1);y=arm(b,9,h2)
 h=max(4,x[2],y[2])
 step=9<<h
 assert step>b
 for factor,(_,_,clock,end,odd) in zip((1,9),(x,y)):
  delta=factor*3**odd*(step>>clock)
  assert step>K*delta and b+step>=K*(end+delta)
  assert clock<=(b+step).bit_length()
 return [h1,x[1],h2,y[1],h,x[2],x[3],x[4],y[2],y[3],y[4]]
paid={b:verify(b,*hw) for b,hw in zip(sorted(centres),clocks)}
assert len(paid)==18613 and sum(b<K for b in paid)==31
assert max(max(v[0],v[2]) for v in paid.values())==354
assert max(max(v[0],v[2])-b.bit_length() for b,v in paid.items())==329
# The nested binary classes are disjoint iff no existing prefix matches.
levels=dd(set)
for b,v in sorted(paid.items(),key=lambda p:p[1][4]):
 k,a=(b-10)//144,v[4]-4
 assert not any(k%(1<<j) in s for j,s in levels.items())
 levels[a].add(k%(1<<a))
assert (min(levels),max(levels))==(28,350)
print('Receipt clocks, positive lifts and disjointness',len(paid),'depths',min(levels),max(levels))
late=json.loads((C/'late'/'lean.json').read_text('utf-8'))
last=json.loads((C/'final'/'lean-new.json').read_text('utf-8'))
for f in last:f['final']=True
late+=last
new=[]
cnt=0
for f in late:
 m=re.search(r'OneFamilyFundedIssuer(\d+)\.lean$',f['path'])
 if not m:continue
 txt=(C/('final' if f.get('final') else 'late')/(f['sha']+'.lean')).read_text('utf-8-sig')
 assert hashlib.sha256(txt.encode()).hexdigest()==f['sha']
 i=int(m.group(1));bb,dd0=bp(i)
 group=txt.split('def receipts'+str(i)+' ')[1].split(']')[0]
 new.extend(pp(bb+dd0*int(j),dd0*3**int(k)) for j,k in re.findall(r'⟨(\d+),(\d+),',group))
 cnt+=1
ext=envelope(reg+new)
total={i:val[i]+ext[i]-eb[i] for i in val}
print('Late issuer files, added receipts, total receipts',cnt,len(new),len(reg+new))
print('New maximum fraction',float(max(total.values())),max(total,key=total.get))
assert all(q<1 for q in total.values())
results=[]
for line in guard.splitlines():
 i,t,yes=map(int,line.split())
 a,d=bp(i)
 R=[i,str(w[i]),str(native.get(i,'')),str(ext.get(i,0)),str(total.get(i,''))]
 if i in direct: R+=['All, direct']
 elif i==14750:R+=['All, donor']
 elif i==15063:R+=['Empty']
 else:
  assert t>=0
  b=a+d*t
  v=paid[b];s=9<<v[4]
  period=s//math.gcd(s,d)
  assert d*period%s==0
  R+=['P485 forward class',t,period,b,*v]
 results.append(R)
assert len(results)==18822 and sum(len(x)>6 for x in results)==18794
head='Request|20 disjoint classes, exact congruence fraction|Native 14-bit fraction, P432|Issuer lift upper fraction, including supplement|Upper fraction for specified menus, excluding whole rows|Reason|Cofactor start t|Cofactor stride|Buyer b at t|Lower first clock|Lower first value|Upper first clock|Upper first value|L for b plus 9 times 2^L|Lower lift clock|Lower lift value|Lower odd count|Upper lift clock|Upper lift value|Upper odd count'.split('|')
with open('Sparse-checks.csv','w',newline='',encoding='utf-8-sig') as f:
 wr=csv.writer(f);wr.writerow(head);wr.writerows(x+['']*(len(head)-len(x)) for x in results)
print('2828:',results[2828])
