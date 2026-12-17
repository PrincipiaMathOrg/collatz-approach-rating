"""Read only Lean source text and prepare the supplemental register. Run late_scan.py first."""
from pathlib import Path
import csv, re, json, sqlite3, collections, hashlib
from anchors import partition, stripped, positions, naked, flat
import extract
here=Path(__file__).resolve().parent
w=here/'scratch'
raw=here.parent/'corpus'/'late'
fs=json.loads((w/'files.json').read_text('utf8'))
manifest=json.loads((raw/'lean.json').read_text('utf8'))
assert len(manifest)==57
db=sqlite3.connect((w/'decls.sqlite').as_uri()+'?mode=ro',uri=True)
db.row_factory=sqlite3.Row
# Parse later files in a separate memory database, leaving existing declaration and CSV indexes intact.
tmp=extract.dbh=sqlite3.connect(':memory:')
tmp.row_factory=sqlite3.Row
tmp.execute(db.execute("select sql from sqlite_master where name='d'").fetchone()[0])
fp={Path(r['path']).stem:k for k,r in fs.items() if r['origin']=='hosted'}
new=set()
late=[]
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
def info(i):
    if i==0:return ('imports','Generated collection of imports. It adds no theorem statement.')
    if i==1:return ('support','Exact free Catalan kernel. A killed survival estimate still needs an argument.')
    if i==2:return ('composition','R-test exit identities and survival imply shortcut convergence on the stated domain.')
    if i==3:return ('support','Signed telescope rewrites first-passage mass. It does not bound its sign or its error.')
    if i==4:return ('composition','Survival on odd inputs, prefix times and the cone at any split. See the variable buffer argument.')
    if i in (5,48):return ('shard','Fixed finite output of a completeness checker. No global completeness assertion.')
    if i in (6,7,51):return ('support','Block valuations or Cramer identity. No exclusion of all admissible cycle lengths.')
    if i in (8,9):return ('support','Preimage and dead-sibling identities on a doubling ray.')
    if i in (10,11,12):return ('finite','Guarded cells at one cofactor. Reaching one in opposite phases can rule out equal-clock contact even on successes.')
    if i==13:return ('support','Parity algebra for fixed complementary probabilities.')
    if i in (14,15):return ('shard','Finite lookahead masks and check.')
    if i in (16,17):return ('shard','Odd-branch meeting classes only.')
    if i==18:return ('support','The initial string of odd shortcut steps is controlled by the valuation of y+1.')
    if 19<=i<=44:return ('composition','A guarded buyer payment. One member of the joint 247-file receipt exclusion.')
    if i==45:return ('composition','Complete residue-agreement equivalence including all three remaining rows.')
    if i==46:return ('composition','Two later exits under a strict budget let us remove a pure source on both specified ranks.')
    if i==47:return ('finite','Paid and Certified upper exits on 4096 ≤ t < 6016. This does not supply a lower exit.')
    if i in (49,50):return ('support','Abstract forcing or word-intercept identity. No proof of all tower hypotheses.')
    return ('shard','One part of the depth-21 merged classes on the unified row (2,5). The remaining guard has to be supplied separately.')
for i,r in enumerate(manifest):
    data=(raw/(r['sha']+'.lean')).read_bytes()
    assert h(data)==r['sha']
    s=data.decode('utf-8-sig').replace('\r\n','\n');sha=h(s.encode())
    so,ax,imports=extract.parse(sha,s)
    new.add(sha)
    fs[sha]=dict(sha=sha,origin='hosted',source=r['url'],path=r['path'],author='',sorries=so,axioms=ax,imports=imports)
    fp[Path(r['path']).stem]=sha
    count=collections.Counter(z['kind'] for z in decls(sha))
    typ,note=info(i)
    late.append(dict(path=r['path'],source=r['url'],sha256=r['sha'],normalized_sha=sha,lines=len(s.splitlines()),declarations=sum(count.values()),theorems=count['lemma']+count['theorem'],open_markers=so,axioms=ax,status=typ,role=note))
