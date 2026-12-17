"""Read the archived P052, P056 and P057 certificates as data only.

Run with python -B middle_audit.py from any directory with this snapshot present.
Uses PyMuPDF to obtain attached ZIP bytes. Does not execute any attached scripts,
extract files to disk, search for additional orbits, or use Lean.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd
from io import BytesIO
from zipfile import ZipFile
import gzip
import sys
import csv
import json
import fitz

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
O = Path(__file__).resolve().parents[1]
C = O / "corpus"
BINARY, TERNARY = 2**19, 3**6
GRID = BINARY * TERNARY
DOMAIN = GRID // 2
CAP = Q(4381,173)
assert CAP < 26
digests = {
    52:"45a78fb2a6512610a071be6210ee2e93229a26a40d39bc34ea7371591f17039e",
    56:"2149fcb553e9769cfbd3883df5b5de0c927c2054c36ddb082b2e987395ad6941",
    57:"80dc966c8ec54f078993fdf75bc2ec4e2b74e9cba8cad1fb8045149ba7e0aa31",
}

def load(pid):
    meta = json.loads((C/"doc"/f"P{pid:03d}.json").read_text("utf-8-sig"))
    pdf = (O/Path(meta["file"].replace("\\","/"))).read_bytes()
    assert sha256(pdf).hexdigest() == meta["sha"]
    with fitz.open(stream=pdf, filetype="pdf") as doc:
        blob = doc.embfile_get(meta["attachments"][0]["name"])
    assert sha256(blob).hexdigest() == digests[pid]
    with ZipFile(BytesIO(blob)) as z:
        files = {name:z.read(name) for name in z.namelist()}
        assert len(files) == len(z.namelist())
    manifest = files["RELEASE.sha256"]
    if pid == 56:
        assert sha256(manifest).hexdigest() == "200c13ea0b4c82b6aad5502aa5eaaf54a90aa3fb95397310b65fc02f86ae4628"
    checked = set()
    for line in manifest.decode().splitlines():
        digest,name = line.split()
        assert sha256(files[name]).hexdigest() == digest and name not in checked
        checked.add(name)
    assert checked == set(files) - {"RELEASE.sha256"}
    return files

z52, z56, z57 = [load(x) for x in (52,56,57)]
for f in ("BOUND.json","EARLIER26.json","OTHER.json","least-witness.zip"):
    assert z56[f] == z52["prior/"+f]
assert sha256(z56["least-witness.zip"]).hexdigest() == digests[57]
assert z52["prior/PREVIOUS-CHECKED.json"] == z56["CHECKED.json"]

# All expressions (b,d) represent b+d*t, for every integer t>=0.
def mul(x,k,shift=0):
    return x[0]*k+shift, x[1]*k

def source(x,j):
    assert j in (0,1,2)
    return (x,mul(x,3),mul(x,6,1))[j]

def check_pos(x):
    assert all(type(z) is int and z>0 for z in x)

def smaller(x,y):
    check_pos(x)
    assert x[0] < y[0] and x[1] <= y[1]

def step(x):
    b,d = x
    assert d%2 == 0
    return ((3*b+1)//2,3*d//2) if b%2 else (b//2,d//2)

def walk(x,n):
    assert type(n) is int and n>=0
    for _ in range(n):
        x = step(x)
    return x

def terminal(x):
    check_pos(x)
    while x[1]%2 == 0:
        x = step(x)
        operations["T for compact trees"] += 1
    return x

def odd_middle(x):
    b,d = x
    assert b%12 == 7 and d%12 == 0
    return (b-1)//6,d//6

ops = defaultdict(Counter)
price_records = []
operations = Counter()

def explicit_tree(stage,base,tree,goal,cap=False):
    """Check every node. Return the largest allowed integer price at L leaves."""
    check_pos(base)
    best = float("inf")
    todo = [(tree,goal)]
    while todo:
        node, x = todo.pop()
        check_pos(x)
        b,d = x
        if isinstance(node,str):
            ops[stage][node] += 1
            if node == "L":
                if cap:
                    smaller(x,base)
                else:
                    smaller(mul(x,26),base)
                    best = min(best,(base[0]-1)//b,base[1]//d)
            else:
                assert not cap and node in ("T","V")
                assert x == source(base,int(node=="T"))
            continue
        op,*kids = node
        ops[stage][op] += 1
        if op == "J":
            right,left = kids  # first proof is for 3w in the explicit format
            w = odd_middle(x)
            check_pos(w)
            if cap:
                assert 173*w[0] <= 4381*base[0] and 173*w[1] <= 4381*base[1]
                price_records.append((Q(w[0],base[0]),Q(w[1],base[1]),base,w))
            else:
                smaller(w,base)
            todo.extend([(right,mul(w,3)),(left,w)])
            continue
        kid, = kids
        if op in ("H","O"):
            assert (b%2==1) == (op=="O")
            y = step(x)
        elif op in ("I","E"):
            if op=="I":
                assert b%3==2 and d%3==0
                y = (2*b-1)//3,2*d//3
            else:
                y = mul(x,2)
            assert step(y)==x
        else:
            raise ValueError(op)
        todo.append((kid,y))
    return best

# Flatten the nested 15 mod 24 subprogressions. Check the complete family
# in one pass directly on m>=2, using no fixed-period loop.
m_cases = []
roots = json.loads(z56["BOUND.json"])
assert len(roots)==117
for _,a,b,branches in roots:
    assert a%24==0 and b%24==15
    for d,r,tree in branches:
        m_cases.append(((b+a*r,a*d),tree))
assert len(m_cases)==500
other = [((b,a),tree) for a,b,tree in json.loads(z56["OTHER.json"])]
assert len(other)==25
m_seen = []
for group,family in [("special",m_cases),("rest",other)]:
    mark = len(price_records)
    for m,tree in family:
        b,d=m
        assert 2<=b<=d+1 and d>0
        assert all((b-c)%gcd(d,e)!=0 for c,e in m_seen)
        m_seen.append(m)
        explicit_tree(group,m,tree,m,True)
    current = price_records[mark:]
    print(group,len(family),sum(ops[group].values()),ops[group])
    print("  intercept maximum",max(current))
    print("  slope maximum",max(current,key=lambda p:p[1]))
    assert max(max(u,v) for u,v,_,_ in current)==(CAP if group=="special" else Q(3,16))
assert sum(Q(1,d) for _,d in m_seen)==1
assert len(price_records)==1603
assert sum(ops["special"].values())+sum(ops["rest"].values())==30419
print("Calls attaining coefficient cap",[(str(u),str(v),m,w) for u,v,m,w in price_records if max(u,v)==CAP])

# A progression on the least odd witness v is a dyadic prefix plus a ternary
# residue. Keep a trie of low binary digits with ternary masks on each node.
class Cover:
    def __init__(self):
        self.top = {}
    def include(self,d,r):
        assert d>0 and d%2==0 and GRID%d==0 and 0<r<d and r%2==1
        pow2 = d & -d
        pow3 = d//pow2
        node = self.top
        bit = 2
        while bit < pow2:
            node = node.setdefault(int(bool(r & bit)),{})
            bit *= 2
        node["mask"] = node.get("mask",0) | sum(1<<i for i in range(r%pow3,TERNARY,pow3))
    def counts(self):
        todo = [(self.top,0,BINARY//2)]
        covered = 0
        while todo:
            node,inherited,size = todo.pop()
            mask = inherited | node.get("mask",0)
            if 0 in node or 1 in node:
                assert size%2==0
                todo.extend((node.get(z,{}),mask,size//2) for z in (0,1))
            else:
                covered += size * mask.bit_count()
        return covered
    def residual_mask(self):
        # Row i is v==2*i+1 mod 2^19. Bit j says v==j mod 729
        # remains open after all ten stages. Each row has 92 little-endian bytes.
        width = (TERNARY+7)//8
        data = bytearray((BINARY//2)*width)
        open_bits = (1<<TERNARY)-1
        stack = [(self.top,0,0,1)]
        total = 0
        while stack:
            node,inherited,i,d = stack.pop()
            mask = inherited | node.get("mask",0)
            if 0 in node or 1 in node:
                stack.extend((node.get(z,{}),mask,i+z*d,2*d) for z in (0,1))
            else:
                payload = (open_bits ^ mask).to_bytes(width,"little")
                total += (TERNARY-mask.bit_count())*(BINARY//2//d)
                for t in range(i,BINARY//2,d):
                    data[t*width:(t+1)*width] = payload
        assert total==34823243
        return data

stages = defaultdict(set)

def direct(name,table,shifted):
    for r,d,k,i,j in table:
        assert k in (1,3) and 0<r<d and r%2 and d&(d-1)==0 and BINARY%d==0
        x = (r,d)
        assert walk(mul(x,2 if shifted else 6,1),i) == walk(mul(x,k),j)
        if shifted:
            r, = [q for q in range(r,9*d,d) if q%18==17]
            d *= 9
        stages[name].add((d,r))
    assert len(stages[name])==len(table)

direct("two_paid_orbits",json.loads(z57["ordinary-d19.json"]),False)
assert sum(BINARY//d for d,_ in stages["two_paid_orbits"]) == 146945

# Shifted consequence for v=18t+17 and w=16t+15.
v,w = (17,18),(15,16)
smaller(w,v)
assert walk(w,2)==mul(v,2,1)
assert walk(mul(w,3),3)==v
assert walk(mul(w,6,1),3)==mul(v,6,1)

# For n=3v (or n=v if shifted), n+1=2^e*z with z odd. The condition
# 3^e*z=3 mod 4 fixes one residue modulo 2^(e+2), no full-grid scan.
for k,name in ((3,"middle_crest"),(1,"nine_shift_crest")):
    for e in range(1,18):
        d = 2**(e+2)
        z = (3*pow(3,-e,4))%4
        r = ((2**e*z-1)*pow(k,-1,d))%d
        x = (k*r,k*d)
        assert walk(x,e+2)==walk(mul(x,2,1),e+3)
        if k==1:
            r, = [q for q in range(r,9*d,d) if q%18==17]
            d *= 9
        stages[name].add((d,r))

def records(package,key):
    for line in package[key].splitlines():
        yield json.loads(line)

def prior(d,r,tree):
    if tree is None:
        return
    v = r,d
    allowed = explicit_tree("prior",v,tree,mul(v,6,1))
    assert allowed>=76
    stages["earlier144" if allowed>=144 else "earlier76"].add((d,r))

for d,f in [(432,"m432-k144-lim5000.jsonl"),(10368,"m10368-k76-lim6000.jsonl"),
            (1296,"seed270-m1296-k76-8000.jsonl")]:
    for r,tree in records(z57,f):
        prior(d,r,tree)
for d,r,tree,_ in records(z57,"small-7000.jsonl"):
    prior(d,r,tree)

def integer_path(n,k):
    assert n>0 and k>=0
    for _ in range(k):
        n=(n//2 if n%2==0 else (3*n+1)//2)
    return n

for f in ("matched-18-41.json","matched-24-159.json","centres25000.json"):
    for d,r,e,s,paths,exceptions,*_ in json.loads(z57[f]):
        if GRID % d:
            operations["transport rows off this grid"] += 1
            continue
        operations["transport rows on this grid"] += 1
        v,w=(r,d),(s,e)
        smaller(w,v)
        assert d%2==e%2==0 and s%2==r%2==1
        assert [q for q,_,_ in exceptions] == list(range(r%d,r,d))
        for q,i,j in exceptions:
            assert integer_path(q,i)==integer_path(6*q+1,j)
            operations["exception checks"] += 1
        assert len(paths)==3
        for dst,match in enumerate(paths):
            src,i,j = match if len(match)==3 else [dst,*match]
            assert (src in (0,1) and dst in (0,1)) or src==dst==2
            assert walk(source(v,src),i)==walk(source(w,dst),j)
        stages["smaller_three_meetings"].add((d,r%d))

for d,r,tree in json.loads(z56["EARLIER26.json"]):
    v = r,d
    explicit_tree("26",v,tree,mul(v,6,1))
    stages["26"].add((d,r))

direct("shifted direct",json.loads(z52["prior/ORDINARY-NINE.json"]),True)
for d,r,tree in json.loads(z52["prior/EARLIER-NINE.json"]):
    assert d%18==0 and r%18==17
    v = r,d
    explicit_tree("shifted paired",v,tree,mul(v,2,1))
    stages["shifted paired"].add((d,r))

# Compressed P052 encodes a pair (slope,constant) for each earlier call.
# Instead of generating ordinary move scripts, compare both forward paths
# at their first odd slope. Nonterminal J children are now in the order w,3w.
def compact(v,goal,tree):
    if tree in ("V","T"):
        target = source(v,int(tree=="T"))
        ops["3536"][tree] += 1
    else:
        kind,d,r,*rest = tree
        target = r,d
        ops["3536"][kind] += 1
        if kind=="L":
            assert not rest
            smaller(mul(target,26),v)
        else:
            assert kind=="J" and d%2==0 and r%2==1
            smaller(target,v)
            a,b = rest
            compact(v,target,a)
            compact(v,mul(target,3),b)
            target = mul(target,6,1)
    assert terminal(goal)==terminal(target)

for d,r,tree in records(z52,"CERTIFICATES.jsonl"):
    v = r,d
    compact(v,mul(v,6,1),tree)
    assert (d,r) not in stages["3536"]
    stages["3536"].add((d,r))

print("Additional tree statistics")
for stage in ("prior","26","shifted paired","3536"):
    print(stage,ops[stage])
print(operations)

# Independent of trie counting, sweep disjoint intervals in digit-reversed
# binary order for the final union. Split the 729 ternary cells only at
# certified residue boundaries by sorting base-three digits in reverse.
def reverse(x,base,digits):
    n=0
    while digits>1:
        n=n*base+x%base
        x//=base
        digits//=base
    return n

def sweep(rows):
    events=defaultdict(list)
    for d,r in rows:
        dy = d&-d
        tri = d//dy
        nx,ny = BINARY//dy,TERNARY//tri
        x = reverse(r//2,2,dy//2)*nx
        y = reverse(r,3,tri)*ny
        events[x].append((y,y+ny,1))
        events[x+nx].append((y,y+ny,-1))
    active=Counter()
    area=prev=0
    for x in sorted(events):
        length=0
        last=0
        for lo,hi in sorted(active):
            length+=max(0,hi-max(lo,last))
            last=max(last,hi)
        area+=(x-prev)*length
        for lo,hi,change in events[x]:
            active[lo,hi]+=change
            assert active[lo,hi]>=0
            if not active[lo,hi]:
                del active[lo,hi]
        prev=x
    assert not active
    return area

expect = [(key,info["progressions"],info["new"],info["paid"])
          for key,info in json.loads(z57["AUDIT.json"])["stages"].items()]
expect.extend([("26",126,1427339,132577520),("shifted direct",3019,85048,132662568),
               ("shifted paired",74,9078,132671646),("3536",3536,23608087,156279733)])
assert len(expect)==10 and set(stages)==set(t[0] for t in expect)
trie = Cover()
allrows = set()
count=0
for name,size,net,claimed in expect:
    rows = stages[name]
    allrows.update(rows)
    for d,r in rows:
        trie.include(d,r)
    next_count = trie.counts()
    print(name, len(rows), next_count-count, next_count, DOMAIN-next_count)
    assert (len(rows),next_count-count,next_count)==(size,net,claimed)
    count=next_count
second_count = sweep(allrows)
print("Second count",second_count)
assert second_count==count==156279733 and DOMAIN-count==34823243
assert json.loads(z52["CHECKED.json"]) == dict(additional=23608087, excluded=count,
         odd_domain=DOMAIN,prior=132671646,proofs=3536,remaining=DOMAIN-count)

# Independent endpoint check of the selected 2828 example and its 16 peers.
with (O/"2828-adjacent.csv").open(encoding="utf-8-sig") as fh:
    adjacent=list(csv.DictReader(fh))
assert len(adjacent)==17
with (O/"2828-binary-remainder.csv").open(encoding="utf-8-sig") as fh:
    recorded = list(csv.DictReader(fh))
assert len(recorded)==21542
assert [r for r in recorded
        if r["T^35 lower slope"]==r["T^35 upper slope"]
        and abs(int(r["T^35 lower constant"])-int(r["T^35 upper constant"]))==1]==adjacent
found = set()
for row in adjacent:
    u = int(row["u mod 483729408"])
    assert 0<=u<483729408 and u not in found
    found.add(u)
    y = 378082666+339738624*u, 339738624*483729408
    lo,hi = walk(y,35), walk(mul(y,9,-1),35)
    for side,pair in (("lower",lo),("upper",hi)):
        assert pair==tuple(int(row[f"T^35 {side} {s}"]) for s in ("constant","slope"))
    assert lo[1]==hi[1] and lo[1]%2 and abs(lo[0]-hi[0])==1
    if u==300611743:
        assert lo==(127950236832293,3**30)
        assert hi==(127950236832292,3**30)
        print("D78 endpoints",lo,hi)
assert 300611743 in found
if "--write-mask" in sys.argv:
    data = trie.residual_mask()
    path = Path(__file__).with_name("middle-mask.bin.gz")
    path.write_bytes(gzip.compress(data,compresslevel=6,mtime=0))
    assert gzip.decompress(path.read_bytes()) == data
    print("raw bytes",len(data),"compressed bytes",path.stat().st_size,"raw SHA-256",sha256(data).hexdigest())
print("OK")

