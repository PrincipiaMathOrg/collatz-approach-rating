"""Read-only lexical catalogue of local & optional hosted Lean. No Lean execution.
Command: python extract.py [directory-with-hosted-project]
A second invocation is incremental, keyed by content hashes.
"""
from pathlib import Path
import sqlite3 as db
import hashlib, re, sys, time, itertools, os
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[2]
work=here/"scratch"
work.mkdir(exist_ok=True)
dbh=db.connect(work/"decls.sqlite")
dbh.executescript("""
pragma journal_mode=wal;
pragma synchronous=normal;
create table if not exists f(path text primary key, origin text, sha text, bytes int, lines int, sorries int, axioms int, imports text, stamp real);
create table if not exists d(sha text, line int, kind text, name text, ns text, header text, vars text, body text, doc text, vis text);
create index if not exists sha_d on d(sha);
""")
TOKEN=re.compile(r'"(?:[^"\\]|\\.)*"|/\-|--[^\n]*|-/')
DASH=re.compile(r'/-|-/')
def clean(s):
    # Replace line/block comments with spaces, preserving line/offset. Strings stay untouched.
    out=[]; i=0; docs=[]
    while m:=TOKEN.search(s,i):
        out.append(s[i:m.start()])
        i=m.end()
        t=m.group()
        if t[0]=='"' or t=='-/': out.append(t); continue
        if t=='/-':
            level=1
            while b:=DASH.search(s,i):
                i=b.end(); level+=1 if b.group()=='/-' else -1
                if level==0: break
            if level>0: i=len(s)
            if s[m.start()+2:m.start()+3]=='-': docs.append((i, ' '.join(s[m.start()+3:i-2].split())[:2000]))
        val=s[m.start():i]
        out.append(re.sub('[^\n]+',lambda m: ' '*len(m.group()),val) if '\n' in val else ' '*len(val))
    out.append(s[i:]); return ''.join(out),docs
cmd=re.compile(r"(?m)^[ \t]*(?:(?:@\[[^\n]*?\])\s*)?(?P<vis>(?:(?:noncomputable|partial|private|protected|public|unsafe|nonrec|meta|scoped|local)\s+)*)"
 r"(?P<kw>theorem|lemma|def|alias|abbrev|structure|inductive|axiom|opaque|instance|example|notation|macro|syntax|elab|mutual|section|namespace|end|set_option|variable|variables|include|omit|#print|#check|#eval|#guard|open|import|export|attribute|universe|initialize|infix|prefix|postfix|deriving)(?=\s|$)")
ident=re.compile(r"(?:[\w'.!?₀-₉ᵃ-ᵛₐ-ₜᵝ-ᵡ]+|«[^»]*»)+")
fmt=lambda s:' '.join(s.split())
brack=re.compile(r'[:(){}⦃⦄⟨⟩\[\]]|(?<!\w)let\b')
def split(s):
    depth=let=0
    for t in brack.finditer(s):
        c=t.group()
        if c in '({[⦃⟨': depth+=1
        elif c in ')}]⦄⟩': depth-=1
        elif depth==0:
            if c=='let': let+=1
            elif c==':' and s.startswith(':=',t.start()):
                if let>0: let-=1
                else: return fmt(s[:t.start()]),s[t.end()+1:]
    return fmt(s),''