write('late-files.csv',late)
print('Late',len(late),collections.Counter(z['status'] for z in late),'declarations',sum(z['declarations'] for z in late),'markers',sum(z['open_markers']+z['axioms'] for z in late))
base=read('candidates.csv')
parents={r['id'] for r in base}
used=set((r['title'].rpartition('.')[0],stripped(r['statement'])) for r in base if r['scope']=='full')
usedpairs=set((r['title'],stripped(r['statement'])) for r in base)
out=[]
def push(z,stmt,dep,obs,form,family,par='',num=False,origin='implicit',definition='',extra='',scope='full'):
    f=fs[z['sha']]
    fn=fullname(z)
    if (fn,stripped(stmt)) in usedpairs:return
    if f['origin']=='hosted':
        status=('Later hosted source, raw SHA-256 matched.' if z['sha'] in new else 'Hosted snapshot source.')
    else:status=f['origin'].capitalize()+' source only.'
    if f['sorries'] or f['axioms']:status+=' Possible markers or axioms in this file.'
    else:status+=' No open marker in this file.'
    status+=' Implication assessed from text without a fresh Lean build.'
    if extra:status+=' '+extra
    assert not par or par in parents or par in {r['id'] for r in out},par
    key='LX-'+h('|'.join([fn,form,stripped(stmt),stripped(dep)]).encode())[:11]
    assert key not in parents and key not in {r['id'] for r in out}
    usedpairs.add((fn,stripped(stmt)))
    out.append(dict(id=key,title=fn,scope=scope,kind='bound' if num else 'structural',origin=origin,statement=flat(stmt),dependencies=flat(dep),obstruction=obs,assessment=status,source=f['source'],line=z['line'],form=form,family=family,path=f['path'],author=f['author'],lean_header=flat(z['kind']+' '+fn+' '+z['header']),section_context=z['vars'],definition=definition,parent=par,source_type=f['origin'],normalized_sha=z['sha']))
    return key
qpat=re.compile(r'∀(\w)(?::ℕ)?,0<\1→\1%9=1→(?:QP\1|\(P\1↔P\(9\*\1-1\)\))$')
flatpat=re.compile(r'∀(\w)(?::ℕ)?,0<\1→\(P\1↔P1\)$')
def hit(a):
    if qpat.fullmatch(stripped(a)):return 'universal residue agreement'
    if flatpat.fullmatch(stripped(a)):return 'constant invariant'
    return ''
def convert(s):return re.sub(r'\bP\b','ReachesOne',s)
def add_form(z):
    head=z['header']
    if z['kind'] not in ('theorem','lemma','example') or '∀' not in head:return
    if '%9' not in re.sub(r'\s','',head) and 'P1' not in re.sub(r'\s','',head):return
    ctx,b=partition(head);b=naked(b)
    misc=''
    if b.startswith('let ') and partial(z) in ['Row314CostlyTerminalLift.criterion','Row314DescendingDiscounts.criterion']:
        b0=b.index('(∀ n, 0 < n')
        misc='Use the local abbreviation '+b[:b0].strip()+'.'
        b=b[b0:]
    pos=list(positions(b,'↔'))
    if len(pos)==1 or partial(z)=='OneFamilyLow0FourState.invariant_iff_readout':
        p=pos[0];a=b[:p].strip();y=b[p+1:].strip();mode=hit(a)
        if not mode:mode=hit(y);a,y=y,a
        if not mode:return
        y=convert(y)
        if (fullname(z).rpartition('.')[0],stripped(y)) in used:return
        rule='Take the direction toward the universal condition.'
    elif not pos and hit(b):
        mode=hit(b);rule='Take the forward conclusion.'
        if partial(z)=='OneFamilyAssembly.label_one_of_profile214':return # already a weaker direct test on this affine family
        y='Supply the callback '+convert(ctx[ctx.index('(step :'):])
    else:return
    if partial(z) in ('TriplingLow0RemainingTower.remaining_iff_constancy','WalletSelectiveStack.all_iff'):return
    dep='Set P = ReachesOne. Use OneFamilyChainEndToEnd.reachesOne_shortcut_invariant. Supply all other binders of the header at that P, including every side condition and instance. '+misc+' '+rule
    if mode=='universal residue agreement':
        dep+=' Its conclusion gives Q at every positive b congruent to 1 modulo 9. It supplies the callback of TriplingNineStackedThree.collatz_of on its entire domain.'
        parent='L-ddd4263f1c0';family='Complete residue agreement'
        meaning='Q P b means P b ↔ P (9*b-1).'
    else:
        dep+=' Use ReachesOne 1 to conclude ReachesOne n for every positive n.'
        parent='';family='Constant invariant'
        meaning='The conclusion is agreement with the label at one on every positive input.'
    obs='The exact predicate, caller weight, guards, parameters and prior comparisons from this source must be used together.'
    if partial(z)=='PureBelowQuarterResidual.criterion':
        meaning+=' Here covered b means that a valid entry r and v give b=2^(812+66*(r.first+r.period*v))-12.'
    labels[(partial(z),z['sha'])]=push(z,y,dep,obs,mode,family,parent,definition=meaning)
