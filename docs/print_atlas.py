"""Create the three indexed print volumes from the reviewed tables. Windows, ReportLab."""
from guide import read,txt
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from fontTools.ttLib import TTFont as FFont
from functools import lru_cache
from urllib.parse import urlparse
import sys, re, math, itertools, collections, json, html
out=Path('output/pdf');out.mkdir(parents=True,exist_ok=True)
tmp=Path('tmp/pdfs');tmp.mkdir(parents=True,exist_ok=True)
W,H=A4
L=39;R=W-L;C=R-L
ink='#152f31';teal='#006859';text='#233b3a';muted='#485f5e';warm='#9b4220'
light='#e8f4ee';rule='#c9dbd4';paper='#f6f8f6';white='#ffffff';tan='#fbf2e8'
fontnames={'B':'seguisb.ttf','R':'segoeui.ttf','Q':'georgia.ttf','M':'consola.ttf','S':'seguisym.ttf'}
maps={};widths={}
for font,name in fontnames.items():
 fn=str(Path('C:/Windows/Fonts')/name)
 pdfmetrics.registerFont(TTFont(font,fn))
 maps[font]=FFont(fn).getBestCmap()
 widths[font]=pdfmetrics.getFont(font).face.charWidths
formats={'𝔽':'F','𝓝':'nhds','𝔼':'E','𝒟':'D','ᐟ':'⁄','\u00ad':'','\u200b':'','\ufeff':''}
def clean(v):
 s=str(v).replace('⁻¹ᐟ²','^(−1/2)').translate(str.maketrans(formats))
 return re.sub(r"^'(?=[+@=\-])",'',' '.join(s.split()))
@lru_cache(None)
def char(font,c):
 cp=ord(c)
 for f in [font,'R','S']:
  if cp in maps[f]:return f,widths[f][cp]/1000
 raise ValueError((font,c,hex(cp)))
def length(s,font='R',pt=10):
 return sum(char(font,c)[1] for c in clean(s))*pt
def lines(s,w,font='R',pt=10):
 # Whitespace is collapsed by the source register. Break only very long tokens.
 s=clean(s)
 if not s:return []
 ws=[char(font,c)[1]*pt for c in s]
 out=[];i=0
 while i<len(s):
  j=i;ww=0;cut=-1
  while j<len(s) and ww+ws[j]<=w-.1:
   if s[j]==' ':cut=j
   ww+=ws[j];j+=1
  end=j if j==len(s) or s[j]==' ' or cut<=i else cut
  assert end>i,(s[i:i+20],w)
  out.append(s[i:end].strip())
  i=end
  while i<len(s) and s[i]==' ':i+=1
 return out
def url(s):
 return s.startswith('https://') and urlparse(s).netloc in ('principia-math.com','github.com','arxiv.org','www.lmfdb.org','pure.mpg.de','raw.githubusercontent.com')
def sUrl(r):
 return next((x for x in [r.get('source','')]+r.get('links','').split() if url(x)),None)
def bookletText(name,prefix=''):
 return (prefix+name).replace('CollatzConjecture.','')
class Book:
 def __init__(self,name,title,subtitle):
  self.n=name;self.c=canvas.Canvas(str(out/(name+'.pdf')),pagesize=A4,pageCompression=1)
  self.c.setTitle(title);self.c.setAuthor('Principia Collatz project · independent source review')
  self.c.setSubject(subtitle);self.c.setCreator('Research atlas · 17 December 2026')
  self.page=0;self.title=title;self.subtitle=subtitle;self.ids={};self.toc={};self.marks=set()
  self.lines=[];self.levels=[]
 def rect(self,x,y,w,h,color):
  self.c.setFillColor(HexColor(color));self.c.rect(x,H-y-h,w,h,stroke=0,fill=1)
 def rule(self,y,x=L,w=C,color=rule,h=.6):self.rect(x,y,w,h,color)
 def go(self,target,x,y,w,h):
  if not target:return
  xy=(x,H-y-h,x+w,H-y)
  if target.startswith('#'):self.c.linkRect('',target[1:],xy,relative=0,thickness=0)
  else:
   assert url(target),target
   self.c.linkURL(target,xy,relative=0,thickness=0)
 def mark(self,id,title='',level=0,top=0):
  assert id not in self.marks,id
  self.marks.add(id);self.c.bookmarkPage(id,fit='XYZ',left=0,top=H-top,zoom=0)
  self.toc[id]=self.page
  if title:self.c.addOutlineEntry(title,id,level,closed=level==0)
 def one(self,x,y,s,font='R',pt=10,color=text,align='left',link=None,maxw=None):
  s=clean(s);w=length(s,font,pt)
  if maxw and w>maxw+.2:raise ValueError(('wide',self.page,str(round(w,1))+'/'+str(round(maxw,1)),s))
  if align=='right':x-=w
  if align=='center':x-=w/2
  assert -.5<=x and x+w<W+.5 and 0<=y and y+pt<H,(self.page,x,y,w,s)
  self.c.setFillColor(HexColor(color))
  left=x
  for f,t in itertools.groupby(s,key=lambda c:char(font,c)[0]):
   phrase=''.join(t)
   self.c.setFont(f,pt);self.c.drawString(left,H-y-pt,phrase)
   left+=sum(char(f,c)[1] for c in phrase)*pt
  if link:self.go(link,x,y,w,pt*1.35)
  self.lines.append((self.page,x,y,w,pt))
  return y+pt*1.34
 def para(self,x,y,s,w=C,font='R',pt=10,color=text,lead=1.38,link=None):
  ls=lines(s,w,font,pt)
  for p in ls:
   self.one(x,y,p,font,pt,color,link=link,maxw=w)
   y+=pt*lead
  return y
 def tiny(self,x,y,s,col=teal,link=None):
  return self.one(x,y,s.upper(),'B',8.2,col,link=link)
 def begin(self,label,title='',key=None,heading='',sub='',level=0):
  if self.page:self.c.showPage()
  self.page+=1
  if key:self.mark(key,heading or title or label,level)
  self.rect(0,0,W,5,ink)
  self.one(L,19,'COLLATZ     /     RESEARCH ATLAS','B',8.3,teal,link='#start' if self.page>1 else None)
  self.one(R,19,label,'B',8.3,muted,'right',maxw=345)
  self.rule(39)
  self.rule(H-39)
  self.one(L,H-30,'17 DEC 2026   ·   04:40 UTC      /      Source review    ·    Conditional statements','R',8.0,muted)
  self.one(R,H-31,str(self.page),'B',9.5,teal,'right')
  y=52
  if title:y=self.para(L,y,title,C,'Q',23,ink,1.18)+7
  if sub:y=self.para(L,y,sub,C,'R',10,muted,1.32)+10
  return y
 def save(self):
  self.c.save()
  (tmp/(self.n+'-map.json')).write_text(json.dumps(dict(pages=self.page,ids=self.ids,toc=self.toc),indent=1),encoding='utf8')
  print(self.n,self.page,'pages',len(self.ids),'records',len(self.lines),'lines',flush=True)
 def register(self,k):
  assert k not in self.ids,k
  self.ids[k]=self.page
 def note(self,y,s,head=None,pt=10.2):
  h=pt*1.4*len(lines(s,C-32,'R',pt))+25+(18 if head else 0)
  self.rect(L,y,C,h,light);self.rect(L,y,2.4,h,teal)
  top=y+11
  if head:self.tiny(L+15,top,head);top+=18
  self.para(L+15,top,s,C-32,'R',pt,text,1.4)
  return y+h+13
 def links(self,y,pairs):
  x=L
  for label,target in pairs:
   w=length(label,'B',9)+17
   if x+w>R:y+=24;x=L
   self.rect(x,y,w,19,light);self.one(x+8,y+3,label,'B',9,teal)
   self.go(target,x,y,w,19);x+=w+7
  return y+30
 def check(self,y):
  if y>H-43:raise RuntimeError(('bottom',self.page,y,H-43))
