"""Build the named index. All conclusions and binders come from source text.
A row records a proof obligation, never a trusted reconstruction of the proof term.
"""
from pathlib import Path
import json,csv,re,hashlib,collections,sys,itertools
from anchors import *
here=Path(__file__).resolve().parent;w=here/'scratch'
fs=json.loads((w/'files.json').read_text('utf8'))
def idx(x):return hashlib.sha256(x.encode()).hexdigest()[:11]
def fullname(x):
    return x['name'].removeprefix('_root_.') if x['name'].startswith('_root_.') else '.'.join(z for z in [x['ns'],x['name']] if z)
def short(name):return name.removeprefix('CollatzConjecture.')
def sx(x):return short(fullname(x))
def qual(x):return x['ns'].removeprefix('CollatzConjecture.')
def clean(t):return re.sub(r'[\s]+',' ',t.strip())
def write(name,rows,keys=None):
    with (here/name).open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=keys or list(rows[0]),extrasaction='ignore');wr.writeheader()
        for row in rows:wr.writerow(row)
def order(x):
    f=fs[x['sha']]
    return ({'hosted':0,'project':1,'extra':2,'workspace draft':3,'attachment':4,'historical source':5,'dependency':6}.get(f['origin'],7),int(f['sorries']>0),int('/Routes/' in f['path']),len(f['path']),f['path'],x['line'])
data=[json.loads(line) for line in (w/'core.jsonl').open(encoding='utf8')]
# Numerical labels in names can be genuine ray definitions as well as generated data.
import sqlite3
with sqlite3.connect(w/'decls.sqlite') as reader:
    reader.row_factory=sqlite3.Row
    for sha,r in fs.items():
        if r['origin']=='hosted' and Path(r['path']).name in ('Row314Ray29Ordinary.lean','CollatzSequentialRay.lean'):
            for row in reader.execute("select * from d where sha=? and name in ('ray29','sparse39')",(sha,)):data.append(dict(row))
defs=sorted((d for d in data if d['kind'] in ('def','abbrev','structure','inductive')),key=order)
ths=sorted((d for d in data if d['kind'] in ('lemma','theorem','example','axiom')),key=order)
als=target_aliases(defs)
dy=collections.defaultdict(list);dx=collections.defaultdict(list);dt=collections.defaultdict(list)
for d in defs:
    dy[short(fullname(d))].append(d);dx[d['name']].append(d);dt[d['sha']].append(d)
def lookup(k,x):
    if not k:return
    # Imported unqualified names with collisions elsewhere.
    ns=qual(x)
    prefer=None
    if k=='After' and ns.startswith('PowerHeight'):prefer='PowerOneHeight.After'
    if k=='Source' and ns=='PowerHeightReduction':prefer='PowerOneHeight.Source'
    if k=='Near' and ns.startswith(('PowerOdd','PowerHeight')):prefer='PowerCycleLine.Near'
    if k=='Small' and ns.startswith('Power'):prefer='PowerBoundaryMeans.Small'
    if k=='Tiny' and ns in ('PowerMidpointWindow','PowerSixTree','PowerWindowFilter'):prefer='PowerWindowFilter.Tiny'
    if k in ('Period','Up','Down','A','Changes','Ray') and ns in ('PowerHart','PowerRayTernary'):prefer='PowerRayUniversal.'+k
    if k=='Root' and ns=='PowerUnitSix':prefer='Row314UnitSingle.Root'
    if k=='RemainingOff' and ns=='Row314OwnOneMeetAudit':prefer='Row314OwnOneMeetCylinders.RemainingOff'
    if k=='Binary' and ns=='TowerJumpLevelFour':prefer='TowerJumpLevelFourCore.Binary'
    if k=='Remaining' and ns=='PowerDepth12Cut':prefer='PowerDepth12Protocol.Remaining'
    if k=='Low224' and ns=='ThreeRow314HeightOneRank.Whole':prefer='ThreeRow314HeightOneRank.Low224'
    if k in ('A','Up') and ns in ('PowerHart','PowerRayTernary'):prefer='PowerRayDirected.'+k
    if k=='Down' and ns=='PowerHart':prefer='PowerRayOneWay.Down'
    if k in ('Up','Down') and ns in ('PowerHeightNineDirected','PowerNineTwo','PowerNinePrimitive'):prefer='PowerNineFlow.'+k
    if k=='Miss' and ns=='CatalanMiddle':prefer='PowerShortWitness.Missing'
    if k=='ray29' and ('Model' in x['header'] or 'event' in x['header']):prefer='CollatzSequentialRay.ray29'
    elif k in ('ray29','sparse39') and ns!='Row314StockForest':prefer='Row314Ray29Ordinary.'+k
    if k in ('Slot','First') and ns.startswith(('Power','CatalanMiddle')):prefer='PowerSixBand.'+k
    if prefer and dy.get(prefer):return dy[prefer][0]
    if '.' in k:
        direct=dy.get(short(k),[])
        if direct:return direct[0]
    else:
        same=[d for d in dt[x['sha']] if d['name']==k]
        if len(same)==1:return same[0]
        if len(same)>1:
            same=[d for d in same if d['line']<x['line']]
            if same:return same[-1]
        direct=dy.get(qual(x)+'.'+k,[])
        if direct:return direct[0]
        if k in ('StepOn','Residual4','Goals','StepOnS','Conj','ReachesOne','MeetsSmaller','PositiveUnitPredecessorMass'):
            pred={'StepOn':'OneFamilyResidual.StepOn','Residual4':'TriplingFullHorizonResidual.Residual4','Goals':'Row314RayFirstFailureCriteria.Goals','StepOnS':'OneFamilyChainEndToEnd.StepOnS','Conj':'OneFamilyEquivalentForms.Conj'}.get(k,k)
            if pred in dy:return dy[pred][0]
        unique=dx.get(k,[])
        if unique and len({sx(i) for i in unique})==1:return unique[0]
