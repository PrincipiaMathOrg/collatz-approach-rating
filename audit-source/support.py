"""Find additional lines of evidence in attachment texts, older pages and the original research archive."""
from pdf_index import *
import sqlite3,bisect
from urllib.parse import urlsplit
db=sqlite3.connect('file:corpus/sources.sqlite?mode=ro',uri=True)
db.row_factory=sqlite3.Row
def tidy(s):return ' '.join(s.replace('\0','').split())
def safe(s):
 if isinstance(s,str) and s.lstrip().startswith(('=','+','-','@')):return "'"+s
 return s
def write(path,header,data):
 export(path,header,([safe(s) for s in row] for row in data))
aux=re.compile(r"(?i)(?:\b(?:would|could|may|suffices? to|sufficient to|enough to)\s+(?:already\s+)?(?:finish|close|eliminate|settle|suffice|solve|force|rule out|give|imply|yield|bound|prove|show|establish|preclude|exclude|kill)\b|(?:(?:no|all|every) (?:infinite|divergent|nontrivial|escaping|unbounded|nonperiodic) (?:positive )?(?:cycles?|orbits?|trajector(?:y|ies)))|(?:⇔|→|⇒|iff|implies|close[sd]?|finishe[sd]|sufficient for|settle[sd]?|reduces? to|equivalent to|to prove|suffices for|prove[sd]?)\s+(?:(?:the|all|both|a|positive|full|ordinary|remaining|original|two|positive-integer|open|conditional|official|of|universal|complete)\s+){0,4}(?:collatz|goals?|conjecture|steps|convergence|induction|conflict|divergence|residuals?|branches|proof|cycle|noDivergentOrbit|noNontrivialCycle)|(?:conditional (?:reduction|theorem|result|implication|criterion|completion|route|conclusion|proof|bridge)|exact (?:criterion|equivalence|reduction)|missing (?:inequality|step|estimate|input|lemma)|\b(?:lim(?:inf|sup)|o\().{0,60}\bsuffic\w+|(?:sufficient|necessary and sufficient) (?:bound|condition|estimate|criterion|criterion|hypothesis))|(?:collatz|open_steps|noDivergentOrbit|noNontrivialCycle)_(?:of|iff|from)_|\b(?:open_steps|noDivergentOrbit|noNontrivialCycle|r4_iff_collatz)\b)")
lite=re.compile(r"(?i)conjecture|collatz|iff|would|suffic|equivalen|noDiverg|noNontriv|conditional|all positive|cycle|diverg|open_steps|official|settle|criterion|prove|every|either arm|both|rule out|obligation|reduce|exclude|missing|unbounded|implies|infinite|follows|enough|↔|⇔|⇒|escaping|converge|proof")
def sources():
 for r in map(json.loads,(D/'history.jsonl').open(encoding='utf8')):yield 'Early archive',r['id'],r['title'],r['url'],r['body'],r['sha']
 for kind in ['page','attachment']:
  for r in db.execute("select id,title,url,loc,body from doc where kind=? and title not like '%.lean'",(kind,)):
   yield ('Project page' if kind=='page' else 'Attachment'),r['loc'] or r['id'],r['title'],r['url'],r['body'],r['id'] if kind=='attachment' else digest(r['body'].encode())
