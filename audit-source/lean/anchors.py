"""Syntactic recognizers for Collatz targets. Returns literal premise, never a proof."""
import re
OPEN='({[⦃⟨'; CLOSE=')}]⦄⟩'
def flat(s):return ' '.join(s.split())
def naked(s):
    s=s.strip()
    while s.startswith('(') and s.endswith(')'):
        b=0
        for i,c in enumerate(s):
            if c=='(': b+=1
            if c==')':
                b-=1
                if not b:break
        if i!=len(s)-1: break
        s=s[1:-1].strip()
    return s
def positions(s,ops='↔→∧:'):
    depth=0
    for i,c in enumerate(s):
        if c in OPEN: depth+=1
        elif c in CLOSE:depth-=1
        elif not depth and c in ops:yield i
def partition(s):
    i=next(positions(s,':'),None)
    if i is None:return '',s
    return s[:i].strip(),s[i+1:].strip()
def binders(s):
    depth=0; a=0
    for i,c in enumerate(s):
        if c in OPEN:
            if not depth: a=i
            depth+=1
        if c in CLOSE:
            depth-=1
            if not depth:yield s[a:i+1]
def stripped(s):
    return re.sub(r'\s+|_root_\.|CollatzConjecture\.','',naked(s)).replace('Nat','ℕ').replace('->','→')
def basic_target(t):
    m={'NoDivergentOrbit':'escape','NoNontrivialCycle':'cycle','NoDivergentOrbit∧NoNontrivialCycle':'full','NoNontrivialCycle∧NoDivergentOrbit':'full'}
    return m.get(t)
def posat(x):
    x=re.escape(x)
    return rf'(?:0<{x}|{x}>0|{x}≠0|0≠{x}|1≤{x}|{x}≥1|{x}\.Positive|{x}\.Pos)'
def rhs_target(x,v):
    z=re.escape(x)
    v=naked(v)
    if v in ('ReachesOne'+x,'ReachesOne('+x+')'):return 'full'
    if v in ('HasBoundedOrbit'+x,'HasBoundedOrbit('+x+')'):return 'escape'
    if re.fullmatch(rf'∃\(?([\w₀-₉]+)(?::ℕ)?\)?,(?:collatzStep|shortcutStep)\^\[\1\]{z}=1',v):return 'full'
    return ''
def forall_target(t):
    if not t.startswith('∀'): return ''
    m=re.match(r'∀[⦃({]?([\w₀-₉]+)(?::ℕ)?[⦄)}]?(.*)',t)
    if not m:return ''
    x,rest=m.groups()
    m=re.fullmatch(rf'(?:,{posat(x)}→|(?:>0|≠0|≥1),)(.+)',rest)
    return rhs_target(x,m[1]) if m else ''
def literal_target(s,aliases=()):
    t=stripped(s)
    a=basic_target(t) or forall_target(t)
    if not a:
        for x,y in aliases:
            if t==x:a=y;break
    if not a and t.startswith('¬'):
        a=basic_target(naked(t[1:])) or forall_target(naked(t[1:]))
        if not a:
            for x,y in aliases:
                if naked(t[1:])==x:a=y;break
        if a:return '-'+a
    return a or ''

def simplify(body,ctx,aliases=()):
    s=naked(body)
    p=literal_target(s,aliases)
    if p and not p.startswith('-'): return (p,'implication',ctx or '[see enclosing proof obligations]','',ctx)
    marks=list(positions(s,'↔'))
    if marks:
        i=marks[0]
        for a,b in [(s[:i],s[i+1:]),(s[i+1:],s[:i])]:
            p=literal_target(a,aliases)
            if p and (len(marks)==1 or b.strip().startswith(('∀','∃'))):
                if p.startswith('-'):return (p[1:],'negative equivalence','¬ ('+b.strip()+')',ctx,ctx)
                return (p,'equivalence',b.strip(),ctx,ctx)
    if not s.startswith(('∀','∃','∃!','let ')):
        for i in positions(s,'→'):
            a,b=s[:i].strip(),s[i+1:].strip()
            p=literal_target(b,aliases)
            if p and not p.startswith('-'): return (p,'implication',a,ctx,ctx)
            p=literal_target(a,aliases)
            if p.startswith('-'):return (p[1:],'contrapositive','¬ ('+b+')',ctx,ctx)
    for x in binders(ctx):
        k,v=partition(x[1:-1]); p=literal_target(v,aliases)
        if p.startswith('-'):
            rest=flat(ctx.replace(x,'',1))
            return (p[1:],'contrapositive','¬ ('+body+')' if body!='False' else rest,rest if body!='False' else '',rest)
    for arg in binders(ctx):
        w=partition(arg[1:-1])[1]
        mm=re.fullmatch(r'(?:0\s*<\s*(\w+)|(\w+)\s*>\s*0|(\w+)\s*≠\s*0|1\s*≤\s*(\w+)|(\w+)\s*≥\s*1)',w)
        if not mm:continue
        x=next(y for y in mm.groups() if y);z=re.escape(x)
        p=rhs_target(x,stripped(s))
        if not p:continue
        remaining=ctx
        for b in binders(ctx):
            k,v=partition(b[1:-1])
            if re.fullmatch(posat(x),stripped(v)) or (stripped(v)=='ℕ' and k==x) or (not k and v.strip()==x):
                remaining=remaining.replace(b,'',1)
        remaining=flat(remaining)
        if re.search(rf'(?<![\w.]){z}(?!\w)',remaining) and arg!=list(binders(ctx))[-1]:
            return (p,'pointwise lift','∀ '+x+' : ℕ, 0 < '+x+' → supply '+remaining,'','')
        return (p,'positive input',remaining or '[see enclosing proof obligations]','',remaining)
    if s.startswith('∃') and '↔' in s:
        # Existentially selected sets/cutoffs. Only the theorem's own witness is valid.
        for a in re.finditer(r'\(\s*\(NoNontrivialCycle\s*∧\s*NoDivergentOrbit\)\s*↔\s*',s):
            if s.endswith(')') and naked(s[a.start():])!=s[a.start():]:
                return ('full','selected witness',s[a.end():-1],flat(ctx+' At the specific witness supplied by '+s[:a.start()].rstrip(' ∧')),ctx)
    return None
def classify(header,aliases=()):
    ctx,body=partition(header)
    return simplify(body,ctx,aliases)
def target_aliases(rows):
    aliases={}
    for d in rows:
        if d['kind'] not in ('def','abbrev'):continue
        if partition(d['header'])[0] or d['header'] not in (': Prop','',':Prop'):continue
        p=literal_target(d['body'])
        if p:aliases.setdefault(d['ns'],[]).append((d['name'],p))
    return aliases
