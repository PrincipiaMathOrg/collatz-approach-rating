"""Write the introduction and shared formula key."""
import csv,collections,re
from pathlib import Path
def read(file):
 with open(file,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def txt(file):return Path(file).read_text(encoding='utf-8-sig')
def save(file,data):Path(file).write_text(data.strip()+'\n',encoding='utf-8')
def totals(l,label):
 v=[sum(x[field]==val for x in l) for field,val in [('kind','bound'),('kind','structural'),('origin','explicit'),('origin','implicit')]]+[len(l)]
 return '| '+label+' | '+' | '.join(f'{n:,}' for n in v)+' |'
def get_guide():
 c=read('Criteria.csv')
 ratings=read('Ratings.csv')
 full=[r for r in c if r['scope']=='full']
 t=['| Source of the record | Bounds | Structural | Explicit | Inferred | Total |','|---|---:|---:|---:|---:|---:|']
 for s in ['Lean source','Research notes','PDF review','Local papers','Early campaign','Combined implications']:
  t.append(totals([r for r in full if r['layer']==s],s))
 t.append(totals(full,'**All full conclusions**'))
 s=collections.Counter(k['scope'] for k in c);a=collections.Counter(k['origin'] for k in full);b=collections.Counter(k['kind'] for k in full)
 data=dict(NJ=len(ratings),NG=len(read('Families.csv')),NX=len(read('Estimates.csv')),NC=len(read('Also-bounds.csv')),NH=len(read('Selected-bounds.csv')),FULL=len(full),BOUND=b['bound'],STRUCT=b['structural'],EXPLICIT=a['explicit'],IMPLICIT=a['implicit'],ESCAPE=s['escape'],CYCLE=s['cycle'],PARTIAL=s['partial']+s['branch'],BLOCKED=s['blocked'])
 d=txt('Guide.template.md')
 for k,v in data.items():d=d.replace('@@'+k+'@@',f'{v:,}')
 d=d.replace('@@TABLE@@','\n'.join(t)).replace('@@LEADERS@@','\n'.join('| {rank} | {key} · {title} | {lean} | {local} | {paper} | **{mean}** |'.format(**r) for r in ratings if int(r['rank'])<=10))
 assert '@@' not in d
 save('Guide.md',d)
def get_notation():
 pa=txt('paper/README.md');pa=pa[pa.index('## Notation'):].replace('## Notation','## Formulas for the Principia notes')
 lo=txt('local/README.md');lo=lo[lo.index('## Conventions and formulas'):lo.index('## Scope and reproducibility')]
 def links(s,category):
  def replace(m):
   v=m.group(1)
   if v.startswith(('http','#')):return m[0]
   return ']('+category+'/'+v+')'
  return re.sub(r'\]\(([^ )]+)\)',replace,s)
 save('Notation.md',"""# Notation and formulas

The same letters are reused in different parts of the project. Read the formula key for the row’s source together with its hypotheses. The catalogue preserves source variable names, including Greek letters and the order of arguments. The original statements control any ambiguity.

## Reading a sufficient condition

* **Full** means the stated premise or bundle would imply the conjecture, subject to every dependency listed. It does not say the premise is proved. **Escape** and **cycle** correspond to the two separate open steps. **Branch** and **partial** leave further proof obligations. **Blocked** flags a specific obstruction to the literal strategy.
* A **bound** identifies a count, threshold, asymptotic estimate, strict comparison, or range that matters to closure. A **structural** condition asks for an implication, object or construction. A structural condition may also have numerical parameters.
* **Explicit** means the connection was stated in the underlying material. **Implicit** includes direct consequences of the cited results, specializations and combinations derived during the audit. A record can express the negation of a necessary condition for failure.
* In a Lean signature, ∀ means for every, ∃ means there exists, → means implies or takes as an input, ∧ means both, ∨ means at least one and ↔ means equivalence. Curly braces in a binder hide an argument that Lean can infer. Section variables and typeclass assumptions can add hypotheses. Read the header and the surrounding file before using a theorem.

"""+links(pa,'paper')+'\n\n'+links(lo,'local')+"""

## Additional definitions for PDF and joint records

**Inverse rows.** For the next-odd map U, b_{n,L}(y) is the sum of 1/x over positive odd x with Uⁿx=y and s_n(x)≤L. When restricted to 1<y≤3ⁿ odd, B denotes the maximum, with an empty maximum counted as zero. Use the particular height, target and endpoint restrictions of the cited paper.

**Timed arrivals in D32–D34.** Write N=2ʲ. Choose odd m>1 prime to 3 with m⁵¹²≤N and Tⁱm≥m for 1≤i≤5j. Choose 2≤e≤13 with 2ᵉm≡4 mod 9. The two last odd starts are b=(2ᵉm−1)/3 and 4b+1. Take the first family from 10021+13122v<N and the other independently from 40085+52488v′<N, v,v′≥0. They first arrive at m at times 4.8j<t≤4.84j, staying strictly above m earlier.

**Synchronized version in P344.** Use the least positive n satisfying 4ⁿ·2^ceil(√(2n))≥2ʲ3ⁿ. Write s=floor(j+n log₂3−log₂m). Require Uⁿx=m and s_n=s with the specified last odd input on each branch. A ballot condition also requires s_b(x)≥2b for every 1≤b≤n.

**Combined tests.** [Request 2828](Request-2828.md) defines the issuer rank, the normalized affine arms and their true labels. [First failure](First-failure.md) defines the least missing middle and the two residual products for m. [Combined crossing](Best-target.md) defines the two-premise extension to the Lean path formulation. [Joint test](joint.md) specifies all vertices, arrows, cutoffs and the result that provides each sign. Distinct witnesses in one combined test must refer to the same predicate.
""")
if __name__=='__main__':get_guide();get_notation()