labels={}
# Prefer hosted text when an identical header occurs in several versions.
seen=set()
attr=[]
for flags,orig,p,sha,line,kind,fn,head,ctx in csv.reader((w/'extras.tsv').open(encoding='utf8'),delimiter='\t'):
    if kind not in ('theorem','lemma','example') or '∀' not in head or '↔' not in head:continue
    if '%9' not in head and '% 9' not in head and 'P 1' not in head:continue
    attr.append((orig!='hosted',sha,int(line),head))
for rank,sha,line,head in sorted(attr):
    ctx,body=partition(head)
    if not re.search(r'∀(\w)(?::ℕ)?,0<\1→(?:\1%9=1→|\(P\1↔P1\))',stripped(body)):continue
    one=[dict(z) for z in db.execute('select * from d where sha=? and line=?',(sha,line)) if z['header']==head]
    if not one:continue
    z=one[0]
    tag=(fullname(z),stripped(head))
    if tag not in seen:
        seen.add(tag);add_form(z)
add_form(get('PureBelowQuarterResidual','criterion'))
print('Agreement forms',len(out))

# A namespaced First may mean least failure among ternary units instead of all starts.
corrections=[]
for old in base:
    if old['id'] not in {'L-0b31755dd97','L-8b83f9a5489','L-76300237469'}:continue
    z=dict(old)
    z['statement']=z['statement'].replace('PowerSixBand.First','Row314UnitCore.First')
    z['dependencies']='PowerUnitPair.first gives a least positive failure among numbers prime to 3. Apply this theorem to that unit and the invariant ReachesOne. Negate its forced configuration.'
    z['obstruction']='The minimum here is taken over ternary units. It can exceed the least global failure.'
    newdef='Row314UnitCore.First (P : ℕ → Prop) (m : ℕ) : Prop means 1 < m, 3 ∤ m, ¬ (P m ↔ P 1) and P z ↔ P 1 for each positive z < m with 3 ∤ z.'
    z['definition']=' | '.join([newdef]+[piece for piece in z['definition'].split(' | ') if not piece.startswith('PowerSixBand.First')])
    z['parent']='L-5930520b116'
    corrections.append(z)
assert len(corrections)==3
for old in base:
    if old['id'] not in {'L-5930520b116','L-eda658fc6f3','L-206b2861d32'}:continue
    z=dict(old)
    if z['id']=='L-206b2861d32':
        first=get('PowerNineOpposite','First')
        z['definition']=partial(first)+' '+first['header']
    else:
        z['definition']=' | '.join([newdef]+[piece for piece in z['definition'].split(' | ') if not piece.startswith('PowerSixBand.First')])
    corrections.append(z)
assert len(corrections)==6
write('errata.csv',corrections)
# The 26 new original receipts use the same exact header as the prior 221.
receipts=[]
for k in sorted(fp):
    if not (m:=re.fullmatch('OneFamilyFundedIssuer([0-9]+)',k)):continue
    sh=fp[k]
    z=get(k,'original'+m[1]);z0=get(k,'filing'+m[1])
    assert re.sub('[0-9]+','N',z['header'])=='(k : ℕ) (hit : ∃ c ∈ receiptsN, reads c k) {P : ℕ → Prop} (inv : ∀ z,P z ↔ P (shortcutStep z)) (live : drops (issuer filingN k) (Nat.size (issuer filingN k)) (issuer filingN k)=false) (below : TriplingAgreementBelowWith V P (buyer filingN k)) : Q P (buyer filingN k)'
    receipts.append(dict(request=int(m[1]),filing=z0['body'],theorem=fullname(z),path=source(k)['path'],line=z['line'],source=source(k)['source'],snapshot='late' if sh in new else 'main'))
