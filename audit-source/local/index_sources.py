"""Read-only Collatz text index. Run with Python 3.11+ anywhere.
No mathematical checks or builds. All outputs stay beside this script.
"""
from __future__ import annotations
import zipfile,tarfile,hashlib,re,csv,os,json,gzip
from pathlib import Path
from collections import Counter
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[3]
SUFFIXES={
    'manuscript':{'.md','.tex','.org','.rst','.mdx','.drawio','.html','.svg','.template','.original'},
    'code':{'.py','.cpp','.cs','.c','.js','.mjs','.cjs','.ts','.h','.sh','.ps1','.jl','.rs','.inc','.ipynb'},
    'output':{'.txt','.log','.out','.yaml','.csv','.json','.jsonl','.tsv','.sql','.toml','.xml','.dat','.steps','.labels','.bank','.choices','.tree','.cert','.records'},
    'archive':{'.zip','.gz','.tgz'},
    'Lean':{'.lean'},'PDF':{'.pdf'},'visual':{'.png','.gif','.jpg','.jpeg'},
}
TYPES={k:v for v,keys in SUFFIXES.items() for k in keys}
RX={
'full':r'(?:implies?|imply|implying|equivalent to|iff|equivalence (?:to|with)|deduce|derive|forces?|proves?|yields?|suffices? for|to prove|equivalent|solve|settles?|finish(?:es)?|obtains?|would (?:give|establish)|gives?|establish(?:es)?|reduces?|enough for|for all|concludes?)\s+(?:[a-z]+\s+){0,6}(?:collatz|3x\s*\+\s*1|both open (?:steps|goals)|full (?:conjecture|convergence)|whole conjecture|all starts|the conjecture\b)|(?:collatz|the conjecture)\s+(?:(?:would|will|is|can|holds|follows?|if|be|become|now|exactly)\s+){0,4}(?:equivalent|if\b|follows?|provided|iff|reduc(?:e|es|ed)|implied|proof|holds|by|would|from)|(?:every|all|each)\s+(?:(?:odd|smaller|positive|sufficiently large|natural|integer)\s+){0,4}(?:start|orbit|number|integer|input|point|n\b|x\b)s?\s+(?:eventually\s+)?(?:hits?|reaches?|reach|converge|descend|land|drop|terminat|merg|meet)|(?:collatz[_ ]of|_iff_collatz|open_steps_iff|collatz_iff|collatz_conjecture|noDivergentOrbit.{0,50}noNontrivialCycle|noNontrivialCycle.{0,50}noDivergentOrbit)',
'cycle':r'(?:noNontrivialCycle|no[_ ]nontrivial[_ ]cycle|(?:exclud|prevent|forbid|rule |kill|block|eliminat|preclud|obstruct|avoid|impossible|true|prove|close|contradict).{0,44}(?:periodic|cycl(?:e|ic))|(?:periodic|(?:true|positive|nontrivial|integer|integral|integrality of a|every|a|each|large|actual|possible|genuine|hypothetical|candidate) cycle).{0,55}(?:must|cannot|could not|fails?|implies?|would|forces?|requires?|impossible|precludes?|suffice|necessary|obstruction|enough|period|exclude|contradiction|equivalent)|(?:cycle|denominator|periodic).{0,35}(?:criterion|target|obstruction|impossibility|goal|conclusion))',
'divergence':r'(?:noDivergentOrbit|no[_ ]divergent[_ ]orbit|(?:no|excluding|kill|prevent|exclud|forbid|rule |block|eliminat|preclud|obstruct|impossible|prove|close|contradict).{0,50}(?:divergen|escap(?:ing|e)|unbounded (?:orbit|trajectory))|(?:divergen|escap(?:ing|e)|unbounded (?:orbit|trajectory)|aperiodic|wandering|never[- ]repeating|nonrepeat).{0,76}(?:must|cannot|could not|fails?|impl(?:ies|y)|would|forces?|requires?|impossible|precludes?|suffice|necessary|enough|exclude|contradiction|equivalent|criterion|obstruction|positive|goal|bound|conclusion)|(?:boundedness|bounded (?:trajector|orbit)).{0,32}(?:suffice|implies|criterion|equivalen))',
'condition':r'(?:sufficien(?:t|cy)|suffices?|is enough|would (?:prove|give|contradict|exclude|solve|force|suffice|settle|be enough|lead|close|rule|finish|complete|imply|eliminate|establish|recover|require)|(?:exact|decisive|desired|remaining|missing|critical|last|open|needed|unproved|target|single|sufficient|equivalent|uniform|conditional) (?:bound|estimate|step|gap|theorem|lemma|counterexample|target|inequality|threshold|claim|premise|condition|hypothesis|assertion|obligation|criterion|statement|input|work|task|direction|case|question|comparison|family)|(?:conditional|reduc[est]|equivalen|criterion|necessary condition|would finish|if and only if|if and only|⇔|↔|⇒|iff\b|conjectur(?:e |al))\w*.{0,65}(?:collatz|arrivals?|basin|bounded|descent|invariant|comparison|orbit|criterion|density|mark|source|proof|one|cycle|diverg|escape|landing|rank|steps?|termination|meeting|threshold|mass|denominator|trace|charges?|pair|converg|prediction|profile|return|transfer|step|uniform|estimate|helper|buyer|closure|unbounded|agreement))',
'guard':r'(?:does not|cannot|can.t|fails?\b|counterexampl|obstruction|barrier|wrong direction|still open|unproved|insufficient|would need|not sufficient|no proof|remains? (?:open|unknown|unverified)|negative test|too weak|did not|not enough|conditional on|assuming|false\b|only conditional|requires? a separate)',
}
RX={k:re.compile(r,flags=re.I) for k,r in RX.items()}
LEAD=re.compile(rb'(?i)collatz|noDivergentOrbit|noNontrivialCycle|equivalent|would (?:prove|exclude|give|imply|suffice|settle)|sufficien|criterion|hypothes|conjecture|divergen|nontrivial cycle|if and only if|would rule|all orbits|every positive|would establish|suffices|open steps|goal|necessary|upper bound|contradict|unbounded orbit|acyclic|boundedness|counterexample')
CUT=re.compile(r'^\\(?:section|subsection|chapter|subsubsection|paragraph|begin\{(?:theorem|lemma|corollary|proposition|definition|problem|remark|question|proof|claim|conjecture|criterion))|^#{1,6}\s+')
def inventory():
    for root in [ROOT/'collatz',ROOT/'output',ROOT/'tmp',ROOT/'.agents'/'skills'/'collatz-proof-search']:
        for d,ds,files in os.walk(root):
            ds[:]=sorted(x for x in ds if x not in {'.git','.lake','.venv','node_modules','closure-atlas','__pycache__','corpora','venv','build-archive'})
            for n in sorted(files):
                f=Path(d)/n
                if f.is_symlink() or '-session.' in n or f.name.startswith('.env') or 'credentials' in n.lower():continue
                yield f
    for f in [ROOT/'AGENTS.md', ROOT/'CLAUDE.md',ROOT/'README.md']:
        if f.is_file():yield f
