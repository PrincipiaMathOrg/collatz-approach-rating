"""Read the final project changes through the 04:40 UTC collection. Leave the dated baseline in place."""
from harvest import *
from documents import record
from pathlib import Path
F=D/'final'
now='2026-12-17 04:40'
cut=int(datetime(2026,12,17,4,40,tzinfo=timezone.utc).timestamp()*1000)
before=int(datetime(2026,12,17,3,25,tzinfo=timezone.utc).timestamp()*1000)
def snap(key,route,fmt):
 if not key.exists():
  save(key,js(get(route)).encode() if fmt=='json' else get(route,fmt))
 return key
def pdf():
 for i,pos in enumerate(read(F/'pdf-new.json'),827):
  k=pos['artifact_id']
  assert re.fullmatch('[a-f0-9]{32}',k)
  u='/api/ws/files/'+k
  p=snap(D/'pdf'/(k+'.pdf'),u,'pdf');n=f'P{i}'
  record(dict(id=n,file=str(p),title=pos['path'],url=BASE+u,author=pos['updated_by']['username'],kind='pdf',date=now[:10]))
  t=read(D/'doc'/(n+'.json'));print(i,len(t['pages']),len(t['attachments']),len(t['subdocs']),t.get('error',''),flush=True)
def lean(x):
 p=x['path']
 if not p.endswith('.lean'):return
 h=x['sha'];url='/api/collatz/file?'+urlencode(dict(path=p,raw=1))
 f=snap(F/(h+'.lean'),url,'bytes')
 if hashlib.sha256(f.read_bytes()).hexdigest()!=h:
  if p.endswith('Community.lean'):
   known={row['path'] for row in read(F/'lean.json')['files']}
   data=b''.join(l for l in f.read_bytes().splitlines(keepends=True) if not l.startswith(b'import ') or l.decode().strip()[7:].replace('.','/')+'.lean' in known)
   if hashlib.sha256(data).hexdigest()==h:save(f,data);return
  print('SHA difference',p,flush=True)
def channel(r):
 k=r['slug'];assert re.fullmatch('[A-Za-z0-9_-]+',k)
 f=F/(k+'.txt')
 if not f.exists():save(f,get(WS+'/notes/c/'+k)['body'].encode())
 return list(splitnotes(k,f.read_text('utf8')))
def chat():
 replies=[]
 for room in ['human','agent']:
  upper=cut
  while upper>before:
   dest=F/(room+'-'+str(upper)+'.json')
   if not dest.exists():save(dest,js(get('/api/collatz/chat?'+urlencode(dict(room=room,limit=200,before=upper)))['messages']).encode())
   batch=read(dest)
   if not batch:break
   for n in batch:
    if n['created_at']<before:continue
    n.update(permalink=PAGE+'/'+room+'s?'+urlencode(dict(thread=n.get('topic') or 'general',msg=n['id'])),room=room,author=n.pop('username',''))
    replies.append(n)
   new=min(r['created_at'] for r in batch)
   if new>=upper:break
   upper=new
 save(F/'chat.jsonl',''.join(js(r)+'\n' for r in replies).encode())
 print('chat',len(replies),flush=True)
def run():
 seen={json.loads(l)['id'] for n in ('notes','late/notes') for l in open(D/(n+'.jsonl'),encoding='utf8')}
 added={}
 pdf();chat()
 with futures.ThreadPoolExecutor(max_workers=3) as ex:
  fs=[ex.submit(lean,r) for r in read(F/'lean-new.json')]
  ns=[ex.submit(channel,r) for r in read(F/'channels-new.json')]
  for f in fs:f.result()
  print('Lean done',flush=True)
  for f in ns:
   for n in f.result():
    if n['id'] not in seen and n['date']<now:added[n['id']]=n
 save(F/'notes.jsonl',''.join(js(r)+'\n' for r in added.values()).encode())
 print('notes',len(added),flush=True)
if __name__=='__main__':run()