assert len(receipts)==247 and sum(r['snapshot']=='late' for r in receipts)==26
write('receipt-index.csv',sorted(receipts,key=lambda r:r['request']))
# The universal callback need not be established for arbitrary labels when using this different proof.
localized=get('OneFamilySparseLocalizedFailure','localized_of_label_failure')
sub=push(localized,
 '∀ c>0 with S c and Residual4 c, TriplingAgreementBelowWith V ReachesOne c → Q ReachesOne c.',
 'If a positive start fails, apply localized_of_label_failure at the actual reaching predicate. Its witness c violates the stated callback. Alternatively, combine outside_r4_step with OneFamilyPaperSourceRule.agreement_of_S at this same predicate.',
 'This version only tests the actual reaching predicate. The definition OneFamilyResidual.StepOn still quantifies over every invariant predicate.',
 'actual sparse label','Sparse, residual or wallet','L-c505e003612',definition='Q P c means P c ↔ P (9*c-1). V on S equals c. Elsewhere V(c) = 9·196609·c.')
push(get('OneFamilyFundedIssuer15575','original15575'),
 'It suffices to prove the preceding actual-label callback outside the exclusions of L-84216ea6390 and outside Funded247. Use their union, retaining S, Residual4, V and Below.',
 'Each indexed original theorem pays any matched buyer under the stated live, receipt and earlier-comparison conditions. For every deletion valid on an arbitrary predicate R, specialize R at the deleted set itself. Its empty remainder gives StepOn for the deleted set. The witness of localized_of_label_failure avoids every such StepOn set.',
 'A live issuer with a matching receipt is required for this additional exclusion. No whole filing follows merely from its presence in receipt-index.csv.',
 'joint receipt pruning','Sparse, residual or wallet',sub,definition='Funded247 c means that for one filing f listed in receipt-index.csv and one natural k with buyer f k=c, the test drops (issuer f k) (Nat.size (issuer f k)) (issuer f k) returns false and some receipt of this filing satisfies reads at k.')
push(localized,
 'At each least failure m, exclude two buyers c ≤ B < 196609m with S c, S B, Residual4 c, TriplingAgreementBelowWith V ReachesOne c and failure of Q ReachesOne at both c and B. Require B to be a paper request issued by m, and require c to avoid every A with StepOn A.',
 'OneFamilyPaperSourceRule.sourceRule_paperRequests applied at m forces one such B. Its issuer has no strict drop, and the ray bounds give B < 196609m and membership in S. Apply minimum_of_sparse_separation to B. Its c has V c ≤ V B, hence c ≤ B by rank_at_sparse. The endpoints may coincide.',
 'The minimum sparse buyer c need not have issuer m. The upper bound applies to B and carries over to c by the rank identity.',
 'two sparse failures','Sparse, residual or wallet',sub,True)
parent=labels[('PureBelowQuarterResidual.criterion',fp['PureBelowQuarterResidual'])]
push(get('PureLaterRankTransfer','bothRanks'),
 'In the first row of PureBelowQuarterResidual.criterion one may further omit b=244+288k whenever b=MixedLateSquare.source t and PaidExit t holds for both PureSuccessorLower5120.lowerExit t and PureExitSandwich.U (MixedLateSquare.grade t). Keep the other two rows unchanged and set P=ReachesOne throughout.',
 'On this additional set take the second projection of bothRanks. It uses exactly ThreeHeightSixRank.W at the same source. Then use all three rows of the parent criterion. The two exits are supplied explicitly at t=0 by grade0.',
 'Both later exits must be strictly affordable at this caller. A certificate for just the upper exit is insufficient.',
 'strict exit budget','Complete residue agreement',parent,True,definition='PaidExit t x asks for some i giving y=T^i(x)>0 with SuccessorExactEvenGate.rate · ExactEvenGatePrice.last y < ThreeHeightSixRank.W (MixedLateSquare.source t).')
for k in ['LinkHelper512','LinkHelperClasses','LinkHelperWords','LinkHelperWordsDepth12','LinkHelperWordsDepth13','LinkHelperWordsDepth14','LinkHelperWordsDepth15']:
    z=get(k,'link_rule_of_off_class' if k=='LinkHelper512' else 'link_on_uncovered')
    stmt='For all w>0 with ¬'+k+'.Covered w, require ReachesOne (4*w-1) → ReachesOne (8*w-1).'
    if k=='LinkHelper512':stmt='For all w with ¬(w%512=1 ∧ 513≤w), require ReachesOne (4*w-1) → ReachesOne (8*w-1).'
    push(z,stmt,
     'Set P=ReachesOne and use its shortcut invariance. This declaration extends the rule to every positive w. Two and three odd steps on the two inputs give 9w−1 and 27w−1. These have distinct odd slopes. Apply AffineCriterion.collatz_of_affine_one_way_forward on w≥1.',
     'Use Covered from this particular module. The implication must hold for every remaining index.',
     'link complement','Links, towers and adjacency','L-ee9a8daa91c')
