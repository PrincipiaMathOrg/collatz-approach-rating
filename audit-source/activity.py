from pathlib import Path
from datetime import datetime,timedelta,timezone
from collections import Counter
from urllib.parse import quote
import csv,json,os
def stamp(ms):
 return datetime.fromtimestamp(ms/1000,timezone.utc).strftime('%Y-%m-%d %H:%M')
def read(f):return json.loads(Path('corpus/'+f+'.json').read_text('utf-8-sig'))['files']
end='2026-12-17 04:40'
h12='2026-12-16 16:40'
h72='2026-12-14 04:40'
le=read('final/lean');ps=read('final/pdf')
nt={j['id']:j for f in ('notes','late/notes','final/notes') for l in open('corpus/'+f+'.jsonl',encoding='utf-8') if (j:=json.loads(l)).get('id')}
lc='https://principia-math.com/api/collatz/file?path='
repo='https://principia-math.com/api/ws/files/'
pub={r['Source']:r['ID'] for r in csv.DictReader(open('paper-register.csv',encoding='utf-8-sig')) if len(r['ID'])==4 and r['ID'][0]=='P'}
data=[]
for z in le:
 t=stamp(z['updated_at'])
 if h72<=t<end and z['path'].endswith('.lean'):
  data.append([t,'Lean',z.get('author',''),z['path'],lc+quote(z['path'],safe='')+'&raw=1',z['sha'],z.get('sorries','')])
for z in ps:
 t=stamp(z['updated_at'])
 if h72<=t<end:
  url=repo+z['artifact_id']
  assert url in pub,z['path']
  data.append([t,'PDF',z['updated_by']['username'],z['path'],url,pub.get(url,''),''])
for z in nt.values():
 t=z['date']
 if h72<=t<end:data.append([t,'Note',z['author'],z['title'],z['permalink'],z['id'],''])
print('Notes',len(nt), 'PDF linked',sum(1 for x in data if x[1]=='PDF' and x[5]),'PDF count',sum(x[1]=='PDF' for x in data))
out=[]
for cutoff in [h12,h72]:
 z=[x for x in data if x[0]>=cutoff]
 print(cutoff, Counter(x[1] for x in z),Counter(x[1] for x in z if x[2]=='kolpakovalexander'))
 print('Kolpakov funded issuers',sum('OneFamilyFundedIssuer' in x[3] and x[1]=='Lean' and x[2]=='kolpakovalexander' for x in z),'tagged 2828',sum('2828' in x[3] and x[1]=='Lean' and x[2]=='kolpakovalexander' for x in z))
 for account in ['All']+sorted({x[2] for x in z}):
  c=Counter(x[1] for x in z if account=='All' or x[2]==account)
  out.append([cutoff,end,account or '(no attribution)',c['Lean'],c['PDF'],c['Note']])
def safe(x):
 if type(x)==str and x.lstrip().startswith(('=','@','-','+')):return "'"+x
 return x
for name,cols,rows in [('Activity','From UTC|Until UTC exclusive|Account|Lean files last updated|PDFs last updated|Dated notes',out),('Recent','UTC|Type|Account|File or title|Link|PDF or note ID or Lean SHA-256|Listed sorries|In last 12 h',[x+['yes' if x[0]>=h12 else 'no'] for x in sorted(data,reverse=True)])]:
 with open(name+'.csv','w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(cols.split('|'));w.writerows([safe(v) for v in row] for row in rows)