BANNED=re.compile(r'(?<![\w.])(?:sorry|admit|sorryAx)(?!\w)')
forbid=re.compile(r'(?m)^\s*(?:private\s+)?axiom\b')
imports=re.compile(r'(?m)^[ \t]*(?:public\s+)?import (.+)$')
def parse(sha,s):
    src,docs=clean(s)
    n=len(src); indices=list(cmd.finditer(src))
    last=0; line=1; sections=[['',[]]]
    meta=[]; didx=0
    for k,m in enumerate(indices):
        b=m.start(); line+=src.count('\n',last,b); last=b
        kw=m['kw']; e=indices[k+1].start() if k+1<len(indices) else n
        chunk=src[m.end():e]
        if kw in {'section','namespace'}:
            a=chunk.partition('\n')[0].strip()
            sections.append([a if kw=='namespace' else '',[]])
        elif kw=='end':
            if len(sections)>1: sections.pop()
        elif kw in ('variable','variables','include','omit'):
            sections[-1][1].append(kw+' '+fmt(chunk)[:1400])
        elif kw in ('lemma','theorem','def','abbrev','axiom','structure','inductive','example','alias','opaque'):
            trimmed=chunk.lstrip()
            name=ident.match(trimmed)
            if kw=='example': name=None
            tname=name.group() if name else '#'+str(line)
            remainder=trimmed[name.end():] if name else trimmed
            ns='.'.join(x[0] for x in sections if x[0])
            while didx<len(docs) and docs[didx][0]<=b: didx+=1
            doc=docs[didx-1][1] if didx and not src[docs[didx-1][0]:b].strip() else ''
            header,body=split(remainder[:50000])
            var=' | '.join(c for x in sections for c in x[1])
            if kw in ('theorem','lemma','example'): body=body[:780]
            else: body=body[:5000]
            meta.append((sha,line,kw,tname,ns,header[:9500],var[:3500],fmt(body),doc,fmt(m['vis'])))
    dbh.executemany("insert into d values(?,?,?,?,?,?,?,?,?,?)",meta)
    return (len(BANNED.findall(src)),len(forbid.findall(src)),' '.join(imports.findall(src)))
def sources(host=None):
    for p in root.rglob('*.lean'):
        r=p.relative_to(root)
        if ('results','closure-atlas')==r.parts[:2] or ('.lake' in r.parts) or '.git' in r.parts: continue
        yield 'collatz/'+r.as_posix(),p,('project' if r.parts[0]=='lean' and r.parts[1] not in ('Erdos1135','FormalConjectures') else 'dependency' if r.parts[0]=='lean' else 'extra')
    if host:
        for p in host.rglob("*.lean"):
            yield "hosted/"+p.relative_to(host).as_posix(),p,'hosted'
def main():
    host=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else None
    old={x[0]:x[1:] for x in dbh.execute("select path,sha,stamp from f where origin in ('hosted','project','dependency','extra')")}
    memo={x[0]:x[1:] for x in dbh.execute('select sha,sorries,axioms,imports from f')}
    if not host: old={k:v for k,v in old.items() if not k.startswith('hosted/')}
    start=time.time(); seen=set(); missing=[]
    for i,(key,p,kind) in enumerate(sources(host),1):
        if i%500==0: print(i,round(time.time()-start,1),key[:90],flush=True); dbh.commit()
        seen.add(key)
        try:
            stamp=p.stat().st_mtime
            if key in old and old[key][1]==stamp: continue
            raw=p.read_bytes()
            s=raw.decode('utf-8-sig',errors='replace').replace('\r\n','\n')
            sha=hashlib.sha256(s.encode()).hexdigest()
            if sha not in memo: memo[sha]=parse(sha,s)
            dbh.execute('insert or replace into f values(?,?,?,?,?,?,?,?,?)',(key,kind,sha,len(raw),s.count('\n')+int(not s.endswith('\n')),*memo[sha],stamp))
        except Exception as ex:
            missing.append((key,str(ex)))
    for key in set(old)-seen:
        dbh.execute("delete from f where path=?",(key,))
    dbh.commit()
    print('Failures',len(missing),missing[:5]); print('Time',round(time.time()-start,2)); print(dbh.execute('select origin,count(*),sum(bytes),count(distinct sha),sum(sorries) from f group by origin').fetchall())
    print(dbh.execute('select kind,count(*) from d where sha in (select sha from f) group by kind').fetchall())
if __name__=='__main__': main()