# An explicit archived criterion uses cstep, a distinct spelling of the ordinary map.
for key,tag,line in [('AdaptiveJumpAudit','convergence_of_adaptive',81),('Row314ShortBound76Witness','witness',50)]:
    sh=next(sha for sha,f in fs.items() if f['path'].endswith('/'+key+'.lean'))
    z=next(z for z in decls(sh) if z['line']==line and z['name']==tag)
    if line==81:
        push(z,'∃ B : ℕ, CollatzAdaptiveAudit.UniformAdaptiveDescent B',
         'Here cstep is the ordinary Collatz map. The source provides the induction, including the separate base at 2.',
         'The same file gives B ≥ 13 from n=63728127. It also proves that 2 is fixed by the adaptive jump.',
         'archived implication','Descent, exits and meetings',num=True,origin='explicit',
         definition='UniformAdaptiveDescent B requires every n>2 to have ajump^[k] n<n for some k≤B. At every jump ajump(x)=T^(⌊log₂ x⌋+1)(x) at the current argument.')
    else:
        push(z,'For every PowerSixBand.First ReachesOne m, exclude an odd v with m ≤ 6v+1, v ≤ 76m, ReachesOne v, ReachesOne (3v) and ¬ReachesOne (6v+1).',
         'Use PowerSixBand.force and its First projection. The attachment substitutes the 76m bound in Position for the 144m bound of PowerShortWitness. It imports the same PowerShortWitness.Missing and 15 separate branch files.',
         'The attachment supplies a smaller window. It does not exclude the short witness in that window. No hosted entry under this attachment name was found.',
         'narrower first failure','Directed witnesses at a minimum','L-289a952f04f',True,extra='Kolpakov, attachment P059, SOURCES.zip.')
push(get('PowerUnitPair','failures'),
 'At every Row314UnitCore.First ReachesOne n, exclude simultaneous odd indices 0<x<27n and 0<y<9n with x≠y, incoming.pick n=some x, outgoing.pick n=some y, R(x), ¬R(9x), ¬R(y), R(9y).',
 'Apply PowerUnitPair.first and then failures at the same n. R means ReachesOne. The two picks are finite lookups.',
 'Retain the least failed ternary unit. This pair uses a factor of nine, unlike the six-times-plus-one law in PowerUnitSix.',
 'unit pair','Directed witnesses at a minimum','L-5930520b116',True)
push(get('PowerSixSingle','cut'),
 'At each PowerSixBand.First ReachesOne m choose b,k and H with b < k*m. Exclude u with 3*u ≤ m, PowerSixOrder.Below ReachesOne u, Screen b k (H u) u, ReachesOne u and ¬ReachesOne (6*u+1).',
 'Use PowerSixBand.force and its First projection. The screen applies at any chosen H once the budget inequalities hold.',
 'A finite screen at chosen parameters narrows the witness. Every possible m must be treated.',
 'screen at a minimum','Directed witnesses at a minimum','L-dbea4776396',True)
push(get('PowerSixPair','forced'),
 'For every Row314UnitCore.First ReachesOne n, choose b,k,H satisfying Funds ReachesOne b k and exclude v,u with PowerSixTariff.price u=n, Pair ReachesOne b k H v u, ¬R(6v+1) and ¬R(6u+1). This entails 3u<4v and v≤u.',
 'Use PowerUnitPair.first and the actual reaching label. PowerSixPair.forced takes this unit minimum and the same funded budget. All Pair fields, including the three Fixed tests, are retained.',
 'Fees, screens and ordinary ordering use the same invariant. The two minima can differ, subject to the change clause.',
 'joint screened unit','Directed witnesses at a minimum','L-5930520b116',True)

# Late Catalan sources give several genuinely different forms.
cat='Catalan prefix and survival criteria'
rz=get('CatalanRTest','reachesOneT_of_survives')
c1=push(rz,
 'For each odd x>0 choose a natural a with CatalanRTest.Survives (2^a*x).',
 'Apply reachesOneT_of_survives and then reachesOneT_two_pow_mul, line 183. Strip the initial powers of two of any positive start. The shortcut and ordinary maps have the same reach-one predicate.',
 'The starting power can depend on x. Requiring Survives x at every odd x is false, for example the first R-test step at 3 is a half-integer.',
 'shifted survival',cat,definition='An integer y survives when iterating (3y+2^ν₂(y))/4 reaches a power of two with each preceding quotient integral.')