def entries():
    for f in inventory():
        name=f.relative_to(ROOT).as_posix()
        ext=f.suffix.lower()
        yield name,ext,f.stat().st_size,f.read_bytes
        try:
            if ext=='.zip':
                with zipfile.ZipFile(f) as z:
                    for i in z.infolist():
                        if i.is_dir():continue
                        yield name+'!'+i.filename,Path(i.filename).suffix.lower(),i.file_size,lambda:z.read(i)
            elif ext=='.tgz' or f.name.endswith('.tar.gz'):
                with tarfile.open(f,'r:gz') as z:
                    for i in z:
                        if not i.isfile():continue
                        yield name+'!'+i.name,Path(i.name).suffix.lower(),i.size,lambda:z.extractfile(i).read()
            elif ext=='.gz':
                b=gzip.decompress(f.read_bytes())
                yield name+'!'+f.stem,Path(f.stem).suffix.lower(),len(b),lambda:b
        except Exception as e:
            print('Cannot list archive',name,e)
def paragraphs(s,kind):
    buf=[];head='';i0=0
    for i,x in enumerate(s.splitlines()+[''],1):
        y=x.strip()
        heading=CUT.match(y)
        if buf and (not y or heading or i-i0>=18 or y.startswith('|') or (kind!='manuscript' and i-i0>=4)):
            yield i0, i-1, head, ' '.join(buf)
            buf=[]
        if heading:head=y[:220]
        if y:
            if not buf:i0=i
            buf.append(y[:3200])
