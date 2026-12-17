"""Check coverage against the manifest and attachment register. No network use."""
from pathlib import Path
import hashlib, json, csv, collections, sqlite3, sys
here=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def main():
    with (here/'sources.csv').open(encoding='utf-8-sig') as f: table=list(csv.DictReader(f))
    assert all(x['scan']=='read' for x in table)
    rows=[x for x in table if x['origin']=='hosted']
    manifest=json.loads((here.parent/'corpus/lean-files.json').read_text(encoding='utf-8-sig'))['files']
    wanted={x['path']:x['sha'] for x in manifest if x['path'].endswith('.lean')}
    assert {x['path']:x['sha256'] for x in rows}==wanted
    db=sqlite3.connect(here/'scratch/decls.sqlite')
    paths=collections.defaultdict(list)
    for path,sha in db.execute('select path,sha from f'):paths[sha].append(path)
    assert all(x['normalized_sha'] in paths for x in table)
    # The normalized hash is a direct match for LF files. For CRLF or a
    # byte-order mark, verify both the raw bytes and their normalization.
    checks=0
    for r in rows:
        if r['sha256']==r['normalized_sha']: continue
        for p in paths[r['normalized_sha']]:
            if p.startswith('hosted/'):f=here.parent/'corpus/lean'/p[7:]
            else:f=here.parents[3]/p
            if not f.is_file():continue
            b=f.read_bytes()
            if H(b)==r['sha256'] and H(b.decode('utf-8-sig','replace').replace('\r\n','\n').encode())==r['normalized_sha']:break
        else:raise ValueError(r['path'])
        checks+=1
    with (here.parent/'attachment-register.csv').open(encoding='utf-8-sig') as f:
        original=collections.Counter(('attachment/'+x['ID']+'/'+x['Attachment or archive path'],x['SHA-256']) for x in csv.DictReader(f) if x['Attachment or archive path'].endswith('.lean'))
    known_paths={k[0] for k in original}
    with (here.parent/'supplement-register.csv').open(encoding='utf-8-sig') as f:
        for x in csv.DictReader(f):
            p='attachment/'+x['ID']+'/'+x['Archive path']
            if p.endswith('.lean') and p not in known_paths:original[(p,x['SHA-256'])]+=1
    recorded=collections.Counter((x['path'],'' if (x['path'],'') in original else x['sha256']) for x in table if x['origin']=='attachment')
    if original!=recorded:
        print(len(original-recorded), 'newer omissions',len(recorded-original),'renamings or removals')
        print((original-recorded).most_common(3));print((recorded-original).most_common(3))
        raise ValueError('attachment register changed')
    print('Manifest',len(wanted),'including',checks,'separately confirmed original byte forms. Attachments',sum(recorded.values()),'origins',dict(collections.Counter(r['origin'] for r in table)))
    if (here/'candidates.csv').exists():
        with (here/'candidates.csv').open(encoding='utf-8-sig') as f:cs=list(csv.DictReader(f))
        ci={r['id'] for r in cs};assert len(ci)==len(cs)
        assert all(r['parent'] in ci for r in cs if r['parent'])
        assert all(r['normalized_sha'] in paths and r['statement'].strip() and r['line'] for r in cs)
        print('Candidates',len(cs),'parents',sum(bool(r['parent']) for r in cs))
if __name__=='__main__':main()