c2=push(get('CatalanSurvival','stime_after_one'),
 'For each odd x>0 prove sup over j≥0 of 2j−s_j(x) is finite, where s_j is the sum of valuations ν₂(3u+1) for the first j odd-map steps from x.',
 'Use the supremum as a nonnegative integer buffer a. CatalanRTest.integral_iff and Rm_eq keep the test integral from 2^a*x. Until a power of two is hit each positive step is at most 5/6 of its input. Conversely after hitting 1 the deficit is constant by stime_after_one.',
 'There is no common bound on all starting points. Odd inputs 2^j−1 have j initial odd-map valuations equal to one.',
 'prefix deficit',cat,c1,True)
push(get('CatalanRTest','Rm_eq'),
 'For each odd x>0 find a,h≥0 with 6^h > 5^h·2^a·x and 2j ≤ a+s_j(x) for all 0≤j≤h.',
 'The buffer keeps h successive R-test steps integral, or the test has already reached a power of two. Otherwise h contractions by 5/6 would leave a positive integer strictly below one.',
 'The finite certificate depends on the start. A check on a finite range of x alone is insufficient.',
 'finite buffered prefix',cat,c1,True)
push(get('CatalanSignedTelescope','firstPassage_telescope'),
 'For every odd positive x choose an odd-map iterate w=S^k x and h with 6^h > 5^h w. Require the sum of the right sides of firstPassage_telescope at w and N=2,4,…,2h to be <1. Each cut length L may be chosen in [0,N].',
 'Each term is a zero-one indicator. CatalanRTest.exitAfter_iff_firstPassage shows that a first nonintegral step within h would contribute one. Thus the h-step contraction applies at w with buffer zero. Reachability transfers back along S by reachesOneT_Sacc.',
 'This is an exact finite sum of signed expressions at each chosen w. The quantified choice of k,h for every input is still open.',
 'first-passage telescope',cat,c1,True)
push(get('CatalanFreeKernel','K_succ_lt_iff'),
 'For each odd x>1 choose h≥96. Put M=max(2j−s_j(x) for 0≤j≤h). Prove K(h+1,M)<K(h,M) for this h.',
 'The free kernel criterion gives M(M+1)<6h, hence M<h/4. At the least failing start x every odd iterate is ≥x≥3. Its first h steps imply 2^(2h−s_h) ≥ (6/5)^h > 2^(h/4), a contradiction.',
 'This uses the actual prefix maximum from the orbit under test. The free kernel sign by itself gives no bound on that maximum.',
 'free kernel at the true maximum',cat,c2,True)
push(get('CatalanRTest','three_mul_add'),
 'For every odd x>1 find h>0 with 2^s_h(x) · x^h > (3x+1)^h. It suffices to treat all odd x above a verified base.',
 'If a least failure x existed, every successive odd value y would satisfy y≥x. Multiply the h ratios S(y)/y=(3+1/y)/2^ν₂(3y+1) to force S^h(x)<x. This violates minimality.',
 'The strict inequality must hold at some time for each applicable x. There is no need to bound all earlier prefix deficits in this version.',
 'endpoint valuation bound',cat,c2,True)
push(get('ReachesOneLowerDensity','reachesOneBool_both_pos_lower_density_of_not_collatz'),
 'For cofinally large X, with arbitrarily small ε>0, find an integer A≥0 such that fewer than εX positive odd x≤X fail the finite buffered test 2j≤A+s_j(x) for every 0≤j≤2^A X.',
 'A passing input reaches one by strict integer descent of the integral R test. If Collatz fails the cited theorem forces at least δX failures of all parities for every large X. For fixed L, at most X/2^L are multiples of 2^L. Each odd core accounts for at most L of the others. Choose 2^(−L)<δ/2 to contradict arbitrarily small ε.',
 'Choose X beyond any requested lower cutoff and ε at any requested tolerance. The same A must work across the selected finite row.',
 'odd finite-table fraction',cat,c1,True)
# Guard-free consequences of affine normalization.
aff=get('AffineCriterion','collatz_of_nat_affine_one_way')
count=get('AffineCriterion','collatz_of_affine_rare_orientation')
afam='Affine or polynomial criterion'
apos='Use the actual reaching predicate. Neither a price condition nor an issuer test is allowed on this tail.'
push(get('PowerHeightReduction','line_iff'),
 'For one fixed positive odd d and r≥0 set q=r+d*t. On a tail of t require R(638+729q) → R(5744+6561q), or its fixed reverse.',
 'Here R is ReachesOne. The slopes 729d and 6561d are odd and unequal. Apply AffineForm.norm_of_odd and AffineCriterion.collatz_of_nat_affine_one_way. This inference uses the actual line and does not use the guarded Required premise.',
 apos,'height line in one direction',afam,'L-4e76f3f1088')
