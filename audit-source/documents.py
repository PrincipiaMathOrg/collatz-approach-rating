"""Index each PDF page plus attached proof texts, without executing or extracting ZIP paths."""
from harvest import *
import io,zipfile,fitz,traceback,collections,html,unicodedata
from urllib.parse import unquote
repo=Path.cwd().parents[2]
D=Path('corpus')
for k in ('doc','other','emb','img'):(D/k).mkdir(exist_ok=True)
fitz.TOOLS.mupdf_display_errors(False)
fitz.TOOLS.mupdf_display_warnings(False)
def digest(data):return hashlib.sha256(data).hexdigest()
def collect_other():
 remote=read(D/'www-files.json')['files']
 registered={r['artifact_id'] for r in remote}
 links={}
 for name in ['notes','chat']:
  for line in (D/(name+'.jsonl')).open(encoding='utf8'):
   if '/api/ws/files/' not in line and '/api/collatz/chat/file/' not in line:continue
   try:row=json.loads(line)
   except Exception:continue
   for m in re.finditer(r'/api/(?:ws/files/[a-f0-9]{32}|collatz/chat/file/[\w-]+/[^\s)"<>\\\]]+)',row['body']):
    ref=html.unescape(m[0].rstrip(".,:;!?*'|")).split('?')[0].split('#')[0]
    code=ref.split('/')[-1]
    if code in registered or ref in links or any(t in unquote(ref) for t in ('..','\\','\x00')):continue
    key=code if re.fullmatch('[a-f0-9]{32}',code) else digest(ref.encode())[:32]
    ext=Path(unquote(code)).suffix.lower()
    if not ext:ext='.bin'
    if not re.fullmatch(r'\.[0-9a-z]{1,8}',ext):continue
    links[ref]=dict(url=BASE+ref,code=key,source=row['permalink'],name=unquote(code),file=key+ext,author=row['author'])
 records=[]
 for url,m in links.items():
  dst=D/'other'/m['file']
  try:
   if not dst.exists():save(dst,get(url,'any',limit=85000000))
   data=dst.read_bytes()
   m.update(size=len(data),sha=digest(data),type='pdf' if b'%PDF-' in data[:1024] else 'zip' if data.startswith(b'PK\x03\x04') else 'other')
  except Exception as e:m['error']=str(e)[:145]
  records.append(m)
  if not len(records)%20:log('other',len(records),len(links))
 save(D/'more-files.json',js(records).encode())
 log('other','done',len(records),collections.Counter(m.get('type','error') for m in records))
def localpaths():
 for root in [repo/'collatz',repo/'tmp'/'pdfs',repo/'output']:
  for base,dirs,files in os.walk(root):
   dirs[:]=[x for x in dirs if x not in ('.git','.lake','node_modules','closure-atlas','__pycache__','.venv','.wrangler')]
   for f in files:
    if f.lower().endswith(('.pdf','.zip')):yield Path(base)/f
def papers():
 for i,r in enumerate(read(D/'www-files.json')['files'],1):
  code=r['artifact_id']
  yield dict(id=f'P{i:03}',file=str(D/'pdf'/(code+'.pdf')),title=r['path'],url=BASE+'/api/ws/files/'+code,author=r['updated_by']['username'],kind='pdf',date=str(datetime.fromtimestamp(r['updated_at']/1000,timezone.utc).date()))
 for i,p in enumerate(sorted(localpaths()),1):
  yield dict(id=f'L{i:03}',file=str(p),title=p.name,url=p.relative_to(repo).as_posix(),author='workspace',kind=p.suffix[1:].lower(),date='')
 if (D/'more-files.json').exists():
  for i,m in enumerate(read(D/'more-files.json'),1):
   if m.get('type') in ('pdf','zip'):
    yield dict(id=f'C{i:03}',file=str(D/'other'/m['file']),title=m['name'],url=m['url'],author=m['author'],kind=m['type'],date='',reference=m['source'])