def goald(x):
    a=list(als.get(x['ns'],()))
    if x['ns'] in ('CollatzAudit','CollatzInverse'):a.extend([('Collatz','full')])
    if qual(x) in ('OriginalIntrinsicSignedInduction','OriginalMixedReducedInduction','OriginalRemainingPairDescent','OriginalRepeatableOriginalPairs','OriginalThreeSuccessiveReductions'):a.append(('Total','full'))
    if x['ns']=='Collatz':a.extend([('CollatzConjecture','full')])
    return a
def splitconj(s):
    s=naked(s)
    for i in positions(s,'∧↔→'):
        if s[i]!='∧':break
        if s.startswith(('∀','∃','¬∀','¬∃')):break
        yield s[:i].strip()
        yield from splitconj(s[i+1:]);return
    yield s
def package(ctx,s,a):
    if s.startswith('∃') and (i:=next(positions(s,','),None)):
        witness=s[:i]
        for term in splitconj(s[i+1:]):
            r=simplify(term,ctx,a)
            if r and not r[2].startswith('[see'):
                yield (r[0],'selected witness',r[2],flat(r[3]+' Use the witness returned by the theorem ('+witness+'). Keep the other stated properties.'),ctx)
def generalize(x,body,ctx):
    if not re.search(r'\bP\s*:\s*(?:ℕ|Nat)\s*→\s*Prop',x['vars']+' '+ctx):return
    if not re.search(r'(?:Inv(?:ariant)? P|P\s*\(?\s*(?:shortcutStep|T)\b|P 1\b)',x['vars']+' '+ctx):return
    b=re.sub(r'\bP\b','ReachesOne',body);a=re.sub(r'[{(]P\s*:\s*(?:ℕ|Nat)\s*→\s*Prop[})]','',ctx);a=re.sub(r'\bP\b','ReachesOne',a).strip()
    o=simplify(b,a,())
    if o and o[0]=='full' and o[1] not in ('pointwise lift',) and not o[2].startswith('[see'):
        return (o[0],'specialize P',o[2],flat(o[3]+' Set P = ReachesOne and supply every retained section assumption.'),a)
def direct(x):
    ctx,b=partition(x['header']);s=naked(b);a=goald(x)
    n=sx(x)
    # A directed implication toward the named global target.
    out=simplify(b,ctx,a)
    if out and out[1]!='selected witness':
        if out[1]=='pointwise lift':
            if re.search(r'(?:reachesOne_le_|reachesOne_of_pos_le|^Row314FirstCut\.|^Row314RelayBasin\.|^AdjacentCostRise\.(?:payW|leftR)|HeavyAlternative.*\.reaches_one|Row314CoupledMinima\.interval|Row314Invariant.*wallet.*|Row314JointPhysicalCharges\.interval)',n):return
        if n in ('open_steps_of_collatz','collatz_conjecture','noNontrivialCycle','noDivergentOrbit'):return
        if not out[2].startswith('[see'):
            yield out
        return
    if s.startswith('∃'):
        yield from package(ctx,s,a)
        return
    terms=list(splitconj(s))
    if len(terms)>1:
        for z in terms:
            y=simplify(z,ctx,a)
            if y and not y[2].startswith('[see'):yield y
    # At the maximum cycle minimum M, an extra base check gives both halves.
    if s.startswith('NoDivergentOrbit ∧') and 'collatzStep' in s and '≤ M' in s:
        yield ('full','finite base',ctx+' together with ∀ n : ℕ, 0 < n → n ≤ M → ReachesOne n','Use the theorem for boundedness and the cycle-minimum cutoff. Verify the base at this very M.','')
    if n=='PowerRayUniversal.all_levels_iff':
        yield ('full','composition','Every ∧ ∃ s, Period ReachesOne s','Apply the forward half of all_levels_iff at that period.',ctx)
    if n=='PowerRayUniversal.obstruction_iff':
        yield ('full','composition','Every ∧ ¬ Changes ReachesOne','Apply the forward half and argue by contradiction.',ctx)
    if n=='PredWeightRay.uniformDecay_iff':
        yield ('escape','conjunct','UniformDecay','Take the first projection.',ctx)
    if n=='LiteralRetainedCallback.literal_implication_iff':
        yield ('full','composition','LiteralOnRetained ∧ (LiteralOnRetained → LiteralOnDeleted)','Apply the reverse implication then instantiate the retained condition.',ctx)
    if re.search(r'\bP\b',b):
        q=generalize(x,b,ctx)
        if q:yield q


def headdef(x,s):
    a=naked(s)
    token=re.match(r"[A-Za-z][\w.']*",a)
    return lookup(token[0],x) if token else None
