"""Freeze the adjudicated catalogue and ratings. Run in the audit directory."""
import csv,os,re,json,sys,collections,io,hashlib
from pathlib import Path
from urllib.parse import quote
from collections import Counter,defaultdict
from decimal import Decimal, ROUND_HALF_UP
csv.field_size_limit(10000000)
p=Path
project='https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5'
leanUrl='https://principia-math.com/api/collatz/file?path='
def note(n):return project+'/notes?note='+n+'#'+n
def read(file):
 with open(file,'r',encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def fixed(x):
 if x is None:return ''
 x=str(x)
 if re.match(r'^[\s\x00-\x1f]*[=+@\-]',x) and not re.fullmatch(r'-?\d+(\.\d+)?',x):return "'"+x
 return x
def write(file,rows,columns=None):
 if columns==None:columns=list(rows[0].keys())
 with open(file,'w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h);w.writerow(columns)
  for r in rows:w.writerow([fixed(r.get(k,'')) for k in columns])
def keyed(file,k='id'):return {x[k]:x for x in read(file)}
def lines(f):return p(f).read_text('utf-8-sig').splitlines()
def asJsons(f):return [json.loads(l) for l in lines(f) if l]
def tags(l):return list(dict.fromkeys(x for x in l if x))
def lets(s):return ' '.join(s.split())
hist={d['id']:d for d in asJsons('corpus/history.jsonl')}
pub=keyed('paper-register.csv','ID')
pdfs=[x for x in pub.values() if not x['Error']]
known_notes={json.loads(l)['id'] for f in ['corpus/notes.jsonl','corpus/late/notes.jsonl','corpus/final/notes.jsonl'] for l in open(f,encoding='utf-8')}
roundmap={x['title'].split('/')[-1]:x for x in hist.values()}
rounds=[]
rl=hist['R1271']['body'].splitlines()
for i,s in enumerate(rl,1):
 mt=re.match(r'^## Round (\d+) — approach (\d+), (.*)',s)
 if mt:
  number,ap,title=mt.groups()
  r=roundmap.get('round-'+number+'-output.md',{})
  rounds.append(dict(approach=ap,round=number,title=title,report_line=i,report=hist['R1271']['url']+'#L'+str(i),artifact=r.get('url',''),artifact_id=r.get('id','')))
assert len(rounds)==97
cross=keyed('lean/crosscheck.csv')
previews=keyed('Lean-previews.csv') if p('Lean-previews.csv').exists() else {}
errata=keyed('lean/errata.csv') if p('lean/errata.csv').exists() else {}
C={}
def add(row):
 assert row['id'] not in C,row['id']
 assert row['scope'] in ['full','escape','cycle','partial','branch','blocked']
 assert row['kind'] in ('bound','structural') and row['origin'] in ('explicit','implicit')
 for key in ['id','title','statement','source','line','group','layer']:assert row[key],(row['id'],key)
 C[row['id']]=row
for f in ['lean/candidates.csv','lean/late-criteria.csv','lean/final-criteria.csv']:
 if not p(f).exists(): continue
 for x in read(f):
  k=x['id'];x=errata.get(k,x);x['group']=x['family'];x['layer']='Lean source'
  x['index_pass']='Final Lean review' if 'final-' in f else 'Additional Lean review' if 'late-' in f else ('Revised Lean reading' if k in errata else 'Main Lean review')
  if x['statement']=='(h1 : ReachesOne 1)' and 'label_of_' in x['title']:
   typ='Binary' if 'binary' in x['title'] else 'Ternary'
   x['statement']=typ+' ReachesOne in the cited namespace, together with shortcut invariance of ReachesOne and ReachesOne 1.'
   x['dependencies']='Apply label_of_'+typ.lower()+' with P = ReachesOne. The section hypothesis hb is essential. The fact at 1 alone does not discharge this premise.'
  if k=='L-ccb4b74b346':
   x['dependencies']='Use TriplingClockThreeDepthTwoNine.Remaining ReachesOne and the imported certified1 in the exact P645 attachment context. The surrounding reduction and certificate dependencies must hold.'
  if k in previews:x['definition']=previews[k]['definition']
  z=cross.get(k,{})
  if x['source_type']=='hosted':
   x['status']='Hosted'
   diag=[]
   if z.get('hosted_modules_containing_possible_holes_or_axioms') or z.get('including_local_fallback_open_markers'):diag+=['Open markers in the import scan']
   if z.get('unresolved_Collatz_imports'):diag+=['Local import fallback or missing file']
   if z.get('remaining_unresolved_Collatz_imports'):diag+=['Unresolved project import']
   if not z:diag+=['No transitive import scan']
   if diag:x['diagnostic']=' · '.join(diag)
  else:x['status']={'extra':'Local draft','attachment':'Attachment','historical source':'Historical Lean','workspace draft':'Workspace draft','project':'Local Lean'}.get(x['source_type'],x['source_type'])
  if x.get('form')=='route subgoals':x['status']='Open route'
  if not x['dependencies']:
   x['dependencies']='Use the full signature and any active section hypotheses. See the declaration and the linked definitions.'
  x['links']=x['source'] if x['source'].startswith('https://') else ''
  x['refs']=x['path']+':'+str(x['line'])
  add(x)
for f in ['paper/paper-targets.csv','paper/additional.csv','paper/pdf-extra.csv','paper/final-criteria.csv']:
 if not p(f).exists():continue
 for x in read(f):
  x['layer']='Research notes' if 'pdf-extra' not in f else 'PDF review'
  x['source_type']='Project evidence'
  x['status']={'hosted':'Reported Lean connection','conditional':'Conditional paper route','reviewed':'Paper with review','paper':'On paper'}.get(x['status'],x['status'])
  if x['id']=='P-D13':
   x['dependencies']+=' For strict “above N”, take N=n₀−1 and include n₀<1/(1−2^(−1/c)) in the checked base. The inclusive case uses N=n₀.'
  add(x)
lg={32:'Angular norms, timed arrivals and ray 29',61:'Harmonic sums, sections and potentials',94:'Parity, arrival laws and spectral tests',153:'Survival, last exits and clocks',198:'Tripling, ranks and first failures',238:'Affine comparisons and cycle arithmetic',278:'Inverse rows, Catalan tests and descents',317:'Sampling, rebounds and cycle denominators',341:'Comparisons and harmonic exceptions',360:'Short intervals, cost and common paths',370:'Early graphs and verifier diagrams'}
for x in read('local/local_criteria.csv'):
 x['layer']='Local papers'
 x['group']=next(g for t,g in lg.items() if int(x['id'][1:])<=t)
 x['source_type']='Workspace'
 x['status']=x['assessment']
 x['refs']=x['source']+':'+x['line']
 if x['id']=='L102':x['scope']='blocked'
 if x['id'] in ['L094','L238']:x['scope']='partial'
 add(x)
def link(token):
 if token.startswith('n-'):
  assert token in known_notes,token
  return note(token)
 if token in C:return C[token]['source']
 k,page=token.split('.')
 if k in hist:
  assert 0<int(page)<=len(hist[k]['body'].splitlines()),token
  return hist[k]['url']+'#L'+page
 assert k in pub and 0<int(page)<=int(pub[k]['Pages']),token
 return pub[k]['Source']+'#page='+page
for f in ['historic1.psv','historic2.psv','pdf-targets.psv','supplemental.psv','inferred.psv','joint-extra.psv','later.psv','local/history-extra.psv','middle.psv','intersection.psv','dec17.psv']:
 if not p(f).exists():continue
 for raw in lines(f):
  if not raw.strip():continue
  vs=raw.split('|')
  assert len(vs)==10,raw
  x=dict(zip('id title kind scope origin statement dependencies obstruction refs group'.split(),vs))
  k=x['id'];refs=x['refs'].split()
  x['layer']='Early campaign' if k.startswith('H') else ('Combined implications' if int(k[1:])>=63 else 'PDF review')
  x['status']='Inferred on paper' if x['origin']=='implicit' else 'On paper'
  if x['scope']=='blocked':x['status']='Obstructed'
  x['source_type']='History' if k.startswith('H') else ('Cross-source' if x['layer']=='Combined implications' else 'PDF or linked note')
  x['assessment']='Review the cited assumptions and the missing direction.' if x['scope']!='blocked' else 'Keep as a warning. Do not pursue the literal premise.'
  x['line']=refs[0]
  urls=[link(t) for t in refs]
  if k in ('H14','H15'):urls+=['https://arxiv.org/pdf/2402.03276v3#page=5']
  if k in ('H17','H51'):urls+=['https://arxiv.org/pdf/2107.11160#page=3']
  if k in ('D74',):urls+=[leanUrl+'Collatz%2FLedger%2FPowerSquareWindow.lean&raw=1']
  x['source']=urls[0];x['links']=' '.join(tags(urls))
  for i,r in enumerate(rounds):
   a=int(r['report_line']);b=int(rounds[i+1]['report_line']) if i+1<len(rounds) else len(rl)+1
   if any((tok.startswith('R1271.') and a<=int(tok.split('.')[1])<b) or (r['artifact_id'] and tok.split('.')[0]==r['artifact_id']) for tok in refs):
    r['related']=lets(r.get('related','')+' '+k)
  add(x)
from further import additional,conversations
additional(C,add,pub,note,known_notes)
conversations(C,write)
rounds.sort(key=lambda a:int(a['round']))
if p('local/attempts-review.csv').exists():
 acts=keyed('local/attempts-review.csv','round')
 for x in rounds:
  if x['round'] not in acts:continue
  xx=acts[x['round']]
  x['assessment']=xx['assessment']
  x['related']=' '.join(tags(x.get('related','').split()+xx['criteria'].split()))
write('Attempts.csv',rounds,['approach','round','title','assessment','related','report_line','report','artifact','artifact_id'])
print('Historical reports linked',sum(bool(x['artifact']) for x in rounds),'with direct criteria',sum(bool(x.get('related')) for x in rounds))
print('Total',len(C),Counter(x['scope'] for x in C.values()))
for layer in sorted(set(x['layer'] for x in C.values())):
 print(layer,Counter((x['kind'],x['origin']) for x in C.values() if x['layer']==layer and x['scope']=='full'))
print('FULL',Counter((x['kind'],x['origin']) for x in C.values() if x['scope']=='full'))
