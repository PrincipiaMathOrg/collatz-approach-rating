"""Build the offline handoff from an explicit public-output list. No network or archive execution."""
import csv,io,sys,hashlib,zipfile,json,re,posixpath,collections,urllib.parse,html
from pathlib import Path
from guide import txt,read
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parent
assert root==Path.cwd()
target=Path('Collatz-atlas.zip')
exclude={'slate.md','slate2.md','slate3.md','link-audit.csv','review-bounds.csv','review-structural.csv'}
omit_columns={'local/local_candidates.csv':'passage','paper/passages.csv':'Excerpt for review only','paper-passages.csv':'Context for review'}
scripts="""check_sparse.py neighbor.py first_link.py intersection.py ports.py trits.py
lean/dyadic.py lean/request_check.py local/intersection_audit.py local/middle_audit.py local/roster_audit.py local/sparse_audit.py
test_atlas.py build_html.py guide.py print_atlas.py verify_print.py print_index.py""".split()
extra="""index.html atlas-shell.html atlas.css atlas.js First-failure.json First-link-data.json Replay-2828.json
intersection-mask.bin.gz local/middle-mask.bin.gz paper/evidence-counts.json""".split()
volumes=['Collatz-review','All-statements','Quantitative']
csv.field_size_limit(1<<23)
def inputs():
    names=[*scripts,*extra]
    for d in ['.','lean','local','paper']:
        names.extend(f.as_posix() for ext in ['*.md','*.csv'] for f in Path(d).glob(ext) if f.is_file() and f.as_posix() not in exclude)
    for title in volumes:
        names.extend(['output/pdf/'+title+'.pdf','tmp/pdfs/'+title+'-map.json'])
    for name in names:
        p=Path(name)
        assert p.is_file() and p.resolve().is_relative_to(root) and p.resolve().relative_to(root).as_posix()==name
        assert not re.search(r'(?:^|/)(corpus|scratch|__pycache__)(?:/|$)',name)
    assert len(set(s.lower() for s in names))==len(names)
    return sorted(names)
def check_links(names):
    names=set(names)
    def check(loc,link,allow_external=False):
        if link.startswith(('https://','http://','#','mailto:')):return
        q=posixpath.normpath(posixpath.join(posixpath.dirname(loc),urllib.parse.unquote(link.split('#')[0])))
        if q.startswith('../') and allow_external:
            assert Path(q).exists(),(loc,q)
            return
        assert q in names,(loc,link,q)
    for f in names:
        if f.endswith('.md'):
            for q in re.findall(r'\]\(([^) ]+)\)',txt(f)):check(f,q,True)
    t=txt('index.html')
    data=json.loads(t.split('<script id="data" type="application/json">')[1].split('</script>')[0])
    assert len(data['criteria'])==3626 and len(data['ratings'])==50
    for f,x in data['docs'].items():
        assert x['file'] in names
        for a in BeautifulSoup(x['html'],'html.parser').select('a[href]'):
            check('index.html',a['href'],True)
    js=txt('atlas.js').split('function files(){')[1].split('function render()')[0]
    refs=re.findall(r"\['([^']+\.(?:csv|md|pdf|py|json|gz))',",js)
    for u in refs:check('index.html',u)
    print('Packaged links checked',len(data['docs']),'chapters and',len(refs),'downloads',flush=True)
def safe(x):
    if not x:return x
    v=x.lstrip()
    if v and v[0] in '=+-@' and not re.fullmatch(r'-?\d+(?:\.\d+)?',v):return "'"+x
    return x
protected=collections.Counter()
def payload(name):
    raw=Path(name).read_bytes()
    if name.endswith('.csv'):
        omit=omit_columns.get(name)
        fh=io.StringIO(raw.decode('utf-8-sig'),newline='')
        rows=csv.reader(fh)
        hdr=next(rows)
        ignore=hdr.index(omit) if omit else None
        target=io.StringIO(newline='')
        w=csv.writer(target)
        w.writerow([v for j,v in enumerate(hdr) if j!=ignore])
        changed=0
        for i,row in enumerate(rows):
            assert len(row)==len(hdr),(name,i,len(row),len(hdr))
            if ignore is not None:row.pop(ignore)
            out=list(map(safe,row))
            if row!=out:changed+=1
            w.writerow(out)
        if changed or omit:
            raw=target.getvalue().encode('utf-8-sig')
            protected[name]=changed
    if name.endswith(('.json','.csv','.md','.py','.html','.css','.js')):
        for key in (b'-----BEGIN PRIVATE KEY',b'Authorization: Bearer ',b'X-Amz-Credential=',b'X-Amz-Signature=',b'ghp_',b'github_pat_'):
            assert key not in raw,(name,key)
    return raw
def sha(b):return hashlib.sha256(b).hexdigest()
def build():
    names=inputs()
    check_links(names)
    sums={}
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
        for i,n in enumerate(names):
            b=payload(n)
            sums[n]=sha(b)
            z.writestr(n,b)
            if len(b)>5_000_000:print('included',n,len(b),flush=True)
        z.writestr('SHA256SUMS',''.join(sums[k]+'  '+k+'\n' for k in sorted(sums)))
    with zipfile.ZipFile(target) as z:
        assert not z.testzip()
        assert set(z.namelist())==set(sums)|{'SHA256SUMS'}
        for line in z.read('SHA256SUMS').decode().splitlines():
            digest,n=line.split('  ')
            assert digest==sums[n]==sha(z.read(n))
    target.with_suffix('.zip.sha256').write_text(sha(target.read_bytes())+'  '+target.name+'\n',encoding='ascii')
    print('Files',len(sums)+1,'size',target.stat().st_size,'CSVs with changed columns or quote escapes',dict(protected))
if __name__=='__main__':build()
