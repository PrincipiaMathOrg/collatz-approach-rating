from index_data import *
reviewers=['lean','local','paper']
extra_ratings={
 'lean':('1.75','The two odd slopes 3²⁵ and 3²⁹ give an exact hosted implication. Existing conditional payments still need a way to remove Below along a whole tail.'),
 'local':('1.85','No guarded buyer payment forces the unconditional implication. Both slopes have equal prime-to-six part, so zero-density exceptions alone fall short.'),
 'paper':('1.8','A fixed bound on both meeting clocks is ruled out by a progression with 2ᴸ dividing the lower arm. Unbounded clocks or a different transfer are needed.')}
judges={}
for j in reviewers:
 d={x['key']:x for f in ['','2','3','4','5','6','7','8','9','10'] for x in read(j+'/ratings'+f+'.csv')}
 a,b=extra_ratings[j];d['S29']=dict(score=a,reason=b)
 assert len(d)==50 and all(0<=float(x['score'])<=4 and x['reason'] for x in d.values())
 judges[j]=d
rates=[]
for line in lines('comparison.psv'):
 k,title,ids,stmt=line.split('|')
 x=dict(key=k,title=title,statement=stmt,criteria=ids)
 for t in ids.split():
  assert t in C,(k,t)
  C[t]['reviews']=lets(C[t].get('reviews','')+' '+k)
 for j in reviewers:
  rec=judges[j][k]
  x[j]=rec['score']
  x[j+'_reason']=rec['reason']
 xx=sum(Decimal(x[j]) for j in reviewers)
 x['mean']=str((xx/3).quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
 x['median']=str(sorted(Decimal(x[j]) for j in reviewers)[1])
 x['_total']=xx
 rates.append(x)
rates.sort(key=lambda x:(-x['_total'],x['key']))
for a,x in enumerate(rates):
 x['rank']=a+1 if a==0 or rates[a-1]['_total']!=x['_total'] else rates[a-1]['rank']
for x in rates:x.pop('_total')
assert len(rates)==len({x['key'] for x in rates})==50
print('Panel',[(x['rank'],x['key'],x['mean']) for x in rates[:9]]+[ (x['rank'],x['key'],x['mean']) for x in rates if x['key'] in ('S29','S38')])
write('Ratings.csv',rates,'rank key title mean median lean local paper statement criteria lean_reason local_reason paper_reason'.split())
rows=sorted(C.values(),key=lambda x:(['full','escape','cycle','partial','branch','blocked'].index(x['scope']),['bound','structural'].index(x['kind']),x['group'],x['id'] if x['layer']!='Lean source' else x['title'],x['id']))
columns='id title scope kind origin layer group statement dependencies obstruction status assessment source line links refs reviews diagnostic rating source_type form path author lean_header section_context definition parent normalized_sha index_pass'.split()
write('Criteria.csv',rows,columns)
for g in ('bound','structural'):
 r=[x for x in rows if x['scope']=='full' and x['kind']==g]
 write('Bounds.csv' if g=='bound' else 'Statements.csv',r,columns)
write('Other-scope.csv',[x for x in rows if x['scope']!='full'],columns)
write('PDFs.csv',pdfs)
write('Old-links.csv',read('link-audit.csv'),['Reference','Result','Filename','Upload URL','Reference in project','SHA-256'])

highlist=[]
for lz in lines('highlights.psv'):
 topic,measure,bound,domain,ids=lz.split('|')
 assert all(i in C for i in ids.split())
 highlist.append(dict(topic=topic,quantity=measure,threshold=bound,domain=domain,criteria=ids))
write('Selected-bounds.csv',highlist)
a=[x for x in read('2828-binary-remainder.csv') if x['T^35 lower slope']==x['T^35 upper slope'] and abs(int(x['T^35 lower constant'])-int(x['T^35 upper constant']))==1]
assert len(a)==17 and all(int(x['T^35 lower constant'])==int(x['T^35 upper constant'])+1 for x in a)
write('2828-adjacent.csv',a)
direct=defaultdict(set)
url2pdf={x['Source'].split('#')[0]:x['ID'] for x in pdfs if len(x['ID'])==4}
for x in rows:
 for z in x.get('links','').split()+[x['source']]:
  if z.split('#')[0] in url2pdf:direct[url2pdf[z.split('#')[0]]].add(x['id'])
 for m in re.findall(r'\b([PG]\d\d\d(?:e\d+)?)(?:\.\d+)?\b',x.get('refs','')):
  if m in pub:direct[m].add(x['id'])
pdfmap=keyed('paper/pdf-map.csv','ID') if p('paper/pdf-map.csv').exists() else {}
for x in pdfs:
 k=x['ID']
 origin=x['First identical item']
 y=pdfmap.get(origin,{})
 x['Review']=y.get('assessment','')
 x['Method']=y.get('method','')
 x['Related criteria']=' '.join(sorted(set(y.get('criteria','').split()).union(direct[k],direct[origin])))
 x['Direct citations']=' '.join(sorted(direct[k]))
write('PDFs.csv',pdfs)
print('PDFs',len(pdfs),len(set(v['First identical item'] for v in pdfs)),len(direct),len(pdfmap))
