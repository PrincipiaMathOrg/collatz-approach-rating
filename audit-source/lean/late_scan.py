"""Independent source pass for unusual heads, aliases, and negations. No Lean."""
from pathlib import Path
import csv, re, json, sqlite3, collections, sys
import anchors
folder=Path('scratch')
fs=json.loads((folder/'files.json').read_text('utf8'))
db=sqlite3.connect('file:scratch/decls.sqlite?mode=ro',uri=True)
db.row_factory=sqlite3.Row
covered={(r['normalized_sha'],int(r['line'])) for r in csv.DictReader(open('occurrences.csv',encoding='utf-8-sig'))}
goals=re.compile(r'\b(?:[Cc]ollatz(?:Conjecture|Statement)?|No(?:NontrivialCycle|DivergentOrbit)|StepOnS|Goals|Remaining|[Cc]onverg(?:es|ence)|[Cc]onjecture|[Gg]lobal|Every|Exclusion|Conj|AllReach(?:One)?|Total|No[CD]iv|MeetsSmaller|RareOrientDyadic|HasPosLowerDensity|Defect|Infinite|Finite|Density|Unbounded|NoCycle|NoDivergence|NoEscape)\b')
anti=re.compile(r'\b(?:First|Fails?|Least|Failure|Obstruction|Counterexample|Miss|F[a-z]*Minimum)\s+(?:[A-Z]\b|ReachesOne)\b')
exp=re.compile(r'\b(?:ReachesOneT?|HasBoundedOrbit|[PRQ]|Good|Reach|[Cc]onverg(?:es|ence)|Success|Done|ReachOne)\s*\(?(\w+)\)?\s*$')
numeric=re.compile(r'\b(?:Summable|Tendsto|IsLittleO|IsBigO|Eventually|[Aa]symptotics|[Ll]iminf|[Ll]imsup|[Pp]osLowerDensity|[Pp]osUpperDensity|positiveDensity|[Ff]ailureCount|[Dd]ensity)\b')
seen=set()
stats=collections.Counter()
with (folder/'extras.tsv').open('w',encoding='utf8',newline='') as of:
 out=csv.writer(of,delimiter='\t')
 for row in db.execute('select sha,line,name,ns,kind,header,vars,case when kind in ("theorem","lemma","example") then "" else body end as defn from d'):
  sha,line,name,ns,kind,h,v,b=row
  if sha not in fs or (sha,line) in covered:continue
  f=fs[sha];o=f['origin']
  k=ns+'.'+name
  x=h if kind in ('theorem','lemma','example') else h+' '+b
  if len(x)>8500 or not x or len(x)>1600 and sum(c.isdigit() for c in x)>len(x)*.56:continue
  if re.search(r'\d{2,}$',name) and '∀' not in x and 'First' not in x and '↔' not in x and 'NoDivergentOrbit' not in x:continue
  flags=''
  if goals.search(x):flags+='g'
  if anti.search(x):flags+='a'
  if (m:=exp.search(x)) and re.search(r'(?:0\s*<\s*'+m[1]+r'|'+m[1]+r'\s*(?:>|≠)\s*0)',x):flags+='e'
  if numeric.search(x):flags+='n'
  if '∀' in x and '↔' in x and 'P ' in x and ('% 9' in x or '%9' in x or '9 *' in x or '9*' in x):flags+='p'
  if (kind in ('def','abbrev','alias','opaque') and '∀' in x and any(s in x for s in ('Reach','Bounded','Diverg','Orbit','T^[','collatzStep','shortcutStep','Cycle','One')) and len(x)<450):flags+='d'
  if re.search(r'(?i)(?:complete|criterion|_iff_(?:all|goals|open|[a-z]*density)|^suffices|^obstruction|all_iff|^all$|^every$|^main$|^endgame$|^conclusion|collatz|open_steps|nocycle|no_nontrivial|boundedness|^close(?:s|d)?$)',name):flags+='t'
  if ('↔' in x or 'NoDivergentOrbit' in x or '∀' in x) and re.search(r'(?:\[.*?\]|\^.*?[a-z])\s*[a-z]\s*=\s*1\b',x):flags+='r'
  if not flags:continue
  if 'NoDivergentOrbit' in x or 'NoNontrivialCycle' in x:flags+='z'
  if (k,h) in seen and o!='hosted':continue
  seen.add((k,h))
  stats[flags]+=1
  out.writerow([flags,o,Path(f['path']).stem,sha,line,kind,k,x,v])
print(stats)