def firstdefs(x,s,limit=3):
    done=[]; keys=[]
    bound={b for binder in binders(partition(x['header'])[0]) for b in partition(binder[1:-1])[0].split()}
    for k in re.findall(r"(?<![.\w])(?:[A-Za-z]\w*\.)*[A-Za-z][\w']*",s):
        if k in keys or k in bound or k in ('ReachesOne','prop','ℕ','Prop','Nat','Good','True','False','NoDivergentOrbit','NoNontrivialCycle','Below','Q','L','P','H','Inv','V','C','W','S','Step','U','B','x','j','c','n','i','t','b','k','s','y','p','m') or (len(k)<3 and k not in ('Up','At','T')):continue
        d=lookup(k,x)
        if not d:continue
        if '.' not in k and k[0].islower() and d['sha']!=x['sha'] and k not in ('ray29','sparse39','reciprocal','markAverage','positiveStartsFraction','badStartFraction','shortcutOddCount','reachesOneBool','shortcutStep','phaseMarkAverage','classCount','basinShellVariance') and qual(d)!=qual(x):continue
        if '.' not in k and k not in ('Up','Down','Ray') and sx(d).rsplit('.',1)[0]!=qual(x) and d['sha']!=x['sha'] and len(k)<5:continue
        if not d['body'] and d['kind'] not in ('inductive','structure'):continue
        done.append(d);keys.append(k)
        if len(done)>=limit:break
    return done
def deftext(d):
    t=sx(d)+' '+d['header']+(' := '+d['body'] if d['body'] else '')
    return flat(t) if len(t)<960 else flat(t[:925])+' […]'
def logical_id(x,m):
    return 'L-'+idx('|'.join((fullname(x),stripped(x['header']),m[0],m[1],stripped(m[2]),stripped(m[3]))))
def step_atom(x,s):
    s=naked(s)
    if sx(x).startswith(('PointwiseTransferSkeleton.','RankCriterion.','SublinearPhiGainDichotomy.')):return ''
    if re.fullmatch(r'(?:OneFamilyResidual\.)?StepOn\s+(?:TriplingFullHorizonResidual\.)?Residual4',s):
        return 'OneFamilyResidual.StepOn TriplingFullHorizonResidual.Residual4'
    if re.fullmatch(r'(?:OneFamilyChainEndToEnd\.)?StepOnS',s):return 'OneFamilyChainEndToEnd.StepOnS'
    if re.fullmatch(r'(?:Row314RayFirstFailureCriteria\.)?Goals',s):return 'Row314RayFirstFailureCriteria.Goals'
    if re.fullmatch(r'Row314CrossedFloorBatchCriterion\.Remaining\s+ReachesOne\s*∧\s*(?:OneFamilyResidual\.)?StepOn\s+(?:TriplingFullHorizonResidual\.)?Residual4',s):return 'Row314RayFirstFailureCriteria.Goals'
    if re.fullmatch(r"[\w.']+(?:\s+ReachesOne)?",s):
        d=headdef(x,s)
        if d and d['kind'] in ('def','abbrev') and len(d['name'])>2:
            h=s.split()
            if '.' not in h[0] and not(d['sha']==x['sha'] or qual(x)==qual(d) or d['ns']=='CollatzConjecture'):return ''
            return sx(d)+(' ReachesOne' if len(h)>1 else '')
    return ''
def compose(x,known):
    # A helper abstracted over an arbitrary proposition called StepOnS
    # does not identify a source for the concrete sparse criterion.
    if re.search(r'[{(]\s*(?:StepOnS|StepOn|Goals)\s*:\s*Prop',x['header']):return
    ctx,b=partition(x['header']);s=naked(b)
    for t in splitconj(s):
        t=naked(t)
        parts=[(t,ctx,'implication')]
        marks=list(positions(t,'↔'))
        if marks:
            i=marks[0];left=t[:i].strip();right=t[i+1:].strip()
            if len(marks)==1 or right.startswith(('∀','∃')):parts=[(left,right,'equivalence'),(right,left,'equivalence')]
        for a,z,mode in parts:
            if not z:continue
            atom=step_atom(x,a)
            parent=known.get(atom)
            if not parent: continue
            px,pm=parent
            if sx(px)==sx(x) or literal_target(z,goald(x)):continue
            if any(literal_target(partition(v[1:-1])[1],goald(x)) for v in binders(ctx)): continue
            yield (pm[0],'via '+mode,z,flat((ctx if mode=='equivalence' else '')+' Apply '+sx(px)+' to '+atom+'.'),ctx),logical_id(px,pm)
    # Specializing an all-residual statement at R4.
    if re.search(r'[(\{]R\s*:\s*(?:ℕ|Nat)\s*→\s*Prop[)}]',ctx) and 'StepOn' in s and '↔' in s:
        for t in splitconj(s):
            t=naked(t);marks=list(positions(t,'↔'))
            if not marks:continue
            i=marks[0];l,r=t[:i].strip(),t[i+1:].strip()
            for a,z in ((l,r),(r,l)):
                if not re.fullmatch(r'(?:OneFamilyResidual\.)?StepOn R',a) or sx(x).startswith(('PointwiseTransferSkeleton.','RankCriterion.')):continue
                p=known.get('OneFamilyResidual.StepOn TriplingFullHorizonResidual.Residual4')
                if p: yield ('full','restrict R4',z,flat(ctx+' Set R = TriplingFullHorizonResidual.Residual4 throughout and use '+sx(p[0])+'.'),ctx),logical_id(*p)
