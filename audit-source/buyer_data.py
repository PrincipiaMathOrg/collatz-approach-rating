"""Check the published Sparse tables, sibling identities, and exact affine forms.
No code embedded in the papers is executed. Read from the snapshot in corpus/.
"""
import csv,json,gzip,collections,hashlib
from extras import fetch,row
sha=lambda d:hashlib.sha256(d).hexdigest()
def item(i,j):
 p='P'+str(i); name=row(p)['attachments'][j]['name'];b=fetch(p,name)
 if name.endswith('.gz'):b=gzip.decompress(b)
 return json.loads(b) if '.json' in name else b.decode('utf8')
def table(n,s,data):
 with open(n+'.csv','w',newline='',encoding='utf-8-sig') as file:
  w=csv.writer(file);w.writerow(s.split('|'));w.writerows(data)
def walk(a,b,k):
 for _ in range(k):
  assert b%2==0
  if a%2:a,b=3*a+1,3*b
  a//=2;b//=2
 return a,b
v2=lambda d:(d&-d).bit_length()-1
def norm(b,d):
 h=v2(d);a,x=walk(b,d,h);c,y=walk(9*b-1,9*d,h)
 assert x%2==y%2==1
 return h,a,x,c,y
def drop(x,s):
 b,d=x,s
 for j in range(1,v2(s)+1):
  b,d=walk(b,d,1)
  if d<s:
   assert b<x
   return j
 return 0
r=item(436,20)
assert sha(json.dumps(r,separators=(',',':')).encode())==item(485,14)['table_sha256']==item(494,13)['decoded_table_sha256']
assert sha(''.join(f'{a}\t{s}\t{(b-10)//144}\t{d//144}\n' for a,s,b,d in r).encode())=='43684ded9aca61364c806e8d2e063adb014675841b922bb61547d91ecd30a1e5'
assert sha(item(485,29).encode())==item(432,2)['original_sha256']
prior=item(494,15)
first=set(prior['removed_requests'])
next153={i for x in item(494,23).values() for i in x['removed']}
assert len(first)==53 and 2828 in first and len(next153)==153 and len(first|next153)==206
meets=[]
for idx,res,step,links in prior['clauses']['2828']:
 assert idx==2828 and step==2
 def arm(i,e):
  b,d=r[i][2:];b+=d*res;d*=step
  return (9*b-1,9*d) if e else (b,d)
 for op in links:
  if op[0]=='T':
   _,[i,e],p,[j,f],k,expected=op
   l=walk(*arm(i,e),p);s=walk(*arm(j,f),k)
   assert l==s==tuple(expected)
   meets.append([res,i,e,p,j,f,k,*l])
  else:
   _,i=op
   assert i in (2827,2829)
   assert r[i][:2]==r[idx][:2] and all(a<b for a,b in zip(r[i][2:],r[idx][2:]))
assert len(meets)==5
table('2828-meetings','u mod 2|Request A|Upper A|Clock A|Request B|Upper B|Clock B|Common constant|Common slope in t for u=2t+residue',meets)
grid=item(432,10);controls=item(432,34);census=item(432,2)
ok=set(tuple(z) for z in census['earlier_sibling_rows'])
ok.update(tuple(z['pair']) for z in item(432,33)['transport'])
assert sha(''.join(f'{i}\t{l}\n' for i,l in sorted(ok)).encode())==controls['positive_list_sha256']
w=item(432,40);assert sha(w.encode())==controls['decompressed_witness_sha256']
no={(int(i),int(j)):(int(t),int(u),side) for i,j,t,u,side in (s.split() for s in w.splitlines())}
groups=collections.defaultdict(list)
for i,(a,s,b,d) in enumerate(r):groups[a,s].append(i)
pairs={(i,j) for i,(a,s,b,d) in enumerate(r) for j in groups[a,s] if r[j][2]<b and r[j][3]<=d}
assert pairs==ok|set(no) and ok.isdisjoint(no)
assert len(pairs)==10550 and len(ok)==2386 and len(no)==8164
assert len({i for i,j in ok})==1803
assert len({r[i][2]+r[i][3]*t for (i,j),(t,u,h) in no.items()})==6715
donor=collections.defaultdict(list);counter=collections.defaultdict(list)
for i,j in sorted(ok):donor[i].append(j)
for i,j in sorted(no):counter[i].append(j)
singles={x[0] for x in census['single_cofinal_issuer']}
empty=set(census['empty']);assert empty=={15063}
depth={z[0]:z[1:] for z in grid['row_free_purchased_outside']}
assert len(depth)==1794 and all(sum(z)==2**14 for z in depth.values())
for extra in item(432,33)['endpoint_counts']:
 assert extra['row'] not in depth and not extra['previous_purchased']
 depth[extra['row']]=[extra[k] for k in ('direct','additional','outstanding')]
