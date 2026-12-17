"""Frozen per-message and per-page manifest. No bodies, private file paths or access credentials."""
import csv,json,re,hashlib,collections,unicodedata,urllib.parse
from guide import read,txt,Path
from datetime import datetime,timezone
from urllib.parse import urlsplit
D=Path('corpus')
def digest(s):return hashlib.sha256(s.encode('utf8')).hexdigest()
def cell(s):
 s=str(s)
 return "'"+s if re.match(r"^[\s\x00-\x1f]*[-+=@]",s) and not re.fullmatch(r'-\d+(?:\.\d+)?',s) else s
def dump(name,head,records):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(head);w.writerows(map(cell,row) for row in records)
hits=collections.defaultdict(set)
for r in read('Criteria.csv'):
 for url in (r['source']+' '+r['links']).split():
  if not url.startswith('https://principia-math.com/'):continue
  parses=urllib.parse.parse_qs(urlsplit(url).query)
  for k in ('note','msg'):
   for link in parses.get(k,[]):hits[link].add(r['id'])
meta=[]
for kind,num in [('notes',25207),('chat',89973)]:
 found={}
 for batch in ('','late/','final/'):
  for line in open(D/(batch+kind+'.jsonl'),encoding='utf-8'):
   x=json.loads(line);uid=x['id']
   if not uid:continue
   note=kind=='notes'
   date=x['date'] if note else datetime.fromtimestamp(x['created_at']/1000,timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
   place=x.get('title' if note else 'topic') or ''
   ref=x.get('permalink') or ''
   if ref:assert urlsplit(ref).hostname=='principia-math.com'
   tx=x.get('body') or ''
   found[uid]=(kind,uid,date,place,ref,len(tx),digest(tx),batch.rstrip('/') or 'initial',' '.join(sorted(hits[uid])))
 print(kind,len(found),sum(bool(r[8]) for r in found.values()),'cited by ID',sum(not r[4] for r in found.values()),'without link')
 assert len(found)==num
 meta.extend(found.values())
dump('Research-sources',['Kind','ID','UTC','Title or thread','Source','Characters','Body text SHA-256','Collection','Direct ID matches in Criteria'],sorted(meta,key=lambda x:x[2],reverse=True))
pdfs={r['ID']:r for r in read('PDFs.csv')}
pages=[]
for l in open(D/'pdfs.jsonl',encoding='utf8'):
 p=json.loads(l)
 if p['id'] not in pdfs:continue
 ref=pdfs[p['id']]
 assert len(p['pages'])==int(ref['Pages'])
 for pn,t in enumerate(p['pages'],1):
  norm=' '.join(unicodedata.normalize('NFKC',t).replace('\u00ad','').replace('\u200b','').split())
  assert norm
  info=''
  if len(norm)<95:
   info={'G024':'Short references','P665':'Archive hash','P698':'Archive hash','P353e1':'Figure','C093':'Figure'}[p['id']]
  pages.append((p['id'],pn,ref['First identical item'],len(norm),digest(t),info))
assert len(pages)==8069 and sum(x[0]==x[2] for x in pages)==6244
dump('PDF-pages',['ID','Page','First identical item','Normalized characters','Extracted text SHA-256','Short page review'],pages)
print('Pages',len(pages),'with fewer than 95 characters',sum(bool(x[-1]) for x in pages))
