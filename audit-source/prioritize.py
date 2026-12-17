"""Join the numerical and structural reviews, keeping family screening distinct from panel scores."""
import csv,collections,re,sys
from pathlib import Path
from guide import read,txt
def write(f,r,fields=None):
 with open(f,'w',encoding='utf-8-sig',newline='') as h:
  w=csv.DictWriter(h,fields or list(r[0]))
  w.writeheader()
  for t in r:
   out={k:("'"+v if re.match(r'^[\s\x00-\x1f]*[=+@\-]',v) and not re.fullmatch(r'-?\d+(\.\d+)?',v) else v) if isinstance(v,str) else v for k,v in t.items()}
   w.writerow(out)
def splitrows(file,keys):
 rows=[]
 for line in txt(file).splitlines():
  if not line.strip():continue
  vals=line.split('|')
  assert len(vals)==len(keys),(file,line)
  rows.append(dict(zip(keys,vals)))
 return rows
def organizer():
 keynames='id quantity threshold domain prospect reason'.split()
 out=splitrows('review-bounds.psv',keynames)
 write('review-bounds.csv',out)
 rules={};queries=[]
 for l in txt('structural-groups.txt').splitlines():
  key,rest=l.split('|',1)
  pat,fam,ap,pr,reasons=rest.rsplit('|',4)
  rules[key]=dict(group_key=key,family=fam,approach=ap,prospect=pr,reason=reasons)
  queries.append((key,pat))
 # The smaller labels distinguish languages in the old sources. Merge them when
 # precisely the same obstacle can be described at family level.
 merges={}
 for ln in txt('merge-groups.psv').splitlines():
  ks,fam,ap,pr,reason=ln.split('|')
  for k in ks.split():merges['A'+k]=dict(group_key='A'+ks.split()[0],family=fam,approach=ap,prospect=pr,reason=reason)
 mapped=[]
 for t in read('Statements.csv'):
  if t['id'][0] in 'HD' or t['layer']=='Lean source' and t['group'] in ('Other global criteria','Descent, exits and meetings','Cycle obstructions'):
   for k,p in queries:
    if re.search(p[1:],t['title']) if p.startswith('=') else t['id'] in p.split():break
   else:raise AssertionError(t['id'])
   mapped.append(dict(id=t['id'],**merges.get(k,rules[k])))
 write('review-structural.csv',mapped)
 print('Organizer',len(out),len(mapped))
def assemble():
 allcriteria={r['id']:r for r in read('Criteria.csv') if r['scope']=='full'}
 screen={};groups={};assessments=[]
 for folder,by in [('lean/','Lean reviewer'),('local/','Local reviewer'),('paper/','Paper reviewer'),('review-','Atlas editor')]:
  for table,typ in [('structural','structural'),('bound-ratings' if folder!='review-' else 'bounds','bound')]:
   file=folder+table+'.csv'
   if not Path(file).is_file() and '--prelim' in sys.argv:continue
   values=read(file)
   print(file,len(values),len(set(z.get('group_key','') for z in values)))
   for v in values:
    assert all(v.values()),v
    assert v['id'] in allcriteria,(file,v['id'])
    orig=allcriteria[v['id']]
    assert orig['kind']==typ and orig['id'] not in screen,v['id']
    assert 0<=float(v['prospect'])<=4,v
    v['reviewer']=by
    if typ=='structural':
     k=v['group_key'];group={a:b for a,b in v.items() if a!='id'}
     if k in groups:assert group=={k:v for k,v in groups[k].items() if k!='criteria'},k
     else:groups[k]=dict(**group,criteria=[])
     groups[k]['criteria'].append(orig['id'])
    screen[orig['id']]=v
 from further import supplement_review
 supplement_review(screen,groups,allcriteria)
 if '--prelim' in sys.argv and set(screen)!=set(allcriteria):return
 assert set(screen)==set(allcriteria),set(allcriteria)-set(screen)
 for k in groups:
  g=groups[k];g['records']=len(g['criteria']);g['criteria']=' '.join(g['criteria'])
 listings=[]
 for t in allcriteria.values():
  v=screen[t['id']]
  v.update(panel=t['reviews'],origin=t['origin'],layer=t['layer'],source_group=t['group'],source=t['source'],line=t['line'],title=t['title'])
  if t['kind']=='bound':listings.append(v)
  else:assessments.append(v)
 fields='panel origin layer source_group source line title'.split()
 write('Quantitative.csv',listings,'id quantity threshold domain prospect reason reviewer'.split()+fields)
 write('Structural-review.csv',assessments,'id group_key family approach prospect reason reviewer'.split()+fields)
 fams=sorted(groups.values(),key=lambda a:(-float(a['prospect']),a['group_key']))
 write('Families.csv',fams,'group_key family records prospect approach reason reviewer criteria'.split())
 print('ALL',len(screen),'numerical',len(listings),'structural',len(assessments),len(fams),'family screening')
 print('quantitative',collections.Counter(str(float(v['prospect'])) for v in listings))
 print('structural',collections.Counter(str(float(v['prospect'])) for v in fams))
def cross():
 clauses=read('Criteria.csv')
 full={r['id']:r for r in clauses if r['scope']=='full'}
 assigned={r['id']:r for r in read('Structural-review.csv')}
 primary=read('Quantitative.csv');secondary=[]
 for v in primary:v['entry']='Quantitative'
 seen={v['id'] for v in primary}
 for folder,by in [('lean/','Lean reviewer'),('local/','Local reviewer'),('paper/','Paper reviewer'),('','Atlas editor')]:
  if folder:
   file=Path(folder+'cross-bounds.csv')
   if not file.exists() and '--prelim' in sys.argv:continue
   data=read(file)
  else:data=splitrows('cross-bounds.psv','id quantity threshold domain prospect reason'.split())
  for v in data:
   k=v['id']
   assert k in assigned and k not in seen,k
   assert by==assigned[k]['reviewer'],(k,by,assigned[k]['reviewer'])
   assert set(v)==set('id quantity threshold domain prospect reason'.split()) and all(v.values()) and 0<=float(v['prospect'])<=4,v
   seen.add(k)
   orig=full[k]
   v.update(reviewer=by,panel=orig['reviews'],origin=orig['origin'],layer=orig['layer'],source_group=orig['group'],source=orig['source'],line=orig['line'],title=orig['title'],entry='Structural cross-reference')
   secondary.append(v)
 print('Also quantitative',len(secondary))
 write('Also-bounds.csv',secondary,list(primary[0]))
 est=primary+secondary
 write('Estimates.csv',est,list(primary[0]))
 qById={t['id']:t for t in est}
 reg=[]
 for k,r in full.items():
  g=assigned.get(k,{})
  q=qById.get(k,{})
  info=q or g
  vals=dict(id=k,kind=r['kind'],origin=r['origin'],title=r['title'],statement=r['statement'],dependencies=r['dependencies'],obstruction=r['obstruction'],quantity=q.get('quantity',''),threshold=q.get('threshold',''),domain=q.get('domain',''),assessment_level='Individual estimate' if q else 'Structural family',prospect=info['prospect'],reason=info['reason'],reviewer=info['reviewer'],group_key=g.get('group_key',''),family=g.get('family',''),family_prospect=g.get('prospect',''),panel=r['reviews'])
  vals.update({key:val for key,val in r.items() if key not in vals and key!='reviews'})
  reg.append(vals)
 write('All-Z.csv',reg)
 print('Complete',len(reg),'indexed estimates',len(est))
if __name__=='__main__':organizer();assemble();cross()
