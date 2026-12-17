"""Integrate note and conversation follow-ups. Keep their individual assessments, exact source and scope."""
import csv,re,json,sqlite3
from urllib.parse import urlsplit,parse_qs
from pathlib import Path
from guide import read,txt
from collections import Counter
files={'lean/chat-extra.csv':'Lean reviewer','local/chat-extra.csv':'Local reviewer','paper/chat-extra.csv':'Paper reviewer','paper/flag-extra.csv':'Paper reviewer'}
def supplement():
 for path,by in files.items():
  if Path(path).is_file():
   for row in read(path):yield row,by
 for line in txt('note-review.psv').splitlines():
  cols='id kind origin group title statement dependencies obstruction refs score reason quantity threshold domain'.split()
  r=dict(zip(cols,line.split('|')))
  assert len(r)==(14 if r['kind']=='bound' else 11)
  yield dict(r,scope='full'),'Atlas editor'
def additional(C,add,pub,note,known_notes):
 h={q['path']:q for q in json.loads(txt('corpus/final/lean.json'))['files']}
 db=sqlite3.connect('file:lean/scratch/decls.sqlite?mode=ro',uri=True)
 def url(k):
  if k in ('3337aa612f7c405595faed03080b2c7e','b634505046714d9d991f783d94db59a7'):return 'https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=Think%3A+Small+vertex+covers+for+paired+first+landings+of+q+an&msg='+k
  if k.startswith('n-'):
   assert k in known_notes,k
   return note(k)
  if k in C:return C[k]['source']
  code,_,p=k.partition('.')
  assert code in pub,k
  return pub[code]['Source']+('#page='+p if p else '')
 for r,by in supplement():
  key=r['id']
  if not r.get('source'):
   links=list(dict.fromkeys(url(k) for k in r['refs'].split()))
   r.update(source=links[0],links=' '.join(u for u in links if u.startswith('https://')),line=r['refs'].split()[0])
  source=r['source']
  indexed=key.startswith('CH-')
  r.update(layer='Research notes',source_type='Project evidence',status='On paper' if r['origin']=='explicit' else 'Inferred on paper',
           index_pass='Message and source review' if indexed else 'Second note screen',
           form='Named condition with its dependencies',assessment='The stated input remains open. Read the cited source for the full definitions.')
  if indexed:
   if key=='CH-L04':r.update(status='Requires a proposed induction')
  elif key in ('M12','M13','M14'):r.update(layer='PDF review',source_type='PDF')
  elif key in ('M02','M10','M11','M16','M27','M28','M29','M30','M31','M32','M34','M38','M39','M40','M41','M42','M43','M44'):r.update(layer='Combined implications')
  if key=='CH-R02':
   r.update(status='Conditional on an external paper',line='rStation 380 v1, Theorem 1',
    dependencies='Assume the unrefereed Theorem 1. From the selected odd iterate n₀ let nᵢ₊₁ be the odd part of 3nᵢ+1. G_tail is the span of the classes of nᵢ for i≥1 modulo rational squares in the positive rationals. Apply the theorem at n₀. Halving handles positive even starts.',
    obstruction='I checked the theorem statement and definition in the cited paper, without verifying its proof. The upper bound must hold over an infinite suffix.')
  if key in ('M02','M04'):r.update(status='Reduction replayed in the audit')
  if key in ('M35','M36'):r.update(status='Reported local Lean connection')
  if source.startswith('https://principia-math.com/api/collatz/file?'):
   path=parse_qs(urlsplit(source).query)['path'][0]
   ctx=h[path]
   row=db.execute("select name,header,vars from d where sha=? and line=?",(ctx['sha'],int(r['line']))).fetchone()
   r.update(layer='Lean source',source_type='hosted',status='Hosted',path=path,author=ctx['author'],form='Specialization or application of a hosted declaration',assessment='Reached through a discussion reference. Theorems were read in the frozen source without a new kernel check.',diagnostic='No new import or axiom check')
   if row:
    r['lean_header']=row[0]+' '+row[1];r['section_context']=row[2] or ''
   else:print('No exact line',key,path,r['line'])
  assert r['scope'] in ('full','escape','cycle','blocked','partial','branch')
  assert r.get('reason') and 0<=float(r.get('score',-1))<=4
  if r['kind']=='bound':assert all(r.get(k) for k in ('quantity','threshold','domain')),key
  add(r)
 db.close()
def supplement_review(screen,groups,allcriteria):
 gseen={}
 for r,by in supplement():
  if r['scope']!='full':continue
  k=r['id']
  assert k in allcriteria and k not in screen,k
  item=dict(id=k,prospect=r['score'],reason=r['reason'],reviewer=by)
  if r['kind']=='bound':
   for t in ['quantity','threshold','domain']:item[t]=r[t]
  else:
   # These are individual, not bulk ratings. Combine only identical assessment text on genuinely related cases.
   key=(r['group'],by,r['reason'],r['score'])
   grp=gseen.setdefault(key,'V'+k.replace('-',''))
   if grp in groups:
    groups[grp]['criteria'].append(k)
   else:
    groups[grp]=dict(group_key=grp,family=r['title'],approach=r['group'],prospect=r['score'],reason=r['reason'],reviewer=by,criteria=[k])
   item.update(group_key=grp,family=groups[grp]['family'],approach=r['group'])
  screen[k]=item
def conversations(C,write):
 m=json.loads(txt('corpus/chat_quality.json'))
 findings=[]
 for folder,by,init in [('paper','Paper reviewer',0),('lean','Lean reviewer',256),('local','Local reviewer',512)]:
  rows=read(folder+'/chat-map.csv')
  assert {int(r['seq']) for r in rows}==set(range(init,init+256)) and len(rows)==256
  for r in rows:
   seq=int(r['seq']);n,tag,uid,title,frag,b,url=m[seq]
   assert n==seq and r['reason'] and r['disposition'] in {'context','new','blocked','mapped','partial'}
   stems=r['criteria'].split()
   assert all(i in C for i in stems),(seq,stems)
   findings.append(dict(seq=seq,disposition=r['disposition'],criteria=r['criteria'],reason=r['reason'],reviewer=by,topic=title,source=url,message=uid))
 assert len({r['message'] for r in findings})==len(m)==len(findings)==768
 write('Discussion.csv',sorted(findings,key=lambda r:r['seq']))
 print('Discussion',Counter(q['disposition'] for q in findings))