def record(item):
 src=Path(item['file']);output=D/'doc'/(item['id']+'.json')
 if not src.exists():return False
 if output.exists():
  r=read(output)
  if r['url']==item['url'] and 'error' not in r:return True
 idx=dict(**item,pages=[],attachments=[],subdocs=[],links=[])
 quota=140*1024**2
 def attachment(label,data,depth):
  nonlocal quota
  ext=Path(label).suffix.lower()
  stamp=digest(data)
  info=dict(name=label,size=len(data),sha=stamp)
  idx['attachments'].append(info)
  if depth>5:info['status']='depth';return
  if len(data)>100*1024**2:info['status']='oversize';return
  if data[:4]==b'PK\x03\x04' or ext=='.zip':
   info['status']='archive'
   try:
    with zipfile.ZipFile(io.BytesIO(data)) as z:
     for member in z.infolist():
      if member.is_dir():continue
      lab=label+'!'+member.filename
      suf=Path(member.filename).suffix.lower()
      rich=suf in ('.lean','.pdf','.zip','.py','.md','.typ','.tex','.txt','.rst','.html','.org','.jl','.sage','.ipynb','.cpp','.cc','.h','.c','.rs','.hs','.wl','.hpp','.m','.docx') or not suf or any(x in member.filename.lower() for x in ['statement','readme','proof.md','theorem','conclusion','summary','assumption','criterion','theory'])
      if not rich or member.file_size>min(24000000 if suf in ('.pdf','.zip') else 7000000,quota) or quota<=0:
       idx['attachments'].append(dict(name=lab,size=member.file_size,status='data' if not rich else 'oversize'));continue
      try:
       quota-=member.file_size
       attachment(lab,z.read(member),depth+1)
      except Exception as e:idx['attachments'].append(dict(name=lab,status='error: '+str(e)[:120]))
   except Exception as e:info['status']='error: '+str(e)[:140]
  elif data[:5]==b'%PDF-':
   if any(d['sha']==stamp for d in idx['subdocs']):info['status']='duplicate pdf';return
   info['status']='embedded pdf'
   try:
    sub=dict(name=label,sha=stamp,pages=[]);idx['subdocs'].append(sub)
    extract(data,sub['pages'],depth+1,label+'!')
   except Exception as e:info['status']='error: '+str(e)[:140]
  elif ext in ('.json','.csv','.tsv','.log','.txt','.jsonl') and (len(data)>1500000 or ext in ('.json','.jsonl','.csv','.tsv','.log') and not re.search(r'(?:summary|claim|theorem|statement|proof\.json|criterion|manifest|status|goal|results)',label,re.I)):
   info['status']='data'
  elif len(data)>7200000:info['status']='oversize'
  elif b'\x00' in data[:4096]:info['status']='binary'
  else:
   text=data.decode('utf8',errors='replace')
   if text.count('\ufffd')>len(text)*.04:info['status']='binary';return
   info['status']='text'
   dst=D/'emb'/(stamp+'.txt')
   if not dst.exists():save(dst,text.encode('utf8','replace'))
 def extract(data,pages,depth,label):
  with fitz.open(stream=data,filetype='pdf') as pdf:
   for page in pdf:
    try:
     tx=page.get_text('text',sort=False)
     pages.append(tx)
     for u in page.get_links():
      if u.get('uri'):idx['links'].append((page.number+1,u['uri']))
     for a in page.annots(types=(fitz.PDF_ANNOT_FILE_ATTACHMENT,)):
      q=a.file_info
      name=q.get('ufilename') or q.get('filename') or 'unnamed'
      if not any(k['name']==label+name for k in idx['attachments']):
       if q.get('size',0)<=100*1024**2:attachment(label+name,a.get_file(),depth+1)
    except Exception as e:idx.setdefault('warnings',[]).append(f'{label} p{page.number+1} '+str(e)[:150])
   for i in range(pdf.embfile_count()):
    q=pdf.embfile_info(i)
    name=q.get('ufilename') or q.get('filename') or q.get('name') or str(i)
    try:
     if q['size']>100*1024**2:idx['attachments'].append(dict(name=label+name,status='oversize',size=q['size']))
     elif not any(k['name']==label+name for k in idx['attachments']):attachment(label+name,pdf.embfile_get(i),depth+1)
    except Exception as e:idx['attachments'].append(dict(name=label+name,status='error: '+str(e)[:130]))
 try:
  if src.stat().st_size>200*1024**2:raise ValueError('local archive larger than 200 MiB')
  data=src.read_bytes();idx['sha']=digest(data)
  if item['kind']=='pdf':extract(data,idx['pages'],0,'')
  else:attachment(src.name,data,0)
 except Exception as e:idx['error']=str(e)[:200]
 save(output,js(idx).encode('utf8','replace'))
 return True
def index():
 docs=list(papers())
 for i,x in enumerate(docs):
  if i%75==0:log('index',i,len(docs))
  record(x)
 log('index','done',len(docs))
if __name__=='__main__':
 for arg in sys.argv[1:] or ['index']:
  if arg=='other':collect_other()
  else:index()
