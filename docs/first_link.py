"""Independently check the first-true occurrence table n-8d53e21f90.
The remaining target S49 is a directed reach-one implication on these rows.
All integers are exact. This checks only the reduction. No research code from
the supplied note is executed. Input JSON contains 91+290 affine paths.
"""
import csv,hashlib,json,collections,itertools,math
from pathlib import Path
def tab(name,head,values):
 with Path(name+'.csv').open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(head);w.writerows(values)
def cut(z):return (3*z+1)//2 if z&1 else z//2
def nu(z):return (z&-z).bit_length()-1
def forward(a,b,n=None):
 if n is None:n=nu(b)
 assert a>0 and b>0 and b%(1<<n)==0
 k=0
 for _ in range(n):
  if a&1:
   a,b=3*a+1,3*b;k+=1
  a//=2;b//=2
 return a,b,k
def consequence(n,r,h):
 # The labels just before link h are false at a first success.
 # Try smaller starts at fixed clocks, including three forms of inverse orbit.
 A,B=n;u,b=r
 for time in range(19):
  if u<A and b<=B:return (time,0,u,b)
  for shift,period,odd in ((1,1,1),(5,3,2),(17,11,7)):
   j=period;pow3=3**odd
   while b%pow3==0 and (u+shift)%pow3==0:
    x=((u+shift)//pow3<<j)-shift
    y=(b//pow3)<<j
    if 0<x<A and y<=B and y%(1<<j)==0 and forward(x,y,j)[:2]==(u,b):return time,j,x,y
    j+=period;pow3*=3**odd
  if time<18:u,b,_=forward(u,b,1)
 return None
def weak_inputs(bits=18):
 # Solve the affine congruence for each word of weight at most three.
 for weight in range(4):
  for pos in itertools.combinations(range(bits),weight):
   r=0;offset=0;factor=1
   for j in range(bits):
    bit=int(j in pos)
    extra=(bit-offset)&1
    r+=extra<<j
    offset+=extra*factor
    if bit:offset=3*offset+1;factor*=3
    offset//=2
   z=r
   for j in range(bits):
    assert (z&1)==int(j in pos)
    z=cut(z)
   yield r
def check():
 primary,extra=json.loads(Path('First-link-data.json').read_text('utf8'))
 assert (len(primary),len(extra))==(91,290)
 mult=2**18
 bad={1,2}
 for _ in range(18):bad={2*q for q in bad}|{(2*q-1)//3 for q in bad if q%3==2}
 weak=set(weak_inputs())
 assert len(weak)==988
 small=set();rows=[];sums=[];Alt=collections.defaultdict(list);First={}
 seen=set();M=max(r[0][1] for r in primary)
 for batch,table in [('P',primary),('A',extra)]:
  for seq,((a,b),path) in enumerate(table,1):
   code=f'{batch}{seq:03d}'
   assert 0<a<b and a%4==3 and b==2**nu(b) and path
   chain=[forward(a,b)[:2]]
   for i,(c,d) in enumerate(path[:-1],1):
    assert 0<c<4096*a and 0<d<=4096*b and c%6==1 and d%6==0
    e=nu(d)
    assert e<=22 and forward(27*c-1,27*d)[:2]==chain[-1]
    u,v,k=forward(c,d)
    assert k>=4 and v%2==1 and u>2
    for z in bad:
     if z>=u and (z-u)%v==0:small.add(a+b*((z-u)//v))
    rows.append((code,a,b,i,c,d,e,u,v,k,*path[-1]))
    chain.append((u,v))
   x,y=path[-1]
   assert 0<x<a and 0<y<=b and forward(x,y)[:2]==chain[-1]
   if batch=='P':
    assert not seen.intersection(range(a,M,b))
    seen.update(range(a,M,b));First[code]=(a,b,chain)
   else:Alt[a,b].append((code,chain[1:]))
 assert seen==set(range(3,M,4))
 table_small=[]
 for n in sorted(small):
  z=n;t=0
  while z>1 and t<=245:z=cut(z);t+=1
  assert z==1
  table_small.append((n,t))
 assert len(small)==129 and max(t for n,t in table_small)==245
 periods=sorted({w for a,w in Alt})
 def substitution(A,B):
  for w in periods:
   if w>B:return
   t,r=divmod(A,w)
   if (r,w) not in Alt:continue
   h=min(18,nu(B//w))
   for label,group in Alt[r,w]:
    ok=True
    for u,v in group:
     z=u+v*t;left=4
     for _ in range(h):
      left-=z&1
      if not left:break
      z=cut(z)
     if left:
      ok=False;break
    if ok:return label
 swap=drop=0
 digest=hashlib.sha256()
 for label,(a,b,labels) in First.items():
  B=b*mult
  for h,(u,v) in enumerate(labels[1:],1):
   vi=pow(v,-1,mult)
   choices=collections.Counter()
   for residue in sorted(weak):
    t=(residue-u)*vi%mult
    A=a+b*t
    sub=substitution(A,B)
    if sub:
     swap+=1;choices[sub]+=1
     witness=sub
    else:
     for j,(c,d) in enumerate(labels[:h]):
      proof=consequence((A,B),(c+d*t,d*mult),j)
      if proof is not None:break
     assert proof is not None,(label,h,residue)
     drop+=1;choices['drop']+=1
     witness=(j,proof)
    digest.update(f'{label},{h},{residue},{witness}\n'.encode())
   sums.append([label,h,988-choices['drop'],choices['drop'],' '.join(k for k in sorted(choices) if k!='drop')])
 assert len(sums)==358 and (swap,drop)==(349008,4696)
 tab('First-link-rows',['Path','n constant','n slope','Link','v constant','v slope','e','U constant','U slope','Prefix odds','smaller constant','smaller slope'],rows)
 tab('First-link-summary',['Primary path','Link','Switches','Earlier drops','Replacement path IDs'],sums)
 tab('First-link-small',['Start','First arrival at 1'],table_small)
 print('Checked',len(rows),'link occurrences',len(sums),'primary',swap,drop,len(small),max(t for n,t in table_small),'ordered replay digest',digest.hexdigest())
if __name__=='__main__':check()
