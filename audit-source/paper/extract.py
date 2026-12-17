"""A narrower sentence-level review queue. Run after scan.py on the same corpus."""
from scan import *

implication = REX(r"""(?:\bw(?:ill|ould)\s+(?:be\s+(?:enough|sufficient)\s+(?:to|for)|suffice(?:\s+for)?|prove|give|settle|close|force|contradict|establish|finish|exclude|rule out|complete|imply|solve|yield)|\b(?:enough|suffices?|sufficient|criterion)\s+(?:to|for)|\b(?:implies?|equivalen(?:ce|t)(?: to| with)?|gives?|settles?|proves?|suffices? for|yields?|forces?|means|if and only if|iff)|⇒|↔|⟹|⇔|\\(?:Longrightarrow|Rightarrow|implies|iff|Leftrightarrow))\s*(?:to\s+)?(?:[\\*(\[\]{}$=^\s-]*)?(?:full\s+|the\s+|both\s+official\s+|ordinary\s+|a\s+proof\s+of\s+|two\s+official\s+|exact\s+|whole\s+|proof\s+of\s+){0,3}(?:Collatz\b(?!\s+(?:map|steps?|rule|labels?|family|tree|trajector|points?|orbit|project|sequence))|conjecture\b|both (?:official |basic |open |remaining )*(?:goals|questions|steps|claims|obligations|exclusions|halves)|ALL\b(?!\s+[a-z])|(?:every|all) (?:positive )?(?:integers?|orbits?|starts?|trajector(?:ies|y)|inputs?) (?:eventually )?(?:reach|hit|visit|converge|terminate)|universal convergence|noNontrivialCycle.{0,24}noDivergentOrbit|noDivergentOrbit.{0,24}noNontrivialCycle)\b|(?:Collatz(?: conjecture)?|both (?:official |open )*(?:steps|goals)|the conjecture)\s*[)*_$ ]{0,4}(?:follow(?:s)?\b|is (?:now |also |exactly )?(?:equivalent|implied|reduced|sufficient)|(?:(?:would|will) (?:then )?(?:hold|follow|be (?:proved|true|settled)))|reduces to\b|if and only if|iff|⇔|↔|⟺|\\(?:iff|Leftrightarrow))""")
count=REX(r'\b(?:liminf|limsup|summability|summable|density one|arbitrarily late|sufficient estimate|unbounded (?:sub)?sequence|power saving|sharp criterion|target inequality|one sided|one-sided comparison)\b|o\([⁰-⁹a-zA-Z0-9]')
def shortlist():
    curatedrefs=curated()
    candidates=[]
    seen=set()
    for group,r,date,who,t,body,l in records(['notes','chat','assignments','parts','tasks']):
        if not body.strip() or not l:continue
        if not core.search(body) and not core.search(t) and r not in curatedrefs:continue
        b=link.sub(' ',t+'\n'+body)
        b=re.sub(r'\s+',' ',b)
        for m in implication.finditer(b):
            win=b[max(0,m.start()-180):m.end()+180]
            if len(win)<50:continue
            key=re.sub(r'\W','',b[max(0,m.start()-75):m.end()+80].lower())
            if key in seen:continue
            seen.add(key)
            rows=curatedrefs.get(r,[])
            tags=['quant'] if count.search(win) else []
            if noise.search(t) or caution.search(win):tags.append('check scope')
            if lean.search(win):tags.append('Lean')
            t0=t[:130]
            if t0.startswith(('+','-','@','=')): t0="'"+t0
            if win.startswith(('+','-','@','=')):win="'"+win
            candidates.append([group,r,date,t0,', '.join(tags),' '.join(rows),win,l])
    with (ROOT/'passages.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['Source kind','Source ID','UTC','Title or thread','Candidate signals','Curated targets','Excerpt for review only','Link'])
        w.writerows(candidates)
    print('Passage counts',Counter(x[0] for x in candidates))
if __name__=='__main__': shortlist()
