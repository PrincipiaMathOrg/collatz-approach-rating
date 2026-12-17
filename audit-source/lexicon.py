"""Companion Lean glossary. This is search assistance, not Lean name resolution."""
from guide import *
import sqlite3,json,hashlib
from prioritize import write
from collections import defaultdict,Counter
from functools import lru_cache
db=sqlite3.connect('file:lean/scratch/decls.sqlite?mode=ro',uri=True)
db.row_factory=sqlite3.Row
fs=json.loads(txt('lean/scratch/files.json'))
active=[r for r in read('Criteria.csv') if r['layer']=='Lean source']
defs={};links=defaultdict(set);index=defaultdict(list);classic={}
def short(s):return s.removeprefix('CollatzConjecture.')
def tag(s,line):return 'T-'+hashlib.sha256(f'{s}-{line}'.encode()).hexdigest()[:11]
def include(t):
 k=tag(t['normalized_sha'],t['line'])
 if k not in defs:
  defs[k]=t
  index[short(t['name'])].append(k)
 return k
for x in read('lean/definitions.csv'):
 classic[x['id']]=include({k:v for k,v in x.items() if k!='id'})
fix={t['id'] for t in read('lean/errata.csv')}
for t in read('lean/premise_links.csv'):
 if t['id'] not in fix:links[t['id']].add(classic[t['definition_id']])
# Corrections and extra terms come directly from the checked out declaration index.
need=set(x['normalized_sha'] for x in active)
wanted={'PowerRayState','PowerWalkMatch','Row314FullPendingRow','Row314FiniteDyadicPrefix','Row314FirstSource','Row314SourcePrice','Row314MiddleFourCut','TowerDyadicOriginalRank','WalletOddBudgetSparse','PairedWalk','Row314ResidualBuyerRank','Row314BoardOriginalRemaining','TriplingShallowTiedProfiles','CNineQ1Global','Row314ShellOriginalInterfaces','TriplingClockThreeJointFourthReduction','Row314CommonRank','PowerAdjacentRules','PowerAdjacentRoom','PowerAdjacentBoundary','PowerInteriorBoundary','PowerInteriorReturn','PowerTwinPrice','PowerDirectedPrice','PowerTwinBoundary','PowerSquareBoundary','PowerSquareWindow','PowerPhaseBoundary','Row314RayFirstFailureCriteria','Step','OpenSteps','Row314UnitSingle','PowerSixBand','ThreeLowPairRank','TriplingMersenneSupport','TriplingRevisedRank','TriplingFullHorizonResidual','TriplingOneFamilySparseRequests','OneFamilyChainEndToEnd','Row314CriticalTransfer','PowerOddTower','Row314ShellTwoStepReadout'}
wanted.update(Path(t['path']).stem for t in defs.values() if t['source_type']=='hosted')
wanted.update({'Row314BatchFloorRay16','Row314BatchFloorAllScales','Row314BatchMixedPrice','Row314SourcePrice','Row314OriginalCover'})
for sha,f in fs.items():
 if f['origin']=='hosted' and Path(f['path']).stem in wanted or f['path'].endswith('WholePhaseFiveNine.tar.xz!TriplingClockThreeDepthTwoNineReduction.lean'):need.add(sha)
local=defaultdict(lambda:defaultdict(list))
for sha in sorted(need.intersection(fs)):
 f=fs[sha]
 for r in db.execute("select line,kind,ns,name,header,body from d where sha=? and kind in ('def','abbrev','structure','inductive') order by line",(sha,)):
  if len(r['body'] or '')>3400 or len(r['header'] or '')>2050 or not r['name']:continue
  name='.'.join(k for k in (r['ns'],r['name']) if k)
  t=dict(name=name,type=r['kind'],header=r['header'] or '',body=r['body'] or '',line=str(r['line']),source=f['source'],path=f['path'],source_type=f['origin'],normalized_sha=sha)
  k=include(t)
  local[sha][r['name']].append(k)
def preferred(term):
 keys=index.get(term,[])
 for k in keys:
  if defs[k]['source_type']=='hosted':return k
 if len(keys)==1:return keys[0]
def add(i,term):
 k=preferred(term)
 if k:links[i].add(k)
 else:print('unspecified',term,i)
@lru_cache(None)
def fileopens(path):
 for p in (Path('corpus/lean')/path,Path('../../lean')/path):
  if p.exists() and p.is_file() and p.stat().st_size<5000000:
   s=txt(p)
   return {symbol:ns for ns,names in re.findall(r'^open ([\w.]+)\s*\(([\w\s]+)\)',s,re.M) for symbol in names.split()}
 return {}
