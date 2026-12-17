"""Replay the public Huffman request table and affine normalization independently.
No orbit forecast, no Lean execution. Every decoded tuple must match the SHA-256
in TriplingMersenneSupport.lean. All operations below use integer arithmetic.
"""
from pathlib import Path
from collections import Counter
import hashlib,csv,re,string
here=Path(__file__).resolve().parent
target='Collatz/Community/Ledger/TriplingMersenneSupport.lean'
sha='43684ded9aca61364c806e8d2e063adb014675841b922bb61547d91ecd30a1e5'
H=lambda b:hashlib.sha256(b).hexdigest()
def request_data():
    with (here/'sources.csv').open(encoding='utf-8-sig') as f:
        want=next(x['normalized_sha'] for x in csv.DictReader(f) if x['origin']=='hosted' and x['path']==target)
    for path in (here.parent/'corpus/lean'/target,here.parents[2]/'lean'/target):
        if path.is_file():
            data=path.read_text(encoding='utf-8-sig')
            if H(data.encode())==want:break
    else:raise FileNotFoundError(target)
    assert sha in data
    alphabet=string.ascii_uppercase+string.ascii_lowercase+string.digits+'-_'
    def codebook(name):
        part=data.split('def '+name+' : Codebook := [',1)[1].split(']]',1)[0]+']'
        return [[int(i) for i in row.split(',') if i] for row in re.findall(r'#\[([\d,\-]*)\]',part)]
    books=[codebook(k) for k in ('sourceDeltas','sourceStrides','parentResiduals','indexStrides')]
    first=data.split('def initialRequests :',1)[1].split(']',1)[0]
    entries=[(a,b,(x-10)//144,y//144) for a,b,x,y in (map(int,z.split(',')) for z in re.findall('⟨([0-9,]+)⟩',first))]
    for count,last,code in re.findall(r'\((\d+),(\d+),"([A-Za-z0-9_\-]+)"\)',data):
        n=int(last)
        bits=sum(alphabet.index(c)<<(6*i) for i,c in enumerate(code))
        for _ in range(int(count)):
            parts=[]
            for book in books:
                p=0
                for row in book:
                    p=2*p+(bits&1);bits>>=1
                    if p<len(row):parts.append(row[p]);break
                    p-=len(row)
                else:raise ArithmeticError('invalid Huffman code')
            delta,s,offset,d=parts
            n+=delta;k=d*n//s+offset
            assert n>0 and s>0 and d>0 and k>=0
            entries.append((n,s,k,d))
        assert bits==0
    assert len(entries)==18822
    assert H(''.join('%s\t%s\t%s\t%s\n'%v for v in entries).encode())==sha
    return entries
def normalized(m,b):
    steps=0
    while m%2==0:
        if b%2:m,b=3*m,3*b+1
        m//=2;b//=2;steps+=1
    return steps,m,b
def check():
    entries=request_data();seen=set();summary=Counter();same=[]
    parent=here.parent/'Sparse-18822.csv';report=[]
    if parent.exists():
        with parent.open(encoding='utf-8-sig') as f:report=list(csv.reader(f))[1:]
        assert len(report)==len(entries)
    for j,(n,s,k,d) in enumerate(entries):
        B,D=10+144*k,144*d
        seen.add((B,D))
        h,m,b=normalized(D,B)
        g,p,c=normalized(9*D,9*B-1)
        assert h==g and m%2==p%2==1
        if report:
            assert list(map(int,report[j][:10]))==[j,n,s,B,D,h,b,m,c,p]
            assert report[j][10].strip().lower()==('yes' if (m,b)!=(p,c) else 'no')
        if j==2828:
            print('2828',n,s,B,D,'steps',h,'normalized',m,b,p,c)
            assert (B,D,h,m,b,p,c)==(378082666,339738624,22,14348907,15968380,1162261467,1293438203)
        if m==p and b==c:summary['identical']+=1;same.append(j)
        elif m==p:summary['equal slopes, different intercepts']+=1
        else:summary['distinct slopes']+=1
    print(dict(summary),len(seen),'distinct physical rays')
    print('indices with identical normalizations, zero based',same)
if __name__=='__main__':check()