a=read('All-Z.csv');A={r['id']:r for r in a}
q=read('Estimates.csv');s=read('Ratings.csv');t=read('Families.csv')
docs={r['ID']:r for r in read('PDFs.csv')}
def cite(pid,page=1):return docs[pid]['Source']+'#page='+str(page)
def src(i):
 v=sUrl(A[i]);assert v,i
 return v
layers=['Combined implications','Research notes','PDF review','Local papers','Early campaign','Lean source']
def volCover(B,number,variant,n,intro,counts,labels):
 y=B.begin('VOLUME '+str(number)+'     /     3',key='start',heading='How to use this volume')
 B.tiny(L,69,'Principia  /  Collatz conjecture')
 B.one(L,94,variant,'Q',31,ink,maxw=C)
 y=B.para(L,154,intro,C,'Q',14,text,1.47)
 y+=20
 B.rule(y);y+=11
 for j,(num,word) in enumerate(labels):
  x=L+j*C/3
  B.one(x,y,f'{num:,}','Q',25,teal)
  B.one(x,y+35,word,'B',9.4,muted,maxw=C/3-4)
 y+=65;B.rule(y);y+=28
 B.tiny(L,y,'Jump to a source group');B.one(R,y,'RECORDS','B',8.2,muted,'right');y+=16
 for j,k in enumerate(layers):
  B.rule(y);B.one(L,y+9,'0'+str(j+1),'M',9,muted)
  B.one(L+32,y+7,k,'B',12,teal);B.one(R,y+7,f'{counts[k]:,}','B',12,ink,'right')
  B.go('#layer'+str(j),L,y,C,32);y+=33
 B.rule(y);y+=22
 y=B.note(y,'Use each identifier to find the full record in the offline atlas. A source link opens the cited file when it is available online. For local records, use the original checkout and the locator in the CSV. Repeated records often describe the same mathematical problem.','How to follow a statement')
 y=B.para(L,y,'Scores are subjective priorities out of 4. A 1 points to a major missing principle. A 2 indicates a mechanism without uniform control. A 3 would require a credible remaining step with strong tests. A 4 would be a bounded, well-supported task. The numerical assessments have one reviewer each. The separate panel rates 46 selected targets.',C,'R',10,muted,1.35)+9
 y=B.para(L,y,'Print notation uses F, E, D and nhds for the corresponding mathematical field, expectation, script D and neighborhood symbols where needed. The source and UTF-8 CSV preserve the exact notation. These reports cover a frozen collection. No new Lean build or comparator verdict is claimed.',C,'R',9,muted,1.35)
 B.check(y)