def family(n,m,desc):
    key=sx(n)+' '+m[2]+' '+desc
    if re.search(r'TwoBranch|BjDefinitions|Inselmann|LauGeneralized|LauMin',key):return 'Persistent minimum and branch counts'
    if re.search(r'TiltedWindow|phaseMark|harmonic|Harmonic|Variance|Density|Fraction|[Ff]lux|MixedClassCriterion|Tendsto|[Ss]ummable|[Aa]rbitrarilyDense|[Pp]ower[Ss]aving|RareOrient|dyadicMass|SparseCount|/ Real.log|Real.log|[Pp]robability|\\lim|liminf|Asymptotic|small[_A-Z]|[Tt]ail[Ff]lux|Frequent|[Dd]isagreeCount|φ ',key):return 'Distribution, summability or flux'
    if re.search(r'AffineCriterion|AffineForm|affine_one|LinearPair|polynomial',key):return 'Affine or polynomial criterion'
    if re.search(r'Monks|[Pp]rogression[Ss]ufficient|SufficientSet|Sufficient|AllProgressions',key):return 'Sufficient sets and progressions'
    if re.search(r'Catalan|PowerShort|PowerReverse|PowerTrit|PowerInterior|PowerSquare|PowerTriplingMinimum|PowerTriplingReturn|PowerShortWitness|PowerShortBoundary',sx(n)):return 'Directed witnesses at a minimum'
    if re.search(r'OneFamily|Sparse|Residual4|StepOnS|Wallet|RowZero|TowerPaid',sx(n)):return 'Sparse, residual or wallet'
    if re.search(r'Row314|(?:Three|Upper|Guarded|Unified|Bottom)(?:Row|Joint|Rank)|Ray(?:29|40)|B1[579]L|Reader',sx(n)):return 'Height one and rank cuts'
    if re.search(r'Power|SignedPower|SixBand|HeightOne',sx(n)):return 'Power and height reductions'
    if re.search(r'Tripling|ThreeRow|ThreeHeight|Deep.*Rank|ThreeRemainder|Shallow|Tower.*Rank|Q ReachesOne',sx(n)):return 'Tripling and profiles'
    if re.search(r'Tower|Jump|Gap|Crest|Adjacent|Binary|Ternary|MulPow|Pair|E[23] ',sx(n)):return 'Links, towers and adjacency'
    if re.search(r'Cycle|Periodic|Primitive|Integral|Arithmetic|Denominator|Nontrivial',sx(n)):return 'Cycle obstructions'
    if re.search(r'Descent|Merge|Mergers|Meet|smaller|Ordered|Smaller|Exit|Floor',key):return 'Descent, exits and meetings'
    if m[0]=='escape':return 'Orbit boundedness'
    if m[0]=='cycle':return 'Cycle obstructions'
    return 'Other global criteria'
def typ(n,m,desc,route):
    z=m[2]+' '+desc
    if sx(n) in ('PowerReverseFirst.bounded','PowerUnitSix.forced','PowerSixClasses.outside','PowerSixClasses.simultaneous'):return 'bound'
    if m[1]=='first failure' and sx(n) in ('PowerHeadRank.home','PowerNaturalRank.home'):return 'structural'
    if sx(n) in ('Row314TerminalPalette.goals_iff_point','Row314BoardPrefixCoefficientsClient.reachesOne','OneFamilySparseFiveShellsResidual.residual_coefficients','FixedBinaryGapSigned.collatz_iff_binary_gap','PowerLineChain.line_iff'):return 'structural'
    if m[1]=='first failure' and (re.search(r'(?:≤|<)[^∧]*(?:m\b|k\*)',z) or sx(n) in ('PowerShortWitness.witness','PowerSixShort.signed','CatalanNeighborWitness.ordinary')):return 'bound'
    if re.search(r'Row314(?:CompletionExponentCriterion\.by_|Terminal(?:Palette\.goals_of_cap|Transcript\.goals_of_gap_cap|DegreeCriterion)|RayFirstFailureCriteria\.finite_test|Ray29(?:MultiplierScreen|FiniteCut|Duration43)|AngularRayFiniteness\.(?:bounded|of_bounded)|CoupledMinima\.sparse_only_of_cap|WeightedRepresentatives\.large_reaches)|Power(?:BoundaryBasin|MidpointMass|MidpointWindow|SixTree\.scaled)|CollatzCompletionFactorial|WalletSyndeticCriterion|AdjacentCostRise\.finite_levels|OriginalPositiveGrowthCriterion|FiniteDescentCertificates|^TriplingExactWitnessCap|SublinearPhiCatalogue|PairWalkDW\.stepOnS|PowerSquareFirst\.joint_iff|PowerShortBoundary\.joint_iff|PowerInterior\.joint_iff',sx(n)):return 'bound'
    if re.search(r'((?:\b[niuv]\b|coefficient|ones E)\s*[≤<]\s*2\s*\^|Model (?:CollatzSequentialRay\.)?ray29 E.*(?:≤|<)|\.factorial|\.card\s*≤|\.testBit|2\s*\^\s*\(h\+|∃ M : ℕ, ∀ t,.* ≤ M)',m[2]):return 'bound'
    if route in ('Persistent minimum and branch counts','Distribution, summability or flux'):return 'bound'
    if re.search(r'\b(?:Tendsto|Summable|Frequent|Eventually|IsBigO|IsLittleO|Filter|Unbounded|Asymptotics|atTop|Finset.card|Measure|Real\.log|limsup|liminf)\b|[ℝ∑∫]|\.card[ <=>≤≥]|(?:<|≤|>|≥)\s*(?:C\s*\*|Real\.|ε|δ)|\.Finite\b|\.Infinite\b|[A-Za-z]Count\b|:[^()]*[<>≤≥].*\^.?(?:shortcut|odd|count)',z):return 'bound'
    if m[1]=='finite base' or re.search(r'WeightedClock|[Cc]oefficient|[Tt]hreshold|[Ff]inite[Tt]est|[Cc]ount[Ss]aving|[Tt]erminal[Pp]alette|SmallExitWeight|[Oo]ccupation|[Uu]niform[Dd]ecay',sx(n)):return 'bound'
    return 'structural'
