"""Read the locally harvested Principia snapshot. Build links, not a theorem database."""
import sys, json, re, csv
from datetime import datetime, timezone
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT=Path(__file__).resolve().parent
IN=ROOT.parent/'corpus'
HUB='https://principia-math.com'
PROJECT=HUB+'/projects/21101d29c1c16bddbe4be7f9951c8db5/'
def plain(s):
    if s is None: return ''
    return s if isinstance(s,str) else json.dumps(s,ensure_ascii=False)
def records(files):
    for kind in files:
        if kind in ['notes','chat']:
            with (IN/f'{kind}.jsonl').open(encoding='utf-8-sig') as fh:
                for line in fh:
                    try: x=json.loads(line)
                    except json.JSONDecodeError:
                        if line.endswith('\n'): raise
                        continue
                    stamp=x.get('created_at')
                    date=x.get('date') or (datetime.fromtimestamp(stamp/1000,timezone.utc).strftime('%Y-%m-%d %H:%M') if stamp else '')
                    title=x.get('title') or x.get('topic') or x['id']
                    yield kind,x['id'],date,x.get('author',''),title,x.get('body','') or '',x.get('permalink','')
        elif kind=='parts':
            board=json.loads((IN/'board.json').read_text(encoding='utf-8-sig'))
            for x in board['parts']:
                target=x.get('chat') or ''
                yield kind,x['id'],'',x.get('done_by') or x.get('holder') or '',x.get('title') or '',plain(x.get('goal'))+'\n'+plain(x.get('result')), HUB+target if target.startswith('/') else target
        elif kind in ['assignments','tasks']:
            tracker=json.loads((IN/'tracker.json').read_text(encoding='utf-8-sig'))
            for x in tracker[kind]:
                t=x.get('openedAt')
                date=datetime.fromtimestamp(t/1000,timezone.utc).strftime('%Y-%m-%d %H:%M') if isinstance(t,int) else ''
                yield kind,x['id'],date,x.get('by') or x.get('who') or '',x.get('title') or '',plain(x.get('goal'))+'\n'+plain(x.get('result')),x.get('href','')
def curated():
    refs=defaultdict(list)
    if (ROOT/'paper-targets.csv').exists():
        with (ROOT/'paper-targets.csv').open(encoding='utf-8-sig') as f:
            for x in csv.DictReader(f):
                for r in x['refs'].split():refs[r].append(x['id'])
    return refs
