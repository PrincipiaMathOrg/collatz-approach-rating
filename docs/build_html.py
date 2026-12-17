"""Build index.html from the adjoining reviewed tables, guides and masks. No network."""
from guide import *
from collections import Counter
from pathlib import PurePosixPath
from bs4 import BeautifulSoup,NavigableString
from markdown_it import MarkdownIt
import posixpath,base64,struct,json,hashlib,gzip,urllib.parse
get_guide();get_notation()
def table(file):
 with open(file,encoding='utf-8-sig',newline='') as fp:
  it=csv.reader(fp)
  return [next(it),list(it)]
def jd(data):
 return json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
fields={'criteria':'Criteria','ratings':'Ratings','pdfs':'PDFs','attempts':'Attempts','activity':'Activity','selected':'Selected-bounds','quant':'Estimates','families':'Families','terms':'Lean-terms','discussion':'Discussion','screen':'Note-screen'}
db={k:read(f+'.csv') for k,f in fields.items()}
db['printPages']={row['id']:{k:int(v) for k,v in row.items() if k.endswith('_page') and v} for row in read('Print-locations.csv')}
for label,keys in [('estimate_page',{r['id'] for r in db['quant']}),('sufficient_page',{r['id'] for r in db['criteria'] if r['scope']=='full'}),('review_page',{r['key'] for r in db['ratings']})]:
 assert {k for k,v in db['printPages'].items() if label in v}==keys
for k,n in [('sparse','Sparse-18822'),('checks','Sparse-checks'),('binary','2828-binary-remainder')]:
 db[k]=table(n+'.csv')