def notes(x,m,route,kind):
    if m[1] in ('one request','any request','one subprogression','one level'):return 'Fix a direction. It must hold for all parameters on the stated tail without the original rank or support conditions.'
    if m[1]=='two levels':return 'The transport identity does not establish either of the two parity bases.'
    if m[1]=='selected witness':return 'Use the actual witness produced here. Sparsity or a freely chosen cutoff alone is insufficient.'
    if m[1]=='finite base':return 'The same verified base must cover every possible cycle minimum.'
    if m[1]=='pointwise lift':return 'Supply every premise for each positive input. A bounded prefix alone leaves a gap.'
    if 'branch counts' in route:return 'Lau and Inselmann enter as hypotheses when named. The missing little-o estimate needs unbounded scales and independent first entries.'
    if 'flux' in route:return 'A finite computation at one scale gives no uniform or cofinal estimate. Keep the stated normalisation and quantifier order.'
    if 'minimum' in route:return 'The witness is forced by failure. A new argument must prevent it at the same label and price.'
    if 'Sparse' in route:return 'Verify the actual issuer, original price and every required cofactor. Source omission may leave the same buyer live.'
    if 'rank' in route or 'height' in route or 'profiles' in route:return 'Retain all guards and the actual rank. Paying only some cases or using another rank leaves a gap.'
    if 'Cycle' in route:return 'Finite period or size checks cannot exclude every remaining cycle.'
    if 'progressions' in route:return 'The required progression is infinite. Its density alone cannot certify each orbit.'
    if 'Links' in route:return 'Enforce the specified direction on every applicable input, including exceptional lifts.'
    if 'Descent' in route:return 'A strict descent or meeting has to cover the full stated domain.'
    if kind=='bound':return 'Reach the displayed threshold with every quantifier and side condition intact.'
    return 'The implication alone supplies no proof of its remaining premise.'


def labeled(x,m):
    n=sx(x);c,a,s,b,_=m
    if a=='pointwise lift' and (re.search(r'\((?:hN|hB) : [nr]\s*[≤<]\s*\d+(?:\s*\^\s*\d+)?\)$',s) or n=='OriginalSparseFirstFailure.failure_orientation_below_twice'):return False
    if not s or s in ('False','True') or s.startswith('[see'):return False
    if a.startswith('via') and (n.startswith(('Internal.','PointwiseTransferSkeleton.','RankCriterion.')) or re.fullmatch('[(]?ReachesOne [a-z][)]?',s)):return False
    return True
def directory_of_consequences():
    seeds=[];known={}
    for x in ths:
        for m in direct(x):
            if not labeled(x,m):continue
            seeds.append((x,m,''))
            f=fs[x['sha']]
            if m[1]!='equivalence' or m[3] or f['origin'] not in ('hosted','project') or f['sorries'] or 'include ' in x['vars']:continue
            atom=step_atom(x,m[2])
            if atom and (atom not in known or sx(x) in ('TriplingFullHorizonResidual.r4_iff_collatz','Row314RayFirstFailureCriteria.goals_iff','OneFamilyPaperSourceRule.collatz_iff_stepOnS')):known[atom]=(x,m)
    print('Direct and first-stage rows',len(seeds),'bridges',len(known),flush=True)
    write('bridges.csv',[dict(predicate=k,scope=m[0],theorem=sx(x),id=logical_id(x,m),source=fs[x['sha']]['source'],line=x['line']) for k,(x,m) in sorted(known.items())])
    return seeds,known
def label(x):return x['sha'],x['name'],x['line']
def secondary(known):
    cache=w/'secondary.jsonl';marker=w/'secondary.key'
    key=idx(str((w/'core.jsonl').stat().st_mtime)+str(sorted(known)))
    if cache.exists() and marker.exists() and marker.read_text('utf8')==key:
        with cache.open(encoding='utf8') as f:
            for line in f:yield json.loads(line)
        return
    import sqlite3
    db=sqlite3.connect(w/'decls.sqlite');db.row_factory=sqlite3.Row
    atoms={s.split()[0].rsplit('.',1)[-1] for s in known}
    atoms.update({'Goals','StepOnS','StepOn','IntegralCycleWordExclusion','CofinalSmallVariance','PrimitiveExclusion'})
    broad=re.compile(r"\b(?:"+'|'.join(sorted(re.escape(k) for k in atoms))+r")\b")
    main={label(x) for x in ths}
    with cache.open('w',encoding='utf8') as f:
        for row in db.execute("select sha,name,line,kind,ns,header,vars from d where kind in ('lemma','theorem','example')"):
            if row['sha'] not in fs or not broad.search(row['header']) or label(row) in main:continue
            x=dict(row);x.update(body='',doc='',vis='')
            f.write(json.dumps(x,ensure_ascii=False)+'\n')
            yield x
    marker.write_text(key,'utf8')
def route_branches():
    import sqlite3
    db=sqlite3.connect(w/'decls.sqlite');db.row_factory=sqlite3.Row
    openrows=[];special=[]
    for sha,f in sorted(fs.items(),key=lambda k:k[1]['path']):
        if not f['sorries'] or not '/Routes/' in f['path']:continue
        family=Path(f['path']).stem
        for row in db.execute("select * from d where sha=? and kind in ('theorem','lemma') order by line",(sha,)):
            x=dict(row);g=x['name']
            role={'TriplingDescent':'joint package for full','LastExit':'escape','CycleArithmetic':'cycle','MixedDescent':'full','DyadicShellTransport':'full'}.get(family,'support only here')
            if re.search(r'\b(?:sorry|admit|sorryAx)\b',x['body']):
                openrows.append(dict(role=role,title=fullname(x),statement=x['header'],source=f['source'],line=x['line'],path=f['path'],origin=f['origin'],normalized_sha=sha))
            if family=='TriplingDescent' and g=='remaining_step':
                body=next((z for z in dt[sha] if z['name']=='BranchStep'),None)
                s='BranchStep i j for i,j ∈ {0,1,2} together with the same guards as this file.'
                if body:s+=' '+deftext(body)
                m=('full','route subgoals',s,'Replace all nine placeholders. Then apply remaining_step and collatz from this version.','')
                special.append((x,m,''))
            if role in ('full','cycle','escape') and re.search(r'\b(?:sorry|admit|sorryAx)\b',x['body']):
                s=x['header'].removeprefix(': ')
                if family=='MixedDescent':s='∀ n : ℕ, 1 < n → MixedShortcutCandidate n → MeetsSmaller n'
                if family=='CycleArithmetic':s='For all w and hypotheses in this declaration, prove cycleRoot w = 1.'
                m=(role,'route subgoals',s,'Replace this open declaration. Use the downstream implication in the same file.','')
                special.append((x,m,''))
    write('open_routes.csv',openrows)
    return special