def listVolume(numeric):
 name='Quantitative' if numeric else 'All-statements'
 title='Numerical conditions' if numeric else 'Sufficient statements'
 data=q if numeric else a
 groups=collections.defaultdict(lambda:collections.defaultdict(list))
 for r in data:groups[r['layer']][r['source_group'] if numeric else r['group']].append(r)
 B=Book(name,title,'Collatz research atlas · Proof conditions under the listed assumptions')
 if numeric:
  intro='Which quantity has to reach which target? Each entry gives the direction of the estimate and the domain where it would have to hold. The other premises in the cited statement remain necessary.'
  n=sum(r['entry']=='Quantitative' for r in data)
  labels=[(len(data),'estimates indexed'),(n,'primary bounds'),(len(data)-n,'structural cross-references')]
 else:
  intro='What would suffice for the full conjecture? Read each statement with its assumptions. The register includes conditional reductions, derived applications and drafts. A sufficient input can still be as hard as the conjecture itself.'
  n=sum(r['origin']=='explicit' for r in data)
  labels=[(len(data),'full-conclusion records'),(n,'explicit'),(len(data)-n,'inferred')]
 volCover(B,2 if numeric else 3,title,len(data),intro,collections.Counter(r['layer'] for r in data),labels)
 y0=56;bottom=H-49
 for j,layer in enumerate(layers):
  def fresh(first=False):
   B.begin(('ESTIMATES' if numeric else 'STATEMENTS')+'     /     '+layer.upper(),key='layer'+str(j) if first else None,heading=layer)
   return y0
  y=fresh(True);total=0
  for no,(sect,values) in enumerate(sorted(groups[layer].items())):
   if numeric:values=sorted(values,key=lambda r:(-float(r['prospect']),r['id']))
   else:values=sorted(values,key=lambda r:(r['kind'],r['title'].lower(),r['id']))
   new=True;groupLabel=sect
   if length(groupLabel,'Q',16)>C-30:print('Long heading?',sect)
   for r in values:
    k=r['id'];x=A[k];total+=1
    readp=sUrl(x)
    cross=numeric and r['entry']!='Quantitative'
    heading='  /  '.join([k,('Inferred' if x['origin']=='implicit' else 'Explicit'),('Also structural' if cross else ('Bound' if x['kind']=='bound' else 'Structural'))])
    fkey=x.get('group_key')
    if x.get('panel'):heading+='  /  '+x['panel']
    if numeric:
     note='     '+r['reviewer']+'   '+r['prospect']+'/4'
    else:
     note=('Family '+fkey if x['assessment_level']=='Structural family' else 'Estimate')+'   '+x['prospect']+'/4'
    source='Online source' if readp else 'File in checkout'
    version=r['line']
    if version.isnumeric():source+=' · line '+version
    elif len(version)<30 and version:source+=' · '+version
    if not numeric:source+='    /    '+x['status']
    # Lay out wrapped lines first and keep the entire item together.
    def item(scale):
     body=[];yp=0
     def row(words,font='R',size=9.4,color=text,extra=4,indent=0,lh=1.32):
      nonlocal yp
      size*=scale
      for l in lines(words,C-indent,font,size):
       body.append((L+indent,yp,l,font,size,color))
       yp+=size*lh
      yp+=extra
     if numeric:
      row(r['quantity'],'B',11.4,ink,3)
      row(r['threshold'],'B',10.5,teal,4)
      row(r['domain'],'R',9.65,text,4)
      row(r['reason'],'R',9.1,muted,4)
     else:
      row(bookletText(x['title']),'B',10.7,ink,4)
      row(x['statement'],'R',9.75,text,4)
      if len(x['statement'])<76 and x['definition'] and not r['quantity']:
       # The supplied signature remains controlling. Use short locally named previews only.
       frags=x['definition'].split(' | ')
       here=[seg for seg in frags if any(name in x['statement'] for name in re.findall(r'^([\w.]+)\b',seg) for name in [name.split('.')[-1]])]
       if here and len(here[0])<=325:
        row('Definition guide    '+here[0],'R',9.05,teal,4)
      if r['quantity']:row('Numerical test    '+r['quantity']+'    /    '+r['threshold'],'B',9.05,teal,4)
      if x['dependencies']:row('Assumptions   ·   '+x['dependencies'],'R',9.1,text,3)
      if x['section_context'] and ('include' in x['section_context'] or ' : ∀ ' in x['section_context'] or ' : Prop)' in x['section_context']):
       row('Section context    '+x['section_context'],'R',8.55,muted,3)
      if x['obstruction']:row('Caution   ·   '+x['obstruction'],'R',8.9,muted,4)
     return body,yp+17+17+17
    scale=1
    body,h=item(scale)
    while h+30>bottom-y0 and scale>.72:scale-=.04;body,h=item(scale)
    assert h+30<=bottom-y0,(k,h,scale)
    if y+h+(30 if new else 0)>bottom:y=fresh();showTitle=True
    else:showTitle=new
    if showTitle:
     if new:B.mark('group'+str(j)+'-'+str(no),sect+'  ('+str(len(values))+')',1,top=y-9)
     B.one(L,y,groupLabel,'Q',15.2,teal,maxw=C-15)
     y+=30;new=False
    B.register(k);B.rule(y)
    B.one(L,y+6,heading,'B',8.2,teal,maxw=C-95)
    B.one(R,y+6,source,'R',8.2,teal if readp else muted,'right',link=readp,maxw=C-length(heading,'B',8.2)-10)
    y+=21
    for xx,yy,st,ft,pt,cl in body:B.one(xx,y+yy,st,ft,pt,cl,maxw=R-xx)
    y+=h-21
    B.one(L,y-24,note,'B',8.4,muted)
    if not numeric and fkey and x['assessment_level']=='Structural family':
     label=x['family']
    elif numeric:label=bookletText(x['title'])
    else:label='See the numerical index for the individual assessment.'
    if length(label,'R',8.25)>C-133:
     label=lines(label,C-140,'R',8.25)[0]+'…'
    B.one(R,y-24,label,'R',8.25,muted,'right',maxw=C-length(note,'B',8.4)-5)
    B.check(y)
  print(' ',name,layer,total,B.page,flush=True)
 assert len(B.ids)==len(data)
 B.save()
