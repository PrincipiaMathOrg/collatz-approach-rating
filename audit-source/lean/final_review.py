"""Additional source and receipt checks through the 04:40 UTC frozen manifest. No Lean execution."""
from pathlib import Path
import collections,re,sqlite3,json
import extract
from anchors import stripped,flat
from urllib.parse import quote
import datetime, io, zipfile, csv, hashlib
cor=Path('../corpus')
fr=cor/'final'
lst=json.loads((fr/'lean-new.json').read_text('utf8'))
fsrc=lambda r:(fr/(r['sha']+'.lean')).read_text('utf-8-sig')
docs=[json.loads((cor/f'doc/P{i}.json').read_text('utf8')) for i in range(827,831)]
def ut(ms):return datetime.datetime.fromtimestamp(ms/1000,datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
import fitz
def atext():
 for doc in docs:
  with fitz.open(Path('..')/doc['file']) as p:
   for t in doc['attachments']:
    if not t['name'].lower().endswith('.lean'):continue
    p0,*sub=t['name'].split('!')
    data=p.embfile_get(p0)
    for z in sub:data=zipfile.ZipFile(io.BytesIO(data)).read(z)
    assert hashlib.sha256(data).hexdigest()==t['sha']
    s=data.decode('utf-8-sig').replace('\r\n','\n')
    yield doc,t,s,hashlib.sha256(s.encode()).hexdigest()

here=Path(__file__).resolve().parent
w=here/'scratch'
prior=json.loads((w/'files.json').read_text('utf8'))
previouslate={z['normalized_sha'] for z in csv.DictReader(open('late-files.csv',encoding='utf-8-sig'))}
fs={}
db=sqlite3.connect('file:scratch/decls.sqlite?mode=ro',uri=True)
db.row_factory=sqlite3.Row
tmp=extract.dbh=sqlite3.connect(':memory:')
tmp.row_factory=sqlite3.Row
tmp.execute(db.execute("select sql from sqlite_master where name='d'").fetchone()[0])
fp={}
new=set()

def h(t):return hashlib.sha256(t).hexdigest()
def write(f,rs,keys=None):
    with (here/f).open('w',encoding='utf-8-sig',newline='') as file:
        wr=csv.DictWriter(file,fieldnames=keys or list(rs[0]));wr.writeheader();wr.writerows(rs)
def read(f):return list(csv.DictReader((here/f).open(encoding='utf-8-sig')))
def source(k):return fs[fp[k]]
def decls(sha):
    return [dict(r) for r in (tmp if sha in new else db).execute('select * from d where sha=? order by line',(sha,))]
def get(k,name):
    ds=[z for z in decls(fp[k]) if z['name']==name]
    assert len(ds)==1,(k,name)
    return ds[0]
def fullname(z):
    return (z['ns']+'.'+z['name']).strip('.').removeprefix('_root_.')
def partial(z):return fullname(z).removeprefix('CollatzConjecture.')

reg=[]
def stage(sh,sha,s,origin,path,author,url,date):
    assert sh==h(s.encode())
    if sh not in new:
        new.add(sh)
        so,ax,imports=extract.parse(sh,s)
        fs[sh]=dict(sha=sh,origin=origin,source=url,path=path,author=author,sorries=so,axioms=ax,imports=imports)
        fp[Path(path.replace('!','/')).stem]=sh
    f=fs[sh]
    ds=decls(sh)
    reg.append(dict(path=path,source=url,date=date,author=author,source_type=origin,sha256=sha,normalized_sha=sh,known=int(sh in prior or sh in previouslate),lines=len(s.splitlines()),declarations=len(ds),theorems=sum(d['kind'] in ('theorem','lemma') for d in ds),open_markers=f['sorries'],axioms=f['axioms']))
assert len(lst)==95
for r in lst:
    s=fsrc(r)
    assert h((fr/(r['sha']+'.lean')).read_bytes())==r['sha']
    stage(h(s.encode()),r['sha'],s,'hosted',r['path'],r.get('author',''),'https://principia-math.com/api/collatz/file?path='+quote(r['path'],safe='')+'&raw=1',ut(r['updated_at']))
for doc,t,s,nsh in atext():
    stage(nsh,t['sha'],s,'attachment',doc['id']+'/'+t['name'],doc['author'],doc['url'],doc['date'])
write('final-files.csv',reg)
for typ in ['hosted','attachment']:
    sub={r['normalized_sha']:r for r in reg if r['source_type']==typ}
    print(typ,'occurrences',sum(r['source_type']==typ for r in reg),'distinct',len(sub),'previously identified',sum(r['known'] for r in sub.values()),'markers',sum(r['open_markers']+r['axioms'] for r in sub.values()),'declarations',sum(r['declarations'] for r in sub.values()))
for key in ['OriginalSparseComponentSeparation','OriginalSparseFirstFailure','OneFamilySparseLocalizedFailure']:
    sh=next(k for k,f in prior.items() if f['origin']=='hosted' and Path(f['path']).stem==key)
    fp[key]=sh
    fs[sh]=prior[sh]
base=read('candidates.csv')+read('late-criteria.csv')

parents={r['id'] for r in base}
used=set((r['title'].rpartition('.')[0],stripped(r['statement'])) for r in base if r['scope']=='full')
usedpairs=set((r['title'],stripped(r['statement'])) for r in base)
out=[]
def push(z,stmt,dep,obs,form,family,par='',num=False,origin='implicit',definition='',extra='',scope='full'):
    f=fs[z['sha']]
    fn=fullname(z)
    if (fn,stripped(stmt)) in usedpairs:return
    if f['origin']=='hosted':
        status=('Final window hosted source, raw SHA-256 matched.' if z['sha'] in new else 'Hosted snapshot source.')
    else:status=f['origin'].capitalize()+' source only.'
    if f['sorries'] or f['axioms']:status+=' Possible markers or axioms in this file.'
    else:status+=' No open marker in this file.'
    status+=' Implication assessed from text without a fresh Lean build.'
    if extra:status+=' '+extra
    assert not par or par in parents or par in {r['id'] for r in out},par
    key='LF-'+h('|'.join([fn,form,stripped(stmt),stripped(dep)]).encode())[:11]
    assert key not in parents and key not in {r['id'] for r in out}
    usedpairs.add((fn,stripped(stmt)))
    out.append(dict(id=key,title=fn,scope=scope,kind='bound' if num else 'structural',origin=origin,statement=flat(stmt),dependencies=flat(dep),obstruction=obs,assessment=status,source=f['source'],line=z['line'],form=form,family=family,path=f['path'],author=f['author'],lean_header=flat(z['kind']+' '+fn+' '+z['header']),section_context=z['vars'],definition=definition,parent=par,source_type=f['origin'],normalized_sha=z['sha']))
    return key

# The older receipt column is a union bound. Adding even duplicate CRT intersections remains an upper bound.
import math
from fractions import Fraction as Fr
from functools import lru_cache
def csvread(f):
    return list(csv.DictReader(Path(f).open(encoding='utf-8-sig')))
sparse=csvread('../Sparse-18822.csv')
checks=csvread('../Sparse-checks.csv')
assert len(checks)==len(sparse)==18822
arcs=collections.defaultdict(set)
receipts=[]
for r in lst:
    if not (m:=re.search(r'OneFamilyFundedIssuer(\d+)\.lean$',r['path'])):continue
    num=m[1];i=int(num); e=sparse[i];src=fsrc(r)
    fvals=tuple(int(e[x]) for x in ['Source constant','Source slope','Buyer constant','Buyer slope'])
    assert re.search('def filing'+num+r' : Filing := ⟨'+','.join(map(str,fvals))+'⟩',src)
    b,d=fvals[2:]
    cc=[(int(j),int(k)) for j,k in re.findall(r'⟨(\d+),(\d+),',src.split('def receipts'+num+' ')[1].split(']')[0])]
    assert cc
    for j,k in cc:
        arcs[d*3**k].add((b+d*j)%(d*3**k))
    receipts.append((i,len(cc)))
@lru_cache(None)
def ctra(mm,g):return collections.Counter(x%g for x in arcs[mm])
changed=0;errs={}
for i,(e,line) in enumerate(zip(sparse,checks)):
    assert int(e['Request'])==i==int(line['Request'])
    q=line['Upper fraction for specified menus, excluding whole rows']
    if not q: continue
    b,d=(int(e[x]) for x in ['Buyer constant','Buyer slope'])
    extra=Fr(0)
    for mm in arcs:
        g=math.gcd(mm,d)
        extra+=Fr(g*ctra(mm,g)[b%g],mm)
    if extra: changed+=1
    errs[i]=Fr(q)+extra
assert len(errs)==18791 and max(errs.values())<1
print('Receipt increment',receipts,'row overlap',changed,'highest upper bound',float(max(errs.values())),max(errs,key=errs.get),'whole',len(checks)-len(errs))

receipt_rows=read('receipt-index.csv')
for i,c in receipts:
    k='OneFamilyFundedIssuer'+str(i)
    z,z0=get(k,'original'+str(i)),get(k,'filing'+str(i))
    assert re.sub('[0-9]+','N',z['header'])=='(k : ℕ) (hit : ∃ c ∈ receiptsN, reads c k) {P : ℕ → Prop} (inv : ∀ z,P z ↔ P (shortcutStep z)) (live : drops (issuer filingN k) (Nat.size (issuer filingN k)) (issuer filingN k)=false) (below : TriplingAgreementBelowWith V P (buyer filingN k)) : Q P (buyer filingN k)'
    receipt_rows.append(dict(request=i,filing=z0['body'],theorem=fullname(z),path=source(k)['path'],line=z['line'],source=source(k)['source'],snapshot='final'))
assert len(receipt_rows)==len(set(int(r['request']) for r in receipt_rows))==251
write('final-receipts.csv',sorted(receipt_rows,key=lambda x:int(x['request'])))

sreg='Sparse, residual or wallet'
push(get('OneFamilyFundedIssuer15636','original15636'),
 'In LX-33ef9cbda1d also exclude the matched buyers from filings 15629, 15632, 15634 and 15636. Retain every remaining positive Sparse buyer satisfying Residual4. Use the actual ReachesOne label, Below at V and the same earlier exclusions.',
 'Use final-receipts.csv, the original theorem in each of these four modules, and OneFamilySparseLocalizedFailure.localized_of_label_failure. Each new exclusion requires buyer equality at k, the matching receipt and the live test at that issuer.',
 'The 148 added receipt records give conditional payments inside four additional filings. No entire output was added by these records.',
 '251 issuer files',sreg,'LX-33ef9cbda1d')
for scope,lab,par in [('cycle','BoundedOutsideOne','L-6435034df7a'),('escape','HasBoundedOrbit','L-fb905c6c9ed'),('full','ReachesOne','LX-e564d81a3fe')]:
    push(get('OriginalSparseComponentSeparation','below_of_earlier_labels'),
     'Fix P='+lab+'. For arbitrarily large positive integers X require fewer than one positive Sparse c≤196609X−1 such that TriplingAgreementBelowWith V P c and ¬Q P c.',
     'P is shortcut invariant. If any Sparse comparison fails at this P, choose the numerically least one. Earlier Sparse comparisons then supply Below at that c by the cited theorem. Absence of failures gives the band-label statement in the parent.',
     'This uses one specified label. P827 instead permits a different invariant predicate to witness failure at each buyer.',
     'one label at its own price',sreg,par,True,scope=scope)
push(get('OriginalSparseFirstFailure','callback_prefix_iff_meeting_prefix'),
 'For arbitrarily large positive integers X, every positive Sparse b≤196609X−1 must have a meeting of b and 9b−1, allowing independent clocks.',
 'By the prefix equivalence this says exactly that P827’s count of genuine Sparse failures up to that ceiling is zero. The interval in first_failure_of_least_counterexample contradicts any least actual failure m by choosing X≥m.',
 'Meetings of all earlier Sparse pairs matter for the reverse implication from callbacks. An individual callback need not itself imply a meeting at that buyer.',
 'physical meaning of the count',sreg,'L-585ef9e050a')
afam='Affine or polynomial criterion'
tower=get('DyadicLiftTowerRenormalize','compare_iff')
tow='Choose any one fixed pair M,k≥0, any positive odd d and r≥1. Set s=r+d·t, A=3^M·8^k·s−1 and C=9·8^k·s−7.'
td='After 3k shortcuts the arguments are 3^(M+3k)·s−1 and 3^(2+2k)·s−7 by renorm_left and renorm_right. Both have odd positive slopes in t. If M+k=2 the constants differ by six, otherwise the slopes differ.'
push(tower,tow+' On a tail of t prove a fixed implication R(A)→R(C), or its fixed reverse, for actual reachability R.',
 td+' Use shortcut invariance and AffineCriterion.collatz_of_nat_affine_one_way.',
 'An implication with a caller price or other guard on t does not give this tail.',
 'one tower core',afam,'L-4e76f3f1088')
push(tower,tow+' For one direction bound the number of failures of the actual reaching implication on [2^j,2^(j+1)) by 2^j/(log(2^j))^B for every sufficiently large j, at the supplied exponent B.',
 td+' Use the exponent supplied by AffineCriterion.collatz_of_affine_rare_orientation for that normalized pair.',
 'The exponent depends on the fixed forms. No small freely chosen B is justified.',
 'directed tower count',afam,'L-4484e92a440',True)
cat='Catalan prefix and survival criteria'
push(get('CatalanGapLaw','card_gapWalk_ballot'),
 'For every ε>0 and every lower cutoff choose X above it such that all but fewer than εX positive odd x≤X admit w=S^k(x), m>0 and z≥0 with walk m z w=true and 3^m·2^(2m+z)>10^m·w.',
 'By walk_iff the odd valuation sum at w is 2m+z. If x fails, all odd iterates are ≥3. TwoBranchTiltWindow.weight_prod gives S^m(w)≤w·(10/3)^m/2^(2m+z)<1, impossible. Then apply the odd-core density argument in LX-a71c626206c.',
 'The exact ballot count covers all inputs of a complete dyadic period at fixed m,z. It does not give the required shifted witnesses for almost all small starts.',
 'gap walks after a variable shift',cat,'LX-a71c626206c',True,
 definition='Here S is the odd acceleration. The walk condition says s_j(w)≤2j+z for j≤m and s_m(w)=2m+z. It has the opposite prefix direction from CatalanRTest survival.')
mreg='Descent, exits and meetings'
push(get('OrbitMinimumResidue','mod_32'),
 'Prove strict shortcut descent at every m>1 with m mod 32 in {7,15,27,31} and m mod 3 in {0,1}.',
 'The least positive failure cannot descend and satisfies the five-step minimum test. If it were 2 mod 3, the odd predecessor (2m−1)/3 would be positive, smaller and failing.',
 'All positive lifts of the listed residues matter. Fixed five-step non-descent is only a necessary condition.',
 'short minimum screen',mreg,'L-dbea4776396')
push(get('TwoBranchTiltWindow','window_bound'),
 'For every m>1 in residues {7,15,27,31} mod 32 and {0,1} mod 3, find n≥1 with 2^stime(m,n)·m^n>(3m+1)^n.',
 'Apply OrbitMinimumResidue.mod_32 and the smaller odd predecessor argument at the least failure. All its odd iterates are ≥m, contradicting window_bound at this n.',
 'The hosted window bound is the obstruction for a hypothetical minimum. It does not prove the requested strict opposite inequality.',
 'screened endpoint valuation',cat,'LX-14bf4c5f2d7',True)
push(get('ThreeDivBackward','eq_pow_mul_of_three_dvd'),
 'For every m>1 with m mod 32 in {7,15,27,31} and 3∤m, prove that its shortcut orbit has a smaller value or never returns to m at positive time.',
 'A nontrivial ordinary cycle projects to a shortcut cycle with the same minimum. OrbitMinimumResidue.mod_32 applies there. A positive return to a multiple of three would give m=2^k·m for k>0 by the cited theorem.',
 'One may use the no-return option on escaping starts. This test deals only with cycles.',
 'periodic minimum screen','Cycle obstructions',scope='cycle')
push(get('TwoBranchFirstEntry','card_reach_add_basin_le'),
 'At every putative injective odd-map orbit x_i=S^i(x_0) with x_0 positive odd, exhibit k and a finite set A of positive odd starts such that the number reaching 1, plus the number reaching x_0, plus the sum of the first-entry counts at steps 1 to k, exceeds |A|.',
 'Use card_reach on this orbit and A. The last two terms equal the number reaching x_k. The cited inequality rules out the strict excess. A divergent positive orbit gives an injective odd subsequence.',
 'The first-entry sets must be disjoint as defined by Entry. Marginal estimates on several overlapping preimage sets cannot be added.',
 'first-entry budget','Distribution, summability or flux',num=True,scope='escape')
push(get('TwoBranchShiftOverlap','S_zero'),
 'Retain LauInput and EarlyInput for every TwoBranchReduction.Setup. For every ε>0 and arbitrarily large j≥20 require the sum of S(j,m,e,h)+S′(j,m,e,h) over (m,e) in BjDefinitions.pairs j and 1≤h≤2^j to be ≤ ε·4^j.',
 'Each U×V pair occurs exactly once by its nonzero signed shift. The diagonal is empty by S_zero since admissible m are odd. Thus this sum equals B j, meeting the first alternative of TwoBranchReduction.reachesOne_of_inputs.',
 'The S_le_two and S′_le_two estimates address individual shifts. Both signs, the growing displacement range and both input hypotheses must be handled.',
 'all nonzero displacements','Persistent minimum and branch counts','L-4a872034231',True)

family='Complete residue agreement'
push(get('PureLaterBoth192','pureComparison'),
 'In the first row of LX-77e99d6736a omit every b=MixedLateSquare.source t with 0≤t<192. In its third row, b=82+288h, also omit the 1,383 residue classes of h mod 131072 listed in PaidSourceEmpty22.merged22_of_mod and the smaller families with the exact buyer in OddMeeting23Shard9 through 12. Keep every other guard and the entire second row.',
 'In row one use the second projection at ThreeHeightSixRank.W and the same caller. In row three each literal same-clock equality gives OriginalPaidRayResidual.Merged, hence Q by callback_of_merged. Apply the three-row criterion at ReachesOne.',
 'The separate upper-exit extension to 4096≤t<6144 in PureSuccessorUpper6016 is not a proof of both exits there. Keep every remaining source.',
 'three-row exclusions',family,'LX-77e99d6736a')
fam='Height one and rank cuts'
guard='Take every h in Row314CrossedFloorBatchCriterion.Remaining with Guard, Callback, unpaid and uncovered hypotheses. Put b=Row314CommonRank.parent h=82+288h and use the original weight W=Row314CriticalOriginal.old.'
push(get('Row314OriginalFundedConnectivity','original'),
 guard+' Prove Connected b b (9b−1), allowing arbitrary finite ordinary edges and both directions of c↔9c−1 for positive c≡1 mod 9 with W(c)<W(b).',
 'The attached equivalence supplies Q at b for every invariant predicate satisfying Below there. Specialize to ReachesOne and use the hosted crossed-floor equivalence.',
 'Only strict original-price edges are available. Sparse V does not automatically supply this condition.',
 'original connectivity',fam,'L-6637edae60d')
push(get('OriginalQRadiusPurchase','original'),
 guard+' Above a chosen base find clocks i,j≥0 with 2^2199·T^i(b)<W(b) and 2^2199·T^j(9b−1)<W(b). Supply Q for every remaining caller at or below the base under the same Below.',
 'The attachment gives Q by the two endpoint inequalities, with no coincidence requirement on the endpoints. Apply it at ReachesOne and use the hosted parent criterion.',
 'The two powers multiply the endpoint values. The weaker target using own price W(b) allows a larger endpoint than the face-value test where b replaces W(b).',
 'two priced endpoints',fam,'L-6637edae60d',True)
push(get('BoundedTriplingRadius','original'),
 'For each proposed least actual failure m, exclude any c with 0<c≤2^78·m, c≡1 mod 9, and R(c) different from R(9c−1), where R is ReachesOne.',
 'At the putative minimum this exactly supplies LocalQRadius.Bank R (2^78·m). Apply the attached original theorem with n=m and R(1).',
 'The factor is a power of two. It is a finite comparison radius for one minimum. It provides no absolute ceiling on m.',
 'local comparison radius',fam,'L-dbea4776396',True)
fields=list(base[0])
assert all(list(z)==fields for z in out)
assert all(z['id'] not in parents for z in out)
out.sort(key=lambda r:(r['scope']!='full',r['scope'],r['kind'],r['family'],r['title'],r['line']))
write('final-criteria.csv',out,fields)
print('Output',len(out),collections.Counter((z['scope'],z['kind'],z['origin']) for z in out))
for r in out: print(r['id'],r['line'],r['form'])
