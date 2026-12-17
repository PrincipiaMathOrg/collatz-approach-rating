"""Check D104 on every listed P829 nonconstant row using exact normalization. No search."""
from local.roster_audit import *
from collections import Counter
import csv
with fitz.open(PAPER) as pdf:raw=pdf.embfile_get(ARCHIVE)
assert sha256(raw).hexdigest()==ZIP_HASH
allrows=[];forms=Counter()
with ZipFile(BytesIO(raw)) as z:
 for src in ('BOARD.tsv','SIGNED.tsv'):
  for key,a,s in roster(z,src):
   if not s:continue
   base=82+576*a;stride=576*s
   nu=(stride&-stride).bit_length()-1
   x,X,i=advance((base,stride,0),nu)
   y,Y,j=advance((9*base-1,9*stride,0),nu)
   assert X%2 and Y%2 and min(x,y)>0
   status='distinct slopes' if X!=Y else ('distinct constants' if x!=y else 'identical')
   forms[status]+=1
   allrows.append([src,key,a,s,base,stride,nu,x,X,y,Y,status])
print('Normalized pairs',forms)
assert len(allrows)==462
for status in forms:
 print(status,next(r[:11] for r in allrows if r[-1]==status))
print('adjacent',[(r[1],r[7:11]) for r in allrows if r[8]==r[10] and abs(r[7]-r[9])==1][:10])
with open('Original-roster.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['File','Row','u constant','u slope','b constant','b slope','Shortcuts','T^h(b) constant','T^h(b) slope','T^h(9b-1) constant','T^h(9b-1) slope','Normalized pair']);w.writerows(allrows)
