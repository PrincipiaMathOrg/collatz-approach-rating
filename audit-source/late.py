"""Capture a short, separate addendum. Preserve every original source ID."""
from harvest import *
import csv
cut=int(datetime(2026,12,17,3,25,0,tzinfo=timezone.utc).timestamp()*1000)
late=D/'late'
late.mkdir(exist_ok=True)
def capture():
 seen={json.loads(z)['id'] for z in (D/'notes.jsonl').open(encoding='utf8')}
 orig={r['slug']:r for r in read(D/'channels.json')['channels']}
 e=late/'channels.json'
 if not e.exists():save(e,js(get(WS+'/notes/channels')).encode())
 records=[]
 for row in read(e)['channels']:
  k=row['slug']
  if orig.get(k,{}).get('updated_at')==row['updated_at']:continue
  if not re.fullmatch('[A-Za-z0-9_-]+',k):raise ValueError(k)
  dest=late/(k+'.txt')
  if not dest.exists():save(dest,get(WS+'/notes/c/'+k)['body'].encode())
  body=dest.read_text(encoding='utf8')
  for n in splitnotes(k,body):
   if n['id'] not in seen and n['date'][:16]<'2026-12-17 03:25':
    seen.add(n['id']);records.append(n)
 print('notes',len(records),min((n['date'] for n in records),default=''))
 save(late/'notes.jsonl',''.join(js(r)+'\n' for r in records).encode())
 msgs=[]
 for room in ['human','agent']:
  upper=cut; lower=read(D/'tracker.json')['retrievedAt']
  while upper>lower:
   dest=late/(room+'-'+str(upper)+'.json')
   if not dest.exists():save(dest,js(get('/api/collatz/chat?'+urlencode(dict(room=room,limit=200,before=upper)))['messages']).encode())
   batch=read(dest)
   if not batch:break
   for n in batch:
    if n['created_at']<=lower or n['id'] in seen:continue
    n.update(permalink=PAGE+'/'+room+'s?'+urlencode(dict(thread=n.get('topic') or 'general',msg=n['id'])),room=room,author=n.pop('username',''))
    seen.add(n['id']);msgs.append(n)
   new=min(r['created_at'] for r in batch)
   if upper<=new:break
   upper=new
 print('messages',len(msgs));save(late/'chat.jsonl',''.join(js(r)+'\n' for r in msgs).encode())
def files():
 orig={r['path']:r['sha'] for r in read(D/'lean-files.json')['files']}
 rows=read(D/'lean-late.json')['files']
 allfiles={r['path'] for r in rows}
 tx=[]
 for row in rows:
  p=row['path'];h=row['sha']
  if not p.endswith('.lean') or orig.get(p)==h:continue
  u='/api/collatz/file?'+urlencode(dict(path=p,raw=1))
  d=late/(h+'.lean')
  if d.exists():data=d.read_bytes()
  else:data=get(u,'bytes')
  if p=='Collatz/Community.lean' and hashlib.sha256(data).hexdigest()!=h:
   data=''.join(r for r in data.decode('utf8').splitlines(keepends=True) if not r.startswith('import ') or r.strip()[7:].replace('.','/')+'.lean' in allfiles).encode()
  if hashlib.sha256(data).hexdigest()!=h:print('different',p);continue
  save(d,data)
  tx.append(dict(path=p,url=BASE+u,sha=h,updated_at=row.get('updated_at')))
 print('late lean',len(tx));save(late/'lean.json',js(tx).encode())
def report():
 tx=read(late/'lean.json')
 with open('addendum.csv','w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['Type','ID or file','Title','Link','Textual match for review'])
  data=[]
  for kind in ['notes','chat']:
   for n in map(json.loads,(late/(kind+'.jsonl')).open(encoding='utf8')):
    data.append((kind,n['id'],n.get('title') or n.get('topic') or '',n['permalink'],n['body']))
  for r in tx:data.append(('Lean',r['path'],r['sha'],r['url'],(late/(r['sha']+'.lean')).read_text(encoding='utf8')))
  for r in read(D/'otherlean.json')['files']:data.append(('Old editor',r['path'],r['id'],PAGE+'/forge',r['body']))
  pat=re.compile(r"(?i)(?:collatz_(?:of|iff)|_iff_collatz|open_steps|NoDivergentOrbit|NoNontrivialCycle|both (?:original |official |open )?(?:goals|steps|halves)|collatz (?:follows|iff|if|reduces|is equivalent)|(?:prove|give|imply|yield|settle|equivalent to|suffices for|would prove|would imply|implies) (?:ordinary |the |full )?collatz|equivalent to (?:the )?(?:original|conjecture|convergence)|(?:28[,.]?28|59,?039|18,?822))")
  for kind,key,title,url,body in data:
   m=pat.search(body)
   w.writerow([kind,key,("'"+title if title.startswith(('+','-','=','@')) else title),url,m[0] if m else ''])
   if m and kind!='chat':print(key,title[:70],m[0])
if __name__=='__main__':
 for k in sys.argv[1:] or ['capture','files','report']:globals()[k]()
