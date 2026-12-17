"""Source-level checks for theorem provenance. Not a proof build or dependency checker."""
from pathlib import Path
from collections import defaultdict, Counter
import csv,json,re,hashlib
here=Path(__file__).resolve().parent
fs=json.loads((here/'scratch/files.json').read_text(encoding='utf8'))
with (here/'candidates.csv').open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
source={p.removesuffix('.lean').replace('/','.'):r for r in fs.values() for p in r['hosted']}
checkout={p.removeprefix('collatz/lean/').removesuffix('.lean').replace('/','.'):r for r in fs.values() for p in r['local'] if p.startswith('collatz/lean/')}
def names(ledger):
    token=re.compile(r"[\w'.]+\b")
    found=defaultdict(set)
    # Catalogue text is not uniform. Only link a fully identifiable name
    # or a shorthand from the same slash-separated field.
    for no,line in enumerate(ledger.read_text(encoding='utf-8-sig').splitlines(),1):
        if not line.startswith('|'):continue
        a=re.match(r'^\|\s*(?:\d+\s*\|\s*)?' + chr(96) + r'([^' +chr(96)+ r']+)',line)
        if not a:continue
        current=''
        for term in a[1].split(' / '):
            m=token.match(term.strip())
            if not m:continue
            k=m[0].removeprefix('CollatzConjecture.')
            if '.' in k:
                current=k.split('.')[0]+'.'
                found[k].add(no)
            elif current:found[current+k].add(no)
            else:found[k].add(no)
    return found
def chase(path,graph=source):
    todo=[path.removesuffix('.lean').replace('/','.')];seen=set();outside=set();issues={}
    while todo:
        k=todo.pop()
        if k in seen or k in outside:continue
        if k not in graph:
            outside.add(k)
            continue
        seen.add(k);v=graph[k]
        if v['sorries'] or v['axioms']:issues[k]=(v['sorries'],v['axioms'])
        todo.extend(v['imports'].split())
    return len(seen),','.join(sorted(issues)),','.join(sorted(v for v in outside if v.startswith('Collatz'))),len(outside)
def main():
    local=names(here.parents[2]/'lean/LEDGER.md');hosted=names(here.parent/'corpus/lean/LEDGER.md')
    info={};cnt=Counter();fallback={};mixed=checkout|source
    lines=lambda m,s:' '.join(str(n) for n in sorted(m.get(s,())))
    with (here/'crosscheck.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['id','title','line','source_type','hosted_modules_seen','hosted_modules_containing_possible_holes_or_axioms','unresolved_Collatz_imports','external_or_unresolved_import_count','local_ledger_lines','hosted_ledger_lines','path','including_local_fallback_module_count','including_local_fallback_open_markers','remaining_unresolved_Collatz_imports'])
        for r in rows:
            s=r['title'].removeprefix('CollatzConjecture.')
            a=b=c=d=e=g=h=''
            if r['source_type']=='hosted':
                p=r['path']
                if p not in info:info[p]=chase(p)
                a,b,c,d=info[p];cnt[(r['scope'],'graph with markers' if b or c else 'no project marker found')]+=1
                if c:
                    if p not in fallback:fallback[p]=chase(p,mixed)
                    e,g,h,_=fallback[p]
            if s in local:cnt[r['scope'],'local name hit']+=1
            if s in hosted:cnt[r['scope'],'hosted name hit']+=1
            w.writerow([r['id'],r['title'],r['line'],r['source_type'],a,b,c,d,lines(local,s),lines(hosted,s),r['path'],e,g,h])
    print('Hosted roots',len(info),cnt)
if __name__=='__main__':main()
