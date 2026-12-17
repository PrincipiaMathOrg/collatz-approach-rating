"""Read additional archive formats, split caches and remaining attached statements as data."""
from documents import *
import csv,tarfile,gzip,lzma,sqlite3
db=sqlite3.connect(D/'sources.sqlite')
def row(i):return read(D/'doc'/(i+'.json'))
def fetch(i,path):
 t=row(i)
 parts=path.split('!')
 if t['kind']=='pdf':
  with fitz.open(t['file']) as pdf:
   names=pdf.embfile_names()
   key=parts[0]
   raw=pdf.embfile_get(names.index(key) if key in names else 0)
 else: raw=Path(t['file']).read_bytes()
 for member in parts[1:]:
  with zipfile.ZipFile(io.BytesIO(raw)) as z:raw=z.read(member)
 return raw
def relevant(name):
 return name.lower().endswith(('.lean','.md','.txt','.tex','.pdf','.csv','.py','.cpp','.rs','.sage','.hs','.rst','.docx','.jsonl.md')) or re.search(r'(?i)(?:readme|proofs?|statement|theorem|criterion|audit)\.(?:html|json)$',name)
def inspect(i,path,raw,depth=0):
 if depth>9:raise ValueError('depth')
 if len(raw)>256*1024**2:raise ValueError('size')
 lab=path.lower();sha=digest(raw)
 if lab.endswith(('.tar.xz','.tgz','.tar','.tar.gz')):
  with tarfile.open(fileobj=io.BytesIO(raw),mode='r|*') as z:
   size=0
   for k in z:
    if k.isfile():
     size+=k.size
     if size>900000000:raise ValueError('size')
     if k.size<36000000 and (relevant(k.name) or k.name.endswith(('.zip','.tar.gz','.tar.xz'))):
      inspect(i,path+'!'+k.name,z.extractfile(k).read(),depth+1)
     else:out.writerow([i,path+'!'+k.name,'data',k.size,''])
  return
 if lab.endswith('.zip.xz'):
  dec=lzma.LZMADecompressor(memlimit=2**28);r=dec.decompress(raw,max_length=2**28)
  if not dec.eof:raise ValueError('xz')
  return inspect(i,path[:-3],r,depth+1)
 if lab.endswith('.lean.gz'):return inspect(i,path[:-3],gzip.GzipFile(fileobj=io.BytesIO(raw)).read(36000000),depth+1)
 if lab.endswith('.zip'):
  with zipfile.ZipFile(io.BytesIO(raw)) as z:
   if sum(k.file_size for k in z.infolist())>1400000000:raise ValueError('zip')
   for k in z.infolist():
    if k.is_dir():continue
    if k.file_size<36000000 and (relevant(k.filename) or k.filename.endswith(('.zip','.tar.gz','.tar.xz'))):inspect(i,path+'!'+k.filename,z.read(k),depth+1)
    else:out.writerow([i,path+'!'+k.filename,'data',k.file_size,''])
  return
 if not relevant(lab) or re.search(r'(?i)(?:wit_pruned\.txt|logs/gen\d+)$',lab):out.writerow([i,path,'data',len(raw),sha]);return
 if lab.endswith('.pdf'):
  st='supplementary PDF'
  code='E'+sha[:8];file=D/'pdf'/(code+'.pdf')
  save(file,raw)
  url,author=db.execute('select url,author from file where id=?',(i,)).fetchone()
  record(dict(id=code,title=path,file=str(file),kind='pdf',url=url,author=author,date=''))
 elif b'\0' in raw[:4096]:st='binary'
 else:
  st='text'
  body=raw.decode('utf8','replace')
  if not db.execute('select 1 from doc where id=?',(sha,)).fetchone():
   title,url,au=db.execute('select title,url,author from file where id=?',(i,)).fetchone()
   db.execute('insert into doc values (?,?,?,?,?,?,?,?,?)',(sha,'attachment',title+' › '+path,body,url,au,i,'',''))
 out.writerow([i,path,st,len(raw),sha])
def main():
 global out
 with open('supplement-register.csv','w',encoding='utf-8-sig',newline='') as ff:
  out=csv.writer(ff);out.writerow(['ID','Archive path','Status','Bytes','SHA-256'])
  select=list(db.execute('select parent,name,status from embedded where status="depth" or status="oversize" or name like "%.tar.xz" or name like "%.tar.gz" or name like "%.tgz" or name like "%.tar" or name like "%.zip.xz" or name like "%.lean.gz"'))
  for i,name,st in select:
   if '.zip.part' in name or i=='L125':continue
   try:inspect(i,name,fetch(i,name))
   except Exception as ex:print('error',i,name,ex)
  with zipfile.ZipFile(row('L125')['file']) as f:
   for i,name,st in select:
    if i=='L125':inspect(i,name,f.read(name.split('!',1)[1]))
  for ids,stub in [(['P723','P722','P720'],'complete-prefix40-source-cache.zip'),(['P733','P732'],'FourRiseAuthorCompiledCache.zip')]:
   parts=[]
   for i in ids:
    p=next(a['name'] for a in row(i)['attachments'] if stub+'.part' in a['name'])
    parts.append(fetch(i,p))
   try:inspect(ids[0],stub,b''.join(parts))
   except Exception as ex:print('error',ids,ex)
 db.commit()
 print('text attachments',db.execute("select count(*) from doc where kind='attachment'").fetchone())
if __name__=='__main__':main()
