"""P049 / P052 overlap and P041 fixed contacts by interval sweep.
No embedded code is executed.

Use the archived snapshot and local/middle-mask.bin.gz. All ternary columns on
the branch denote v mod 729, with m=6v+1. Rows encode odd v via (v-1)/2.
"""
from pathlib import Path
from collections import Counter, defaultdict
from functools import cache
from fractions import Fraction
from hashlib import sha256
import csv,gzip,io,json,math,zipfile
import fitz

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
root=Path(__file__).resolve().parents[1]
pdf=(root/"corpus/pdf/fda830ff5c7d4cc6fdf817376f8887b6.pdf").read_bytes()
assert sha256(pdf).hexdigest()=="95844996325bd266324a43a2b16c57b78888afe440bc3d304b1205f940fda0cb"
with fitz.open(stream=pdf,filetype="pdf") as document:
    data=document.embfile_get("Ordinary-descent.zip")
assert sha256(data).hexdigest()=="8b615a7bdcd121cbb00d7b2dbd767cb6f49ed15d74b379d4bc39253ffa761c19"
with zipfile.ZipFile(io.BytesIO(data)) as z:
    ordinary=[json.loads(t) for t in z.read("ORDINARY.jsonl").splitlines()]
    charts=[json.loads(t) for t in z.read("CHARTS.jsonl").splitlines()]
assert len(ordinary)==8474 and len(charts)==10261
remaining=gzip.decompress((root/"local/middle-mask.bin.gz").read_bytes())
assert sha256(remaining).hexdigest()=="1ff57bea9ac7d509ed41fe24fe233a4e193010baeb916e6d33f9878a66da24b4"

def endpoint(b,a,k,limit=23):
    """Read the word at t=0. Divisibility of the slope fixes it for all t."""
    assert 0<=k<=limit and a%(2**k)==0
    odds=0
    for _ in range(k):
        if b%2:
            b=(3*b+1)//2
            odds+=1
        else:
            b//=2
    return b, a//(2**k)*3**odds

def validate(rows,chart):
    seen=set()
    for a,b,c,d,i,j in rows:
        assert a>0 and (a,b) not in seen
        seen.add((a,b))
        if chart:
            assert a%2==0 and b%2 and 0<b<a
            a,b=6*a,6*b+1
        else:
            assert 2<=b<=a+1
        assert 0<c<=a and 0<d<b and endpoint(b,a,i)==endpoint(d,c,j)

validate(ordinary,False)
validate(charts,True)

def reverse(i,bits):
    return int(f"{i:0{bits}b}"[::-1],2) if bits else 0

@cache
def column_mask(height,mod,r):
    assert height%mod==0 and 0<=r<mod
    return sum(1<<j for j in range(r,height,mod))

def sweep(rows,bits,height,kind):
    """Make reversed-digit binary intervals, with ordinary ternary masks."""
    events=defaultdict(list)
    events[0]=[]
    events[2**bits]=[]
    for a,b,*_ in rows:
        D=a&-a
        E=a//D
        r,s=b%D,b%E
        if kind=="pull":
            # Solve 6*v+1=b in each prime-power coordinate separately.
            if D>1:
                if r%2==0:
                    continue
                D//=2
                r=(r-1)//2*pow(3,-1,D)%D
            if E>1:
                if s%3!=1:
                    continue
                E//=3
                s=(s-1)//3*pow(2,-1,E)%E
        if kind!="global" and D>1:
            if r%2==0:
                continue
            D//=2
            r//=2
        assert 2**bits%D==0 and height%E==0
        length=2**bits//D
        start=reverse(r,D.bit_length()-1)*length
        mask=column_mask(height,E,s)
        events[start].append((mask,1))
        events[start+length].append((mask,-1))
    current=Counter()
    result=[]
    for x in sorted(events):
        for m,sign in events[x]:
            current[m]+=sign
            assert current[m]>=0
            if current[m]==0:
                del current[m]
        mask=(1<<height)-1
        for m in current:
            mask &= ~m
        if x<2**bits and (not result or result[-1][1]!=mask):
            result.append((x,mask))
    assert not current
    result.append((2**bits,0))
    return result