def evidence():
 totals=collections.Counter();index=[];cases=[];frags=[]
 for src,k,t,u,b,h in sources():
  b=b.replace('\r','')
  count=0
  totals[src]+=1
  if not t.lower().endswith('.json') or re.search(r'(?i)(?:items|rounds|summary|readme|proof|approach|claims|criterion|statement)',t):
   lines=b.split('\n')
   done=-2
   for i,line in enumerate(lines):
    if not lite.search(line) or len(line)>45000:continue
    window=' '.join([line,lines[i+1][:160] if i+1<len(lines) else ''])
    a=explicit.search(window)
    m=a or aux.search(window)
    if not m or m.start()>=len(line) or i==done:continue
    if m.end()>len(line):done=i+1
    url=u+('#L'+str(i+1) if u.startswith('https://github.com/') else '')
    context=tidy(window[max(0,m.start()-118):m.end()+185])
    cases.append([src,k,t,i+1,'Full wording' if a else 'Check scope',tidy(m[0])[:140],url,h])
    frags.append((k,t,i+1,context))
    count+=1
  index.append([src,k,t,len(b),count,u,h])
 write('support-texts.csv',['Category','Container','Source title','Characters','Possible matches','Source','SHA-256'],index)
 write('support-lines.csv',['Category','Container','Source title','Line','Search tag, unreviewed','Match','Source','SHA-256'],cases)
 export(D/'support-fragments.csv',['id','file','line','excerpt'],frags)
 print(totals, len(cases),collections.Counter((r[0],r[4]) for r in cases))
def extra():
 rec=read(D/'more-files.json')
 owner={r['source'] for r in rec}
 groups={}
 for name in ['notes','chat']:
  for line in (D/(name+'.jsonl')).open(encoding='utf8'):
   if '/api/ws/files/' not in line and '/api/collatz/chat/file/' not in line:continue
   n=json.loads(line)
   if n['permalink'] in owner:groups[n['permalink']]=n
 pdfs=[x for x in map(json.loads,(D/'pdfs.jsonl').open(encoding='utf8')) if x['id'].startswith('P') and 'e' not in x['id']]
 skip=set('about against through those would these given still until small without three bound below after orbit paths steps using center every under collatz finite exact original failure failed first another active ledger claim issue still review proposal project pricing strict upper lower start reviewer proofs reach shortcut which system buyer proof supplied would family covered supported results there main before they such paper reduction report replay appendix makes route cases single notes this test from level checks without whole alone true'.split())
 def tokens(t):return {x for x in re.findall('[a-zA-Z0-9]{4,}',t.lower()) if x not in skip and len(x)<=24}
 data=[]
 info={p['id']:tokens(p['title']+' '+(' '.join(p['pages'][:2])[:2100])) for p in pdfs}
 freq=collections.Counter(t for ts in info.values() for t in ts)
 def weight(t):return 1./(freq[t]+1)**.5
 af={};candidate={}
 for j,k in enumerate(rec,1):
  r=groups.get(k['source'],{})
  title=r.get('title',r.get('topic',''))
  stat=k.get('type','error '+str(k.get('error','')))
  names='';label=''
  if k.get('error'):
   refs=r.get('body','')
   idx=refs.find(k['code'])
   tmp=refs[max(0,idx-120):idx].split('[')[-1].split(']')[0][:92]
   label=tidy(tmp)
   tc=tokens(title+' '+label);tw=tokens(refs[:1900])
   def score(p):
    t=info[p['id']]
    return (sum(weight(w) for w in tc&t)*3+sum(weight(w) for w in tw&t))*(1.4 if p['author']==r.get('author') else 1.)
   top=sorted(pdfs,key=score,reverse=True)[:3]
   names=' '.join(p['id'] for p in top if score(p)>1.)
   candidate[j]=dict(label=label,title=title,author=k['author'],link=k['url'],top=[(p['id'],p['title']) for p in top],source=k['source'])
  data.append([f'C{j:03d}',stat,(k['name'] if stat!='other' and not k.get('error') else ''),k['url'] if stat!='other' else '',k['source'] if stat!='other' else '',names if stat!='other' else '',k.get('sha','')])
 save(D/'link-work.json',js(candidate).encode())
 write('link-audit.csv',['Reference','Result','Filename','Upload URL','Reference in project','Possible related current PDFs, heuristic only','SHA-256'],data)
 print('linked',collections.Counter(x[1] for x in data))
if __name__=='__main__':
 for f in sys.argv[1:] or ['extra','evidence']:globals()[f]()
