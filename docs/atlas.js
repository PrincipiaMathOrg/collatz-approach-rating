'use strict';
const db=JSON.parse(document.getElementById('data').textContent);
const $=s=>document.querySelector(s);
const $$=s=>Array.from(document.querySelectorAll(s));
const view=$('#view');
const nf=n=>Number(n).toLocaleString('en-US');
const escapeMap={'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'};
const e=v=>String(v??'').replace(/[&<>"']/g,c=>escapeMap[c]);
const toks=s=>String(s||'').trim().split(/\s+/).filter(Boolean);
const norm=s=>s.toLowerCase().normalize('NFKC').replace(/\u2212/g,'-').replace(/\s+/g,' ');
const makeMap=(rows,key)=>new Map(rows.map(r=>[r[key],r]));
const C=makeMap(db.criteria,'id'), S=makeMap(db.ratings,'key'), P=makeMap(db.pdfs,'ID');
const T=makeMap(db.terms,'term_id'),termsFor=new Map();
for(const t of db.terms)for(const id of toks(t.criteria)){if(!termsFor.has(id))termsFor.set(id,[]);termsFor.get(id).push(t)}
const Q=makeMap(db.quant,'id'), F=makeMap(db.families,'group_key'), groupById=new Map();
for(const g of db.families) for(const k of toks(g.criteria))groupById.set(k,g);
const reviewOf=r=>{
 const q=Q.get(r.id), g=groupById.get(r.id);
 return (q?'<section class="measure"><div class="line">'+tag('Individual assessment · '+q.prospect+' / 4','ok')+jump('quant?q='+r.id,'Numerical index →')+'</div>'+
 row('Quantity',stripQuote(q.quantity))+row('Sufficient target',stripQuote(q.threshold))+row('Domain and qualifications',stripQuote(q.domain))+row(q.reviewer,stripQuote(q.reason))+'</section>':'')+
 (g?'<section class="measure"><div class="line">'+tag('Family assessment · '+g.prospect+' / 4')+jump('family/'+g.group_key,g.group_key+' · '+g.family+' →')+'</div>'+
 row('Related construction',g.approach)+row(g.reviewer+' on this family',g.reason)+'</section>':'');
};
function exportCriterion(r){
 const g=groupById.get(r.id),q=Q.get(r.id);
 return {...r,quantity:q?.quantity,threshold:q?.threshold,domain:q?.domain,numeric_score:q?.prospect,numeric_reason:q?.reason,numeric_review:q?.reviewer,group_key:g?.group_key,structural_group:g?.family,family_score:g?.prospect,family_reason:g?.reason,family_review:g?.reviewer};
}
const jump=(path,label,cl='')=>'<a href="#'+e(path)+'" class="'+cl+'">'+e(label)+'</a>';
const doc=(label,target)=>jump(target,label,'action');
const outside=(url,label,cl='')=>{
 let ok=false;
 if(/^https:\/\//i.test(url)){
  try{ok=['principia-math.com','github.com','arxiv.org','raw.githubusercontent.com','pure.mpg.de','www.lmfdb.org','rstation.ai'].includes(new URL(url).hostname)}catch{}
 }
 if(ok)return '<a target="_blank" rel="noopener noreferrer" class="'+cl+'" href="'+e(url)+'">'+e(label)+' ↗</a>';
 if(/^(collatz|tmp|output)\//.test(url)&&!url.includes('..')){
  if(location.protocol!=='file:')return '<span class="muted" title="'+e(url)+'">'+e(label)+' · local source</span>';
  const file=url.split('!')[0].split('#')[0].split('/').map(encodeURIComponent).join('/');
  return '<a class="'+cl+'" target="_blank" href="../../../'+e(file)+'" rel="noopener noreferrer" title="Original checkout">'+e(label)+' ↗</a>';
 }
 return '<span class="muted">'+e(label)+'</span>';
};
const pathFor=k=>C.has(k)?'record/'+k:S.has(k)?'score/'+k:P.has(k)?'pdf/'+k:F.has(k)?'family/'+k:'';
const ref=k=>pathFor(k)?jump(pathFor(k),k,'ref'):e(k);
const refs=s=>'<div class="tags">'+toks(s).map(ref).join('')+'</div>';
const tag=(s,cl='')=>s?'<span class="tag '+cl+'">'+e(s)+'</span>':'';
const titles={home:'Overview',catalogue:'All criteria',quant:'Bounds',families:'Families',ratings:'Ratings',first:'First failure',joint:'Joint test',request:'2828',sparse:'Sparse lookup',terms:'Lean glossary',pdfs:'PDFs',attempts:'Attempts',reviewed:'Discussion',methods:'Methods',files:'Files'};
const extra={further:'ratings',cover:'ratings',term:'terms',thresholds:'quant',family:'families',best:'ratings',latest:'home',roster:'home',leanfinal:'methods',paperfinal:'methods',leangroups:'families',localgroups:'families',papergroups:'families',record:'catalogue',score:'ratings',pdf:'pdfs',guide:'home',notation:'methods',middle:'first',check:'first',clock:'first',sparseaudit:'sparse',lean:'methods',paper:'methods',local:'methods',leanlate:'methods',history:'attempts',recent:'home',remainder:'request'};
const iconTitle=(tagline,title,sub)=>'<div><span class="eyebrow">'+e(tagline)+'</span><h1>'+e(title)+'</h1><p class="sub">'+sub+'</p></div>';
const rawFile=(file,label=file,cl='')=>'<a href="'+e(file)+'" class="'+cl+'" download>'+e(label)+'</a>';
const pre=v=>'<pre>'+e(v)+'</pre>';
const row=(label,value,style='p')=>value?'<div class="field"><b>'+e(label)+'</b><'+style+'>'+e(value)+'</'+style+'></div>':'';
const searchBox=(id,label,place,style='wide',initial='')=>'<label class="'+style+'">'+e(label)+'<input type="search" id="'+id+'" autocomplete="off" placeholder="'+e(place)+'" value="'+e(initial)+'"></label>';
const select=(id,label,options,initial='',style='')=>'<label class="'+style+'">'+e(label)+'<select id="'+id+'">'+Object.entries(options).map(([k,v])=>'<option value="'+e(k)+'"'+(k===initial?' selected':'')+'>'+e(v)+'</option>').join('')+'</select></label>';
const choices=(rows,key,label)=>Object.fromEntries([['',label],...Array.from(new Set(rows.map(r=>r[key]).filter(Boolean))).sort().map(v=>[v,v])]);
const button=(label,attrs='')=>'<button type="button" '+attrs+'>'+e(label)+'</button>';
const stringSQL=(r)=>norm(Object.entries(r).filter(([k])=>!['normalized_sha','SHA-256','source','links'].includes(k)).map(([k,v])=>v).join(' '));
const texts=new WeakMap();
const matches=(r,words)=>{if(!words.length)return true;if(!texts.has(r))texts.set(r,stringSQL(r));const hay=texts.get(r);return words.every(w=>hay.includes(w))};
const stripQuote=s=>String(s).replace(/^'(?=[-+@=])/,'');
const scopes={full:'Full Collatz',escape:'Escape only',cycle:'Cycle only',partial:'Partial',branch:'Single branch',blocked:'Blocked'};
const typeName={bound:'Quantitative',structural:'Structural'};
const byId={};
function toCSV(rows,name){
 if(!rows.length)return;
 const one=v=>{let t=String(v??'');if(/^[\u0000-\u0020]*[-+=@]/.test(t)&&!/^-\d+(\.\d+)?$/.test(t))t="'"+t;return '"'+t.replace(/"/g,'""')+'"'};
 const hd=Object.keys(rows[0]), body=[hd.map(one).join(','),...rows.map(r=>hd.map(k=>one(r[k])).join(','))];
 const url=URL.createObjectURL(new Blob(['\ufeff'+body.join('\r\n')+'\r\n'],{type:'text/csv;charset=utf-8;'}));
 const a=document.createElement('a');a.href=url;a.download=name+'.csv';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),8000);
}
function scoreMark(r){return '<div class="score"><div class="mark">'+e(r.mean)+'<small> / 4</small></div><div class="scale" role="img" aria-label="Mean score '+e(r.mean)+' out of 4"><span style="width:'+(Number(r.mean)*25)+'%"></span></div></div>'}
function home(){
 const m=(num,title,line,path)=>'<a href="#'+path+'"><b>'+nf(num)+'</b><span>'+e(title)+' →</span><small>'+e(line)+'</small></a>';
 const mini=r=>'<article class="card mini"><div class="line">'+ref(r.key)+'<b>'+e(r.mean)+' / 4</b></div><h3>'+jump('score/'+r.key,r.title)+'</h3><p>'+e(r.statement)+'</p><div class="links">'+jump('score/'+r.key,'Read the three reviews →')+'</div></article>';
 view.innerHTML='<section class="hero"><div><span class="eyebrow">Principia research audit &nbsp; / &nbsp; Collatz conjecture</span>'+
 '<h1>What would prove Collatz?</h1><p class="lede">Every nonempty Sparse request has a paid subfamily. I found whole coverage for at least 31 of 18,822 outputs. Here are the statements that would close the gap across the project’s different approaches.</p>'+
 '<div class="row">'+jump('catalogue','Explore the full list','action primary')+doc('Read the findings','guide')+doc('Top target','best')+'<a class="action" target="_blank" rel="noopener" href="output/pdf/Collatz-review.pdf">Review PDF ↗</a>'+'</div></div>'+
 '<aside class="card attention"><span class="eyebrow">One sufficient statement &nbsp; · &nbsp; D78</span><h2>A pair one unit apart</h2><p>Let f indicate eventual arrival at 1. For natural t, set</p>'+
 '<div class="math">x = 127950236832292 + 3³⁰ t.</div><p>Proving <b>f(x+1) = 1 ⇒ f(x) = 1</b> for all sufficiently large t would suffice. The original 2828 result still assumes earlier comparisons.</p>'+jump('request','See why one direction suffices →')+'</aside></section>'+
 '<div class="metrics">'+m(db.metrics.full,'Full implications','Sources, versions and inferences','catalogue')+m(db.metrics.bound,'Quantitative conditions','Plus '+nf(db.quant.length-db.metrics.bound)+' structural cross-references','quant')+m(db.metrics.structural,'Structural conditions',db.families.length+' groups with assessments','families')+m(db.metrics.pdf,'Distinct PDFs',nf(db.pdfs.length)+' copies · '+nf(db.metrics.pages)+' distinct-file pages','pdfs')+'</div>'+
 '<div class="links"><a href="https://github.com/PrincipiaMathOrg/collatz-approach-rating" target="_blank" rel="noopener noreferrer">GitHub repository ↗</a><a href="https://github.com/PrincipiaMathOrg/collatz-approach-rating/releases/download/v2026.12.17/Collatz-atlas.zip">Offline atlas · ZIP ↓</a>'+jump('files','Tables and replays →')+'</div>'+
 '<div class="headrow"><h2>Where the reviewers would start</h2>'+jump('ratings','All '+db.ratings.length+' ratings →')+'</div>'+
 '<div class="three">'+db.ratings.slice(0,3).map(mini).join('')+'</div><p class="note">The three reviewers scored the missing proof on a scale of 0 to 4. None gave a 3. Small differences carry little weight.</p><div class="links">'+jump('best','Why the leading target would suffice →')+jump('thresholds',db.selected.length+' example bounds →')+jump('latest','The four latest PDF releases →')+jump('further','First successful links →')+jump('cover','Paired landings →')+'</div>'+
 '<div class="headrow gap2"><h2>What has been covered?</h2>'+jump('recent','Last 12 and 72 hours →')+'</div>'+
 '<div class="grid2"><div class="card stack"><h3>31 of 18,822 Sparse outputs documented in full</h3><p>Thirty have complete payment arguments in hosted Lean source and one has no retained buyers. No additional whole output was substantiated on paper. Every nonempty output has at least one paid subfamily.</p><div class="links">'+jump('sparse','Look up an output')+jump('request','2828 in detail')+jump('remainder','The 21,542 remaining addresses')+'</div></div>'+
 '<div class="card stack"><h3>Two residue products for the first failure</h3><p>The fixed tables leave 177,130,623 classes of m. Two ordinary orbits are enough for this route, but a fixed limit on the clocks cannot work. Independent checks reproduced every class.</p><div class="links">'+jump('first','Test a first failure')+jump('clock','Why a clock cap fails')+jump('joint','Combine several forced failures')+'</div></div></div>'+
 '<div class="callout gap2"><b>Scope.</b> The main count includes conditional reductions, overlapping versions and drafts. '+nf(db.criteria.length-db.metrics.full)+' further records are separated by scope. The project still has no end-to-end proof established by this audit. '+jump('methods','Coverage and limitations →')+'</div>';
}
function panel(title,note,links){return '<section class="panel"><h3>'+e(title)+'</h3><p class="note">'+note+'</p><div class="links gap">'+links+'</div></section>'}
function sourceLinks(r){
 const list=[...new Set([r.source,...toks(r.links)].filter(Boolean))];
 const label=(u,i)=>{
  if(u.includes('/file?path='))return decodeURIComponent(u.split('path=')[1].split('&')[0]).split('/').pop()+(i===0&&/^\d/.test(r.line)?' · '+r.line:'');
  if(u.includes('/notes?'))return 'Note '+(u.match(/n-[a-zA-Z0-9]+/)||[''])[0];
  if(u.includes('/ws/files/')){const f=db.pdfurls[u.split('#')[0]];return (f||'Paper')+(u.includes('#page=')?' · p. '+u.split('#page=')[1]:'')}
  if(u.includes('github.com/'))return 'Archive '+decodeURIComponent(u.split('/').pop());
  if(u.includes('arxiv.org'))return 'arXiv';
  return u.startsWith('https://')?'Source '+(i+1):'Checkout file · '+r.line
 };
 return list.map((u,i)=>outside(u,label(u,i))).join('');
}
function printed(id){
 const pages=db.printPages[id];
 if(!pages)return '';
 const volumes=[['sufficient_page','All-statements','Full list'],['estimate_page','Quantitative','Estimate'],['review_page','Collatz-review','Review']];
 const links=volumes.filter(([key])=>Number.isSafeInteger(pages[key])&&pages[key]>0).map(([key,slug,label])=>'<a href="output/pdf/'+slug+'.pdf#page='+pages[key]+'" rel="noopener" target="_blank">'+label+' · p. '+pages[key]+' ↗</a>');
 return links.length?'<div class="field"><b>In the PDF</b><div class="links">'+links.join('')+'</div></div>':'';
}
function record(r,open=false){
 if(!r)return empty();
 const related=[...new Set(toks(r.refs).map(s=>s.split('.')[0]).filter(k=>pathFor(k)&&k!==r.id))];
 const kids=[...new Set(toks(r.parent).filter(k=>C.has(k)))];
 return '<article class="card catalog" id="r-'+e(r.id)+'"><div class="line"><div class="tags">'+ref(r.id)+tag(scopes[r.scope],r.scope==='full'?'ok':'warn')+tag(typeName[r.kind])+tag(r.origin==='implicit'?'Inferred':'Explicit')+tag(r.layer)+'</div><span class="small muted">'+e(r.group)+'</span></div>'+
 '<h3 class="title">'+jump('record/'+r.id,r.title)+'</h3><p class="statement">'+e(stripQuote(r.statement))+'</p>'+
 (r.diagnostic?'<p class="note warm">'+e(r.diagnostic)+'</p>':'')+
 '<div class="links">'+sourceLinks(r)+(r.reviews?' &nbsp; Reviews '+refs(r.reviews):'')+'</div>'+
 '<details '+(open?'open':'')+'><summary>Dependencies, evidence and source details</summary>'+
 row('Required assumptions',r.dependencies)+row('Obstacle',r.obstruction)+reviewOf(r)+row('Source status',r.status)+row('Reading',r.assessment)+
 row('Form',r.form)+(!r.source.startsWith('https://')?row('Original checkout path',r.source,'pre'):'')+row('Reference',r.refs||r.path||r.line)+row('Name on source',r.author)+row('Source review',r.index_pass)+
 (kids.length?'<div class="field"><b>Parent record</b>'+refs(kids.join(' '))+'</div>':'')+
 (related.length?'<div class="field"><b>Related records</b>'+refs(related.join(' '))+'</div>':'')+
 row('Section context',r.section_context,'pre')+row('Lean header',r.lean_header,'pre')+row('Definitions or notes',r.definition,'pre')+leanHint(r.id)+printed(r.id)+
 (r.normalized_sha?row('Normalized hash',r.normalized_sha,'pre'):'')+
 (r.rating?row('Paper reviewer only',r.rating+' · Separate from the three-reviewer panel'):'')+
 '</details></article>';
}
function empty(){return '<p class="card empty">No matches in this selection. Try fewer terms or change the scope.</p>'}

function browse({key,filters,rows,draw,fields=[],custom=()=>true,pageSize=16,sort=null,table=false,preset={},exportRow=r=>r}){
 const base='#'+key;
 const query=new URLSearchParams(location.hash.split('?')[1]||'');
 const filterKeys=['q',...fields.map(f=>Array.isArray(f)?f[0]:f)];
 let page=Math.max(0,parseInt(query.get('page')||'1',10)-1)||0;
 let current=[];
 $('#browser').innerHTML='<div class="filters '+(key==='catalogue'?'':key==='quant'?'compact figures':'compact')+'">'+filters+button('Reset','id="reset"')+'</div>'+
 '<div class="toolbar"><div id="resultsize" aria-live="polite"></div><div class="row">'+button('Export results ↓','id="export"')+'</div></div><div id="pages1"></div><div id="hits" class="'+(table?'':'list')+'"></div><div id="pages2"></div>';
 const inputs=filterKeys.map(k=>$('#'+k)).filter(Boolean);
 for(const el of inputs){
  const key=el.id,v=query.get(key)??preset[key];
  if(v!=null){if(el.type==='checkbox')el.checked=v==='1';else if(el.tagName!=='SELECT'||[...el.options].some(o=>o.value===v))el.value=v}
 }
 const vals=()=>Object.fromEntries(inputs.map(el=>[el.id,el.type==='checkbox'?(el.checked?'1':'0'):el.value]));
 const th=()=>{const p=new URLSearchParams(vals());for(const [k,v] of Object.entries(vals())){if(!v&&k!=='scope')p.delete(k)}if(page>0)p.set('page',String(page+1));try{history.replaceState(null,'',base+(p.size?'?'+p:'').toString())}catch{}};
 function show(){
  const n=current.length;const pages=Math.max(1,Math.ceil(n/pageSize));page=Math.min(page,pages-1);const offset=page*pageSize;
  $('#resultsize').innerHTML='<strong>'+nf(n)+' '+(n===1?'result':'results')+'</strong>'+(n?' <span class="muted small"> · '+nf(offset+1)+'–'+nf(Math.min(offset+pageSize,n))+'</span>':'');
  $('#export').disabled=!n;
  const slice=current.slice(offset,offset+pageSize);
  $('#hits').innerHTML=!n?empty():table?draw(slice):slice.map(x=>draw(x)).join('');
  const controls=pages<=1?'':'<div class="pager"><div class="row">'+button('← Previous','data-delta="-1" '+(page===0?'disabled':''))+button('Next →','data-delta="1" '+(page===pages-1?'disabled':''))+'</div><div class="row"><label class="check">Page <input aria-label="Page number" class="fitrange" type="number" step="1" min="1" max="'+pages+'" value="'+(page+1)+'"></label> of '+nf(pages)+'</div></div>';
  $('#pages1').innerHTML=$('#pages2').innerHTML=controls;
  const move=p=>{page=Math.max(0,Math.min(pages-1,p));show();th();$('.toolbar').scrollIntoView({block:'start'})};
  $$('[data-delta]').forEach(el=>el.onclick=()=>move(page+Number(el.dataset.delta)));
  $$('.fitrange').forEach(el=>el.onchange=()=>move((parseInt(el.value,10)||1)-1));
 }
 const update=(fresh=false)=>{
  if(fresh)page=0;
  const v=vals(),terms=toks(norm(v.q||''));
  current=rows.filter(r=>fields.every(f=>Array.isArray(f)?!v[f[0]]||r[f[1]]===v[f[0]]:true)&&custom(r,v)&&matches(r,terms));
  if(sort)sort(current,v);
  const idField={catalogue:'id',ratings:'key',pdfs:'ID',quant:'id',families:'group_key',terms:'term_id'}[key]||((key.startsWith('family/')||key.startsWith('term/'))?'id':'');
  if(idField&&terms.length===1){
   const exact=current.filter(r=>norm(r[idField])===terms[0]);
   if(exact.length)current=exact;
  }
  show();if(fresh)th();
 };
 $('#reset').onclick=()=>{for(const el of inputs){if(el.type==='checkbox')el.checked=el.defaultChecked;else if(el.tagName==='SELECT')el.value=[...el.options].find(o=>o.defaultSelected)?.value||el.options[0].value;else el.value=''}update(true)};
 let timer;
 inputs.forEach(el=>el.addEventListener('input',()=>{clearTimeout(timer);if(el.type==='search')timer=setTimeout(()=>{if(el.isConnected)update(true)},95);else update(true)}));
 $('#export').onclick=()=>toCSV(current.map(exportRow),'Collatz-'+key.replace('/','-')+'-'+current.length);
 update();
}
const box='<div id="browser"></div>';
function catalogue(arg){
 view.innerHTML=iconTitle('Source register · '+nf(db.criteria.length)+' records','All sufficient conditions','The initial view shows full implications only. Each assumes every dependency in the record. Select another scope to see the remaining cases. '+jump('notation','Notation')+' · '+jump('terms','Lean glossary')+' · '+jump('methods','How to read the sources'))+box;
 const filters=searchBox('q','Search statements, names, sources and IDs','Try 2828, liminf, D78 or PowerAdjacent')+
 select('scope','Conclusion',{'':'All scopes',...scopes},'full')+
 select('kind','Statement type',{'':'Both types',...typeName})+select('origin','Connection',{'':'Both',explicit:'Explicit',implicit:'Inferred'})+
 select('layer','Evidence',choices(db.criteria,'layer','All sources'),'','double')+
 select('group','Family',choices(db.criteria,'group','All families'),'','double')+
 select('check','Review',{'':'All records',panel:'Panel reviewed',alert:'Import warning',hosted:'Hosted Lean',nonlean:'Paper and notes'});
 let preset={};if(['bound','structural'].includes(arg))preset.kind=arg;
 if(arg in scopes)preset.scope=arg;
 if(arg==='all')preset.scope='';
 const params=new URLSearchParams(location.hash.split('?')[1]||'');if(params.has('all'))preset.scope='';
 browse({key:'catalogue',filters,rows:db.criteria,fields:[['scope','scope'],['kind','kind'],['origin','origin'],['layer','layer'],['group','group'],'check'],preset,draw:record,exportRow:exportCriterion,custom:(r,v)=>!v.check||(v.check==='alert'&&r.diagnostic)||(v.check==='panel'&&r.reviews)||(v.check==='hosted'&&r.source_type==='hosted')||(v.check==='nonlean'&&r.layer!=='Lean source')});
}
function termName(t){return t.name.replace(/^CollatzConjecture\./,'')}
function leanHint(k){
 const keys=termsFor.get(k)||[];
 if(!keys.length)return '';
 return '<div class="field"><b>Glossary links</b><div class="links">'+keys.map(t=>jump('term/'+t.term_id,termName(t),'ref')).join('')+'</div></div>';
}
function termCard(t,one=false){
 const ids=toks(t.criteria);
 return '<article class="card"><div class="line"><div class="tags">'+tag(t.type,'ok')+tag(t.source_type)+tag('Line '+t.line)+'</div><span class="small muted">'+nf(ids.length)+' related '+(ids.length===1?'record':'records')+'</span></div>'+
 '<h3 class="title">'+(one?e(termName(t)):jump('term/'+t.term_id,termName(t)))+'</h3>'+pre(stripQuote(t.header)+(t.body?(t.header?'\n':'')+stripQuote(t.body):''))+
 '<div class="links">'+outside(t.source,'Source · '+t.line)+(one?'':jump('term/'+t.term_id,'See related statements →')+refs(ids.slice(0,6).join(' ')))+'</div>'+row('File',t.path)+'</article>';
}
function terms(){
 view.innerHTML=iconTitle('Lean glossary · '+nf(db.terms.length)+' terms','What does the premise mean?','Use the exact namespace and source line to distinguish terms with the same name. The index uses text matches, explicit namespace openings and selected imports. Check the original Lean for binders, local notation, name resolution and instances.')+
 '<div class="row gap">'+doc('All conditions','catalogue')+doc('Reading the notation','notation')+doc('Source checks','lean')+rawFile('Lean-terms.csv','Glossary ↓','action')+'</div>'+box;
 const filters=searchBox('q','Search terms or record IDs','Try PowerAdjacentRoom, Remaining or L-9dd28297708')+select('type','Declaration',choices(db.terms,'type','All kinds'))+select('where','Version',choices(db.terms,'source_type','All versions'))+select('order','Order by',{name:'Name',count:'Most links'});
 browse({key:'terms',filters,rows:db.terms,fields:[['type','type'],['where','source_type'],'order'],sort:(rs,v)=>v.order==='count'?rs.sort((a,b)=>toks(b.criteria).length-toks(a.criteria).length):rs.sort((a,b)=>termName(a).localeCompare(termName(b))),draw:termCard});
}
function term(k){
 const t=T.get(k);if(!t){view.innerHTML=empty();return}
 view.innerHTML='<div class="row">'+doc('← Glossary','terms')+doc('All conditions','catalogue')+doc('Notation','notation')+'</div><div class="gap">'+termCard(t,true)+'</div><h2 class="gap2">Related statements</h2><p class="note">Text links can be ambiguous. Verify each declaration against the named source and its imports.</p>'+box;
 const subset=toks(t.criteria).map(id=>C.get(id));
 browse({key:'term/'+k,rows:subset,filters:searchBox('q','Search linked records','A phrase or statement ID')+select('scope','Conclusion',{'':'All scopes',...scopes}),fields:[['scope','scope']],draw:record,exportRow:exportCriterion});
}
function quantCard(r){
 const c=C.get(r.id),g=groupById.get(r.id);
 return '<article class="card quant"><div class="line"><div class="tags">'+ref(r.id)+tag(r.entry)+tag(r.layer)+tag(r.origin==='implicit'?'Inferred':'Explicit')+'</div><span class="small muted">'+e(r.source_group)+'</span></div>'+
 '<div class="quantpair"><section><div class="micro">Quantity X</div><h3>'+e(stripQuote(r.quantity))+'</h3></section><section><div class="micro">Sufficient target Y</div><h3>'+e(stripQuote(r.threshold))+'</h3></section></div>'+
 '<p class="statement">'+e(stripQuote(r.domain))+'</p><p class="note"><strong>'+e(r.reviewer)+' · '+e(r.prospect)+'/4.</strong> '+e(stripQuote(r.reason))+'</p>'+
 '<div class="links">'+jump('record/'+r.id,'Exact premises →')+(g?jump('family/'+g.group_key,'Family '+g.group_key):'')+sourceLinks(c)+(r.panel?refs(r.panel):'')+'</div></article>';
}
const rankingOpts={score:'Highest assessment',id:'Identifier',low:'Lowest assessment'};
const rankSort=k=>(rs,v)=>rs.sort((a,b)=>((v.order==='id')?0:(v.order==='low'?1:-1)*(Number(a.prospect)-Number(b.prospect)))||a[k].localeCompare(b[k],undefined,{numeric:true}));
const scoreFilter=()=>select('level','Prospect',{'':'All scores',high:'2.5 and higher',mid:'2 to below 2.5',low:'Below 2'});
const okLevel=(r,v)=>!v.level||(+r.prospect>=2.5?'high':+r.prospect>=2?'mid':'low')===v.level;
function quant(){
 view.innerHTML=iconTitle('Quantitative index · '+nf(db.quant.length)+' records','Which quantity has to reach which target?','The '+nf(db.metrics.bound)+' primary bounds are joined by '+nf(db.quant.length-db.metrics.bound)+' structural conditions with a quantitative requirement. Each numerical estimate has one assessment. The exact statement and its other hypotheses are linked under each ID.')+
 '<div class="row gap">'+doc('See '+db.selected.length+' highlights','thresholds')+doc('Three-reviewer rankings','ratings')+doc('Notation','notation')+rawFile('Estimates.csv','All estimates ↓','action')+'</div>'+box;
 const filters=searchBox('q','Search quantities, targets or IDs','Try liminf, D109, Catalan or 2828')+select('order','Order by',rankingOpts)+select('entry','Inclusion',choices(db.quant,'entry','All records'))+select('layer','Source',choices(db.quant,'layer','All sources'))+select('origin','Connection',{'':'Both',implicit:'Inferred',explicit:'Explicit'})+select('who','Reviewed by',choices(db.quant,'reviewer','All reviewers'))+scoreFilter();
 browse({key:'quant',filters,rows:db.quant,fields:['order',['entry','entry'],['layer','layer'],['origin','origin'],['who','reviewer'],'level'],sort:rankSort('id'),draw:quantCard,custom:okLevel});
}
function familyCard(g,one=false){
 const keys=toks(g.criteria);
 return '<article class="card family"><div class="line"><div class="tags">'+ref(g.group_key)+tag(nf(g.records)+' '+(g.records==='1'?'record':'records'))+tag(g.reviewer)+'</div><b>'+e(g.prospect)+' / 4</b></div>'+
 '<h3 class="title">'+(one?e(g.family):jump('family/'+g.group_key,g.family))+'</h3><p class="statement">'+e(g.approach)+'</p><p class="note">'+e(g.reason)+'</p>'+
 (!one?'<div class="links">'+jump('family/'+g.group_key,'View statements →')+refs(keys.slice(0,5).join(' '))+(keys.length>5?'<span class="muted">+'+(keys.length-5)+' more</span>':'')+'</div>':'')+'</article>';
}
function families(){
 view.innerHTML=iconTitle('Structural index · '+nf(db.metrics.structural)+' conditions','Which constructions would suffice?','One reviewer assessed each of '+db.families.length+' families. These judgments apply to a shared proof obstacle. Similar formulations may require different hypotheses. Search by ID to locate a condition, then open its family to see all the statements.')+
 '<div class="row gap">'+doc('All structural records','catalogue/structural')+doc('Lean families','leangroups')+doc('Local families','localgroups')+doc('Paper families','papergroups')+rawFile('Families.csv','Download families ↓','action')+'</div>'+box;
 const filters=searchBox('q','Search families or statement IDs','Try crossing, 2828, F17 or L193')+select('order','Order by',{...rankingOpts,total:'Most records'})+select('who','Reviewed by',choices(db.families,'reviewer','All reviewers'))+scoreFilter();
 browse({key:'families',filters,rows:db.families,fields:['order',['who','reviewer'],'level'],sort:(rs,v)=>v.order==='total'?rs.sort((a,b)=>Number(b.records)-Number(a.records)):rankSort('group_key')(rs,v),draw:familyCard,custom:okLevel});
}
function family(k){
 const g=F.get(k);
 if(!g){view.innerHTML=empty();return}
 view.innerHTML='<div class="row">'+doc('← All families','families')+doc('Three-reviewer rankings','ratings')+doc('Notation','notation')+'</div><div class="gap">'+familyCard(g,true)+'</div>'+box;
 const subset=toks(g.criteria).map(id=>C.get(id));
 browse({key:'family/'+k,rows:subset,filters:searchBox('q','Search within this family','A phrase or statement ID')+select('origin','Connection',{'':'Both',implicit:'Inferred',explicit:'Explicit'})+select('layer','Source',choices(subset,'layer','All sources')),fields:[['origin','origin'],['layer','layer']],draw:record,exportRow:exportCriterion});
}
function thresholdTable(rows){
 return '<div class="tablebox"><table class="bounds"><thead><tr><th>Quantity X</th><th>Sufficient target Y</th><th>Where it must hold</th><th>Evidence</th></tr></thead><tbody>'+
 rows.map(r=>'<tr><td><span class="micro">'+e(r.topic)+'</span>'+e(r.quantity)+'</td><td><strong>'+e(stripQuote(r.threshold))+'</strong></td><td>'+e(r.domain)+'</td><td>'+refs(r.criteria)+'</td></tr>').join('')+'</tbody></table></div>';
}
function thresholds(){
 view.innerHTML=iconTitle('Estimates and cutoffs','How far does X have to move?','A selection of '+db.selected.length+' readable thresholds. Follow any ID for the quantifiers, associated assumptions and source. The complete quantitative list has '+nf(db.metrics.bound)+' full-conclusion records.')+
 '<div class="row gap">'+jump('quant','All '+nf(db.quant.length)+' numerical targets →','action primary')+doc('All structural conditions','catalogue/structural')+rawFile('Selected-bounds.csv','Download highlights','action')+'</div>'+box;
 browse({key:'thresholds',filters:searchBox('q','Search quantities or targets','Try energy, ray, k or 2828')+select('topic','Family',choices(db.selected,'topic','All families')),rows:db.selected,fields:[['topic','topic']],table:true,draw:thresholdTable,pageSize:60});
}
function rating(r,open=false){
 if(!r)return empty();
 const more={S02:'guide',S17:'joint',S29:'request',S30:'guide',S38:'request',S40:'joint',S41:'first',S42:'request',S43:'clock',S44:'latest',S45:'latest',S46:'best',S47:'further',S48:'further',S49:'further',S50:'cover'}[r.key];
 const why=[['lean','Lean review'],['local','Local review'],['paper','Paper review']].map(([k,t])=>'<section class="reason"><div class="line"><b>'+t+'</b><b>'+e(r[k])+' / 4</b></div><p>'+e(r[k+'_reason'])+'</p></section>').join('');
 return '<article class="card rating"><span class="ranknum">'+e(r.rank)+'</span><div class="core"><div class="tags">'+ref(r.key)+tag('Median '+r.median)+'</div>'+
 '<h3 class="title">'+jump('score/'+r.key,r.title)+'</h3><p class="statement">'+e(r.statement)+'</p><div class="links">'+refs(r.criteria)+(more?jump(more,'Worked explanation →'):'')+'</div></div>'+
 scoreMark(r)+'<details '+(open?'open':'')+'><summary>Reviewer scores and reasoning</summary><div class="reasons">'+why+'</div>'+printed(r.key)+'</details></article>';
}
function ratings(){
 view.innerHTML=iconTitle('Three independent reviewers · '+db.ratings.length+' targets','Which inputs look most attainable?','These are judgments on representative remaining statements, conditional on the stated reductions. The mean orders the reviews. It is not a probability. Compare the reasons before reading significance into hundredths.')+
 '<details class="card gap"><summary>How the scale works</summary><p><b>0</b> invalid or blocked &nbsp; · &nbsp; <b>1</b> major missing principle &nbsp; · &nbsp; <b>2</b> concrete approach without control over all inputs &nbsp; · &nbsp; <b>3</b> specific credible step with strong tests &nbsp; · &nbsp; <b>4</b> bounded, well-supported task.</p><p class="note">Fractions were allowed. Exact ties share a rank. The common panel is a selected set, so other rows do not inherit scores from nearby entries. S29 and later additions were collected by follow-up. No individual rating reached 3.</p></details>'+box;
 browse({key:'ratings',rows:db.ratings,filters:searchBox('q','Search all three reviews','Try a route, keyword or S number')+select('order','Order by',{mean:'Mean score',lean:'Lean reviewer',local:'Local reviewer',paper:'Paper reviewer',id:'Target ID'}),fields:['order'],draw:rating,pageSize:50,sort:(r,v)=>{if(v.order==='id')r.sort((a,b)=>a.key.localeCompare(b.key));else if(v.order!=='mean')r.sort((a,b)=>+b[v.order]-a[v.order])}});
}
function detail(t,k){
 const isScore=t==='score',r=isScore?S.get(k):C.get(k);
 const head=()=>'<div class="row">'+doc('← All conditions','catalogue')+doc('Ratings','ratings')+doc('Notation','notation')+'</div>';
 if(!r){view.innerHTML=head()+empty();return}
 const linked=isScore?toks(r.criteria).map(id=>C.get(id)):toks(r.reviews).map(id=>S.get(id));
 const neighbors=isScore?db.ratings:db.criteria,pos=neighbors.indexOf(r);
 const pg=(n,label)=>neighbors[n]?jump((isScore?'score/':'record/')+(isScore?neighbors[n].key:neighbors[n].id),label,'action'):'';
 view.innerHTML='<div class="line">'+head()+'<div class="row">'+pg(pos-1,'← Previous')+pg(pos+1,'Next →')+'</div></div>'+
 '<div class="headrow"><h2>'+e((isScore?'Rating ':'Condition ')+k)+'</h2>'+button('Export this entry ↓','id="export"')+'</div>'+
 (isScore?rating(r,true):record(r,true))+(linked.length?'<h2 class="gap2">'+(isScore?'Referenced statements':'Panel assessment')+'</h2><div class="list">'+linked.map(x=>isScore?record(x,true):rating(x,true)).join('')+'</div>':'');
 $('#export').onclick=()=>toCSV([isScore?r:exportCriterion(r)],k);
 if(!isScore){
  const sources=db.pdfs.filter(p=>toks(p['Direct citations']).includes(k));
  if(sources.length)view.insertAdjacentHTML('beforeend','<h2 class="gap2">PDF sources</h2><div class="list">'+sources.map(p=>paperCard(p)).join('')+'</div>');
 }
}

function paperCard(p,full=false){
 if(!p)return empty();
 const id=p.ID,source=p.Source,first=p['First identical item'],direct=p['Direct citations'],rel=toks(p['Related criteria']).filter(k=>!toks(direct).includes(k)).join(' ');
 return '<article class="card"><div class="line"><div class="tags">'+ref(id)+tag(nf(p.Pages)+' pages')+(first!==id?' Same bytes as '+ref(first):'')+tag(p['Account or location'])+'</div><span class="small muted">'+e(p['Date (UTC)'])+'</span></div>'+
 '<h3 class="title">'+jump('pdf/'+id,p['Source title'])+'</h3><p>'+e(p.Review)+'</p><div class="links">'+outside(source,id.includes('e')?'Container':'Original file')+(direct?' Direct citations '+refs(direct):'')+'</div>'+
 '<details '+(full?'open':'')+'><summary>Review method, page hints and related work</summary>'+
 row('Method',p.Method)+row('Full-conclusion terms',p['Pages mentioning a full conclusion'])+row('Other page hints',p['Pages with related language'])+row('Attachment entries',p['Attachment entries'])+(rel?'<div class="field"><b>Topical matches</b>'+refs(rel)+'</div>':'')+
 row('SHA-256',p['SHA-256'],'pre')+row('Location',source)+'</details></article>';
}
function papers(){
 view.innerHTML=iconTitle('PDF register · '+nf(db.pdfs.length)+' readable copies','Papers, archives and attachments','All '+nf(db.metrics.pdf)+' distinct files were screened, covering '+nf(db.metrics.pages)+' pages. Review depth varies. Direct citations point to identified source material. Topic links and text matches are leads. The archive also records '+rawFile('Old-links.csv','52 unavailable older links')+'.')+box;
 browse({key:'pdfs',filters:searchBox('q','Search title, author, review or ID','Try Kolpakov, P496 or Catalan')+select('copies','Files',{unique:'Distinct files',all:'All copies',same:'Byte duplicates'})+select('link','Evidence',{'':'Any association',direct:'Direct citations',topical:'Has a topic link',none:'No linked criteria'}),rows:db.pdfs,fields:['copies','link'],draw:paperCard,custom:(r,v)=>(v.copies==='all'||(r.ID===r['First identical item'])===(v.copies==='unique'))&&(!v.link||(v.link==='direct'&&r['Direct citations'])||(v.link==='topical'&&r['Related criteria'])||(v.link==='none'&&!r['Related criteria']))});
}
function singlePDF(k){
 const p=P.get(k);
 if(!p){view.innerHTML=empty();return}
 const copies=db.pdfs.filter(r=>r['First identical item']===p['First identical item']&&r.ID!==p.ID);
 const linked=toks(p['Direct citations']).map(k=>C.get(k)).filter(Boolean);
 view.innerHTML='<div class="row">'+doc('← All PDFs','pdfs')+doc('Methods','methods')+'</div><div class="list">'+paperCard(p,true)+'</div>'+
 (copies.length?'<p class="gap">Also stored as '+copies.map(x=>ref(x.ID)).join(' ')+'</p>':'')+
 (linked.length?'<h2 class="gap2">Direct citations</h2><div class="list">'+linked.map(x=>record(x)).join('')+'</div>':'');
}
function reviewed(){
 const rows=db.discussion.map(r=>({kind:'Message',seq:r.seq,id:r.message,topic:r.topic,source:r.source,disposition:r.disposition,criteria:r.criteria,reason:r.reason,reviewer:r.reviewer,cited:'',hint:'',match:''})).concat(db.screen.map(r=>({kind:'Research note',seq:r.seq,id:r.note,topic:r.topic,source:r.source,disposition:r.disposition||'unclassified',criteria:r.criteria,reason:r.reason,reviewer:r.disposition?(r.seq==='1279'?'Atlas editor':'Paper reviewer'):'',cited:r['direct citations'],hint:r['suggested IDs'],match:r['initial match']})));
 const labels={mapped:'Mapped',new:'New lead',context:'Context',partial:'Partial',blocked:'Blocked',unclassified:'Search only'};
 const draw=r=>'<article class="card"><div class="tags">'+tag(r.kind+' '+r.seq)+tag(labels[r.disposition],['mapped','new'].includes(r.disposition)?'ok':r.disposition==='blocked'?'warn':'')+tag(r.reviewer)+'</div><h3 class="title">'+e(stripQuote(r.topic)||r.id)+'</h3>'+
 (r.reason?'<p>'+e(r.reason)+'</p>':'')+(r.criteria?'<div class="line"><b>Related records</b>'+refs(r.criteria)+'</div>':'')+
 (r.cited?'<div class="line"><span>Direct citations</span>'+refs(r.cited)+'</div>':'')+
 (r.hint?'<details class="gap"><summary>Possible matches by '+e(r.match)+' · unverified</summary>'+refs(r.hint)+'</details>':'')+
 '<div class="links">'+outside(r.source,'Open '+(r.kind==='Message'?'message':'note'))+'<small class="muted">'+e(r.id)+'</small></div></article>';
 view.innerHTML=iconTitle('Second review of sufficiency claims','What the discussions add','Three reviewers read the 768 messages selected by the wording search. The research-note list adds 1,312 candidates, including 181 with a separate assessment. Search matches can include objections and false leads. '+jump('methods','Selection and limits →'))+box;
 browse({key:'reviewed',filters:searchBox('q','Search a title, reason, ID or record','Try M37, power saving or n-edd92bc87e')+select('type','Source',{'':'Both',Message:'Message','Research note':'Research note'})+select('stage','Review',{'':'All',...labels}),fields:[['type','kind'],['stage','disposition']],rows,draw});
}
function attempts(){
 const draw=r=>'<article class="card"><div class="tags">'+tag('Round '+r.round,'ok')+tag('Approach '+r.approach)+'</div><h3 class="title">'+e(r.title)+'</h3><p>'+e(r.assessment)+'</p><div class="links">'+outside(r.report,'Report · line '+r.report_line)+outside(r.artifact,'Round output')+refs(r.related)+'</div></article>';
 view.innerHTML=iconTitle('Earlier public campaign','97 approaches already tried','Each entry links to the pinned report and its round output. Some attempts disprove a proposed premise. Earlier reasoning and formal claims need separate review. '+jump('history','Review of the earlier results →'))+box;
 browse({key:'attempts',filters:searchBox('q','Search previous attempts','Try transfer, cover, H10 or cycle')+select('order','Order by',{round:'Round',approach:'Approach'}),rows:db.attempts,fields:['order'],draw,sort:(r,v)=>r.sort((a,b)=>Number(a[v.order])-Number(b[v.order]))});
}
const sparseData=db.sparse[1],binary=db.binary[1],statusField=11;
const whole=sparseData.filter(r=>!r[statusField].startsWith('No whole'));
const asObj=(h,r)=>Object.fromEntries(h.map((k,i)=>[k,r[i]]));
function dl(h,r,indices=null){
 return '<dl>'+(indices||h.map((_,i)=>i)).filter(i=>r[i]!=='').map(i=>'<dt>'+e(h[i])+'</dt><dd>'+e(r[i])+'</dd>').join('')+'</dl>';
}
function requestDetail(q){
 if(!/^\d{1,6}$/.test(q)||Number(q)>=sparseData.length)return '<p class="empty">Enter a request number from 0 to 18821.</p>';
 const a=Number(q),r=sparseData[a],z=db.checks[1][a],key=Number(r[0]),status=r[statusField];
 const formula=(label,x,y)=>'<div class="math">'+e(label)+' = '+e(x)+' + '+e(y)+'u</div>';
 return '<article class="card"><div class="line"><h2>Request '+key+'</h2>'+tag(status,status.startsWith('No whole')?'':'ok')+'</div>'+
 (a===2828?'<div class="callout">Under the original price, ten ternary classes remained in Lean. The paper table narrows this to 21,542 possible addresses. '+jump('request','Read the proof obligations →')+'</div>':'')+
 '<div class="grid2 gap"><div><span class="micro">Source and buyer</span>'+formula('n',r[1],r[2])+formula('b',r[3],r[4])+'</div><div><span class="micro">Endpoints after '+e(r[5])+' shortcuts</span>'+formula('T^'+r[5]+'(b)',r[6],r[7])+formula('T^'+r[5]+'(9b−1)',r[8],r[9])+'</div></div>'+
 '<p class="callout">'+(r[10]==='yes'?'The two normalized forms differ. A fixed one-way implication between their actual reaching labels on an entire tail of u would suffice for Collatz. This also works on any one odd-modulus subprogression. '+ref('D63'):'The two normalized forms agree. This supplies a direct meeting, so the distinct-forms criterion does not apply here.')+'</p>'+
 '<div class="grid2"><section><h3>Source and price evidence</h3>'+dl(db.sparse[0],r,[12,13,14,15,16,17,18,19])+'</section><section><h3>Check of the selected subfamily</h3>'+dl(db.checks[0],z,[5,6,7,8,9,10,11,12])+'</section></div>'+
 '<details><summary>Full arithmetic cross-check</summary><p class="note">These bounds apply only to the selected price menus. Fractions are exact. Other methods can pay more. '+jump('sparseaudit','Read the scope of the calculation')+'</p>'+dl(db.checks[0],z)+'</details>'+
 '<div class="links">'+button('Export this row ↓','id="oneSparse"')+jump('sparseaudit','Evidence for the 31 outputs')+jump('request','Why one unguarded tail suffices')+'</div></article>';
}
function sparse(arg){
 view.innerHTML=iconTitle('All 18,822 progressions · zero-based numbering','Sparse request lookup','The documented lower bound is 31 whole outputs. The remaining 18,791 have incomplete evidence for whole coverage. Issuer deletion, partial progress and whole payments are distinct claims.')+
 '<div class="panel"><div class="lookup"><label>Request from 0 to 18821<input id="rq" type="number" step="1" min="0" max="18821" value="'+e(arg||'2828')+'"></label>'+button('Previous','id="prior"')+button('Next','id="next"')+doc('Go to 2828','sparse/2828')+rawFile('Sparse-18822.csv','All rows ↓','action')+'</div><p class="note">Choose a documented whole output below. Of these, 26 are identities, two use siblings, two use a depth-14 proof and 15063 has no retained buyers.</p><div class="tags gap">'+whole.map(r=>jump('sparse/'+r[0],r[0],'ref')).join('')+'</div></div><div id="rqResult"></div>';
 function draw(){
  const q=$('#rq').value,a=Number(q);$('#rqResult').innerHTML=requestDetail(q);
  $('#prior').disabled=!(a>0&&a<=18822);$('#next').disabled=!(a>=0&&a<18821);
  if($('#oneSparse')){
   $('#oneSparse').onclick=()=>toCSV([{...asObj(db.sparse[0],sparseData[a]),...asObj(db.checks[0],db.checks[1][a])}],'Request-'+a);
   try{history.replaceState(null,'','#sparse/'+a)}catch{}
  }
 }
 $('#rq').oninput=draw;
 $('#prior').onclick=()=>{$('#rq').value=Number($('#rq').value)-1;draw()};
 $('#next').onclick=()=>{$('#rq').value=Number($('#rq').value)+1;draw()};draw();
}
let binrows;
function remainder(){
 if(!binrows)binrows=binary.map(v=>({u:v[0],r:v[1],issuer:v[2],w:v[3],index:v[4],small:v[5],a:v[6],b:v[7],c:v[8],d:v[9],type:v[7]!==v[9]?'different':BigInt(v[6])-BigInt(v[8])===1n?'adjacent':'equal'}));
 const d=binrows.find(r=>r.u==='300611743');
 const draw=r=>'<article class="card"><div class="line"><h3>u = '+e(r.u)+' + 483729408t</h3>'+tag(r.type==='adjacent'?'Adjacent pair':r.type==='equal'?'Equal slopes':'Unequal slopes','ok')+'</div>'+
 '<div class="grid2 gap"><span class="math">T³⁵(b) = '+e(r.a)+' + '+e(r.b)+'t</span><span class="math">T³⁵(9b−1) = '+e(r.c)+' + '+e(r.d)+'t</span></div>'+
 '<p class="note">u ≡ '+e(r.r)+' mod 59049 · Possible issuer '+e(r.issuer)+' · w ≡ '+e(r.w)+' mod 8192</p></article>';
 view.innerHTML=iconTitle('Request 2828 · binary refinement','21,542 possible addresses','All entries have distinct normalized forms. Each has an unguarded implication that would suffice. The table is an upper set after P496, before subsequent partial exclusions. '+jump('request','Full derivation →'))+
 '<div class="headrow"><h2>One example from the 52333 class</h2>'+refs('D78 S42')+'</div>'+draw(d)+box;
 browse({key:'remainder',filters:searchBox('q','Search any coefficient or address','Try 300611743')+select('type','Contact',{'':'All 21,542',adjacent:'17 adjacent pairs',same:'993 equal slopes',different:'20,549 unequal slopes'},'adjacent')+select('residue','u mod 59049',choices(binrows,'r','All ten classes')),
 rows:binrows,fields:['type',['residue','r']],custom:(r,v)=>!v.type||r.type===v.type||(v.type==='same'&&r.type!=='different'),draw,pageSize:18,
 exportRow:r=>asObj(db.binary[0],[r.u,r.r,r.issuer,r.w,r.index,r.small,r.a,r.b,r.c,r.d,r.type])});
}

let middleBytes;
function tester(){
 return '<div class="panel"><div class="line"><h3>Check a proposed first failure or missing middle</h3>'+refs('S41 S43')+'</div><p class="note">These are two separate necessary tests. Passing a filter only means that this table did not exclude the input.</p>'+
 '<div class="lookup gap">'+select('which','Table',{m:'First failure m · P041',v:'Least odd witness v · P052'})+'<label>Positive integer<input id="testn" inputmode="numeric" maxlength="500" value="1347327"></label>'+button('Check','id="go" class="primary"')+button('Example outside the table','id="openEg"')+button('Excluded example','id="paidEg"')+'</div>'+
 '<div aria-live="polite" id="answer"></div></div>';
}
function testFirst(){
 const s=$('#testn').value.replace(/[,\s]/g,''),m=$('#which').value==='m',el=$('#answer');
 if(!/^\d{1,500}$/.test(s)||BigInt(s)<(m?2n:1n)||(!m&&BigInt(s)%2n===0n)){el.innerHTML='<p class="note warm">'+(m?'Enter m≥2.':'Enter a positive odd v.')+'</p>';return}
 const n=BigInt(s);let hit=false,text='';
 if(m){
  const p=Number(n%BigInt(db.blocks.period)),j=p%2187;
  const row=db.blocks.blocks.find(([d,r,c])=>p%d===r);
  hit=!!row&&!!(BigInt(db.blocks.masks[row[2]])>>BigInt(j)&1n);
  text='m ≡ '+p+' mod '+db.blocks.period+'. '+(row?'Binary prefix '+row[1]+' mod '+row[0]+', mask '+row[2]+', ternary residue '+j+'.':'No residual binary prefix matches.');
  if(p%12===7)text+=' On this branch the least v would have to equal '+((n-1n)/6n)+'.';
  else if(p%96===27)text+=' On this branch v≤'+((3n-1n)/16n)+'.';
  else if(p%24===15)text+=' On this branch v≤'+(4381n*n/173n)+'.';
  if(hit&&((n>=1347327n&&(n-1347327n)%113246208n===0n)||(n>=439596700911n&&(n-439596700911n)%24679069470425088n===0n)))text+=' A separate variable-contact example in P041 excludes this progression. It is outside the fixed table.';
 }else{
  if(!middleBytes)middleBytes=Uint8Array.from(atob(db.middle.codes),c=>c.charCodeAt(0));
  const i=Number(n%524288n)/2|0,j=Number(n%729n);
  const k=middleBytes[i*2]+middleBytes[i*2+1]*256;
  hit=!!(BigInt(db.middle.masks[k])>>BigInt(j)&1n);
  text='v ≡ '+Number(n%382205952n)+' mod 382205952. The binary row is '+i+' and the ternary residue is '+j+'.';
 }
 el.innerHTML='<div class="callout"><b>'+(hit?'Left open by this table.':'Excluded by this table.')+'</b> '+e(text)+'</div>';
}
function showDoc(key){
 const d=db.docs[key];
 if(!d){view.innerHTML=empty();return}
 const topics={best:['ratings','first','joint','middle','clock'],latest:['roster','leanfinal','paperfinal','request'],roster:['latest','leanfinal','paperfinal'],guide:['best','ratings','latest','first','request','joint','methods'],first:['middle','check','clock','joint'],joint:['first','request','guide'],request:['sparse','remainder','sparseaudit','joint'],methods:['notation','terms','lean','leanlate','leanfinal','local','paper','paperfinal','history','recent'],notation:['methods','guide','request'],lean:['leanlate','methods'],sparseaudit:['sparse','request'],check:['first','clock'],clock:['first','joint'],middle:['first','check']};
 const others=(topics[key]||['guide','methods','notation']).map(k=>jump(k,db.docs[k]?.short||titles[k])).join('');
 const toc=d.sections.map((s,i)=>button(s,'data-title="'+i+'"')).join('');
 const tools=key==='first'?tester():key==='request'?'<div class="row" style="margin-bottom:20px">'+jump('sparse/2828','Look up 2828','action primary')+doc('Search the 21,542 addresses','remainder')+doc('Audit of all 31 outputs','sparseaudit')+'</div>':'';
 const old=d.earlier?'<div class="callout">This is a supporting review from an earlier pass. The '+jump('catalogue','integrated catalogue')+' and '+jump('ratings','final ratings')+' incorporate later corrections and additions.</div>':'';
 view.innerHTML=tools+'<div class="reading"><article class="paper">'+old+d.html+'<div class="links gap2">'+rawFile(d.file,'Markdown ↓')+jump('files','Data files')+'</div></article><aside class="side"><div class="micro">On this page</div>'+toc+'<hr><div class="micro">Related</div>'+others+rawFile(d.file,'Markdown ↓')+'</aside></div>';
 if(location.protocol!=='file:')for(const a of $$('.paper a[href^="../"]')){
  const s=document.createElement('span');
  s.className='muted';s.textContent=a.textContent+' (original checkout, '+a.getAttribute('href').replace(/^(\.\.\/)+/,'')+')';a.replaceWith(s);
 }
 $$('[data-title]').forEach(b=>b.onclick=()=>$$('.paper h2')[Number(b.dataset.title)]?.scrollIntoView());
 if(key==='first'){
  $('#go').onclick=testFirst;
  $('#testn').addEventListener('input',testFirst);
  $('#which').onchange=()=>{$('#testn').value=$('#which').value==='m'?'1347327':db.middle.example;testFirst()};
  $('#openEg').onclick=()=>{$('#testn').value=$('#which').value==='m'?'26646790799359':db.middle.example;testFirst()};
  $('#paidEg').onclick=()=>{$('#testn').value=$('#which').value==='m'?'4839':'1';testFirst()};
  testFirst();
 }
}
function basicTable(rows){
 const h=Object.keys(rows[0]||{});
 return '<div class="tablebox"><table><thead><tr>'+h.map(s=>'<th>'+e(s)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+h.map(k=>'<td>'+e(r[k])+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
}
function recent(){
 view.innerHTML=iconTitle('Snapshot ending 17 December at 04:40 UTC','Recent project activity','Counts of file paths by their most recent update and notes by their recorded date. These are activity measures. A batch of many small receipts can account for a large share of the changes.')+
 '<div class="callout"><b>Alexander Kolpakov.</b> The 12-hour snapshot attributes 392 updated Lean paths, 50 updated PDF paths and four notes to kolpakovalexander. Of the 392, 251 have OneFamilyFundedIssuer in the name and 10 have 2828 in the name. In 72 hours his totals reach 1,682 Lean paths, 127 PDF updates and 108 dated notes.</div>'+
 '<div class="row gap">'+doc('Project findings','guide')+doc('Latest papers','latest')+doc('Request 2828','request')+doc('First failure','first')+rawFile('Recent.csv','Dated list ↓','action')+'</div>'+
 '<h2 class="gap2">Last 12 hours</h2>'+basicTable(db.activity.filter(x=>x['From UTC']==='2026-12-16 16:40'))+
 '<h2 class="gap2">Last 72 hours</h2>'+basicTable(db.activity.filter(x=>x['From UTC']!=='2026-12-16 16:40'));
}
function files(){
 const groups=[
 ['Full lists',[['README.md','Where to start and replay instructions'],['Guide.md','Guide to the findings'],['All-Z.csv','All sufficient statements and reviews'],['Estimates.csv','All quantities, thresholds and domains'],['Families.csv','Structural families'],['Structural-review.csv','Structural statements by family'],['Criteria.csv','All records and dependencies'],['Bounds.csv','All quantitative conditions'],['Statements.csv','All structural conditions'],['Other-scope.csv','Escape, cycle, branch and blocked'],['Selected-bounds.csv','Selected thresholds'],['Ratings.csv',db.ratings.length+' targets and '+(db.ratings.length*3)+' assessments'],['Notation.md','Notation and formulas']]],
 ['Sources and activity',[['Methods.md','Scope and limitations'],['Lean-terms.csv','Linked Lean definitions'],['PDFs.csv','PDF register'],['PDF-pages.csv','All 8,069 pages by ID'],['Research-sources.csv','Research notes and message index'],['Old-links.csv','Unavailable earlier uploads'],['Attempts.csv','97 historical approaches'],['Activity.csv','12 and 72 hour counts'],['Recent.csv','Dated activity by account'],['attachment-register.csv','Attachment register'],['support-texts.csv','Supporting text inventory']]],
 ['Sparse and 2828',[['Request-2828.md','What closing 2828 would imply'],['Sparse-18822.csv','All 18,822 requests'],['Sparse-checks.csv','Checks of source, clocks and overlaps'],['check_sparse.py','Offline arithmetic replay'],['Replay-2828.json','Published 2828 certificate fields'],['2828-classes.csv','The ten classes'],['2828-binary-remainder.csv','All 21,542 addresses'],['2828-adjacent.csv','17 adjacent pairs'],['2828-upper-bounds.csv','Additional compatible payments']]],
 ['Discussion and additional tests',[['Discussion.csv','768 message assessments'],['Note-screen.csv','1,312 flagged research notes'],['Further-implications.md','Three conditional implications'],['Odd-neighbor.csv','The prescribed pair and exact clocks'],['First-link-data.json','Primary and replacement paths'],['First-link-rows.csv','All first-link occurrences'],['First-link-small.csv','129 exceptional starts'],['First-link-summary.csv','353,704 path checks'],['Paired-landings.md','Vertex cover proof and variants']]],
 ['Numerical assessments',[['Quantitative.csv','Primary quantitative records'],['Also-bounds.csv','Additional structural estimates'],['Best-target.md','The top ranked sufficient condition'],['output/pdf/Collatz-review.pdf','Printable review and scores'],['output/pdf/Quantitative.pdf','All estimates for print'],['output/pdf/All-statements.pdf','All full statements for print'],['Print-locations.csv','Find any ID in the printed lists']]],
 ['Latest records',[['New-results.md','What the last papers add'],['Original-roster.csv','462 nonconstant original pairs'],['Original-trits.csv','398 original-price progressions'],['local/roster-review.md','Roster audit'],['lean/final-review.md','Final Lean pass'],['paper/final-review.md','Final notes pass']]],
 ['First failures',[['First-failure.md','Two residual products'],['joint.md','The combined finite test'],['First-failure.csv','Counts by branch'],['First-failure.json','All remaining fixed-contact classes'],['local/middle-mask.bin.gz','Odd witness table'],['local/middle-review.md','Shorter interval proof audit'],['local/intersection-review.md','Independent union check'],['lean/s43.md','Bounded-clock obstruction']]]
 ];
 view.innerHTML=iconTitle('Data and supporting files','Files and downloads','The main searches, tables and explanations are embedded in this page. Download the ZIP and extract it to work offline. Some external sources require the original checkout.')+
 '<div class="links"><a class="action primary" href="https://github.com/PrincipiaMathOrg/collatz-approach-rating/releases/download/v2026.12.17/Collatz-atlas.zip">Download the offline ZIP ↓</a><a href="https://github.com/PrincipiaMathOrg/collatz-approach-rating/releases/tag/v2026.12.17">Release files and checksums ↗</a></div>'+
 '<div class="callout">For exact arithmetic, import the CSV columns as text. Some numbers exceed spreadsheet precision. Use the integrated tables for the final readings. '+jump('methods','Full methods and limits →')+'</div>'+
 '<div class="grid2 gap">'+groups.map(([label,rows])=>'<div class="card"><h3>'+e(label)+'</h3>'+rows.map(([u,title])=>'<div class="line gap">'+rawFile(u,title+' ↓')+'<small class="muted">'+e(u.split('.').pop().toUpperCase())+'</small></div>').join('')+'</div>').join('')+'</div>';
}
function render(){
 const frag=location.hash.slice(1).split('?')[0], [raw,arg]=frag.split('/');
 const key=raw&&/^[a-z]+$/.test(raw)&&raw!=='main'&&!Object.hasOwn(Object.prototype,raw)?raw:'home';
 const nav=extra[key]||key;
 $('#nav').innerHTML=Object.entries(titles).map(([k,t])=>'<a href="#'+k+'"'+(nav===k?' aria-current="page"':'')+'>'+t+'</a>').join('');
 const anchor=$('#nav a[aria-current]');if(anchor)anchor.scrollIntoView({block:'nearest',inline:'nearest'});
 view.setAttribute('aria-busy','true');
 if(Object.hasOwn(db.docs,key))showDoc(key);
 else if(key==='record'||key==='score')detail(key,arg);
 else if(key==='pdf')singlePDF(arg);
 else ({home,catalogue,thresholds,quant,families,family,terms,term,ratings,pdfs:papers,attempts,reviewed,sparse,remainder,recent,files}[key]||home)(arg);
 document.title=(titles[key]||db.docs[key]?.short||arg||'Overview')+' · Collatz research atlas';
 view.setAttribute('aria-busy','false');window.scrollTo(0,0);
}
window.addEventListener('hashchange',render);render();
