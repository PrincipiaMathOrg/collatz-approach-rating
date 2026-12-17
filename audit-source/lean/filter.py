"""Cache relevant headers and definition snippets for analysis, without proof term execution."""
from pathlib import Path
import re,json
w=Path(__file__).parent/'scratch'
goal=re.compile(r'\b(?:NoNontrivialCycle|NoDivergentOrbit|CollatzStatement|AllReach|ReachesOne|HasBoundedOrbit|HasUnboundedOrbit|Conj|Total|Collatz|CC|MeetsSmaller|StepOnS|StepOn)\b|(?:collatzStep|shortcutStep)\^\[.*\]=?\s*\w+\s*=\s*1\b|(?:∀|→)\s*P\s+\w+$|:\s*P\s+\w+\s*$')
name=re.compile(r'collatz|open_?steps|noNontrivial|DivergentOrbit|^complete|^suffices|^criterion|^main$',re.I)
def run():
    nf=nd=ns=0
    with (w/'selected.jsonl').open(encoding='utf8') as src,(w/'core.jsonl').open('w',encoding='utf8') as dst,(w/'iter.jsonl').open('w',encoding='utf8') as it:
        for line in src:
            d=json.loads(line)
            if d['kind'] in ('theorem','lemma','example','axiom'):
                if name.search(d['name']) or goal.search(d['header']):
                    dst.write(line);nf+=1
                if '↔' in d['header'] or 'StepOn' in d['header'] or 'Remaining' in d['header'] or 'MeetsSmaller' in d['header'] or '¬' in d['header'] and '∃' in d['header']:it.write(line);ns+=1
            elif len(d['body'])<2700 and not (d['kind']=='def' and (d['body'].isdigit() or d['body'].startswith('['))):
                dst.write(line);nd+=1
    print('Core headers',nf,'definitions',nd,'secondary',ns)
if __name__=='__main__':run()