push(get('DyadicTailQTransport','dyadic_tail_q_transport'),
 'Choose any one j≥85, set B=7570+9·2^j(2t+1) and prove one fixed direction between R(B) and R(9B−1) on a tail of t, even on a fixed subprogression of positive odd modulus.',
 'By dyadic.py the center pairs after 85 and 86 steps are (2,2) and (1,1), with respective odd counts 46 and 40 on both dates. Each two further steps add one odd on each side. Thus after j+1 shortcuts the two slopes are odd and have ratio 81 at every fixed j. Apply the affine criterion separately from the two-level recursion.',
 apos,'one arbitrary late level',afam,'L-4e76f3f1088')
even=push(aff,
 'For request 2828 choose any fixed positive modulus D with ν₂(D)≤13 and any residue r≥0. At u=r+D*t, require either fixed direction of R(15968380+14348907u) versus R(1293438203+1162261467u) on all sufficiently late t.',
 'The upper form equals 81 times the lower minus 577. After ν₂(D) further shortcut decisions the two odd-slope forms cannot coincide. See the intercept proof in late-review.md. Apply norm_of_odd and the one-way theorem.',
 apos,'all residues with up to thirteen dyadic bits',afam,'L-5aabc04f28d')
generic=push(aff,
 'For any one of the 18,796 nonidentical request pairs choose D=2^s d with arbitrary s≥0 and d>0 odd. Choose any residue modulo d, and modulo 2^s choose u so the already normalized form with smaller slope is divisible by 2^s. For equal slopes either arm may be used. Prove one fixed unguarded orientation of R on the resulting tail u=r+D*t.',
 'The chosen slope is odd before restriction, so the required residue exists uniquely modulo 2^s. This arm takes s halves. The other slope is multiplied by a power of three. With equal original slopes, either the other arm has an odd step, or the intercept difference survives division. The final affine forms have positive odd slopes and are distinct.',
 'This constructs eligible residues for every modulus. An arbitrary even-modulus class is not justified by this construction.',
 'one eligible class for every modulus',afam,'L-76f67f587b0')
push(count,
 'For any fixed progression from the two preceding extensions, normalize through its additional s=ν₂(D) shortcuts. For one direction bound the number of t∈[2^k,2^(k+1)) violating that implication by 2^k/(log(2^k))^B at all sufficiently large k, with the exponent B supplied for this ordered normalized pair.',
 'Each physical label equals its newly normalized label at the same t. The intercept proof and the all-moduli construction are separate ways to ensure unequal normalized forms. Use the common B supplied by collatz_of_affine_rare_orientation for this fixed pair.',
 'A fixed positive power saving in 2^k suffices. An arbitrary k-subsequence or a freely chosen small B does not follow from this source.',
 'one directed count at even modulus',afam,'L-4484e92a440',True,definition='Eligible progressions are specified by '+even+' and '+generic+'.')