assert all(len(db[k][1])==18822 and all(int(r[0])==i for i,r in enumerate(db[k][1])) for k in ['sparse','checks'])
assert len(db['binary'][1])==21542
assert sum(int(x['Pages']) for x in db['pdfs'] if x['ID']==x['First identical item'])==6244
db['pdfurls']={r['Source'].split('#')[0]:r['ID'] for r in db['pdfs'][::-1] if r['Source'].startswith('https://')}
assert {t for r in db['terms'] for t in r['criteria'].split()}<={r['id'] for r in db['criteria']}
db['blocks']=json.loads(txt('First-failure.json'))
full=Counter(r['kind'] for r in db['criteria'] if r['scope']=='full')
db['metrics']=dict(**full,full=sum(full.values()),pdf=len(set(p['SHA-256'] for p in db['pdfs'])),pages=sum(int(x['Pages']) for x in db['pdfs'] if x['ID']==x['First identical item']))
assert {r['id'] for r in db['quant'] if r['entry']=='Quantitative'}=={r['id'] for r in db['criteria'] if r['scope']=='full' and r['kind']=='bound'}
assert {t for g in db['families'] for t in g['criteria'].split()}=={r['id'] for r in db['criteria'] if r['scope']=='full' and r['kind']=='structural'}
code=bytearray()
masks={}
raw=gzip.decompress(Path('local/middle-mask.bin.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()=='1ff57bea9ac7d509ed41fe24fe233a4e193010baeb916e6d33f9878a66da24b4'
for j in range(0,len(raw),92):
 w=int.from_bytes(raw[j:j+92],'little')
 code.extend(struct.pack('<H',masks.setdefault(w,len(masks))))
def opened(w):
 i=w%524288//2
 return (raw[i*92+(w%729)//8]>>(w%729%8))&1
assert not opened(1)
db['middle']=dict(codes=base64.b64encode(code).decode('ascii'),masks=[hex(i) for i in masks],example=str(next(w for w in range(1,382205952,2) if opened(w))))
assert len(code)==524288
print('First odd example',db['middle']['example'])
doc_titles={
'further':('Further-implications.md','Three further tests'),'cover':('Paired-landings.md','Paired landings'),
'guide':('Guide.md','Main findings'),'first':('First-failure.md','First failure'),'middle':('local/middle-review.md','Missing-middle replay'),'check':('local/intersection-review.md','Independent overlap audit'),'clock':('lean/s43.md','Clock obstruction'),
'request':('Request-2828.md','Request 2828'),'joint':('joint.md','Joint finite test'),'methods':('Methods.md','Methods and limits'),'notation':('Notation.md','Notation'),'sparseaudit':('local/sparse-review.md','Sparse evidence'),
'lean':('lean/README.md','Lean overview'),'leanlate':('lean/late-review.md','Further Lean checks'),'local':('local/README.md','Local sources'),'paper':('paper/README.md','Boards and trackers'),'history':('paper/second-review.md','Historical review'),
'latest':('New-results.md','Latest papers'),'roster':('local/roster-review.md','Common cofactor audit'),'leanfinal':('lean/final-review.md','Last Lean review'),'paperfinal':('paper/final-review.md','Last notes review'),'best':('Best-target.md','Combined crossing'),
'leangroups':('lean/structural-review.md','Lean families'),'localgroups':('local/structural-review.md','Local families'),'papergroups':('paper/structural-review.md','Paper families'),
'localreview':('local/review.md','Local review'),'leanreview':('lean/review.md','Lean review')}
mapping={v[0]:'#'+k for k,v in doc_titles.items()}
byId={}
for code,item,key in [('score','ratings','key'),('pdf','pdfs','ID'),('record','criteria','id'),('family','families','group_key')]:
 for row in db[item]:byId[row[key]]='#'+code+'/'+row[key]
md=MarkdownIt('commonmark',{'html':False,'typographer':False}).enable('table')
patt=re.compile(r'(?<![\w\-])(?:L[XF]?-[0-9a-f]{11}|[AUFN]\d{2,3}|P-[A-Z]\d{2,3}|[GLP]\d{3}(?:e\d+)?|CH-[LAPR]\d{2,3}|[HSDM]\d{2,3})(?![\w\-])')
def doc(key,file,title):
 html=md.render(txt(file))
 tree=BeautifulSoup(html,'html.parser')
 sections=[]
 for a in tree.find_all('a'):
  u=a['href']
  if u.startswith('https://'):
   assert urllib.parse.urlparse(u).netloc in ('principia-math.com','arxiv.org','github.com','www.lmfdb.org','pure.mpg.de','rstation.ai')
   a['target']='_blank'
   a['rel']='noopener noreferrer'
  elif u.startswith('#'):pass
  else:
   v=posixpath.normpath(posixpath.join(posixpath.dirname(file),u))
   assert not posixpath.isabs(v) and ':' not in v,v
   a['href']=mapping.get(v,v)
   if not Path(v.split('#')[0]).is_file():print('file check',file,v)
 for node in list(tree.find_all(string=patt)):
  if node.find_parent(['a','code','pre','h1','h2','h3','h4']):continue
  x=str(node);old=0
  for mat in patt.finditer(x):
   target=byId.get(mat[0])
   if not target:continue
   if mat.start()>old:node.insert_before(NavigableString(x[old:mat.start()]))
   a=tree.new_tag('a',href=target);a.string=mat[0];node.insert_before(a);old=mat.end()
  if old:
   if old<len(x):node.insert_before(NavigableString(x[old:]))
   node.extract()
 for node in tree.find_all('table'):
  node.wrap(tree.new_tag('div',attrs={'class':'tablebox'}))
 for h2 in tree.find_all('h2'):sections.append(h2.get_text(' ',strip=True))
 return dict(file=file,short=title,sections=sections,html=str(tree),earlier=key in {'lean','paper','local','leanreview','localreview','history','leanlate','sparseaudit'})
db['docs']={k:doc(k,*v) for k,v in doc_titles.items()}
data=jd(db)
assert '</script' not in data.lower()
html=txt('atlas-shell.html').replace('@@CSS@@',txt('atlas.css')).replace('@@JS@@',txt('atlas.js')).replace('@@DATA@@',data)
save('index.html',html)
print('Bytes',Path('index.html').stat().st_size,'metrics',db['metrics'])
