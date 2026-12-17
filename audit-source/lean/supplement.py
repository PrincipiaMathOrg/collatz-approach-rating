"""Index Lean in paper and ZIP attachments plus historical and workspace drafts.
Inputs are inert text. ZIP entries are read in memory by exact name, never executed.
"""
from extract import dbh as c, work, root, here, parse
from pathlib import Path
import csv, re, hashlib, json, time, zipfile, collections, sys, sqlite3
corpus=here.parent/'corpus'
pub=here.parent
H=lambda b:hashlib.sha256(b).hexdigest()
ledger={r[0]:r[1:] for r in c.execute('select sha,sorries,axioms,imports from f')}
known=set(ledger)
memo={}
rows=[]
t=time.monotonic()
def record(path,group,data,sha='',url='',author=''):
    if sha in memo:
        rows.append((path,group,sha,memo[sha],url,author));return
    if not sha: sha=H(data)
    if H(data)!=sha:
        text=data.decode('utf-8-sig','replace')
        if H(text.encode())!=sha and H(text.replace('\r\n','\n').encode())!=sha: print('Decoded attachment differs from raw source',path[:160],flush=True)
    text=data.decode('utf-8-sig','replace').replace('\r\n','\n')
    h=H(text.encode())
    memo[sha]=h
    rows.append((path,group,sha,h,url,author))
    if h not in known:
        if h not in ledger:
            ledger[h]=parse(h,text)
        c.execute("insert or replace into f values(?,?,?,?,?,?,?,?,?)",(path,group,h,len(data),text.count('\n')+int(not text.endswith('\n')),*ledger[h],0))
        known.add(h)
def main():
    for child in root.parent.iterdir():
        if child.name in {root.name,'.git','.lake','node_modules'} or child.name.startswith('.'):continue
        for p in child.rglob('*.lean') if child.is_dir() else [child]:
            if p.suffix!='.lean' or any(a in p.parts for a in ('.git','.lake','node_modules')):continue
            data=p.read_bytes()
            if re.search(r'(?:[Cc]ollatz|ReachesOne|NoNontrivialCycle|NoDivergentOrbit|Row314|MeetsSmaller|TriplingAgreement)',data.decode('utf8','replace')):
                record(p.relative_to(root.parent).as_posix(),'workspace draft',data)
    for l in (corpus/'history.jsonl').open(encoding='utf-8-sig'):
        r=json.loads(l)
        if r['title'].endswith('.lean'):record('history/'+r['title'],'historical source',r['body'].encode(),url=r['url'])
    with (pub/'paper-register.csv').open(encoding='utf-8-sig') as f:
        pdf={r['ID']:r for r in csv.DictReader(f)}
    reg=pub/'attachment-register.csv'
    with reg.open(encoding='utf-8-sig') as f, zipfile.ZipFile(root/'results/tripling-budget/astra-handoff/collatz-local-lean-sources.zip') as bundle:
        for row in csv.DictReader(f):
            name=row['Attachment or archive path']
            if not name.endswith('.lean'):continue
            if len(rows)%1000==0:print(len(rows),len(memo),len(known),round(time.monotonic()-t,1),flush=True);c.commit()
            key=row['ID'];path='attachment/'+key+'/'+name
            sha=row['SHA-256']
            if row['Status']=='text':
                data=b'' if sha in memo else (corpus/'emb'/(sha+'.txt')).read_bytes()
            elif row['Status']=='oversize' and name.startswith('collatz-local-lean-sources.zip!'):
                data=bundle.read(name.partition('!')[2])
            else:
                print('unread',key,name);continue
            src=pdf.get(key,{})
            record(path,'attachment',data,sha,src.get('Source',''),src.get('Account or location',''))
    extras()
def extras():
    if not rows:
        for s in (work/'supplement.jsonl').open(encoding='utf8'):
            rr=json.loads(s);rows.append(rr);memo[rr[2]]=rr[3]
    prior={a[0] for a in rows}
    with (pub/'paper-register.csv').open(encoding='utf-8-sig') as f:
        pdf={r['ID']:r for r in csv.DictReader(f)}
    with (pub/'attachment-register.csv').open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            name=row['Attachment or archive path'];key=row['ID'];sha=row['SHA-256']
            if not name.lower().endswith('.lean'):continue
            path='attachment/'+key+'/'+name
            if path in prior:continue
            if row['Status']!='text':raise ValueError('check new archive member '+path)
            data=b'' if sha in memo else (corpus/'emb'/(sha+'.txt')).read_bytes()
            src=pdf.get(key,{})
            record(path,'attachment',data,sha,src.get('Source',''),src.get('Account or location',''))
    con=sqlite3.connect((corpus/'sources.sqlite').as_uri()+'?mode=ro',uri=True)
    with (pub/'supplement-register.csv').open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            name=row['Archive path'];key=row['ID'];sha=row['SHA-256']
            if not name.lower().endswith('.lean'):continue
            path='attachment/'+key+'/'+name
            if path in prior:continue
            url,author=con.execute('select url,author from file where id=?',(key,)).fetchone()
            data=b'' if sha in memo else con.execute('select body from doc where id=?',(sha,)).fetchone()[0].encode()
            record(path,'attachment',data,sha,url,author)
    # The retired area includes its own Round 52 challenge. Keep this
    # separate from the official full-conjecture challenge in the manifest.
    if (corpus/'otherlean.json').exists():
        with (here/'archive.csv').open('w',encoding='utf-8-sig',newline='') as o:
            wr=csv.writer(o);wr.writerow(['path','type','embedded_lean','bytes','sha256','file_id','source'])
            for r in json.loads((corpus/'otherlean.json').read_text(encoding='utf-8-sig'))['files']:
                path='archive/'+r['path'];data=r['body'].encode()
                url='https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/forge'
                entries=[]
                if path.endswith('.lean'):entries.append((path,data))
                if path.endswith('.json'):
                    obj=json.loads(r['body'])
                    if isinstance(obj,dict):
                        for k in ('files','sources'):
                            for child in obj.get(k,[]) or []:
                                if isinstance(child,dict) and child.get('path','').endswith('.lean') and child.get('source'):
                                    entries.append((path+'!'+child['path'],child['source'].encode()))
                for p,d in entries:
                    if p not in prior:record(p,'archived workspace',d,url=url)
                wr.writerow([r['path'],Path(path).suffix,len(entries) if not path.endswith('.lean') else 0,len(data),H(data),r['id'],url])
    with (work/'supplement.jsonl').open('w',encoding='utf8') as o:
        for x in rows:o.write(json.dumps(x,ensure_ascii=False)+'\n')
    c.commit()
    print('Rows',len(rows),'hashes',len(memo),'normalized',len(set(memo.values())),'duration',round(time.monotonic()-t,2))
    print(c.execute('select origin,count(*),sum(bytes) from f group by origin').fetchall())
if __name__=='__main__':extras() if '--extras-only' in sys.argv else main()