# Follow explicit namespace openings for alias-level board, forest and tied clauses.
fp['Row314BoardGate20Remaining']='445d6f018adb7316ec1301e179ad4740ff08dd6c0836ea7f95b957ba7d0816d2'
for item in 'Row314BoardOriginalRemaining:54,90 Row314BoardMarkedEquivalence:56 Row314BoardGateRemaining:9 Row314BoardGate22Remaining:14 Row314BoardGuardScreen:27 Row314BoardM331ExactPriceClient:10 Row314BoardOriginalMark:46 Row314BoardPrefix21Exact:32 Row314BoardPrefixRepresentatives:71 Row314CatalogueScreenTruth:396 Row314JacobiBuyerOriginal:69,72 Row314PhysicalDegreeFamilies:211,224 Row314OriginalBuyerCut:15 Row314H1FiniteRepresentatives:257 HeightOnePairedThree:17 Row314BoardT12Family:56 Row314BoardT22Family:28 Row314BoardTernaryFamilies:55 Row314BoardTernaryIssuerFamilies:75 Row314OriginalBallotRemaining:30 HeightOneAffineOriginalComparison:58 HeightOneOrdinaryBuyerMeeting:113 HeightOneOriginalLocalReadout:30 HeightOnePermanentOriginalBuyers:28 Row314BoardGate20Remaining:8 Row314BatchOrbitForest:116 TriplingShallowTiedProfiles:281'.split():
    k,lines=item.split(':')
    for line in lines.split(','):
        z=next(z for z in decls(fp[k]) if z['line']==int(line))
        ctx,body=partition(z['header']);left,rhs=body.split('↔',1)
        assert stripped(left) in ('RemainingP','RemainingReachesOne','Row314CrossedFloorBatchCriterion.RemainingP')
        rhs=convert(rhs.strip())
        if (fullname(z).rpartition('.')[0],stripped(rhs)) in used:continue
        comp='Row314CrossedFloorBatchCriterion.open_steps_iff';par='L-6637edae60d'
        ob='Keep all the indicated guards and all side hypotheses. The finite index set may encode infinitely many arguments per index.'
        fam='Height one, board families and original buyers'
        if k=='Row314BatchOrbitForest':comp='Row314BatchSeedCriterion.collatz_iff';par='L-3f82ecc0729'
        if k=='TriplingShallowTiedProfiles':
            comp='TriplingClockThreeJointFourthReduction.collatz';par='L-6559695fdb0';fam='Tripling and joint clocks'
            ob='Both conjuncts are needed, including the cases outside the tied profiles.'
        if 'catalogue :' in ctx:ob='The catalogue clauses must also be supplied. This is a conditional reduction to the nineteen remaining indices.'
        if k=='Row314CatalogueScreenTruth':ob='Supply all six CorrectedScreen and all five NoTerminal clauses in the header. The earlier Screen and NoEndpoint hypotheses were refuted in this same source.'
        if k=='Row314BoardGate20Remaining':ob='An attachment gives the twenty-family mask. Its source has not been checked in a new Lean build.'
        dep='Take P=ReachesOne, with shortcut invariance when required. Take the reverse direction and apply '+comp+'.'
        if any(x in ctx for x in ('catalogue :','s15 :','clock :','Mask :','licensed :')):
            dep+=' Also supply every displayed side binder at this same predicate. '+convert(ctx[ctx.index(next(x for x in ['(catalogue :','(s15 :','(clock :','(Mask :','(licensed :'] if x in ctx)):])
        if '(clock :' in ctx:dep=dep.split('Also supply every displayed side binder')[0]+'Choose a clock ℕ → ℕ and retain this same clock throughout.'
        push(z,rhs,dep,ob,'imported remainder',fam,par)
push(get('Axis36Barrier','obstruction'),
 'For each proposed least positive failure m, find any positive failure y and n≥1 with 2y·shortcutSlope(n,y)+n·2^n < 2m·2^n. One may require y=m, or use any known failed endpoint of the same configuration.',
 'Set P=ReachesOne, A=2^(n+1), B=A·m−1. All positive z with A·z≤B succeed by minimality. Multiplying the strict integer gap by A gives 2A·y·shortcutSlope(n,y)+A·n·2^n ≤ 2B·2^n. This contradicts obstruction at y.',
 'The failure of y must be forced by this same m and this same invariant. A shortcut slope on an unconstrained path does not yield this contradiction.',
 'slope at a failed endpoint','Directed witnesses at a minimum','L-289a952f04f',True)
push(get('CycleBlindnessTransport','uniform_descent_iff_forall_limInfLe'),
 'Fix a single M≥1, verify all positive starts at most M and prove ∀ n>0, LimInfLe M n.',
 'Apply this equivalence to obtain strict descent above M. Use the verified interval to complete induction, or use the indicated parent.',
 'Allowing M to depend on n loses the uniform interval condition and can leave cycles unaddressed.',
 'bounded returns with a common base','Descent, exits and meetings','L-c5800e2e0d5',True,
 definition='DivergenceTailFiltration.lean line 43. LimInfLe M n means that after every time k there is a time m≥k at which the ordinary iterate is ≤M.')
fields=list(base[0])
assert all(list(z)==fields for z in out+corrections)
assert all(z['id'] not in parents for z in out)
out.sort(key=lambda x:(x['scope']!='full',x['scope'],x['kind'],x['family'],x['title'],x['line']))
write('late-criteria.csv',out,fields)
print('Output',len(out),collections.Counter((z['scope'],z['kind'],z['origin']) for z in out))
print('Source types',collections.Counter(z['source_type'] for z in out))
for r in out:
    if r['form'] not in ('universal residue agreement','constant invariant','link complement'):print(r['id'],r['form'])