def body(source,ext,size,read):
    typ=TYPES.get(ext,'other')
    if source.startswith('tmp/hart-lit/'):typ='external metadata'
    if typ in ('output','code','manuscript','external metadata') or ext in {'.par-20261209','.seq-20261209','.local-before-20261217',''}:
        if size>64*1024*1024:return typ,None,'large machine data',''
        raw=read()
        if source.endswith('.build.txt'):
            # Compiler transcripts repeat the ledger thousands of times. Preserve
            # fingerprints, and search only non-diagnostic prose in this pass.
            key=hashlib.sha256(raw).hexdigest()
            lines=raw.splitlines()
            keep=[(j,x) for j,x in enumerate(lines)
                  if b' ' in x and len(x)>34 and
                  not x.startswith((b'info:',b'warning:',b'error:',b'Hint:',b'Note:',b'  ',b'\xe2\x9a',b'\xe2\x84',b'\xe2\x9c'))
                  and any(token in x.lower() for token in (b'suffices for',b'collatz follows',b'implies collatz',b'would prove',b'reduction to',b'criterion for',b'prove collatz',b'if and only if'))]
            if not keep:return typ,None,'compiler transcript screened',key
            filtered=['']*len(lines)
            for j,x in keep:filtered[j]=x.decode('utf8','replace')
            return typ,'\n'.join(filtered),'compiler prose only',key
        if b'\x00' in raw[:500] and raw[:2] not in (b'\xff\xfe',b'\xfe\xff'):return typ,None,'binary',''
        lower=raw.lower()
        if raw[:2] in (b'\xff\xfe',b'\xfe\xff'):s=raw.decode('utf-16','replace')
        elif typ in ['output','code'] and not any(t in lower for t in (b'collatz',b'divergen',b'nontrivialcycle',b'cycle',b'conjecture',b'criterion',b'upper bound',b'necessary',b'open steps',b'contradict',b'sufficien',b'suffice',b'equivalent',b'would ',b'every positive',b'boundedness',b'hypoth',b'goal',b'counterexample',b'all orbits')):return typ,None,'no prose indicator',hashlib.sha256(raw).hexdigest()
        else:s=raw.decode('utf-8-sig','replace')
        return typ,s,'screened',hashlib.sha256(s.replace('\r\n','\n').encode()).hexdigest()
    return typ,None,'separate review' if typ in ['Lean','PDF'] else 'manifest only',''
def main():
    included={};counts=Counter()
    with (OUT/'local_sources.csv').open('w',encoding='utf-8-sig',newline='') as f,(OUT/'local_candidates.csv').open('w',encoding='utf-8-sig',newline='') as g:
        w,c=csv.writer(f),csv.writer(g)
        w.writerow(['source','type','bytes','treatment','same_as','sha256','passages'])
        c.writerow(['source','line','through','indicators','section','passage'])
        for source,ext,size,read in entries():
            try:typ,s,status,sha=body(source,ext,size,read)
            except Exception as e:typ,s,status,sha='error',None,str(e),''
            same=included.get(sha,'') if sha else ''
            if sha and not same:included[sha]=source
            passages=0
            if s and not same and typ!='external metadata':
                for start,end,head,x in paragraphs(s,typ):
                    if typ in ['output','code'] and not LEAD.search(x.encode()):continue
                    if typ=='output' and len(re.findall('[A-Za-z]{3,}',x))<6:continue
                    x=x.replace('*','').replace(chr(96),'')
                    keys=[key for key,r in RX.items() if r.search(x)]
                    if not keys or keys==['guard']:continue
                    if re.search(r'(?i)(?:password|apikey|api_key|token|authkey|api-key)[ =:]+[\'"]?\w{12,}',x):continue
                    if x.startswith(('=','+','-','@')):x="'"+x
                    c.writerow([source,start,end,' '.join(keys),head,x[:2600]])
                    passages+=1
            w.writerow([source,typ,size,status,same,sha,passages]);counts[(typ,status)]+=1
    print(counts)
if __name__=='__main__':main()
