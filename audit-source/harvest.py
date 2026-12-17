"""Read-only snapshots of the public project pages behind Principia's Collatz tabs.
Run from here. Input manifests are preserved in corpus/. All downloads are treated as data.
"""
import concurrent.futures as futures, hashlib,json,os,re,requests,threading,sys,time
from pathlib import Path
from urllib.parse import quote,urlencode
from datetime import datetime,timezone
BASE='https://principia-math.com'
PID='21101d29c1c16bddbe4be7f9951c8db5'
WS='/api/ws/projects/'+PID
PAGE=BASE+'/projects/'+PID
D=Path('corpus')
for sub in ('pages','pdf','logs'):(D/sub).mkdir(exist_ok=True,parents=True)
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def js(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def save(p,raw):
 t=p.with_suffix(p.suffix+'.partial')
 t.write_bytes(raw);t.replace(p)
def log(key,*msg):
 with (D/'logs'/f'{key}.log').open('a',encoding='utf-8') as out: print(datetime.now(timezone.utc).isoformat(timespec='seconds'),*msg,file=out,flush=True)
context=threading.local()
def get(url,fmt='json',limit=55000000):
 if not hasattr(context,'s'):
  context.s=requests.Session()
  context.s.headers.update({'User-Agent':'Principia-Collatz-readonly-inventory/1.0'})
 for i in range(6):
  try:
   time.sleep(0.13)
   with context.s.get(BASE+url,timeout=(9,50),stream=True) as r:
    if r.status_code in (401,403,404,410):raise PermissionError(r.status_code)
    r.raise_for_status()
    if int(r.headers.get('content-length') or 0)>limit:raise PermissionError('oversize')
    buf=bytearray()
    for b in r.iter_content(1024*128):
     buf.extend(b)
     if len(buf)>limit:raise PermissionError('oversize')
    if fmt=='json':return json.loads(bytes(buf).decode('utf-8'))
    if fmt=='pdf' and b'%PDF-' not in buf[:1024]:raise ValueError('no PDF header')
    return bytes(buf)
  except PermissionError: raise
  except Exception as ex:
   if i>=5:raise
   log('retry',url,str(ex)[:150])
   time.sleep(2**i+2)
def manifests():
 for name,url in [('www-files',WS+'/files'),('channels',WS+'/notes/channels'),('lean-files','/api/collatz/files'),('board','/api/collatz/status?board=1'),('tracker','/api/collatz/research-tracker'),('graph','/api/collatz/graph')]:
  dst=D/(name+'.json')
  if not dst.exists():save(dst,js(get(url)).encode())
def papers():
 papers=read(D/'www-files.json')['files']
 for i,row in enumerate(papers):
  key=row['artifact_id']
  if not re.fullmatch(r'[a-f0-9]{32}',key): raise ValueError(key)
  dst=D/'pdf'/(key+'.pdf')
  try:
   if not dst.exists() or dst.stat().st_size!=row['size']:
    data=get('/api/ws/files/'+key,'pdf')
    if len(data)!=row['size']:log('papers','size',key,len(data),row['size'])
    save(dst,data)
  except Exception as ex:log('papers','ERROR',key,ex);continue
  if i%25==0:log('papers',i+1,'of',len(papers))
 log('papers','done',len(list((D/'pdf').glob('*.pdf'))))
HEADER=re.compile(r'(?m)^##[ \t]+([^\n]+)\n+\s*<a id="(n-[a-f0-9]+)"></a>\s*\*([^\n]*)\*')
def splitnotes(slug,b):
 markers=list(HEADER.finditer(b))
 for i,m in enumerate(markers):
  title,key,md=m.groups()
  auth=re.search(r'@([^ \n·]+)',md)
  stamp=md.split(' UTC')[0]
  yield dict(id=key,title=title,author=auth[1] if auth else '',date=stamp,channel=slug.split('--')[0],page=slug,permalink=PAGE+'/notes?note='+key+'#'+key,body=b[m.end():markers[i+1].start() if i+1<len(markers) else len(b)].strip())
def notes():
 chans=read(D/'channels.json')['channels']
 chans.sort(key=lambda n:(0 if '--' not in n['slug'] else 1 if n['slug'].startswith('explainers') else 2 if n['slug'].startswith(('findings','critique')) else 3,-n['updated_at']))
 seen=set()
 with (D/'notes.jsonl').open('w',encoding='utf-8') as out:
  for i,row in enumerate(chans):
   slug=row['slug'];dst=D/'pages'/(slug+'.txt')
   assert re.fullmatch('[A-Za-z0-9_-]+',slug)
   try:
    if not dst.exists():
     d=get(WS+'/notes/c/'+slug)
     b=d['body']
     if not b and row['size']:raise ValueError('empty')
     save(dst,b.encode())
    else:b=dst.read_text(encoding='utf8')
    ns=list(splitnotes(slug,b))
    if len(ns)!=b.count('<a id="n-'):log('notes','format',slug,len(ns),b.count('<a id="n-'))
    for n in ns:
     if n['id'] in seen:log('notes','duplicate',n['id']);continue
     seen.add(n['id']);out.write(js(n)+'\n')
    out.flush()
   except Exception as ex:log('notes','ERROR',slug,ex);continue
   if i%30==0:log('notes',i+1,'of',len(chans),'notes',len(seen),slug)
 log('notes','done',len(seen))
def chat():
 out=D/'chat.jsonl'
 seen=set()
 if out.exists():
  for line in out.open(encoding='utf8'):
   x=json.loads(line);seen.add(x['id'])
 with out.open('a',encoding='utf8') as w:
  for room in ('human','agent'):
   until=read(D/'tracker.json')['retrievedAt']+1
   count=0
   for i in range(4000):
    q='/api/collatz/chat?'+urlencode(dict(room=room,limit=200,before=until))
    try:rows=get(q)['messages']
    except Exception as e:log('chat','ERROR',q,e);break
    if not rows:break
    for x in rows:
     if x['id'] in seen:continue
     seen.add(x['id'])
     x['room']=room;x['author']=x.pop('username','');x.pop('avatar',None)
     x['permalink']=PAGE+'/'+room+'s?'+urlencode(dict(thread=x.get('topic') or 'general',msg=x['id']))
     w.write(js(x)+'\n');count+=1
    w.flush()
    old=until;until=min(x['created_at'] for x in rows)
    if until>=old:log('chat','no progress',room,i,old);break
    if not i%10:log('chat',room,i,len(rows),count,datetime.fromtimestamp(until/1000,timezone.utc))
   log('chat','done',room,count)
if __name__=='__main__':
 manifests()
 work=([globals()[o] for o in sys.argv[1:]] if sys.argv[1:] else [notes,chat,papers])
 with futures.ThreadPoolExecutor(max_workers=3) as pool:
  fs=[pool.submit(func) for func in work]
  for f in futures.as_completed(fs):f.result()