leanRoot='https://principia-math.com/api/collatz/file?path=Collatz%2F'
def leanLink(s):return leanRoot+s.replace('/','%2F')+'.lean&raw=1'
def review():
 B=Book('Collatz-review','What would prove Collatz?','The Principia project · An audit of sufficient conditions')
 def topic(y,title,s='',size=10.7):
  y=B.para(L,y,title,C,'Q',15.5,ink,1.25)+6
  if s:y=B.para(L,y,s,C,'R',size,text,1.42)+14
  return y
 def strip(y,cols,rows,spans,step=21):
  pts=[L+sum(spans[:i])+8 for i in range(len(cols))]
  B.rect(L,y,C,step,ink)
  for n,words in enumerate([cols]+rows):
   if n and n%2==1:B.rect(L,y,C,step,paper)
   for j,v in enumerate(words):
    a=pts[j] if j==0 else pts[j]+spans[j]-16
    B.one(a,y+(step-12.4)/2,v,'B' if n==0 or j==0 else 'R',9.45,white if not n else ink,'left' if not j else 'right',maxw=spans[j]-14)
   y+=step
  B.rule(y)
  return y+16
 y=B.begin('VOLUME 1     /     3',key='start',heading='What would prove Collatz?')
 B.rect(L,66,26,3,teal)
 B.tiny(L,84,'Principia   /   Independent project review')
 B.one(L,111,'What would prove Collatz?','Q',33,ink,maxw=C)
 y=B.para(L,173,'The clearest opening is a proof that can use several known successes at once. The obstacle is making that construction work at every allowed input, with the earlier comparisons still available.',C,'Q',14,ink,1.46)
 y+=25
 B.rule(y);y+=15
 for j,(word,desc,dest) in enumerate([(f'{len(a):,}','sufficient-condition records','#inventory'),(str(len(q)),'quantitative entries','#numeric'),(str(len(s)),'three-reviewer targets','#leaders')]):
  x=L+j*C/3
  B.one(x,y,word,'Q',27,teal)
  B.one(x,y+37,desc,'B',9.4,muted,maxw=C/3-4)
  B.go(dest,x,y,C/3-8,52)
 y+=68;B.rule(y);y+=23
 y=topic(y,'Has the project tried hard enough?','The record shows extensive work. There are 97 documented early approaches, detailed negative tests and exact certificate families. All 18,821 nonempty Sparse outputs have a paid subfamily on paper. I could substantiate whole coverage for at least 31 of 18,822 outputs, including one empty output.')
 y=topic(y,'Would finishing request 2828 finish the conjecture?','Under its original earlier-comparison assumption, it would discharge that one request. There is another way to use just one class. For x = 127950236832292 + 3³⁰t, prove that whenever x+1 reaches 1, x reaches 1, for all sufficiently large t. The implication must be unconditional on prior comparisons.')
 y=B.note(y,'The project still has two official open steps. A conditional reduction shows how a proposed input would suffice. No new universal proof or end-to-end Lean verdict is claimed here.','Status at 04:40 UTC on 17 December 2026')
 y=B.links(y,[('Coverage','#inventory'),('Best target','#best'),('Why it works','#proof'),('2828','#request'),('Estimates','#numeric'),('Rankings','#leaders')])
 B.check(y)
 # Inventory
 y=B.begin('FINDINGS     /     01','What the inventory covers','inventory',sub='The source counts include overlapping versions and inferences. The lists are a map of choices, never a count of independent proofs or of conjuncts that must all be completed.')
 entries=[]
 for label in layers:
  rows=[r for r in a if r['layer']==label]
  entries.append([label]+[f'{v:,}' for v in (sum(r['kind']=='bound' for r in rows),sum(r['kind']=='structural' for r in rows),sum(r['origin']=='explicit' for r in rows),sum(r['origin']=='implicit' for r in rows),len(rows))])
 nb=sum(r['kind']=='bound' for r in a);ne=sum(r['origin']=='explicit' for r in a)
 entries.append(['All full conclusions']+[f'{v:,}' for v in (nb,len(a)-nb,ne,len(a)-ne,len(a))])
 y=strip(y,['Material','Bounds','Structural','Explicit','Inferred','Total'],entries,[150,72,81,73,75,C-451],20)
 y=topic(y,'The three lists',f'Volume 2 contains {nb:,} primary quantitative conditions plus {len(q)-nb:,} quantitative cross-references from the structural list. Volume 3 covers all {len(a):,} full-conclusion records, including {len(a)-nb:,} structural statements. The atlas assigns those statements to {len(t):,} families. The numerical estimates and families have one reviewer each. The panel compared {len(s)} targets on the same scale.',10.1)
 y=topic(y,'The project over the last 12 and 72 hours')
 y=strip(y,['Window ending 04:40 UTC','Lean paths','PDF paths','Dated notes'],[['Project · 12 hours','925','95','1,200'],['Kolpakov · 12 hours','392','50','4'],['Project · 72 hours','5,858','483','13,760'],['Kolpakov · 72 hours','1,682','127','108']],[218,96,96,C-410],20)
 y=B.para(L,y,'Each file is counted at its last update. Of Kolpakov’s 392 Lean paths, 251 are issuer modules and 10 mention 2828. At the original guarded rank the dashboard reports 21 of 40 families and 178 of 423 exact runs closed. The alternatives with 138 or 128 runs left use different minimum ranks and still need their own Sparse arguments.',C,'R',10,text,1.4)+15
 y=topic(y,'Other scopes','The archive also records 322 conditions for boundedness, 108 for excluding cycles, 15 branch or partial results and eight blocked formulations. One complete result of each of the two official kinds suffices when both reach their required goals. The two lists keep those combinations implicit.',10.1)
 y=B.links(y,[('Open steps',leanLink('OpenSteps')),('Reduction',leanLink('Reduction')),('Original rank dashboard','https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=a45e7d92be704e29acd89f7aeaf6054c')])
 B.check(y)
 # S46
 y=B.begin('FINDINGS     /     02','One crossing with two earlier premises','best',sub='S46   /   D108–D109   /   Mean 2.73 out of 4. This is a paper combination of the Lean path reduction and the missing-middle certificates. Its central obligation remains open.')
 y=B.note(y,'For each eligible configuration and each candidate w, obtain Buy or derive any target from the available inputs together with w and 3w. The allowed moves include a rule using two earlier successes.','What would suffice')
 y=topic(y,'Fix the exact configuration','Use all of PowerInterior.joint_iff, lines 65–67. Keep Demand, Site, Limit, Anchor, Balance and Residual at the same parameters. In particular, do not exchange the original prices for prices from another rank. Buy is the original choice of a crossing, a patch or the prescribed label. Let m denote the first omission at these cutoffs.',10.4)
 y=B.para(L,y,'Inputs include 1 through m−1, then 9x, 27z, 2m−1, 3m−1, 3m, 3m+3 and six adjacent-rule sources. The targets are 27x, 9z, m, 2m+1, 3m+1, 3m+2 and six destinations. Add 6w+1 as a target. Use x≤203m, z≤769m and 9 min(x,z)≤40m. Only the smaller trit index has the last bound.',C,'R',10.4,text,1.42)+13
 y=topic(y,'Choose the candidates','Retain the two products of the fixed P041 contact table. Discard any meeting from an input to an original target with both clocks through 23. For the surviving m consider the positive odd w left by P052 with m≤6w+1, 173w≤4381m and the sharper cases on the next page.',10.4)
 y=topic(y,'Use only these moves')
 for n,sent in enumerate(['Ordinary shortcut steps in either direction. T(2k)=k and T(2k+1)=3k+2.','The comparison c↔9c−1 for Valid c when its traded rank is strictly below that of d, or its door rank is strictly below that of b. This is the exact Funded d b c test.','For odd positive q, use 9q→27q when q<x and 27q→9q when q<z. Each of six adjacent directions must be in its own zone and strictly before its own cutoff.','If both r and 3r have been derived for the same positive odd r<w, add 6r+1. Using just one premise, or using this rule at w, breaks the argument.'],1):
  B.one(L,y,str(n).zfill(2),'B',9.9,teal);y=B.para(L+28,y,sent,C-28,'R',10.2,text,1.39)+7
 y+=5
 y=B.links(y,[('Interior criterion',src('L-eb049fe5ce5')),('Inputs and outputs',src('L-9dd28297708')),('Funded',leanLink('Ledger/PowerDirectedPrice')),('Buy',leanLink('Ledger/PowerTwinBoundary'))])
 B.check(y)
 y=B.begin('FINDINGS     /     03','Why the combined condition suffices','proof',sub='This argument uses the same predicate for all signs. It does not assume that the first omission at a restricted rank is the least failure of the true reaching function.')
 y=topic(y,'Start with only the original moves','Suppose Buy and Bridge both fail in a case of PowerInterior.joint_iff. Define P(n) to mean that n can be reached by a Walk from some permitted input. Each Walk predicate is Strict. Their union preserves every unary implication and equivalence. It contains all inputs, including 1, and misses all outputs. Its first positive failure is m.',10.2)
 y=B.para(L,y,'Ordinary meetings between opposite signs are impossible. This yields the P041 restriction and short-clock check. If 203m<x or 769m<z, PowerInterior.cheap would give P(m). Balance supplies the bound on min(x,z).',C,'R',10.2,text,1.4)+13
 y=topic(y,'Choose the missing middle before adding the fourth rule','P056 forces some odd positive w with P(w) and P(3w) true and P(6w+1) false. Select the least such w among all positive odd witnesses. The replayed P052 tests give the remaining residue set. Minimality now permits every earlier two-premise rule. Taking unions after imposing such a rule would be unsafe, since the two premises might come from different predicates.',10.2)
 y=B.para(L,y,'Every vertex in the proposed derivation must satisfy P by induction. The targets all fail P. This contradiction gives Buy or the original Bridge in every required case, hence both open steps by the cited reduction.',C,'R',10.2,text,1.4)+13
 y=strip(y,['m modulo','Restriction','What the fourth rule adds'],[['7 mod 12','6w+1=m','Nothing beyond the original inputs'],['27 mod 96','16w≤3m−1','All earlier 6r+1 follow immediately'],['15 mod 24','173w≤4381m','Both premises may require work']],[104,146,C-250],23)
 y=B.note(y,'The first branch gains no classes when P052 is intersected with the global P049 filter. The earlier figure of 2,225,938 extra removals came from using the residue of (w−1)/2 instead of w in the ternary mask. The corrected gain is zero.','A check that changed the interpretation',9.85)
 y=topic(y,'The quantitative version','For each retained configuration A without Buy, count the allowed w that still have no derivation on vertices 1 through H. The target is E_A(H)<1 at some finite H depending on A. For fixed A there are only finitely many w, so one may take the largest height of their finite derivations. The set of configurations remains unbounded.',10.2)
 y=B.links(y,[('Walk.certify',leanLink('Ledger/PowerAdjacentRoom')),('P041 · contacts',cite('P041')),('P056 · bound',cite('P056')),('P052 · exclusions',cite('P052'))])
 B.check(y)
 y=B.begin('FINDINGS     /     04','Request 2828 and whole progressions','request',sub='All request numbers are zero-based. A buyer b asks for agreement of the labels at b and 9b−1. A source can call that buyer. Several sources can call the same buyer.')
 y=topic(y,'What the 59,039 classes mean','At b=378082666+339738624u, the Lean result uses a shortcut-invariant label P and the earlier-comparison hypothesis Below at the original Sparse rank. It gives agreement if u mod 59049 is different from 52333 and u mod 6561 is different from 5958. That covers 59,039 of 59,049 residues. Each remaining residue has infinitely many lifts.',10.4)
 y=strip(y,['Class of u modulo 59,049','Other issuer','Lifts per class','Still possible'],[['52333','7461','8,192','6,899'],['5958+6561j, 0≤j≤8','12217','8,192','9 × 1,627'],['Other residues','None','8,192','0'],['All addresses','Two candidates','483,729,408','21,542']],[177,106,113,C-396],22)
 y=B.para(L,y,'The narrower paper upper set follows from the source intersections and the 13-bit refinement. The exact replays leave at most 21,542 of 483,729,408 parameter addresses, giving at least 99.99554668% coverage at the specified price. This measures a particular refinement of one progression. It says nothing about the fraction of the conjecture proved.',C,'R',10.4,text,1.43)+15
 y=topic(y,'What has been paid in full','I found 26 normalized identities and four more whole-output payments at requests 14567, 14750, 13714 and 13719. Request 15063 has no retained buyers. That gives at least 31 documented whole outputs. The compatible price tests examined on paper did not substantiate a further whole output. There may be more coverage outside the tests examined.',10.4)
 y=B.note(y,'At least one paid subfamily exists on each of the 18,821 nonempty outputs. This weaker paper result is consistent with only 31 documented whole outputs. Removing an issuer from a source proof also leaves open whether the buyer is needed elsewhere.','The three relevant counts')
 y=topic(y,'The later original-rank papers','A shared cofactor synchronizes 924 heads on 462 nonconstant rows. The other paper gives 398 distinct purchases, including one very fine progression in each of 243 allowed seven-trit prefixes. These use the original guarded price. They cannot automatically be credited to the separate Sparse rank.',10.15)
 y=B.links(y,[('2828 in Lean',leanLink('Community/Ledger/OneFamilySource2828')),('P496 · p. 3',cite('P496',3)),('P829 · roster',cite('P829',2)),('P827 · trits',cite('P827'))])
 B.check(y)
 y=B.begin('FINDINGS     /     05','One direction on just one tail','tails',sub='D63–D68, D77–D78 and D104–D107. Let f(x) be 1 if x reaches 1, and 0 otherwise. All parameters in this section are natural numbers.')
 y=B.note(y,'Choose one row in the table. Prove f(x+1)=1 implies f(x)=1 for all sufficiently large t. Alternatively, fix the reverse implication on such a tail. Either choice suffices for the full conjecture. No earlier price or residual guard may remain.','A short statement of the open problem')
 y=strip(y,['Origin','x','Shortcuts per arm'],[['Original row B09','48340 + 59049t','15'],['Original row B22','1003255 + 4782969t','28'],['2828 remainder','127950236832292 + 3³⁰t','35']],[145,231,C-376],25)
 y=topic(y,'Why it works','The affine criterion applies when the normalized forms are distinct. Here the slopes are odd and the constants differ by one. On request 2828, take u=300611743+483729408t. After 35 parity-forced shortcuts the two sides are x+1 and x. I found 17 adjacent pairs among the 21,542 addresses. All 21,542 have distinct normalized forms.',10.4)
 y=B.para(L,y,'Across the original 18,822 outputs there are 17,210 pairs with unequal normalized slopes and 1,586 pairs with equal slopes and different constants. Each of those 18,796 pairs offers an analogous unguarded test. The 26 identities do not. Any fixed odd-modulus subprogression preserves distinctness here.',C,'R',10.4,text,1.42)+14
 y=topic(y,'How many exceptions could remain?','Fix one orientation on a qualifying 2828 progression. Let dₖ be the fraction of parameters in [2ᵏ,2^(k+1)) where the premise succeeds and the conclusion fails. The inputs differ across these three estimates.',10.4)
 for key,short in [('D65','Eventually dₖ≤(ln 2ᵏ)^(−B), using the exponent supplied by the ordered affine theorem. A fixed power saving in 2ᵏ is sufficient.'),('D66','The paper criterion allows Σ dₖ/√k finite. The rate O(k^(−1/2−ε)) suffices for any fixed ε>0. The borderline O(1/√k) leaves a harmonic series.'),('D67','With additional density and joint-limit results, liminf √k dₖ=0 suffices here. The two slopes have equal parts prime to 6. Those extra inputs are essential.')]:
  B.one(L,y,key,'B',10,teal,link=src(key))
  y=B.para(L+38,y,short,C-38,'R',10.25,text,1.4)+8
 y+=6
 y=B.links(y,[('Affine criterion',src('D63')),('Square-root test',src('D66')),('Sharper law',src('D67')),('B09 and B22',src('D107'))])
 B.check(y)
 y=B.begin('FINDINGS     /     06','Eight numerical thresholds worth reading','numeric',sub='These are sufficient targets. Their numerical size is not a measure of proof difficulty. Use the linked IDs to recover the precise terms, full domain and other hypotheses.')
 for k,head,body in [
  ('D109','Unresolved middles at the simultaneous cut   < 1','For every retained configuration without Buy, find some finite height at which the count is below one. The height may depend on the configuration.'),
  ('P-Z02','34,823,243 odd residue classes   →   zero possible witnesses','Retain the least missing middle and prove the exclusion on every positive lift. The counts refer to classes of the witness w, not the first failure m.'),
  ('D84','1,452 binary blocks   →   zero possible first failures','The 177,130,623 classes of m are two products. Take 156,315 binary residues paired with 1,133 ternary residues, then 25,728 binary residues paired with 136 alone. All lifts matter.'),
  ('D73','Unconnected configurations E(M,H)   < 1','For arbitrarily large M, some finite H≥32768M must work in the combined test for the true label. This version uses different signs and prices from D109.'),
  ('P-X01','Maximum price along a walk   < 8d','Choose one k. On its specified left ray d=L(3ᵏu), handle every positive u with 27∤u. The direct comparison costs exactly 8d. A strict improvement is essential.'),
  ('D88','Genuine Sparse failures F_s(196609X−1)   < 1','Use arbitrarily large X and the full earlier price condition. The upper entropy estimate admits a single failure at a fixed price. The count must fall below one.'),
  ('D01','Normalized Catalan energy drop   ≥ 0.255 infinitely often','A sufficient target using the sharper paper bounds. Add the true masses at coincident sites before squaring. A signed identity gives no such positive lower estimate.'),
  ('D62','Rank of the matrix with m+1 columns   ≤ m','For every n₀=327+2304t, find some m≥1 witnessing this loss of rank over F₂(X,Y) for the prescribed rows 0 through 5m+3. The matrix is defined in the record.')]:
  B.rule(y);y+=8
  B.one(L,y+1,k,'B',9.5,teal,link=src(k))
  y=B.para(L+49,y,head,C-49,'B',11.2,ink,1.25)+5
  y=B.para(L+49,y,body,C-49,'R',10,text,1.35)+11
 B.rule(y);y+=14
 y=B.para(L,y,'Volume 2 includes all '+str(len(q))+' numerical entries. The offline atlas can filter them by reviewer, source, explicit or inferred status and the 0–4 assessment. IDs in this page’s left column link to the underlying sources.',C,'R',9.5,muted)
 B.check(y)
 # Follow-up results
 y=B.begin('FINDINGS     /     07','Three ways to narrow the proof obligation','further',sub='S47–S49. Write f(v) for the assertion that v reaches 1, using T(2k)=k and T(2k+1)=3k+2. The reductions below are conditional results on paper.')
 y=topic(y,'S49   /   Implication at the first successful link','A hypothetical least failure n starts a path ending at a smaller positive integer. Each link compares v with 27v−1. A first successful v has a failing predecessor on the path. Proving f(v) ⇒ f(27v−1) at those particular links gives a contradiction. Retain the first-success condition whenever changing paths.',10.45)
 y=B.para(L,y,'All 91 primary and 290 replacement paths passed the affine checks. The 358 primary links have 988 weak words each. Of these cases 349,008 switch paths and 4,696 force an earlier drop. What remains has four or more odd inputs before e≤22, at least four more in the next 18 steps, and stays above 2. The 129 exceptional starts reached 1 within 245 steps. The remaining implication is still open.',C,'R',10.45,text,1.42)+14
 y=topic(y,'S47   /   One odd pair for each candidate','At each integer m in the two P041 products, use its single prescribed w. The low arm 8w−3 meets a smaller positive start. The high arm 8w−1 meets m or 2m+1. Hence f(8w−3) ⇒ f(8w−1) would contradict a least failure. The six contact rows account for every one of the 177,130,623 residual addresses. Only 688,275 addresses need the relaxed price 3w≤64m+110. The others have 4w≤m+1.',10.45)
 y=topic(y,'S48   /   Change the exponents on an odd trajectory','Take 2^{eᵢ}xᵢ₊₁=3xᵢ+1 at the least odd failure m. Build the M03 transfer to uᵢ=(cxᵢ+qᵢ)/2^{dᵢ} with 0<u₀<m and new gaps gᵢ=eᵢ+dᵢ₊₁−dᵢ≥1. Sublinear dᵢ forces each uᵢ to be integral. A fractional dyadic would acquire at least one more denominator bit per step forever. The new gaps would eventually equal 2. Their mean agrees asymptotically with the old mean, bounded above by log₂(3+1/m)<2. Constructing the transfer is the open step.',10.45)
 y=B.note(y,'Further-implications.md contains the proofs and replay instructions. M10 and M11 weaken the demand on an infinite transfer.','What the checks establish',9.9)
 y=B.links(y,[('First link','#S49'),('Odd pair','#S47'),('Gap transfer','#S48'),('Original path table',sUrl(A['M04']))])
 B.check(y)
 y=B.begin('FINDINGS     /     08','How small must a landing cover be?','paired',sub='S50   /   M37–M44. This is a sufficient estimate for one fixed graph. The cover estimate remains unproved. Its derivation does not assume a bound on peak orbit heights.')
 y=B.note(y,'For every sufficiently large j, set X=2ʲ and B=⌊√X⌋. Bound the minimum vertex cover of the following graph by O(B^(1−ε)) for some fixed ε>0.','Target M37',10.25)
 y=topic(y,'Which graph?','Use q≡1 mod 128 in [X,2X). On each arm q and 3q record the first landing ≤B within 2,000,000(j+3) steps. At each physical site save the landing and the next 1+⌊log₂(B/5)⌋ steps. Pool sites by chains of intersecting records. For pairs landing in distinct components, add an edge between the actual two sites. Cⱼ counts the fewest sites meeting all these edges.',10.4)
 y=topic(y,'Why a power saving suffices','A first landing at y≤Y from [X,6X) at step s satisfies y=n·3ᵒ·2^(−s) times a factor between 1 and exp(s/(3Y)), where o counts odd steps. At fixed s and y only three o can fit for large j, and each gives at most 1+4Xs/Y inputs. Summing to the deadline gives O(Xj²/Y) sources per site for B≤Y≤6X.',10.4)
 y=B.para(L,y,'Take eight geometric levels down from 6X to B. With r=⌊log₂B⌋, failing to descend one level within r steps requires more than 17r/32 odd inputs. At most a fraction exp(−r/512) of r-bit words qualify. Counting the landing sites in complete residue blocks and using the preceding source estimate bounds the timeout count by O(Xj² exp(−r/512)).',C,'R',10.4,text,1.42)+12
 y=B.para(L,y,'Ordinary intersections preserve f. Thus the fraction of disagreements between q and 3q is at most O(j² exp(−r/512)+j² Cⱼ/B). Under M37 this saves a power of X. Writing q=128t+1 and taking seven steps gives 81t+2 and 81t+1 on a full dyadic shell. The affine criterion then gives Collatz.',C,'R',10.4,text,1.42)+13
 y=B.note(y,'Paired-landings.md supplies all constants, two alternative estimates and an obstruction to shortening the record by one step. The moving-modulus graph is a separate problem.','Scope',9.8)
 y=B.links(y,[('Panel assessment','#S50'),('Graph source',sUrl(A['M37'])),('Affine criterion',leanLink('Community/Ledger/AffineCriterion'))])
 B.check(y)
 # Ranked index
 for page in range(2):
  y=B.begin('PANEL     /     '+str(page+1)+' OF 2','The reviewers’ shortlist' if not page else 'The remaining panel targets','leaders' if not page else 'leaders2',sub='Select a row to read all three judgments. Columns give the Lean, local-material and project-paper reviewers’ scores out of 4. The mean orders their judgments. Exact ties share a rank.')
  cols=['Rank','ID','Target','Lean','Local','Paper','Mean']
  pts=[L+6,L+40,L+73,R-130,R-88,R-47,R-6];span=pts[3]-pts[2]-28
  B.rect(L,y,C,23,ink)
  for j,z in enumerate(cols):B.one(pts[j],y+5,z,'B',8.7,white,'left' if j<=2 else 'right')
  y+=23
  for n,z in enumerate(s[page*25:(page+1)*25]):
   color=light if page==0 and n<3 else (paper if n%2==0 else white)
   B.rect(L,y,C,21.4,color)
   B.one(pts[0],y+5,z['rank'],'R',9,muted)
   B.one(pts[1],y+5,z['key'],'B',9.2,teal)
   B.one(pts[2],y+5,z['title'],'B',min(9.4,span/length(z['title'],'B',1)),ink,maxw=span)
   for j,k in enumerate(['lean','local','paper','mean']):
    B.one(pts[3+j],y+4.7,f'{float(z[k]):.2f}','B' if k=='mean' else 'R',9.5,teal if k=='mean' else muted,'right')
   B.go('#'+z['key'],L,y,C,21.4)
   y+=21.4
  B.rule(y);y+=16
  y=B.para(L,y,'A 1 means a major principle is missing. A 2 means there is a concrete mechanism without a uniform argument. A 3 would require a credible remaining step supported by strong tests. No reviewer assigned a 3. Small differences in the means have little significance. The scores are judgments of tractability, with no probabilistic interpretation.',C,'R',9.65,muted,1.39)+11
  y=B.links(y,[('Other half of the ranking','#leaders2' if not page else '#leaders'),('How to use the results','#inventory'),('Evidence and limits','#limits')])
  B.check(y)
 # Two targets per page
 for pos,z in enumerate(s):
  if pos%2==0:
   B.begin('PANEL     /     INDIVIDUAL ASSESSMENTS')
   if not pos:B.mark('all-reviews',f'All {len(s)} assessments')
  ix=pos%2;top=56+ix*369
  y=top
  k=z['key']
  B.mark(k,k+'   '+z['title'],1,top=top-8);B.register(k)
  if ix:B.rule(y-14)
  B.tiny(L,y,k+'     /     Rank '+str(z['rank'])+'     /     median '+str(z['median']))
  B.one(R,y-4,z['mean']+' / 4','B',13,teal,'right')
  y+=18
  y=B.para(L,y,z['title'],C,'Q',15.8,ink,1.23)+6
  y=B.para(L,y,z['statement'],C,'B',10.15,text,1.32)+10
  for f,who in [('lean','Lean'),('local','Local'),('paper','Paper')]:
   B.one(L,y,who,'B',9.2,muted)
   B.one(L,y+14,f'{float(z[f]):.2f}','B',10.5,teal)
   y=max(y+28,B.para(L+48,y,z[f+'_reason'],C-48,'R',9.55,text,1.31))+8
  if y>top+328:print('tight',z['key'],y-top)
  assert y<top+333,(k,y-top)
  y=top+325
  B.one(L,y,'Records','B',8.8,muted)
  x=L+48
  for h in z['criteria'].split():
   target=sUrl(A.get(h,{}))
   width=length(h,'M',8.8)+10
   B.one(x,y,h,'M',8.8,teal if target else muted,link=target)
   x+=width
  B.one(R,y,'Back to ranking','B',8.6,teal,'right',link='#leaders' if pos<25 else '#leaders2')
  assert x<R-66,(k,x)
  B.check(y+14)
 y=B.begin('EVIDENCE     /     SCOPE AND LIMITS','How far the review goes','limits',sub='The project changes continuously. This report uses a frozen collection gathered on 17 December 2026, starting around 02:47 UTC and ending at 04:40 UTC. Hosted paths can be updated after that point.')
 y=topic(y,'Sources screened','The collection includes 16,475 hosted Lean paths, 25,207 research notes and 89,973 chat records, alongside project boards, the early campaign archive, local work, attachments and drafts. I screened 1,088 readable PDF copies, including 830 from the hosted collection. Identical bytes collapse to 919 files with 6,244 pages.',10.5)
 y=topic(y,'How the mathematical entries were chosen','The review combined declaration and alias searches, conditional language in notes and papers, selected page images, mathematical review and exact replays of several attached certificates. An inferred statement requires an identifiable source chain. Examples include an affine specialization or the contrapositive of a necessary condition on a first failure.',10.5)
 y=topic(y,'Limits on completeness','A finite inventory cannot exhaust all substitutions or logically stronger statements. Repeated versions and bundles can refer to the same missing lemma. Some statements can be hidden in images, local notation or unindexed data. Fifty-two old links returned 404, three local files labelled PDF contained error payloads, and one later external issuer-deletion receipt was unavailable. The review is selective at proof level.',10.5)
 y=topic(y,'How to check a result','Start with the ID, read the statement, dependencies, original source and line, then check the status and the actual rank. A file with no listed proof holes may still depend on another file’s assumptions. The glossary gives lexical hints. I did not rebuild the project, run a new axiom report or obtain a comparator receipt. No result was posted to Principia.',10.5)
 y=topic(y,'Files in the archive','Open index.html for the searchable catalogue, paper register and request lookup. Estimates.csv gives the numerical conditions. All-Z.csv is the full-conclusion list. Criteria.csv also includes the other scopes. Best-target.md gives the detailed S46 proof of sufficiency, the ceiling simplification and D110’s extra endpoints. The arithmetic readers require the original papers and, for some replays, the private collection.',10.5)
 y=B.note(y,'The actual proof still needs a universal argument. The highest-ranked combination helps most where both premises can be hard to obtain. On the branch where they are already inputs, a different construction is needed.','Reading the scores',9.9)
 y=B.links(y,[('Overview','#start'),('Top target','#best'),('Rankings','#leaders'),('Principia project','https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5')])
 B.check(y)
 B.save()
if __name__=='__main__':
 which=sys.argv[1:] or ['review','numeric','all']
 if 'numeric' in which:listVolume(True)
 if 'all' in which:listVolume(False)
 if 'review' in which:review()