def further(seeds,known):
    """Concrete, oriented implications via a forced first failure or an exact bridge."""
    import sqlite3
    named={sx(x):(x,m) for x,m,p in seeds if fs[x['sha']]['origin']=='hosted'}
    db=sqlite3.connect(w/'decls.sqlite');db.row_factory=sqlite3.Row
    selected=set('CatalanMiddle.witness CatalanNeighborWitness.ordinary PowerAdjacentRules.witness PowerAdjacentRules.least PowerHeadRank.home PowerNaturalRank.home PowerReverseFirst.witness PowerShortWitness.witness PowerSixAddress.first PowerSixInner.least PowerSixShort.signed PowerSixSingle.least PowerSixTariff.charge PowerSixTriple.forward PowerSquareFirst.witness PowerTriplingWindow.odd_minimum PowerTritFirst.witness'.split())
    base=named['PowerSixBand.force']
    for sha,f in fs.items():
        if f['origin']!='hosted' or not re.search('/(?:Power|Catalan|TiltedWindow)',f['path']):continue
        for row in db.execute("select * from d where sha=? and kind in ('theorem','lemma') and (header like '%First P m%' or name='tendsto_F')",(sha,)):
            x=dict(row);n=sx(x)
            if n in selected:
                ctx,s=partition(x['header'])
                s=re.sub(r'\bP\b','ReachesOne',s)
                extra='For one fixed slot r, ' if n=='PowerAdjacentRules.witness' else ''
                stmt=extra+'∀ m, PowerSixBand.First ReachesOne m → ¬ ('+s+')'
                dep='PowerSixBand.force supplies First at a failure. Apply this theorem with the invariant ReachesOne and negate its forced configuration.'
                m=('full','first failure',stmt,dep,ctx)
                yield x,m,logical_id(*base)
            if n=='PowerSquareFirst.witness':
                stmt=('For each First ReachesOne m, exclude a simultaneous pair of odd indices x,z with '
                     'm ≤ 27*x, x ≤ 203*m, m ≤ 9*z, z ≤ 769*m, PowerTritFirst.Gap ReachesOne x, '
                     'PowerReverseFirst.Gap ReachesOne z, both corresponding Prior conditions and 9*min x z ≤ 40*m.')
                yield x,('full','first failure',stmt,'Apply PowerTritFirst.witness and PowerReverseFirst.witness at the same first m. Combine their Prior hypotheses using PowerSquareFirst.both and bound.',''),logical_id(*base)
            if n=='TiltedWindowCriterion.tendsto_F':
                yield x,('full','subsequence','∀ ε : ℝ, 0 < ε → ∀ T : ℕ, ∃ t ≥ T, F t < ε','The displayed series is nonnegative and has a limit by tendsto_F. Its liminf being zero forces that limit to vanish. Apply open_steps_iff.',''),logical_id(*named['TiltedWindowCriterion.open_steps_iff'])
    p=known['OneFamilyResidual.StepOn TriplingFullHorizonResidual.Residual4']

    look={'PowerReverseFirst.lean':'bounded','DyadicTailQTransport.lean':'dyadic_tail_q_transport','Row314NineCallerDescent.lean':'all_of_multiples'}
    for sha,f in fs.items():
        leaf=Path(f['path']).name
        if f['origin']!='hosted' or leaf not in look:continue
        for row in db.execute("select * from d where sha=? and name=?",(sha,look[leaf])):
            x=dict(row);n=sx(x)
            if n=='PowerReverseFirst.bounded':
                s=('For every PowerSixBand.First ReachesOne m, require ReachesOne (27*z) → ReachesOne (9*z) '
                   'for odd z with m ≤ 9*z, z ≤ 769*m and 1 ≤ ν₂(27*z+1) ≤ 14.')
                yield x,('full','first failure',s,'Apply PowerReverseFirst.witness, extract the odd part of 27*z+1 and use bounded with this same first m. The lower valuation bound follows from odd z.',''),logical_id(*base)
            if n=='Row314NineCallerDescent.all_of_multiples':
                s='∀ r : ℕ, 0 < r → ReachesOne (9*r) → ReachesOne (72*r+7)'
                yield x,('full','specialize P',s,'Use the invariant ReachesOne and ReachesOne 1. Write every positive multiple of nine as 9*r.',''),''
            if n=='DyadicTailQTransport.dyadic_tail_q_transport':
                s=('For j ∈ {85,86} and every positive odd s, prove Q ReachesOne (7570 + 9*2^j*s).')
                dep=('The fixed centres 7570 and 68129 reach 1 at shortcut times 86 and 56. For j+2 apply this theorem at j with cofactor 3*s on the lower level. Split n>0 into an odd part and a power of two. Use PowerHart.ray_iff at k=80.')
                yield x,('full','two levels',s,dep,''),logical_id(*named['PowerHart.ray_iff'])
                for j,A,C,d in ((85,49,45,7),(86,48,44,1)):
                    s=('Fix B(t) = 7570 + 9*2^'+str(j)+'*(2*t+1). Prove ReachesOne (B t) → ReachesOne (9*B t-1) for all sufficiently large t, or the fixed reverse implication on a tail.')
                    dep=('This uses the centre identities independently of the two-level recursion. At shortcut time '+str(j+1)+' the inputs are a*t+(a+'+str(d)+')/2 and c*t+(c+'+str(d)+')/2, with a=3^'+str(A)+' and c=3^'+str(C)+'. Their slopes are odd and unequal. Apply AffineForm.norm_of_odd and AffineCriterion.collatz_of_nat_affine_one_way. See dyadic.py and README for the argument.')
                    yield x,('full','one level',s,dep,''),logical_id(*named['AffineCriterion.collatz_of_nat_affine_one_way'])
    for x in ths:
        n=sx(x)
        if n in ('OriginalRemainingPairAlternative.Complete.step','Residual4MergeForm.stepOn_of_meet'):
            ctx,_=partition(x['header'])
            s=ctx[ctx.index('('):].replace(' R ',' TriplingFullHorizonResidual.Residual4 ').replace(' R)',' TriplingFullHorizonResidual.Residual4)')
            yield x,('full','restrict R4',s,'Specialize R at Residual4. Apply TriplingFullHorizonResidual.r4_iff_collatz.',''),logical_id(*p)
        if n=='OneFamilyWholeBuyerUnion.residual_paths' and fs[x['sha']]['origin']=='hosted':
            s=('StepOn (fun c => Residual4 c ∧ ¬ Settled c ∧ ¬ OneFamilySourcePathReduction.HasPath c '
               '∧ (∀ u, OneFamilySource2828.Selected u → c ≠ OneFamilySource2828.buyer u) '
               '∧ (∀ v, c ≠ 785098 + 42467328*v) ∧ ¬ ∃ k, c = 1141976458 + 1207959552*k)')
            dep=('Apply residual_paths. Then specialize OneFamilySource2828.residual, OneFamilySparseSiblingWindow.residual and OneFamilySparse15063.prune successively on the remaining predicate. Reassociate conjunctions. Preserve the same V, Below and all invariant labels throughout.')
            yield x,('full','joint pruning',s,dep,''),logical_id(*p)


    affine=logical_id(*named['AffineCriterion.collatz_of_nat_affine_one_way'])
    for x in ths:
        if fs[x['sha']]['origin']!='hosted':continue
        if sx(x)=='AffineCriterion.collatz_of_nat_affine_one_way':
            s=('Fix any r < 59049. For B(u)=378082666+339738624*u, u=r+59049*t, prove ReachesOne (B u) → ReachesOne (9*B u-1) for all t beyond one fixed cutoff, or prove the fixed reverse direction on a tail.')
            d=('Request 2828. The first 22 shortcuts leave slopes 14348907 and 1162261467 with intercepts 15968380 and 1293438203. After substitution the slopes remain odd and unequal. Apply AffineForm.norm_of_odd and this theorem unconditionally. No S, Residual4, live-issuer or Below guard is permitted in this inference.')
            yield x,('full','one request',s,d,''),affine
            s=('For any one of 18796 rows of TriplingMersenneSupport.paperRequests with nonidentical normalized affine forms, choose one positive odd modulus and one residue for its parameter. Prove one fixed orientation of ReachesOne (B u) versus ReachesOne (9*B u-1) on that entire subprogression beyond a fixed cutoff.')
            d=('The parameter restriction preserves unequal normalized forms. This uses AffineForm.norm_of_odd and an ordinary unguarded implication. The count comes from request_check.py. The remaining 26 rows normalize identically and cannot use this test.')
            yield x,('full','any request',s,d,''),affine
            s=('For all sufficiently large t, prove ReachesOne (27*t+18) → ReachesOne (8*(27*t+18)+7), or the fixed reverse implication on a tail.')
            d=('A subprogression of the nine-multiple caller law. The right side takes three odd shortcuts to 729*t+512. The left slope 27 and right slope 729 are odd and unequal. Apply AffineForm.norm_of_odd and this theorem.')
            yield x,('full','one subprogression',s,d,''),affine

        if sx(x)=='PowerUnitSix.open_steps_iff':
            s=('At every first failed positive unit n for ReachesOne, exclude a selected pair with ReachesOne u, ¬ReachesOne (6*u+1), ¬ReachesOne v, ReachesOne (6*v+1) and a meeting of 6*u+1 with v within 64 shortcuts on each side.')
            d=('In the proof of PowerUnitSix.forced retain the First witness from PowerUnitPair.first, together with Root and Selected. The bare statement of Root alone does not assert minimality.')
            yield x,('full','least unit',s,d,''),logical_id(*named['PowerUnitSix.forced'])
        if sx(x)=='WalletSyndeticCriterion.open_steps':
            s='∃ L : ℕ, ∀ x : ℕ, 0 < x → ∃ i ≤ L, ReachesOne (x+i)'
            d='In BoundedGaps take modulus 1, residue 0, threshold 1, and this L.'
            yield x,('full','special case',s,d,''),logical_id(*named['WalletSyndeticCriterion.open_steps'])
        if sx(x)=='PowerShortWitness.open_steps_iff':
            s=('Whenever odd v has ReachesOne v, ReachesOne (3*v), ¬ReachesOne (6*v+1), find odd u with both successes, a common iterate of 6*u+1 and 6*v+1, and τ(u)+τ(3*u)<τ(v)+τ(3*v). Here τ is the first shortcut time of 1.')
            d=('The meeting transfers failure. Choose a violation minimizing the sum of the two actual finite hitting times. The strict decrease contradicts its minimality. This is the paper proposal in collatz/catalan-middle-clocks.md, line 9.')
            yield x,('full','hitting times',s,d,''),logical_id(*named['PowerShortWitness.open_steps_iff'])