for x in active:
 i=x['id'];sha=x['normalized_sha'];ns=short(x['title'].rsplit('.',1)[0]);body=x['statement']
 if sha not in fs:continue
 opened=fileopens(x['path']) if x['source_type']=='hosted' else {}
 for token in set(re.findall(r'[\w.]+',body)):
  symbol=token.split('.')[-1]
  if not symbol or (len(symbol)<2 and not (ns in ('TiltedWindowCriterion','Row314FullPendingRow','Row314FullPendingRowClient','SparseCoinvariants','WalletSourceOddBudget') and symbol in ('D','ε','T','F','W','M','S'))):continue
  own=local[sha].get(symbol,[])
  if len(own)==1 and int(defs[own[0]]['line'])<int(x['line']) and ('.' not in token or short(defs[own[0]]['name'])==short(token) or ns==short(defs[own[0]]['name']).rsplit('.',1)[0]):links[i].add(own[0])
  elif '.' in token and preferred(short(token)):links[i].add(preferred(short(token)))
  elif '.' not in token and symbol in opened:
   cand=preferred(short(opened[symbol])+'.'+symbol)
   if cand:links[i].add(cand)
 if 'Power' in ns and 'stage.Remaining' in body or ns.startswith('PowerRayState.') and '.Remaining' in body:add(i,'PowerRayState.Stage.Remaining')
 if ns=='Row314FullPendingRowClient':add(i,'Row314FullPendingRow.W')
 if ns.startswith('Row314FullPendingRow'):
  for q in ['pending','weight']:add(i,'Row314FullPendingRow.'+q)
 if ns=='TiltedWindowCriterion':
  for q in ['term','E','oddCount']:add(i,ns+'.'+q)
 if x['statement']=='(h1 : ReachesOne 1)' or x['statement'].endswith('together with shortcut invariance of ReachesOne and ReachesOne 1.'):add(i,ns+('.Binary' if 'binary' in x['title'] else '.Ternary'))
 if i in ('L-eb049fe5ce5','L-9dd28297708'):
  for q in ['PowerTwinPrice.Buy','PowerTwinPrice.Site','PowerAdjacentRoom.Anchor','PowerAdjacentRoom.Balance','PowerAdjacentRoom.Input','PowerAdjacentRoom.Output','PowerAdjacentRoom.Bridge','PowerAdjacentRoom.Walk','PowerPhaseBoundary.Demand','PowerDirectedPrice.Funded','PowerSquareFirst.Limit']:add(i,q)
 if i=='L-eb049fe5ce5':
  for q in ['Residual','Within','Pattern','Test','Budget']:add(i,'PowerInterior.'+q)
 if i=='LX-9efb96b9b73':add(i,'Row224HeightTenExactResidual.Remaining')
 if i=='L-f13cdaaea01':add(i,'Row314ShellTwoStepReadout.residual')
 if i=='L-ccb4b74b346':add(i,'TriplingClockThreeDepthTwoNine.Remaining')
 if i=='L-8333a5f6852':
  add(i,'PowerOddTower.Ticket')
  add(i,'PowerOddTower.Last')
 if i in fix:
  for token in set(re.findall(r'\b(?:[A-Z][\w]+\.)+[\w]+',x['definition'])):
   if preferred(short(token)):add(i,short(token))
# Require module reachability for hosted term suggestions whenever indexed.
# This excludes word matches such as an unrelated historical definition named Collatz.
public={p.removesuffix('.lean').replace('/','.'):h for h,r in fs.items() for p in r['hosted']}
checked={p.removeprefix('collatz/lean/').removesuffix('.lean').replace('/','.'):h for h,r in fs.items() for p in r['local'] if p.startswith('collatz/lean/')}
go=checked|public
@lru_cache(maxsize=90)
def closure(sha):
 todo=[sha];seen=set()
 while todo:
  k=todo.pop()
  if k in seen:continue
  seen.add(k)
  todo.extend(go[j] for j in fs[k]['imports'].split() if j in go)
 return seen
removed=Counter()
previews=[]
for x in active:
 sha=x['normalized_sha'];i=x['id']
 if i not in links:continue
 use=closure(sha) if x['source_type']=='hosted' and sha in fs else None
 for k in sorted(links[i]):
  t=defs[k]
  if (use is not None and t['normalized_sha'] not in use) or (t['name']=='CollatzAudit.Collatz' and x['source_type']!='historical source'):
   links[i].remove(k)
   candidates=[h for h in index.get(short(t['name']),[]) if use is not None and defs[h]['normalized_sha'] in use]
   if len(candidates)==1:links[i].add(candidates[0])
   else:removed[short(t['name'])]+=1
 if x['id'] in fix:continue
 # The links are conventional name hints. Keep hand-written, special-case notes.
 if x['id'].startswith('L-'):
  rec=sorted(links[i],key=lambda k:(-int(sha==defs[k]['normalized_sha']),-int(defs[k]['name'].rsplit('.',1)[-1] in x['statement']),defs[k]['name']))
  seg=[]
  for k in rec[:8]:
   t=defs[k];piece=short(t['name'])+' '+t['header']
   if t['body']:piece+=' := '+t['body']
   seg.append(piece)
  previews.append(dict(id=i,definition=' | '.join(seg)))
print('Removed unconfirmed hints',sum(removed.values()),removed.most_common(10))
write('Lean-previews.csv',previews)
reverse=defaultdict(set)
for i,keys in sorted(links.items()):
 for k in sorted(keys):reverse[k].add(i)
deforder=lambda k:(defs[k]['name'],defs[k]['source_type'],k)
finish=[]
for k in sorted(reverse,key=deforder):
 t=defs[k]
 if not t['name'] or not t['body'] and not t['header']:continue
 finish.append(dict(term_id=k,**t,criteria=' '.join(sorted(reverse[k]))))
write('Lean-terms.csv',finish)
print('terms',len(finish),'links',sum(len(r['criteria'].split()) for r in finish),'records',len({i for v in finish for i in v['criteria'].split()}))
print('short titles')
for x in active:
 if x['scope']=='full' and not links.get(x['id']) and len(x['statement'])<60 and re.search('Rem|Stage|Cash|Tied|Source|Family|Live|Rank|Duty|Sparse|Ticket|residual|Back |Ternary|Binary',x['statement']):print(x['id'],x['statement'])
print('most',sorted((len(k),i) for i,k in links.items())[-4:])