G=sweep(ordinary,23,2187,"global")
global_count=sum((b-a)*u.bit_count() for (a,u),(b,_) in zip(G,G[1:]))
assert global_count==181078896
print("global m",global_count)
subtotal=0
for modulus,residue in [(24,7),(96,91),(96,27),(24,15)]:
    d=modulus//3
    width=2**23//d
    pos=reverse(residue%d,d.bit_length()-1)*width
    mask=column_mask(2187,3,residue%3)
    n=sum(max(0,min(b,pos+width)-max(a,pos))*(u&mask).bit_count()
          for (a,u),(b,_) in zip(G,G[1:]))
    subtotal+=n
    print("m branch",modulus,residue,n)
assert subtotal==global_count

O=sweep(ordinary,21,729,"pull")
C=sweep(charts,18,729,"chart")
co=cc=0
sums=Counter()
residues=Counter()
entries={}
for rx in range(2**18):
    idx=reverse(rx,18)
    W=int.from_bytes(remaining[idx*92:idx*92+92],"little")
    while C[cc+1][0]<=rx:
        cc+=1
    charts_left=C[cc][1]
    sums["charts"]+=charts_left.bit_count()
    sums["charts and P052"]+=(charts_left&W).bit_count()
    low=8*rx
    projection=0
    while low<8*(rx+1):
        while O[co+1][0]<=low:
            co+=1
        high=min(O[co+1][0],8*(rx+1))
        ordinary_left=O[co][1]
        assert ordinary_left & ~charts_left == 0
        projection |= ordinary_left
        sums["ordinary"]+=(high-low)*ordinary_left.bit_count()
        joint=ordinary_left&W
        if joint:
            sums["ordinary and P052"]+=(high-low)*joint.bit_count()
            residues[(2*idx+1)%16]+=(high-low)*joint.bit_count()
            for y in range(low,high):
                ix=idx+(reverse(y%8,3)<<18)
                assert ix not in entries
                entries[ix]=joint
        low=high
    sums["ordinary projection"]+=projection.bit_count()
    sums["joint projection"]+=(projection&W).bit_count()