def linked_keys(x,m):
    s=m[2];ctx=m[3]
    if m[1]=='pointwise lift':
        s=re.sub(r'^∀ (\w+) : ℕ, 0 < \1 → supply ',r'For each positive \1, supply the remaining arguments at that input. ',s)
    if 'include ' in x['vars']:
        if m[1]=='specialize P' and 'Ternary' in x['vars']:
            ctx+=' Include invariance and Ternary ReachesOne.'
        elif 'Row314UnitCore.Book.' in sx(x):ctx+=' Supply a : Book rs K.'
        elif 'Certified]' in x['vars']:ctx+=' Supply the Certified instance(s) shown in section_context.'
        elif m[1]=='specialize P':ctx+=' Include the applicable assumptions in section_context with P = ReachesOne.'
        else:ctx+=' Check section_context for active include and omit directives.'
    if m[0]=='cycle':ctx+=' Also prove NoDivergentOrbit for full Collatz.'
    if m[0]=='escape':ctx+=' Also prove NoNontrivialCycle for full Collatz.'
    if m[1]=='selected witness' and m[4] and m[4] not in ctx:ctx=m[4]+' '+ctx
    return s,clean(ctx)
def status(x,m):
    f=fs[x['sha']]
    if m[1]=='route subgoals':return 'Open route declaration(s)'
    if f['sorries'] or f['axioms']:
        return f['origin']+' with possible open markers or axioms in file. Check dependencies.'
    if f['origin']=='hosted' and '/Ledger/' in f['path']:return 'Hosted ledger source. Manifest lists zero sorries.'
    if f['origin']=='hosted':return 'Hosted outside ledger. Manifest lists zero sorries.'
    if f['origin']=='project' and '/Ledger/' in f['path']:return 'Local ledger source. No open marker in file.'
    return f['origin']+' only. Inspect build and dependencies.'
