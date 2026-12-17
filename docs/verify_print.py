"""Check every printed ID, target and domain against the CSVs, including mathematical symbols."""
from print_atlas import clean,read,txt,tmp,out
import fitz, json,collections,sys,unicodedata
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFC',clean(s)) if not c.isspace())
vol={'All-statements':('All-Z.csv','id',['statement','dependencies','obstruction']),'Quantitative':('Estimates.csv','id',['quantity','threshold','domain','reason']),'Collatz-review':('Ratings.csv','key',['statement','lean_reason','local_reason','paper_reason'])}
errs=[]
for name in sys.argv[1:] or vol:
 spec=vol[name]
 doc=fitz.open(out/(name+'.pdf'))
 meta=json.loads(txt(tmp/(name+'-map.json')))
 assert not doc.needs_pass
 assert doc.page_count==meta['pages']
 ids=meta['ids']
 data={r[spec[1]]:r for r in read(spec[0])}
 assert ids.keys()==data.keys(),(name,ids.keys()^data.keys())
 links=0;pageids=collections.defaultdict(list)
 for k,j in ids.items():pageids[j].append(k)
 for no,p in enumerate(doc,1):
  words=p.get_text('words')
  assert len(words)>9,(name,no)
  body=p.get_text()
  if '\ufffd' in body or '\x00' in body:errs.append((name,no,'bad glyph'))
  flat=norm(body)
  for k in pageids[no]:
   if k not in body:errs.append((name,no,k,'missing id'))
   for field in spec[2]:
    val=norm(data[k][field])
    if val not in flat:errs.append((name,no,k,field,val[:50]))
  for x0,y0,x1,y1,*_ in words:
   if x0<30 or x1>p.rect.width-30 or y0<0 or y1>=p.rect.height:errs.append((name,no,'edge',x0,x1));break
  for link in p.get_links():
   links+=1
   if link['kind']==fitz.LINK_GOTO:assert 0<=link['page']<len(doc)
   elif link['kind']==fitz.LINK_URI:assert link['uri'].startswith('https://')
   else:errs.append((name,no,'link',link['kind']))
 print(name,len(doc),'pages',len(ids),'records',links,'links',len(doc.get_toc()),'bookmarks',len(errs),'issues to check',flush=True)
print(errs[:10])
assert not errs,len(errs)
