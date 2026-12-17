"""Local private search cache for audit use. Public report has only math and source pointers."""
from documents import *
import sqlite3, csv
db=sqlite3.connect(D/'sources.sqlite')
def put(key,kind,title,body,url,author='',loc='',date='',meta=''):
 if not isinstance(key,str) or not key:return
 db.execute("insert or replace into doc values (?,?,?,?,?,?,?,?,?)",(key,kind,title,body,url,author,str(loc),date,meta))
def raw():
 db.executescript("""CREATE TABLE IF NOT EXISTS doc(id text primary key,kind text,title text, body text,url text,author text,loc text,date text,meta text);create index if not exists k on doc(kind);""")
 for name in ['notes','chat']:
  with (D/(name+'.jsonl')).open(encoding='utf8') as f:
   for line in f:
    n=json.loads(line)
    if name=='notes': put(n['id'],'note',n['title'],n['body'],n['permalink'],n['author'],n['page'],n['date'])
    elif 'body' in n:put(n['id'],n['room'],n.get('topic'),n.get('body') or '',n['permalink'],n['author'],n.get('topic'),str(datetime.fromtimestamp(n['created_at']/1000,timezone.utc))[:16])
  db.commit()
  log('db',name,db.execute('select count(*) from doc').fetchone())
 for path in (D/'pages').glob('*.txt'):
  b=path.read_text(encoding='utf8')
  m=HEADER.search(b)
  if m:b=b[:m.start()]
  if len(b)>150:
   put('page-'+path.stem,'page',path.stem,b,PAGE+'/notes?channel='+path.stem,'','')
 for f in ['board','tracker','graph']:
  board=read(D/(f+'.json'))
  for t in board.get('parts',board.get('tasks',[])):
   if 'id' not in t:continue
   k=t['id']
   if f=='board':v='\n'.join(str(t.get(kind) or '') for kind in ['goal','result','steer','lean_name','lean_file'])
   else:v=js(t)
   put(f+'-'+k,'part' if f=='board' else f,t.get('title',''),v,PAGE+'/harness?part='+k,'',k,'',str(t.get('route')))
 db.commit()
 log('db','pages, parts',db.execute('select count(*) from doc').fetchone())
def pdf():
 db.execute('create table if not exists file(id text primary key, sha text,title text, author text, url text,info text)')
 db.execute('create table if not exists embedded(parent text, sha text,name text,status text,bytes int)')
 db.execute('delete from embedded')
 seen={r[0] for r in db.execute("select id from doc where kind='attachment'")}
 new=[]
 for p in sorted((D/'doc').glob('*.json'),key=lambda p:(not p.name.startswith('P'),p.name)):
  t=read(p);i=t['id'];sha=t.get('sha','')
  a=t.get('author','');title=t['title'];url=t['url']
  att=t.pop('attachments')
  pages=t.pop('pages');sub=t.pop('subdocs');t['n']=len(pages);t['embedded']=len(sub)
  t['size']=sum(len(q) for q in pages)
  t['attachments']=len(att)
  db.execute('insert or replace into file values (?,?,?,?,?,?)',(i,sha,title,a,url,js(t)))
  for pn,b in enumerate(pages,1):put(f'{i}.{pn}','pdf',title,b,url+(f'#page={pn}' if url.startswith('https:') else ''),a,pn,t['date'],sha)
  for j,d in enumerate(sub,1):
   for pn,b in enumerate(d['pages'],1):put(f'{i}.e{j}.{pn}','embedded',title+' › '+d['name'],b,url,a,pn,t['date'],d['sha'])
  for k in att:
   code=k.get('sha') or ''
   db.execute('insert into embedded values(?,?,?,?,?)',(i,code,k['name'],k['status'],k.get('size',0)))
   if k['status']=='text' and code not in seen:
    seen.add(code)
    new.append((code,title+' › '+k['name'],url,a,i,t['date']))
 db.commit()
 log('db','pages',len(new),db.execute("select count(*) from doc where kind='pdf'").fetchone())
 for j,(code,title,url,a,i,date) in enumerate(new):
  p=D/'emb'/(code+'.txt');b=p.read_text(encoding='utf-8')
  put(code,'attachment',title,b,url,a,i,date)
  if j%1000==0:db.commit();log('db','attachment',j,len(new))
 db.commit()
def run():
 for x in sys.argv[1:] or ['raw','pdf']:
  globals()[x]()
 log('db','finished',str(list(db.execute('select kind,count(*) from doc group by kind'))))
if __name__=='__main__':run()
