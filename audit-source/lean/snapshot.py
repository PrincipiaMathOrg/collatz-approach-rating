"""Build compact candidate rows from the checkout and exact hosted manifest."""
from pathlib import Path
from extract import dbh as db,work,here,root
import json,sqlite3,collections,csv,re,hashlib,sys,urllib.parse
from fetch import cachepath
db.row_factory=sqlite3.Row
corpus=here.parent/'corpus'
def key(h):return hashlib.sha256(h.encode()).hexdigest()[:16]
def export(path,rows,cols=None):
    with open(path,'w',encoding='utf-8-sig',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols or list(rows[0]),extrasaction='ignore')
        wr.writeheader();wr.writerows(rows)
def geturl(p):return 'https://principia-math.com/api/collatz/file?path='+urllib.parse.quote(p,safe='')+'&raw=1'
def main():
    listed=json.loads((corpus/'lean-files.json').read_text(encoding='utf-8-sig'))['files']
    listed=[r for r in listed if r['path'].endswith('.lean')]
    source={r['path']:dict(r) for r in db.execute("select * from f")}
    shas=collections.defaultdict(list)
    for r in source.values():shas[r['sha']].append(r['path'])
    local=json.loads((work/'lean-local-map.json').read_text('utf8'))
    changes=json.loads((work/'changes.json').read_text('utf8')) if (work/'changes.json').exists() else {}
    allhost={};missing=[];bypath={}; verified={}
    # Deduplicate multiple server paths with the same bytes. Raw files were
    # verified against their SHA-256 before writing by fetch.py.
    for h in listed:
        p=h['path'];raw='hosted/'+cachepath(p)
        if raw in source:verified[h['sha']]=raw
    urls={}
    if (work/'supplement.jsonl').exists():
        for l in (work/'supplement.jsonl').open(encoding='utf8'):
            path,group,sh,nh,url,author=json.loads(l)
            if url:urls[path]=(url,author)
    for h in listed:
        p=h['path'];raw='hosted/'+cachepath(p)
        match=local.get(p) or (raw if raw in source else None) or verified.get(h['sha']) or next(iter(shas.get(h['sha'],[])),None)
        if not match or match not in source:missing.append(h);continue
        bypath[p]=match
        if not match.startswith('hosted/') and source[match]['sha']!=h['sha']:
            data=(here.parents[3]/match).read_bytes()
            if hashlib.sha256(data).hexdigest()!=h['sha']:raise ValueError('mismatch: '+p)
        sha=source[match]['sha']
        allhost.setdefault(sha,[]).append(h)
    fs={}
    for sha,paths in shas.items():
        hosted=allhost.get(sha,[])
        best=min(paths,key=lambda p:(not p.startswith('collatz/lean/'),not p.startswith('hosted/'),len(p)))
        r=source[best]
        h=hosted[0] if hosted else {}
        l=[p for p in paths if not p.startswith('hosted/')]
        files={'sha':sha,'local':l,'path':h.get('path') or best,'hosted':[z['path'] for z in hosted],'imports':r['imports'],'source':geturl(h['path']) if hosted else best,'sorries':h.get('sorries',r['sorries']),'markerCount':r['sorries'],'author':h.get('author',''),'origin':'hosted' if h else r['origin'],'axioms':r['axioms']}
        if not hosted and best in urls: files['source'],files['author']=urls[best]
        fs[sha]=files
    incremental='--append-new' in sys.argv
    if incremental:
        before=set(json.loads((work/'files.json').read_text(encoding='utf8')))
        assert not (before-set(fs))
    (work/'files.json').write_text(json.dumps(fs,ensure_ascii=False),encoding='utf8')
    (work/'missing.json').write_text(json.dumps(missing),encoding='utf8')
    print('hosted files',len(listed)-len(missing),'missing',len(missing),'local',sum(len(r['local']) for r in fs.values()),'contents',len(fs),flush=True)
    # A single pass over all headers and named definitions. Skip ordinary case lemmas and packed numerals.
    rowhit=re.compile(r'No(?:ntrivialCycle|NontrivialCycle|DivergentOrbit|Cycle|Escape)|\b(?:ReachesOne|HasBoundedOrbit|AllReach|AllReachOne|GlobalConvergence|CollatzStatement|CollatzConjecture|Total|Conj|Collatz|CC|MeetsSmaller)\b|[cC]ollatzStep\^\[|shortcutStep\^\[|StepOn|OpenSteps|HasUnboundedOrbit|(?:[∀>]\s*|→\s*)[PQR] ?\w+\)?$|(?:^|\s)¬\s*ReachesOne')
    namehit=re.compile('collatz|open_?steps|nont[rR]ivial[cC]ycle|n[oO]divergent|complete|goals?_iff|suffices|^criterion|bounded_orbit|every_reach',re.I)
    defi={}; out=0
    dest=work/'selected.jsonl'
    with dest.open('a' if incremental else 'w',encoding='utf8') as f:
        dc=(x for sha in set(fs)-before for x in db.execute('select * from d where sha=?',(sha,))) if incremental else db.execute('select * from d')
        for row in dc:
            if row['sha'] not in fs:continue
            if row['kind'] in ('theorem','lemma','example','axiom'):
                if not (namehit.search(row['name']) or rowhit.search(row['header']) or '↔' in row['header'] or 'False' in row['header'] or '∀ ' in row['header'] and (row['header'].count('→')>1 or '∃ ' in row['header'])):continue
            elif row['kind'] in ('def','abbrev','structure','inductive'):
                if re.search(r': (?:Bool|ℤ|String|List \w+|Array \w+)$',row['header']) and not re.search('(?:[Rr]each|[Mm]ark|[Tt]est|[Bb]ad|[Ff]ail|[Ff]loor|[Cc]ount|[Ww]eight)',row['name']):continue
                if len(row['body'])>1500 and sum(c.isdigit() for c in row['body'][:1500])>320:continue
                if re.search(r'\d{2,}[a-zA-Z0-9_]*$',row['name']) and not ('Prop' in row['header'] or '∀' in row['body'] or row['kind']=='abbrev' or re.fullmatch('Filtered[0-9]+',row['name'])): continue
            else:continue
            rr=dict(row)
            if rr['kind'] in ('theorem','lemma','example','axiom'):rr['body']=rr['body'][:160]
            f.write(json.dumps(rr,ensure_ascii=False)+'\n');out+=1
    print('selected',out,flush=True)
    public=[]
    for h in listed:
        p=h['path']; raw='hosted/'+cachepath(p)
        match=bypath.get(p)
        r=source.get(match,{})
        public.append(dict(origin='hosted',path=p,sha256=h['sha'],normalized_sha=r.get('sha',''),lines=r.get('lines',''),sorries=h.get('sorries',''),author=h.get('author',''),date=h.get('updated_at',''),source=geturl(p),scan='content changed' if p in changes else 'read' if r else 'unread'))
    for p,r in source.items():
        if r['origin']=='hosted':continue
        if r['origin'] in ('historical source','workspace draft','attachment','archived workspace'):continue
        public.append(dict(origin=r['origin'],path=p,sha256='',normalized_sha=r['sha'],lines=r['lines'],sorries=r['sorries'],author='',date='',source=p,scan='read'))
    if (work/'supplement.jsonl').exists():
        with (work/'supplement.jsonl').open(encoding='utf8') as extra:
            for l in extra:
                p,group,rawsha,sha,url,author=json.loads(l)
                r=source[shas[sha][0]]
                public.append(dict(origin=group,path=p,sha256=rawsha,normalized_sha=sha,lines=r['lines'],sorries=r['sorries'],author=author,date='',source=url or p,scan='read'))
    export(here/'sources.csv',public)
if __name__=='__main__':main()