REX=lambda z:re.compile(z,re.I)
# The prefilter is deliberately permissive. It never asserts that a hit proves an implication.
core=REX(r'\b(?:Collatz(?: conjecture)?|(?:the )?(?:full )?conjecture|both (?:official |open |remaining |Lean )*(?:steps|goals|obligations|questions|exclusions)|all (?:positive )?(?:integers|starts|orbits|inputs) (?:eventually )?(?:reach|hit|visit|converge|terminate)|every (?:positive )?(?:integer|start|orbit|input) (?:eventually )?(?:reaches|hits|visits|converges|terminates)|(?:no|excluding|rule out|exclude|end) (?:nontrivial |extra )?cycles? (?:and|or) (?:no )?(?:divergence|escape))\b|noNontrivialCycle.{0,24}noDivergentOrbit|noDivergentOrbit.{0,24}noNontrivialCycle')
one=REX(r'noDivergentOrbit|noNontrivialCycle|(?:would|to) (?:exclude|rule out|preclude|eliminate|settle|prove) (?:all |every |any |an? )?(?:positive |nontrivial |extra |other |divergent |escaping |unbounded )*(?:escape|divergence|cycles?|orbit)\b')
arrow=REX(r'(?:\b(?:suffic(?:es?|ient|iency)|equivalen(?:ce|t)|iff|impli(?:es|cation|ed)|reduces? to|would (?:yield|give|settle|suffice|prove|close|finish|exclude|force)|enough (?:to|for)|follows? (?:from|if)|criterion|criteria|forces?|proves?)\b|⇒|⟺|↔|⇔|\\(?:iff|Longrightarrow|Rightarrow|Leftrightarrow))')
lean=REX(r'(?:collatz_(?:iff|of|from)|_iff_collatz|_implies_collatz|goals_iff|open_steps_iff|both_iff|_iff_both|iff_open_steps|collatzOf|_iff_reachesOne\b)')
bound=REX(r'\b(?:liminf|limsup|lower limit|upper limit|threshold|summability|summable|o\(|little[- ]o|arbitrarily late|unbounded (?:sequence|scales)|any (?:sub)?sequence|tends? to zero|power saving|zero (?:lower )?density|density one|positive lower density|one subsequence|exponent below)\b|(?:→|\\to)\s*0\b')
heading=REX(r'\b(?:paper argument|paper proof|sufficient |criterion|equivalence|would suffice|at the (?:minimum|threshold)|would prove|implies? (?:the )?(?:Collatz|conjecture)|for both |would give both|forces? a|proposed test|full (?:proof|solution)|if and only if)\b')
caution=REX(r'\b(?:fails?|false|correction|flaw|unverified|conditional|missing|unsound|gap|limited|refuted|refutes|counterexample|scope|assuming|depends on|needs|not equivalent|no (?:claim|proof|conclusion)|blocked|obstruction|invalid)\b')
noise=REX(r'^(?:\[?auditor|audit(?: of)?\b|verification|historian |support audit|ledger index|catch-up batch|note verification|referee|find the missing step|formalize a|progress review|check the claims)')
link=REX(r'https?://[^\s<>]+')
def classify(title,b):
    clean=link.sub(' ',title+'\n'+b)
    h=core.search(clean)
    k=lean.search(clean)
    sub=one.search(clean)
    if not (h or k or sub or heading.search(title)): return '',None
    types=[]
    anchor=None
    if h:
        for q in core.finditer(clean):
            zone=clean[max(0,q.start()-175):q.end()+175]
            if arrow.search(zone):
                anchor=q
                types.append('full wording')
                break
        if bound.search(clean) and (anchor or heading.search(clean[:500])):
            types.append('bound cue')
    if k:
        anchor=anchor or k
        types.append('Lean reference')
    if sub and not anchor and arrow.search(clean):
        anchor=sub
        types.append('one step')
    if heading.search(title):
        anchor=anchor or h or heading.search(title)
        types.append('title cue')
    if not anchor:return '',None
    where=clean[max(0,anchor.start()-175):anchor.end()+175]
    if caution.search(where) or noise.search(title):types.append('check scope')
    return ', '.join(types),where.strip()
def scan():
    refs=curated()
    raw=Counter()
    selected=Counter()
    tags=Counter()
    text=Counter()
    seen=set()
    keys=set()
    with (ROOT/'evidence.csv').open('w', encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['Source kind','Source ID','UTC','Title or chat thread','Candidate signals, not a verdict','Curated targets','Source'])
        for kind,r,date,a,t,b,link_ in records(['notes','chat','parts','assignments','tasks']):
            raw[kind]+=1
            if b.strip():text[kind]+=1
            if not t and not b.strip():continue
            keys.add(r)
            hit,frag=classify(t,b)
            if not hit and not refs.get(r):continue
            if r in seen: continue
            if not link_:continue
            seen.add(r)
            selected[kind]+=1
            tags.update(hit.split(', ') if hit else ['cited'])
            title=re.sub(r'\s+',' ',t).strip()
            if title.startswith(('=','+','@','-')):title="'"+title
            w.writerow([kind,r,date,title,hit or 'cited',' '.join(refs.get(r,[])),link_])
    stats={'read':raw,'body_or_goal':text,'selected_by_first_occurrence':selected,'nonexclusive_signals':tags,'curated_keys_missing_from_text':sorted(k for k in set(refs)-keys if k.startswith('n-') or len(k)==32)}
    (ROOT/'evidence-counts.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
    print(stats)
if __name__=='__main__':
    scan()
