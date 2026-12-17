from documents import *
import csv
commit=read(D/'PrincipiaMathOrg-tree.json')['sha']
base='https://github.com/PrincipiaMathOrg/collatz/blob/'+commit+'/'
def main():
 with zipfile.ZipFile(D/'early.zip') as z,(D/'history.jsonl').open('w',encoding='utf8') as out:
  k=0;stats=collections.Counter();lat=[]
  for i,f in enumerate(z.infolist()):
   if f.is_dir():continue
   label=f.filename.split('/',1)[-1]
   ext=Path(label).suffix.lower()
   b=z.read(f)
   sha=digest(b)
   if ext=='.pdf':
    k+=1
    file=D/'pdf'/('G%03d.pdf'%k)
    if not file.exists():save(file,b)
    row=dict(id='G%03d'%k,file=str(file),title=Path(label).name,url=base+quote(label),author='PrincipiaMathOrg',kind='pdf',date='')
    record(row)
   elif ext in ['.md','.tex','.txt','.py','.lean','.rst','.html','.json','.c','.cpp','.wl','.ps1','.js','.sh'] and len(b)<6000000 and b'\0' not in b[:4096]:
    out.write(js(dict(id='R%04d'%i,title=label,url=base+quote(label),body=b.decode('utf8','replace'),sha=sha))+'\n')
   stats[ext]+=1
   lat.append([label,ext,sha,len(b),base+quote(label)])
  print('early',sum(stats.values()),stats.most_common(22),k)
 with open('historical-files.csv','w',newline='',encoding='utf-8-sig') as out:
  w=csv.writer(out);w.writerow(['Path','Type','SHA-256','Bytes','Source']);w.writerows(lat)
if __name__=='__main__':main()