assert len(depth)==1803 and all(sum(z)==2**14 for z in depth.values())
assert list(map(sum,zip(*depth.values())))==[1957296,4086080,23496976]
assert set(depth)==set(donor)
assert sorted(i for i,z in depth.items() if z[2]==0)==[14567,14750]
direct=set();slow=set();data=[]
for i,(a,s,b,d) in enumerate(r):
 assert d%144==0 and b%144==10
 delay=drop(a,s)
 if delay:slow.add(i)
 h,A,X,C,Y=norm(b,d)
 status='No whole-row finding in this lower bound'
 if (A,X)==(C,Y):direct.add(i);status='Direct meeting'
 elif i in empty:status='No retained buyers'
 elif i in {13714,13719}:status='Sibling proof at all parameters'
 elif i in grid['complete_rows']:status='Covered at depth 14'
 data.append([i,a,s,b,d,h,A,X,C,Y,'yes' if i not in direct else 'no',status,
 'drop by '+str(delay) if delay else 'no forced drop','none' if i in empty else 'one' if i in singles else 'multiple',
 'original 53' if i in first else 'next 153' if i in next153 else 'kept in 18616',
 ' '.join(map(str,donor[i])),' '.join(map(str,counter[i])),*depth.get(i,['','',''])])
assert len(direct)==26 and len(slow)==10 and slow==set(prior['always_dead'])
assert len(direct|empty|set(grid['complete_rows'])|{13714,13719})==31
assert len(singles)==2637 and len(groups)==10809
assert len({(b,d) for _,_,b,d in r})==len(r)==18822
table('Sparse-18822','Request|Source constant|Source slope|Buyer constant|Buyer slope|Shortcut clocks h|Lower constant A|Lower slope X|Upper constant C|Upper slope Y|Unconditional one-way tail would suffice|Whole output evidence, lower bound only|Own source prefix|Cofinal issuers|Source reduction of P494|Universally cheaper same-source candidates, P432|Candidates with counterexamples, P432|Direct cells at depth 14, P432|Other paid cells at depth 14, P432|Outside this test at depth 14, P432',data)
assert r[2828]==[553831,497664,378082666,339738624] and norm(*r[2828][2:])==(22,15968380,14348907,1293438203,1162261467)
assert [x[:3] for x in prior['q2828']['compatible'] if x[-1] is None]==[[7461,52333,59049],[12217,5958,6561]]
residues=[(7461,52333)]+[(12217,5958+6561*j) for j in range(9)]
assert len(set(x for _,x in residues))==10
t=[]
for j,res in sorted(residues,key=lambda z:z[1]):
 b,d=r[2828][2:]; a,B=b+d*res,d*59049
 h,g,u,p,v=norm(a,B)
 assert h==22 and u==3**25 and v==3**29 and p==81*g-577
 t.append([res,59049,j,a,B,g,u,p,v])
table('2828-classes','u residue r|Modulus|Additional possible issuer|Buyer constant|Buyer stride|T^22 lower constant|T^22 lower slope|T^22 upper constant|T^22 upper slope',t)
print('decoded',len(r),'source forms',len(groups),'equal forms',len(direct),'distinct',len(r)-len(direct),'slow',len(slow),'pair tests',len(pairs))
print('2828',data[2828]);print('classes',[z[0] for z in t])