assert sums["charts"]==8716996 and sums["ordinary and P052"]==sum(v.bit_count() for v in entries.values())
assert sums["charts and P052"] == sums["charts"]
assert sums["ordinary and P052"] == sums["ordinary"] == 68335383
assert sums["ordinary projection"] == sums["joint projection"] == 8549625
case_counts = Counter(entries.values())
mask1,mask2 = sorted(case_counts,key=int.bit_count)
assert (mask1.bit_count(),case_counts[mask1],mask2.bit_count(),case_counts[mask2]) == (437,130587,438,25728)
assert (mask1^mask2)==1<<387
m=26646790799359
v=(m-1)//6
assert m==6*v+1 and v%2==1 and (m+1)%2**23==0 and (m-1)%3**14==0
assert entries[(v//2)%2**21]>>(v%729)&1
print(sums)
print("v residues mod 16",residues)
print("rows",len(entries),"distinct masks",len(set(entries.values())))
print("joint share of branch",Fraction(sums["ordinary and P052"],2**21*729))

def serialize(rows):
    h=sha256()
    for k,v in sorted(rows.items()):
        h.update(k.to_bytes(3,"little"))
        h.update(v.to_bytes(92,"little"))
    return h.hexdigest()

@cache
def t_columns(vmask):
    return sum(1<<t for t in range(729) if vmask>>((2*t+1)%729)&1)

print("digest in v columns",serialize(entries))
print("digest in t columns",serialize({ix:t_columns(v) for ix,v in entries.items()}))
path=root/"intersection-mask.bin.gz"
if path.exists():
    raw=gzip.decompress(path.read_bytes())
    assert sha256(raw).hexdigest()==serialize({ix:t_columns(v) for ix,v in entries.items()})
    print("snapshot comparison",sha256(raw).hexdigest())

# P041. Verify every fixed contact using both its actual affine endpoints
# and the original P049 row it reindexes.
pdf=(root/"corpus/pdf/4af12b39060755084b78775925ee12eb.pdf").read_bytes()
assert sha256(pdf).hexdigest()=="3579f2b472ceb8d243624b28ad4839a5b4bdd43bf8053cb129d3d0d78a4005a6"
with fitz.open(stream=pdf,filetype="pdf") as doc:
    port_archive=doc.embfile_get("Common-first-omission.zip")
assert sha256(port_archive).hexdigest()=="f4feb75c2e6a45371b66c785f4ec82e02c80d455df7f1d0c254046990fabc500"
with zipfile.ZipFile(io.BytesIO(port_archive)) as z:
    assert z.read("Ordinary-descent.zip")==data
    portdata=z.read("ordinary/ROWS.jsonl")
assert sha256(portdata).hexdigest()=="439d8f33db5bfa7b6f32bb66d67ec41d5cc52a6d7ff305a02ac17c807a5d7fcf"
contacts=[json.loads(x) for x in portdata.splitlines()]
assert len(contacts)==20453
for d,r,marker,y,q,h,index,i,j in contacts:
    assert marker==-1 and 2<=r<=d+1 and 0<y<r and 0<q<=d
    assert 0<=h<4 and 0<=index<len(ordinary)
    u,w=((1,0),(2,1),(3,1),(3,2))[h]
    assert endpoint(u*r+w,u*d,i)==endpoint(y,q,j)
    a,b,c,e,p,k=ordinary[index]
    at,rem=divmod(u*r+w-b,a)
    inc,rem2=divmod(u*d,a)
    assert rem==rem2==0 and at>=0 and inc>0 and (i,j)==(p,k)
    assert (y,q)==(e+c*at,c*inc)
assert {(a,b) for a,b,*_ in contacts} >= {(a,b) for a,b,*_ in ordinary}
print("P041",Counter(row[5] for row in contacts),len(set((a,b) for a,b,*_ in contacts)))
ports=sweep(contacts,23,2187,"global")
first=json.loads((root/"First-failure.json").read_text(encoding="utf-8-sig"))
assert first["period"]==2**23*2187
masks=[int(x,16) for x in first["masks"]]
assert [m.bit_count() for m in masks]==[1133,1134] and masks[0]^masks[1]==1<<136
blocks=first["blocks"]
assert len(blocks)==1452
intervals=[]
catalog=Counter()
for d,r,k in blocks:
    assert d>1 and d&(d-1)==0 and 2**23%d==0 and 0<=r<d and r%2==1 and k in (0,1)
    width=2**23//d
    lo=reverse(r,d.bit_length()-1)*width
    intervals.append((lo,lo+width,masks[k]))
    catalog[k]+=width
assert catalog==Counter({0:130587,1:25728})
lo=0
decoded=[]
for a,b,mask in sorted(intervals):
    assert a>=lo
    if a>lo:
        decoded.append((lo,a,0))
    decoded.append((a,b,mask))
    lo=b
if lo<2**23:
    decoded.append((lo,2**23,0))
def merged_runs(L):
    # Coalesce neighboring equal intervals before comparing actual sets.
    out=[]
    for low,high,mask in L:
        if out and out[-1][1]==low and out[-1][2]==mask:
            out[-1]=(out[-1][0],high,mask)
        else:
            out.append((low,high,mask))
    return out
assert merged_runs(decoded)==[(a,b,m) for (a,m),(b,_) in zip(ports,ports[1:])]
assert sum((b-a)*m.bit_count() for a,b,m in decoded)==177130623
print("P041 reconstructed residual",len(blocks),"blocks",catalog,"mask checks passed")
# The first two ports already give all the fixed-table exclusions.
first_two=sweep([row for row in contacts if row[5]<2],23,2187,"global")
assert first_two==ports
with (root/"First-failure.csv").open(encoding="utf-8-sig") as fh:
    reader=csv.reader(fh)
    next(reader)
    for row in reader:
        mod,r,full,old,new,gain=map(int,row)
        dy=mod//3
        width=2**23//dy
        left=reverse(r%dy,dy.bit_length()-1)*width
        col=column_mask(2187,3,r%3)
        def measure(swept):
            return sum(max(0,min(right,left+width)-max(start,left))*(m&col).bit_count()
                       for (start,m),(right,_) in zip(swept,swept[1:]))
        assert full==width*729 and measure(G)==old and measure(ports)==new and old-new==gain

# The two all-lift examples outside the fixed table in P041 p. 1.
for a,b,c,d,i,j in [(113246208,1347327,56623104,673663,21,20),
                    (24679069470425088,439596700911,20266198323167232,360992294847,1,34)]:
    assert 0<c<=a and 0<d<b and a%27==b%27==0
    common=endpoint(b,a,i,34)
    assert common==endpoint(d,c,j,34)
    assert all((r-b)%math.gcd(a,step) for step,r,*_ in contacts)
    print("Outside P041 fixed",b,a,common)
print("OK")


