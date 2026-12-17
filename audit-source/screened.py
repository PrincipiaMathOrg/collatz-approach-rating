"""Backlink keyword and name matches to the actual discussion, separate from reviewed judgments."""
import json,csv,re,collections
from guide import read,txt
def esc(x):
 x=str(x)
 return "'"+x if re.match(r'^[\s\x00-\x1f]*[-+=@]',x) else x
m=json.loads(txt('corpus/note_matches.json'))
n=json.loads(txt('corpus/note_quality.json'))
flags={int(r['seq']):r for r in read('paper/note-flags.csv')}
criteria={r['id'] for r in read('Criteria.csv')}
notes={r['ID']:r for r in read('Research-sources.csv') if r['Kind']=='notes'}
assert len(m)==len(n)==1312 and len(flags)==181
assert set(flags)=={q['seq'] for q in m if q['type'] in ('review','negative')}
with open('Note-screen.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out)
 w.writerow(['seq','note','topic','source','search tags','initial match','initial negative language','suggested IDs','direct citations','disposition','criteria','reason'])
 count=collections.Counter()
 for i,(row,x) in enumerate(zip(m,n)):
  index,tag,key,title,_,_,url=x
  assert index==i==row['seq'] and key==row['note']
  hint=' '.join(k for k in row['match'] if k in criteria)
  review=flags.get(i,{})
  direct=notes[key]['Direct ID matches in Criteria']
  if i==1279:
   assert key=='n-dfcdf59ae1'
   review=dict(disposition='mapped',criteria='M37 M38 M39 M40 M41 M42 M43 M44',reason='Graph recovered from the original discussion. The sufficient direction now has a separate counting argument in Paired-landings.md. The claim about polynomial peak heights remains unchecked.')
  disposition=review.get('disposition','')
  count[disposition or 'unclassified']+=1
  ids=review.get('criteria','')
  assert not set(ids.split())-criteria,(key,ids)
  w.writerow(map(esc,[i,key,title,url,row['tags'],row['type'],row['negative'],hint,direct,disposition,ids,review.get('reason','')]))
print('Notes with screening information',count)
