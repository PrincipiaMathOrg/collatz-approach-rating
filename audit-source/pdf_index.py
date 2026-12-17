"""Build a per-page locator and a searchable evidence queue. A detected phrase is not a theorem."""
from documents import *
import csv
explicit=re.compile(r'(?i)(?:\b(?:impl(?:y|ies|ying)|implied by|equivalent to|entails?|settles?|would (?:prove|establish|show|give|imply|settle|solve|close|finish|suffice|rule out)|gives?|yields?|then|forces?|sufficient (?:condition|criterion|for))\b.{0,55}?(?:\bCollatz\b|both (?:open |official )?(?:halves|steps|obligations)|all (?:positive |the )?(?:integers|starts|orbits|inputs|numbers)|(?:every|each) positive|every (?:trajectory|orbit|natural|integer|start))|\b(?:Collatz(?: conjecture)?|both (?:official |open )?(?:steps|halves|obligations)|every positive integer|all positive (?:starts|integers|orbits))\b.{0,52}?(?:\b(?:iff|if|follows?|is equivalent|reduces?|holds? (?:if|when)|would follow|is implied|is true if)\b|[↔⇐⟺⇔])|(?:↔|⟺|⇒|⇔|⇐|→|⟹)\s*(?:Collatz\b|noNontrivialCycle)|\b(?:criterion|test) for (?:the (?:full )?)?Collatz|(?:collatz_(?:of|iff)_|_iff_collatz|open_steps_(?:of|iff)|_iff_open_steps)|both open steps\b|prove[s]? (?:the full )?Collatz conjecture)')
related=re.compile(r'(?i)(?:it (?:would )?suffices? (?:to|that)|enough to (?:prove|bound|show|control|exclude|rule out)|equivalent (?:criterion|test|formulation|problem)|(?:necessary and sufficient|sufficient (?:condition|estimate|criterion|inequality|test|bound|target)|conditional (?:criterion|proof|reduction|theorem|result|statement)|implies (?:the )?convergence|would (?:suffice|settle|prove|establish|exclude|rule out|finish|imply|force)|reduces? (?:to|the conjecture)|would yield|remaining (?:gap|step|theorem|estimate|inequality|target)|would (?:therefore|already|also) suffice|(?:necessary|exact) (?:threshold|test|criterion)|one needs (?:only|to)|[⇔⟺↔]\s*(?:∀|for every|for all))|(?:every|all) (?:positive )?(?:integer|input|start|trajectory|orbit|number)s? .{0,30}(?:reaches?|converge|hits? 1|terminates?)|(?:exclude|preclude|rule out|no) (?:any |all )?(?:non[- ]?trivial |divergent |extra |escaping |positive )?(?:cycles?|escapes?|orbits?)\b|(?:one|both|two) (?:open|official) (?:obligations?|goals?|step|halves)|would (?:disprove|close)|nontrivial cycles? (?:must|cannot|are (?:excluded|impossible))|noDivergentOrbit|noNontrivialCycle)')
def clean(s):
 return re.sub(r'\s+',' ',unicodedata.normalize('NFKC',s).replace('\u00ad','').replace('\u200b','')).strip()
def export(name,cols,data):
 with open(name,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(cols);w.writerows(data)
def main():
 stats=collections.Counter();docs=[];index=[];first={};aidx=[];gaps=[];shorth=[];bigs=[]
 with (D/'pdfs.jsonl').open('w',encoding='utf8') as out,(D/'paper-hits.jsonl').open('w',encoding='utf8') as ev:
  for p in sorted((D/'doc').glob('*.json'),key=lambda p:('PLCGE'.index(p.name[0]),p.stem)):
   m=read(p)
   i=m['id'];sha=m.get('sha','')
   data=[(i,m['title'],m['pages'],sha)]+[(i+'e'+str(j),x['name'],x['pages'],x['sha']) for j,x in enumerate(m['subdocs'],1)]
   for x in m['attachments']:
    aidx.append([i,x['name'],x['status'],x.get('size'),x.get('sha','')])
    if x['status'] not in ('archive','binary','data','text','embedded pdf','duplicate pdf'):gaps.append(aidx[-1])
   for k,title,pages,h in data:
    if k==i and m['kind']=='zip':continue
    origin=first.setdefault(h,k)
    hits=[];pageids=[];relevant=[];short=[]
    source=m['url']
    rec=dict(id=k,title=title,author=m['author'],file=m['file'],url=source,date=m.get('date'),sha=h,original=origin,pages=pages,error=m.get('error',''))
    out.write(js(rec)+'\n')
    for pn,txt in enumerate(pages,1):
     b=clean(txt)
     if len(b)<95:short.append(pn);shorth.append([k,title,pn,len(b),b])
     if len(b)>100000:bigs.append([k,pn,len(b)])
     match=list(explicit.finditer(b));other=list(related.finditer(b))
     if match:pageids.append(pn)
     if other:relevant.append(pn)
     window=-1
     for z in sorted(match+other,key=lambda a:a.start()):
      if z.start()<window:continue
      start=max(0,z.start()-140);end=min(len(b),z.end()+230)
      window=z.end()+70
      rec1={'id':k,'page':pn,'title':title,'url':source,'direct':z.re is explicit,'quote':b[start:end],'hit':z[0]}
      hits.append(rec1)
      ev.write(js(rec1)+'\n')
      if origin==k:index.append([k,pn,title,'Conclusion language' if rec1['direct'] else 'Related language',z[0],b[start:end],source+(f'#page={pn}' if source.startswith(BASE) and i==k else '')])
    docs.append([k,title,m['author'],m['date'],len(pages),origin,' '.join(map(str,pageids)),' '.join(map(str,relevant)),len(m['attachments']) if k==i else '',source,h,m.get('error','')])
    stats[(i[0] if k==i else 'embedded')]+=len(pages)
 export('paper-register.csv',['ID','Source title','Account or location','Date (UTC)','Pages','First identical item','Pages mentioning a full conclusion','Pages with related language','Attachment entries','Source','SHA-256','Error'],docs)
 export('paper-passages.csv',['ID','Page','Source title','Search tag, unreviewed','Matched text','Context for review','Source'],index)
 export('attachment-register.csv',['ID','Attachment or archive path','Status','Bytes','SHA-256'],aidx)
 export(D/'doc-gaps.csv',['ID','Attachment','Status','Bytes','SHA-256'],gaps)
 export(D/'short.csv',['ID','Title','Page','Chars','Text'],shorth)
 print('papers',len(docs),'pages',stats,'unique',len(first),'contexts',len(index),'short',len(shorth),'oversize',bigs[:8])
 print('att',len(aidx),collections.Counter(x[2] for x in aidx).most_common(12),collections.Counter(x[0] for x in gaps).most_common(10))
if __name__=='__main__':main()
