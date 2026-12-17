"""Reconcile the original Sparse output coverage in the archived snapshot.
Uses only published chart parameters and tables. No execution of attached code,
no orbit search, no claim that the account is exhaustive over all methods.
Requires PyMuPDF plus the read-only hosted snapshot under ../corpus.
"""
from pathlib import Path
import csv,re,collections,json
O=Path(__file__).resolve().parents[1]
C=O/'corpus'
L=C/'lean'
def csvs(n):
    with (O/n).open('r',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
r=csvs('Sparse-18822.csv'); F=L/'Collatz'/'Community'/'Ledger'
forms={(int(x["Buyer constant"]),int(x["Buyer slope"])):int(x["Request"]) for x in r}
assert len(r)==len(forms)==18822
assert all(int(entry['Request'])==i for i,entry in enumerate(r))
from collections import defaultdict as dd
import fitz,zipfile,io,gzip
def fetch(i,j):
 p=json.loads((C/'doc'/f'P{i}.json').read_text(encoding='utf-8-sig'))
 part=p['attachments'][j]['name'].split('!')
 with fitz.open(O/p['file']) as h:
  obj=h.embfile_get(part[0])
 for name in part[1:]:obj=zipfile.ZipFile(io.BytesIO(obj)).read(name)
 if obj.startswith(b'\x1f\x8b'):obj=gzip.decompress(obj)
 return obj
def item(i,j):return json.loads(fetch(i,j))

import math,itertools,struct,hashlib
from fractions import Fraction as Q
u=(F/'OneFamilyWholeBuyerUnion.lean').read_text(encoding='utf-8-sig')
def tuples(part):
    js=u.split('def '+part+' ',1)[1].split(']',1)[0]
    return [(int(a),int(h)) for a,h in re.findall(r'\((\d+),(\d+)\)',js)]
direct={forms[x] for x in tuples('directForms')}
assert {i for i,e in enumerate(r) if (e['Lower constant A'],e['Lower slope X'])==
        (e['Upper constant C'],e['Upper slope Y'])}==direct and len(direct)==26
c0=direct|{14567,14750,13714,13719,15063}
assert len(c0)==31 and len(set(item(494,15)['removed_requests'])&c0)==29
def bp(i):return int(r[i]['Buyer constant']),int(r[i]['Buyer slope'])
def pp(a,d):
    assert a%144==10 and d%144==0
    return ((a-10)//144,d//144)
def power(a,d):return (((a-10)//16)*pow(9,-1,1<<(d-4))%(1<<(d-4)),1<<(d-4))
sheets=[power(a,d) for a,d in tuples('sheets')]
col=[(i,*pp(*bp(i))) for i in range(len(r))]
assert len(sheets)==16
p18=sheets+[pp(*bp(i)) for i in [14567,14750]]
p19=p18+[pp(785098,42467328)]
p20=p19+[pp(1141976458,1207959552)]
def weight(A,a,d):
    out=Q()
    for x,y in A:
        g=math.gcd(y,d)
        if (a-x)%g==0:
            out+=Q(g,y)
    return out
def disjoint(A):
    return all((x-a)%math.gcd(y,d) for (x,y),(a,d) in itertools.combinations(A,2))
def counts(A,expect):
    assert disjoint(A)
    w={i:weight(A,a,d) for i,a,d in col}
    z={i for i in w if w[i]==1}
    print(len(A),'classes',len(z),'full',sum(0<w[i]<1 for i in w),'partial',sum(Q(1,y) for _,y in A),'density',max((v,i) for i,v in w.items() if i not in c0))
    assert z==expect
    assert all(any((a-x)%y==0 and d%y==0 and a>=x for x,y in A) for i,a,d in col if i in z)
    return w
counts(p18,direct|{14567,14750})
counts(p19,direct|{14567,14750,13714,13719})
w=counts(p20,c0)

claims=item(485,19)
ck=fetch(485,20)
guard=fetch(485,22)

assert hashlib.sha256(guard).hexdigest()==claims['guard_table_sha256']
centres=set()
for l in guard.splitlines():
    i,t,h=map(int,l.split())
    if t>=0 and i not in direct:
        a,d=bp(i)
        centres.add(a+d*t)
clocks=list(struct.iter_unpack('<HH',ck))
assert len(centres)==len(clocks)==18613
decoded=''.join(f'{b} {x} {y}\n' for b,(x,y) in zip(sorted(centres),clocks)).encode()
assert hashlib.sha256(decoded).hexdigest()==claims['decoded_clock_table_sha256']
levels={int(r[i]['Shortcut clocks h'])-4 for i,a,d in col}
assert all(int(r[i]['Shortcut clocks h'])-4==(d&-d).bit_length()-1 for i,a,d in col)
tally=dd(int)
for b,(v,y) in zip(sorted(centres),clocks):
    k=(b-10)//144
    e=max(28,v-4,y-4)
    for level in levels:
        mod=min(level,e)
        tally[level,k%(1<<mod),mod]+=1<<(354-e+mod)
wu={}
for i,a,d in col:
    level=(d&-d).bit_length()-1
    wu[i]=Q(sum(tally.get((level,a%(1<<mod),mod),0) for mod in range(0,level+1)),1<<354)
print('dyadic',float(max(wu.values())),max((float(wu[i]),i) for i in w if i not in c0),max((float(wu[i]+w[i]),i) for i in w if i not in c0))
print('exact maximum of dyadic bounds',max(wu.values()))
assert max(wu.values())<Q(1,255)
stat=item(328,47)
counts37=stat['by_trit_depth']
assert sum(counts37.values())==1571
aux=sum(Q(h,3**int(j)) for j,h in counts37.items())*max((d>>(int(r[i]['Shortcut clocks h'])-4)) for i,a,d in col)
print('ternary',aux,float(aux))
assert all(w[i]+wu[i]+aux<1 for i in w if i not in c0)

# Use exact congruence intersections. Summing gives an upper bound even for overlaps.
def envelope(rowlist):
    blocks=dd(set)
    for x,y in rowlist:
        blocks[y].add(x%y)
    from functools import lru_cache
    @lru_cache(None)
    def lookup(m,n):
        return collections.Counter(a%n for a in blocks[m])
    out=dd(Q)
    for i,a,d in col:
        for m in blocks:
            g=math.gcd(m,d)
            c=lookup(m,g)[a%g]
            if c:out[i]+=Q(c*g,m)
    return out
def pages():
    entries=[]
    for p in F.glob('OneFamilySparse*Dyadic*Page*.lean'):
        lines=p.read_text(encoding='utf-8-sig').splitlines()
        for s in lines:
            if re.match(r'^  \u27e8\d+',s):
                b,h,k=map(int,re.findall(r'\d+',s)[:3])
                entries.append(pp(b,2**h*3**k))
    print('dyadic pages',len(entries))
    assert len(entries)==862
    u=(F/'OneFamilySparseInfiniteDyadicBuyers.lean').read_text(encoding='utf-8-sig')
    for i,rj,mod in re.findall(r'^theorem original(\d+)_(\d+)_(\d+) ',u,flags=re.M):
        a,d=bp(int(i))
        entries.append(pp(a+d*int(rj),d*int(mod)))
    print('with InfiniteDyadicBuyers',len(entries))
    assert len(entries)==939
    return entries
ways=pages()
env=envelope(ways)
print('chart envelope',max((env[i],i) for i in w if i not in c0))
def receipts():
    regs=[]
    num=0
    for p in F.glob('OneFamilyFundedIssuer*.lean'):
        i=int(re.findall(r'\d+',p.name)[0])
        b,d=bp(i)
        u=p.read_text(encoding='utf-8-sig')
        if 'def receipts'+str(i)+' ' not in u:continue
        num+=1
        u=u.split('def receipts'+str(i)+' ')[1].split(']')[0]
        for j,k in re.findall(r'\u27e8(\d+),(\d+),',u):
            regs.append(pp(b+d*int(j),d*3**int(k)))
    print('issued select',num,len(regs))
    assert (num,len(regs))==(221,6800)
    return regs
reg=receipts()
eb=envelope(reg)
print('issuer envelope',max((eb[i],i) for i in w if i not in c0))
v={i:env[i]+eb[i]+w[i]+wu[i]+aux for i in w if i not in c0}
print('total',max((float(v[i]),i) for i in v))
assert all(e<1 for e in v.values())

# Count native P432 endpoint tests. For q12013 its directly merged half
# is already included at depth 14. All other overlaps can be overcounted.
a0,s0=bp(12013)
assert a0%2**23==6990154 and s0%2**23==2**22
native={i:Q(f+p,2**14) for i,f,p,h in item(432,10)['row_free_purchased_outside']}
extra=item(432,33)['endpoint_counts']
assert len(native)==1794 and len(extra)==9
for row in extra:
    i=row['row']
    assert i not in native and row['outstanding']>0
    native[i]=Q(16384-row['outstanding'],16384)
print('native target rows',len(native),'direct,purchased,outside',
      [sum(x[k] for x in extra) for k in ['direct','additional','outstanding']])
assert native[12013]>=Q(1,2)
val={i:v[i]+native.get(i,0)-(Q(1,2) if i==12013 else 0) for i in v}
print('including native counts',max((float(val[i]),i) for i in val))
assert max(val.values())<Q(847,1000)
assert max(val,key=val.get)==12013
keys=['direct','additional','outstanding']
grid=item(432,10)
totals=[grid[j]+sum(x[k] for x in extra) for j,k in zip(['free','purchased','outside'],keys)]
print('native grid totals',totals)
assert totals==[1957296,4086080,23496976]
assert sum(totals)==1803*16384
seen=set()
for p in json.loads((C/'lean-late.json').read_text(encoding='utf-8-sig'))['files']:
    if Path(p['path']).stem in ['OneFamilySparse14567','OneFamilySparse14750','OneFamilySparse15063Paid','OneFamilySparseSiblingWindow','OneFamilyWholeBuyerUnion']:
        assert p.get('landed_at') and p['sorries']==0
        file=L/p['path']
        assert hashlib.sha256(file.read_text(encoding='utf-8-sig').encode()).hexdigest()==p['sha']
        print(file.stem,p['sha'][:12])
        seen.add(file.stem)
assert len(seen)==5

