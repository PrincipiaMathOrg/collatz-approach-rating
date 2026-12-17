"""Read only. Populate a hash-checked cache of hosted Lean sources missing locally.
Requires requests. Uses two sequential HTTP sessions, pauses on overload and can resume.
Only files from the public manifest are fetched, from the named project file endpoint.
"""
from pathlib import Path, PurePosixPath
import threading, requests, json, time, concurrent.futures as futures, sqlite3, re, hashlib, random, sys, csv
here=Path(__file__).resolve().parent
root=here.parents[2]
corpus=here.parent/'corpus'
out=corpus/'lean'
out.mkdir(exist_ok=True)
scratch=here/'scratch';scratch.mkdir(exist_ok=True)
files=json.loads((corpus/'lean-files.json').read_text('utf-8-sig'))['files']
files=[r for r in files if r['path'].endswith('.lean') or r['path']=='LEDGER.md']
def cachepath(path):
    # Both case variants exist on the server. Preserve both on Windows.
    if path=="Collatz/Community/Ledger/AbstractMdpSoundness.lean":
        return "_case/"+path
    return path
def H(data):return hashlib.sha256(data).hexdigest()
def trim_imports(data):
    valid={x['path'] for x in files}
    return ''.join(r for r in data.decode('utf8').splitlines(keepends=True)
                   if not r.startswith('import ') or r.strip()[7:].replace('.','/')+'.lean' in valid).encode()
def dest(path):
    path=cachepath(path)
    base=PurePosixPath(path)
    if base.is_absolute() or '..' in base.parts or ':' in path or '\\' in path: raise ValueError(path)
    actual=(out/path).resolve()
    if not actual.is_relative_to(out.resolve()):raise ValueError(path)
    return actual
def priority(x):
    p=x["path"]; stem=PurePosixPath(p).stem
    if p.endswith('LEDGER.md'): return -3
    if re.search('Equiv|Crit[ei]|Iff|Reasons|Only|Closure|Final|Universe|Density|Smallness|Liminf|Conjecture|Rank|Descent|Minimum|Converge|Residual|TwoBranch|Reaches|Sufficient|Reduction|EndToEnd|Full|OpenStep|Collatz|Transfer|Necessary|Targets|Suffices|Joint.*(?:Step|Gap|Open)|Threshold|Emptiness|Escape|Cycle',stem):return -2
    if re.search('Table|Rows?[0-9]{2,}$|Page|Block|Chunk|Layer|Data[0-9]*$|\\d{3}$|Join\\d|Cert\\d|J\\d+$|[A-Z]\\d+R\\d+|Part[0-9]+$',stem):return 3
    if re.search(r'(?:[a-zA-Z]{1,8}\d|\d+$)',stem):return 1
    return 0
def plan():
    src={}; cache={}; known={}
    if (scratch/'decls.sqlite').exists():
        con=sqlite3.connect(scratch/'decls.sqlite',timeout=30)
        for p,sha in con.execute("select path,sha from f where origin!='hosted'"):
            known.setdefault(sha,p)
        con.close()
    for r in files:
        p=r['path']; h=r['sha']; loc=root/'lean'/p
        f=dest(p)
        if h in known: src[p]=known[h]; continue
        if f.is_file() and H(f.read_bytes())==h: src[p]='hosted/'+p; continue
        if loc.is_file():
            data=loc.read_bytes()
            if H(data)==h or H(data.replace(b'\r\n',b'\n'))==h:
                src[p]='collatz/lean/'+p;continue
        if h in cache:continue
        cache[h]=r
    (scratch/'lean-local-map.json').write_text(json.dumps(src),encoding='utf-8')
    targets=sorted(cache.values(),key=lambda x:(priority(x),-x["updated_at"],x["size"]))
    print('listed',len(files),'local or cached',len(src),'download',len(targets),'expected chars',sum(x['size'] for x in targets),flush=True)
    return targets
th=threading.local(); lock=threading.Lock(); until=0
def get(r):
    global until
    p=r['path']; goal=dest(p); expected=r['sha']
    if not hasattr(th,'s'):
        th.s=requests.Session(); th.s.headers.update({'User-Agent':'Principia Collatz closure atlas (read-only project review https://principia-math.com/)'})
    for n in range(5):
        pause=max(until-time.monotonic(),0)
        if pause>0: time.sleep(pause+random.random())
        start=time.monotonic()
        try:
            u=th.s.get('https://principia-math.com/api/collatz/file',params={'path':p,'raw':1},timeout=(8,32))
            if u.status_code==200:
                data=u.content;sha=H(data)
                if p=='Collatz/Community.lean' and sha!=expected:
                    # The import-only file changes every time someone lands.
                    # Restore an earlier manifest only on an exact hash match.
                    orig=trim_imports(data)
                    if H(orig)==expected:data=orig;sha=expected
                if sha!=expected:
                    return (p,'changed',sha,len(data))
                goal.parent.mkdir(exist_ok=True,parents=True);tmp=goal.with_suffix(goal.suffix+'.tmp')
                tmp.write_bytes(data);tmp.replace(goal)
                time.sleep(max(0,0.14-(time.monotonic()-start)))
                return(p,'ok',sha,len(data))
            error='HTTP '+str(u.status_code)
            if u.status_code==404:return(p,'missing','',0)
            if u.status_code in (429,502,503,504):
                retry=u.headers.get('Retry-After','0')
                with lock:until=max(until,time.monotonic()+max(5+2**n,int(retry) if retry.isdigit() else 0))
            if u.status_code in (401,403):return(p,'forbidden','',0)
        except requests.RequestException as e: error=str(e)[:100]
        time.sleep(1+2**n)
    return(p,error,'',0)
def main():
    todo=plan(); start=time.monotonic(); ok=0; bad=0; amount=0
    with (scratch/'retrieval.tsv').open('a',encoding='utf-8',newline='') as t, futures.ThreadPoolExecutor(max_workers=2) as pool:
        writer=csv.writer(t,delimiter='\t')
        for i,rec in enumerate(pool.map(get,todo),1):
            writer.writerow(rec)
            if rec[1]=='ok':ok+=1;amount+=rec[3]
            else:bad+=1;print(rec,flush=True)
            if i%100==0 or i==len(todo):
                elapsed=time.monotonic()-start
                print(i,'/',len(todo),'ok',ok,'bad',bad,'bytes',amount,'s',round(elapsed),'ETA(s)',round(elapsed/i*(len(todo)-i)),flush=True)
                t.flush()
if __name__=='__main__':main()
