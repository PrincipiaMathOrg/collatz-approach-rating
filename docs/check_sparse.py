"""Read-only arithmetic replay, Python 3.10+ standard library. No project checkout needed.

Target in 2828: Q(P,b) for every retained b under the original Below. This
script verifies reductions of the possible competing-issuer set and the
affine data for the stronger unconditional D78 target. It does not prove
Q, donor arguments, the price lemma, the affine criterion or Collatz.
It uses precomputed tables and checks fixed clocks only.
"""
from pathlib import Path
from math import gcd
import hashlib, csv, json, collections
root=Path(__file__).resolve().parent
def csvrows(name):
    with (root/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)
def walk(n,d,h):
    # T^h(n+dt) = N+Dt on all natural t. Reject any non-forced parity.
    for _ in range(h):
        assert d%2==0
        if n&1:
            n,d=3*n+1,3*d
        n//=2
        d//=2
    return n,d
def check_controls(s):
    K=196609
    centres=set()
    direct=set()
    whole=set()
    counter=collections.Counter()
    checks=list(csvrows('Sparse-checks'))
    assert len(checks)==len(s)==18822
    table=[]
    for i,(x,w) in enumerate(zip(s,checks)):
        assert int(x['Request'])==int(w['Request'])==i
        a,l,b,d=map(int,list(x.values())[1:5])
        assert b%144==10 and d%144==0
        table.append((a,l,b,d))
        h=(d&-d).bit_length()-1
        p=walk(b,d,h)
        q=walk(9*b-1,9*d,h)
        assert (h,*p,*q)==tuple(map(int,list(x.values())[5:10]))
        assert p[1]%2==q[1]%2==1
        assert (p!=q)==(x['Unconditional one-way tail would suffice']=='yes')
        if p==q:direct.add(i)
        if not x['Whole output evidence, lower bound only'].startswith('No whole'):whole.add(i)
        why=w['Reason']
        counter[why]+=1
        if why!='P485 forward class':
            assert p==q and why=='All, direct' or (i,why) in ((14750,'All, donor'),(15063,'Empty'))
            continue
        t,P,B,f1,v1,f9,v9,L,h1,y1,o1,h9,y9,o9=map(int,list(w.values())[6:])
        assert t>=0 and B==b+d*t
        centres.add(B)
        # Check the original centre and the first positive translate.
        # The lifted slope bound propagates strict affordability to all
        # later translates within the displayed cofactor class.
        step=9<<L
        assert step>B and P==step//gcd(d,step)
        assert L==max(4,h1,h9)
        for factor,f,v,clock,y,o in ((1,f1,v1,h1,y1,o1),(9,f9,v9,h9,y9,o9)):
            start=factor*B-(factor==9)
            z=start
            assert 0<f<=clock
            for _ in range(f):
                assert z>max(1,B//K)
                z=(3*z+1)//2 if z&1 else z//2
            assert 0<v==z<=max(1,B//K)
            delta=factor*3**o*(step>>clock)
            assert walk(start,factor*step,clock)==(y,delta)
            assert K*delta<step and K*(y+delta)<=B+step
            assert clock<=(B+step).bit_length()
    sha=hashlib.sha256(''.join(f'{a}\t{l}\t{(b-10)//144}\t{d//144}\n' for a,l,b,d in table).encode()).hexdigest()
    assert sha=='43684ded9aca61364c806e8d2e063adb014675841b922bb61547d91ecd30a1e5'
    assert len({(b,d) for a,l,b,d in table})==18822
    assert len(direct)==26 and whole==direct.union({13714,13719,14567,14750,15063})
    assert len(centres)==18613 and counter['P485 forward class']==18794
    print('Sparse: 18,822 rows, 26 affine identities, 18,794 priced subfamilies on 18,613 centres.')
    print('Source dependencies: the 4 other complete payments and q15063 use the cited Lean arguments.')
    return table
def check_remainder(table):
    data=json.loads((root/'Replay-2828.json').read_text(encoding='utf-8-sig'))
    bx,dx=table[2828][2:]
    assert (bx,dx)==(378082666,339738624)
    # Solve for all intersections of output progressions, then verify the
    # 20 supplied earlier affine drops before considering the binary lifts.
    hits=[]
    for i,(a,l,b,d) in enumerate(table):
        g=gcd(d,dx)
        if (b-bx)%g:continue
        m=d//g
        u=((b-bx)//g*pow(dx//g,-1,m))%m
        if bx+dx*u<b:
            u+=m*((b-bx-dx*u+dx*m-1)//(dx*m))
        t=(bx+dx*u-b)//d
        assert b+d*t==bx+dx*u and t>=0 and (u<m or t<dx//g)
        hits.append([i,u,m,t,dx//g,a+l*t,l*(dx//g)])
    assert hits==[z[:7] for z in data['compatible']] and len(hits)==23
    for i,u,m,t,d,a,l,h in data['compatible']:
        if h=='same':
            assert i==2828
        elif h is None:
            assert i in (7461,12217)
        else:
            A,L=walk(a,l,h)
            assert 0<A<a and L<=l and 0<h<=a.bit_length()
    assert sum(isinstance(z[-1],int) for z in data['compatible'])==20
    D=8192
    modulus=59049*D
    leaves=collections.defaultdict(list)
    for x in csvrows('2828-binary-leaves'):
        i,u,m,r,k,h,a,l=map(int,x.values())
        I,U,M,_,_,A,W,H=next(z for z in data['compatible'] if z[0]==i)
        assert H is None and (U,M)==(u,m) and (a,l)==(A+r*W,k*W)
        assert D%k==0 and 0<=r<k and 0<h<=a.bit_length()
        v,w=walk(a,l,h)
        assert 0<v<a and w<=l
        leaves[i].append((r,k,h))
    allowed={}
    for record in data['physical_rows']:
        i=record['request']
        assert len(leaves[i])==record['affine_certificates']
        digest=hashlib.sha256(json.dumps(leaves[i],separators=(',',':')).encode()).hexdigest()
        assert digest==record['ordered_leaf_hash']
        mask=set()
        for r,k,_ in leaves[i]:
            block=set(range(r,D,k))
            assert mask.isdisjoint(block)
            mask.update(block)
        assert len(mask)==record['bought_classes']
        u,m=record['parameter']
        assert [i,u,m]==next(z[:3] for z in data['compatible'] if z[0]==i)
        for w in range(D):
            if w in mask:continue
            for j in range(59049//m):
                v=u+m*(w+D*j)
                assert 0<=v<modulus and v not in allowed
                allowed[v]=(i,w)
    assert len(allowed)==data['remaining_classes']==21542 and modulus==data['common_modulus']
    ternary={52333}.union(5958+6561*j for j in range(9))
    assert {u%59049 for u in allowed}==ternary=={int(x['u residue r']) for x in csvrows('2828-classes')}
    adjacent=[]
    for row in csvrows('2828-binary-remainder'):
        u,r,i,w,t,v,A,X,C,Y=map(int,list(row.values())[:-1])
        assert allowed.pop(u)==(i,w) and r==u%59049 and u==r+t*59049 and v==u%16384
        b,d=bx+dx*u,dx*modulus
        assert walk(b,d,35)==(A,X) and walk(9*b-1,9*d,35)==(C,Y)
        assert (A,X)!=(C,Y) and X%2==Y%2==1
        if X==Y and abs(A-C)==1:adjacent.append(row)
    assert not allowed and len(adjacent)==17 and adjacent==list(csvrows('2828-adjacent'))
    u=300611743
    assert u%59049==52333
    b,d=bx+dx*u,dx*modulus
    x=127950236832292
    assert walk(b,d,35)==(x+1,3**30)
    assert walk(9*b-1,9*d,35)==(x,3**30)
    print('2828: 23 intersections, 20 initial drops, 990 affine certificates and 21,542 possible addresses.')
    print('17 adjacent pairs. D78: x = 127950236832292 + 3^30 t. The required implication remains open.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O to keep the assertions.')
    check_remainder(check_controls(list(csvrows('Sparse-18822'))))
