"""Local desktop and mobile smoke tests for the standalone HTML. No external page loads."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import csv,io,sys
def read(f):
 with open(f+'.csv',encoding='utf-8-sig',newline='') as h:return list(csv.DictReader(h))
c=read('Criteria');p=read('PDFs');s=read('Ratings');screen='--screens' in sys.argv
nfull=sum(r['scope']=='full' for r in c)
nb=len(read('Bounds'));ns=len(read('Statements'));np=len({r['SHA-256'] for r in p});nall=len(c)
issues=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True)
 pg=b.new_page(viewport={'width':1440,'height':1000})
 pg.on('pageerror',lambda x:issues.append(('error',str(x)[:320])))
 pg.on('console',lambda x:issues.append(('console',x.text[:220])) if x.type in ('error','warning') else None)
 pg.on('request',lambda r:issues.append(('request',r.url[:200])) if r.url.startswith('http') else None)
 pg.set_default_timeout(16000)
 pg.goto(Path('index.html').resolve().as_uri(),timeout=25000)
 get=pg.locator;click=pg.click
 def shot(key):
  if screen:
   path=Path('corpus')/(key+'.png')
   if path.parent.is_dir():pg.screenshot(path=str(path))
 def goto(target):
  pg.evaluate("""k=>{if(location.hash!=='#'+k)location.hash=k;render()}""",target)
  pg.wait_for_timeout(35)
  assert pg.evaluate("()=>!!document.querySelector('#view').textContent.trim()"),target
  assert get('#view').get_attribute('aria-busy')=='false',target
 def results(n):
  count=get('#resultsize strong').inner_text()
  assert count.split()[0].replace(',','')==str(n),(pg.url,count,n)
 def check_width(key):
  widths=pg.evaluate('()=>[document.documentElement.clientWidth,document.documentElement.scrollWidth]')
  if widths[1]>widths[0]+1:issues.append(('horizontal overflow',key,widths))
 def select(key,v):pg.select_option('#'+key,v)
 shot('home')
 click('nav a[href="#catalogue"]');results(nfull)
 click('#pages1 button[data-delta="1"]');assert '17–' in get('#resultsize').inner_text()
 select('kind','bound');results(nb)
 select('origin','implicit');results(sum(r['scope']=='full' and r['kind']=='bound' and r['origin']=='implicit' for r in c))
 select('scope','');results(sum(r['kind']=='bound' and r['origin']=='implicit' for r in c))
 pg.reload(timeout=25000);results(sum(r['kind']=='bound' and r['origin']=='implicit' for r in c))
 click('#reset');results(nfull);shot('catalogue')
 select('scope','');results(nall)
 select('scope','cycle');results(sum(r['scope']=='cycle' for r in c))
 select('scope','escape');results(sum(r['scope']=='escape' for r in c))
 select('scope','blocked');results(sum(r['scope']=='blocked' for r in c))
 goto('catalogue/structural');results(ns)
 pg.fill('#q','D78');pg.wait_for_timeout(220);assert get('#r-D78').count()==1
 click('#r-D78 h3 a');assert '127950236832292' in get('#view').inner_text()
 click('#view a[href="#score/S42"]');assert get('.reasons .reason').count()==3
 goto('catalogue/bound');results(nb)
 with pg.expect_download() as f:click('#export')
 data=f.value.path().read_bytes().decode('utf-8-sig')
 assert len(list(csv.DictReader(io.StringIO(data))))==nb
 goto('ratings');results(len(s));assert get('.rating').count()==len(s);select('order','paper')
 assert get('.rating').first.locator('.ref').first.inner_text()==max(s,key=lambda r:float(r['paper']))['key']
 goto('score/S30');assert 'Buy' in get('#view').inner_text();shot('score')
 assert get('a[href*="Collatz-review.pdf#page="]').count()>=1
 goto('record/D109')
 assert get('a[href*="All-statements.pdf#page="]').count()>=1
 assert get('a[href*="Quantitative.pdf#page="]').count()>=1
 goto('attempts');results(97)
 goto('reviewed');results(2080);select('type','Message');results(768);select('stage','new');results(34)
 select('type','Research note');results(2);select('stage','unclassified');results(1131)
 goto('reviewed?q=M37');assert get('#hits a[href="#record/M37"]').count()>=1
 goto('score/S50');assert get('a[href="#cover"]').count()>0 and get('.reason').count()==3
 goto('cover');assert 'B/5' in get('#view').inner_text()
 goto('further');assert get('article a[href="#record/M04"]').count()>=1
 goto('record/CH-L01');assert 'constant_iff_arm_payment' in get('#view').inner_text()
 goto('record/CH-R02');assert get('a[href*="rstation.ai"]').count()>=1
 goto('record/M42');assert get('a[href*="All-statements.pdf#page="]').count()>=1
 goto('pdfs');results(np);select('copies','all');results(len(p))
 goto('pdf/P496');assert '2828' in get('#view').inner_text()
 goto('sparse');assert get('#rq').input_value()=='2828' and '339738624' in get('#rqResult').inner_text()
 assert get('#view .tags a[href^="#sparse/"]').count()==31
 pg.fill('#rq','15063');assert 'No retained buyers' in get('#rqResult').inner_text()
 pg.fill('#rq','0');assert get('#prior').is_disabled();click('#next');assert 'Request 1' in get('#rqResult').inner_text()
 pg.fill('#rq','18821');assert get('#next').is_disabled()
 pg.fill('#rq','18822');assert 'Enter' in get('#rqResult').inner_text()
 goto('remainder');results(17);select('type','same');results(993);select('type','different');results(20549);select('type','');results(21542);select('residue','52333');results(6899)
 goto('first')
 assert 'Left open' in get('#answer').inner_text();click('#paidEg');assert 'Excluded' in get('#answer').inner_text()
 click('#openEg');assert 'Left open' in get('#answer').inner_text()
 select('which','v');assert 'Left open' in get('#answer').inner_text()
 click('#paidEg');assert 'Excluded' in get('#answer').inner_text()
 pg.fill('#testn','2');assert 'odd' in get('#answer').inner_text()
 pg.fill('#testn',str((10**80)*382205952+5));assert 'Left open' in get('#answer').inner_text()
 goto('thresholds');results(len(read('Selected-bounds')))
 assert 'P-Z01' in get('#view').inner_text()
 goto('recent');assert get('#view table').count()==2 and '392' in get('#view').inner_text()
 q=read('Estimates');f=read('Families');a=read('Also-bounds')
 goto('quant');results(len(q));assert get('.quantpair').count()==16
 select('entry','Quantitative');results(nb)
 select('entry','Structural cross-reference');results(len(a))
 select('order','id');select('who','Atlas editor');results(sum(x['reviewer']=='Atlas editor' for x in a))
 click('#reset');results(len(q));select('level','high');results(sum(float(x['prospect'])>=2.5 for x in q))
 goto('quant?q=D109');results(1);click('#hits a[href="#record/D109"]');assert get('.measure').count()>0
 goto('record/L-3da6f08cf77');assert get('#r-L-3da6f08cf77 .measure').count()==2
 goto('families');results(len(f));select('order','total')
 big=max(f,key=lambda x:int(x['records']))
 click('#hits .family h3 a');results(int(big['records']))
 goto('families?q=A101');results(1);click('#hits .family h3 a');results(2)
 assert get('#r-D108').count()==1 and get('#r-D110').count()==1
 glossary=read('Lean-terms');goto('terms');results(len(glossary))
 select('where','hosted');results(sum(x['source_type']=='hosted' for x in glossary))
 goto('terms?q=L-9dd28297708');results(sum('L-9dd28297708' in x['criteria'].split() for x in glossary))
 click('#hits h3 a');assert get('#r-L-9dd28297708').count()==1
 goto('record/L-03f7101d14c');assert 'Row314MiddleFourCut.Remaining' in get('#view').inner_text()
 goto('record/L-072f1f19e1c');assert 'Ternary ReachesOne' in get('.statement').first.inner_text()
 goto('best');assert get('article a[href="#record/D109"]').count()>=1
 goto('latest');assert get('article a[href^="https://www.lmfdb.org/"]').count()==1
 goto('score/S46');assert get('a[href="#best"]').count()>0 and get('.reason').count()==3
 goto('quant?q=L-3da6f08cf77');results(1);assert get('.quantpair').count()==1
 print('Desktop navigation, both filters, selected IDs, CSV downloads and exact lookups passed.',flush=True)
 nav=pg.evaluate('()=>[...Object.keys(db.docs), ...Object.keys(titles), "record/L-9dd28297708", "score/S41", "pdf/P496","remainder","recent","family/A101","family/F17","record/L-3da6f08cf77","score/S46","term/"+db.terms[0].term_id]')
 for width in [1440,390]:
  pg.set_viewport_size({'width':width,'height':900})
  for key in nav:
   if nav.index(key)%12==0:print('Checking',width,nav.index(key),key,flush=True)
   goto(key);check_width(key)
   if key in ('home','catalogue','ratings','first','request','thresholds','guide','sparse','best','quant','families','family/A101','latest','record/L-3da6f08cf77','record/L-9dd28297708','score/S41','pdfs','further','cover','reviewed'):shot(key.replace('/','_')+str(width))
 print('Widths tested on',len(nav),'routes, desktop and mobile.',flush=True)
 def in_browser(expr):return pg.evaluate('()=>'+expr)
 print('All rows rendered',in_browser("""[db.criteria.filter(r=>record(r).includes('undefined</')).length,db.pdfs.filter(p=>paperCard(p).includes('undefined</')).length,db.ratings.filter(r=>rating(r).includes('undefined</')).length]"""))
 b.close()
print('Browser diagnostics',issues[:10])
assert not issues