def canon(x,m):
    f=fs[x['sha']];s,ctx=linked_keys(x,m)
    used=firstdefs(x,s if m[1] in ('one request','any request','one subprogression','one level') else s+' '+ctx,8)
    preview=' | '.join(deftext(a) for a in used[:4])
    route=family(x,m,preview);kind=typ(x,m,preview,route)
    if m[1]=='route subgoals':
        if 'smallExitWeight' in x['name'] or 'variance' in x['name']:kind='bound'
    explicit=m[1] in ('equivalence','negative equivalence','implication','positive input')
    return dict(id=logical_id(x,m),title=fullname(x),scope=m[0],kind=kind,origin='explicit' if explicit else 'implicit',statement=s,dependencies=ctx,obstruction=notes(x,m,route,kind),assessment=status(x,m),source=f['source'],line=x['line'],form=m[1],family=route,path=f['path'],author=f['author'],lean_header=clean(x['kind']+' '+fullname(x)+' '+x['header']),section_context=x['vars'],definition=preview,parent='',source_type=f['origin'],normalized_sha=x['sha']),used
def main():
    cases,known=directory_of_consequences()
    direct_keys={label(x) for x,m,p in cases};total=0
    for x in itertools.chain(ths,secondary(known)):
        if label(x) in direct_keys:continue
        total+=1
        seen=set()
        for m,p in compose(x,known):
            tag=(m[0],m[1],m[2])
            if tag not in seen and labeled(x,m):cases.append((x,m,p));seen.add(tag)
    print('Secondary declarations',total,'after composition',len(cases),flush=True)
    cases+=list(further(cases,known))
    cases+=route_branches()
    cases.sort(key=lambda t:order(t[0]))
    rows={};occ={};uses={};relations=set()
    for x,m,parent in cases:
        k=logical_id(x,m)
        if k not in rows:
            r,used=canon(x,m);r['parent']=parent;rows[k]=r
            for d in used:
                h='D-'+idx(sx(d)+d['sha']+str(d['line']))
                sf=fs[d['sha']]
                uses[h]=dict(id=h,name=fullname(d),type=d['kind'],header=d['header'],body=d['body'],line=d['line'],source=sf['source'],path=sf['path'],source_type=sf['origin'],normalized_sha=d['sha'])
                relations.add((k,h))
        f=fs[x['sha']]
        occ[k,x['sha'],x['line']]=dict(id=k,title=fullname(x),line=x['line'],path=f['path'],source_type=f['origin'],source=f['source'],normalized_sha=x['sha'])
    out=sorted(rows.values(),key=lambda r:(r['scope']!='full',r['scope'],r['kind'],r['family'],r['title'],r['line']))
    write('candidates.csv',out)
    write('occurrences.csv',sorted(occ.values(),key=lambda r:(r['title'],r['id'],r['source_type'])))
    write('definitions.csv',sorted(uses.values(),key=lambda r:r['name']))
    write('premise_links.csv',[dict(id=k,definition_id=h) for k,h in sorted(relations)])
    print('Rows',len(out),len(occ),len(uses))
    for cols in (('scope','kind'),('scope','form'),('scope','source_type')):print(collections.Counter(tuple(r[c] for c in cols) for r in out))
if __name__=='__main__':main()
