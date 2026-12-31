const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs');
class E{
 constructor(dataset={}){this.dataset=dataset;this.events={};this.attrs={};this.children=[];this.hidden=false;this.style={};this._text='';this._value='';this.classSet=new Set();this.classList={add:(v)=>this.classSet.add(v),toggle:(v,on)=>on?this.classSet.add(v):this.classSet.delete(v),contains:v=>this.classSet.has(v)}}
 addEventListener(key,fn){(this.events[key]??=[]).push(fn)}
 fire(key,extra={}){for(const fn of this.events[key]||[])fn({target:this,preventDefault(){this.prevented=true},...extra})}
 getAttribute(k){return this.attrs[k]||null}setAttribute(k,v){this.attrs[k]=v}
 replaceChildren(){this.children=[]}append(...c){this.children.push(...c)}
 querySelectorAll(){return []}querySelector(){return null}
 focus(){this.focused=true}scrollIntoView(){this.scrolled=true}contains(t){return t===this}
 reportValidity(){this.reported=true}checkValidity(){return this.valid??true}
 setCustomValidity(v){this.validation=v}
 get selectedOptions(){return this.options?.filter(o=>o.value===this.value)}
 get value(){return this._value}set value(v){this._value=v}
 get textContent(){return this._text}set textContent(v){this._text=v}
 showModal(){this.open=true}close(){this.open=false;this.fire('close')}
}
const el=(dataset)=>new E(dataset), ids={}, lists={};
function single(s,e=el()){ids[s]=e;return e}
function list(s,arr){lists[s]=arr;return arr}
const nav=single('#primary-nav'), navlinks=[el(),el()];nav.querySelector=()=>navlinks[0];nav.querySelectorAll=()=>navlinks;
const menu=single('.menu-toggle');menu.setAttribute('aria-expanded','false');
single('.progress');
const progBtns=list('[data-program-filter]',['All','Strength','Conditioning','Coaching','Mobility'].map(programFilter=>el({programFilter})));
const progs=list('[data-cat]',['Strength','Conditioning','Coaching','Mobility'].map(cat=>el({cat})));
const days=list('[data-day]',['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'].map(day=>el({day})));
const category=single('#schedule-category');category.value='All';
const output=single('#schedule-results');const heading=single('#schedule-heading');
const bills=list('[data-billing]',['monthly','annual'].map(billing=>el({billing})));
const rateList=list('[data-monthly]',[[1499,1199],[2499,1999],[4999,3999]].map(([monthly,annual])=>{let r=el({monthly,annual}), caption=el();r.closest=()=>({querySelector:()=>caption});r.caption=caption;return r}));
const galleryButtons=list('[data-gallery-filter]',['All','Spaces','Training','People'].map(galleryFilter=>el({galleryFilter})));
const galleryItems=list('[data-gallery-category]',['Spaces','People','People','Training'].map((galleryCategory,i)=>el({galleryCategory,image:'img'+i,title:'Image '+i})));
const dialog=single('#lightbox'), dialogImg=single('#lightbox-image'), dialogTitle=single('#lightbox-title'), dialogCount=single('#lightbox-count');
const close=single('.close-lightbox'), prev=single('.prev-photo'), next=single('.next-photo');
const form=single('#trial-form'), summary=single('#trial-summary'), summaryDetails=single('#summary-details'), summaryTitle=single('#summary-title');
const fieldset=el();fieldset.disabled=true;form.querySelector=s=>s==='fieldset'?fieldset:null;
const name=single('#trial-name'), edit=single('#edit-trial');
function select(id,opts){const e=single(id);e.options=opts.map(v=>({value:v,textContent:v||'Not sure yet'}));return e}
const experience=select('#trial-experience',['','New to training']),program=select('#trial-program',['','Strength','Conditioning','Mobility','Coaching']),day=select('#trial-day',['','Sunday','Monday']),time=select('#trial-time',['','Morning (6–10 AM)','Daytime (10 AM–4 PM)','Evening (4–9 PM)']),plan=select('#trial-plan',['','Open Gym','All Access','Coached']);
const doc=new E();doc.querySelector=s=>ids[s]||null;doc.querySelectorAll=s=>lists[s]||[];doc.createElement=()=>el();doc.documentElement={scrollHeight:1600};
const win=new E();win.matchMedia=()=>({matches:true,addEventListener(){}});win.innerHeight=800;win.scrollY=0;
const ctx={document:doc,window:win,location:{search:'?program=Conditioning&day=Sunday&time=08:30&plan=All+Access'},URLSearchParams,Intl,Date,requestAnimationFrame:f=>f(),console};
vm.runInNewContext(fs.readFileSync(require('node:path').join(__dirname,'../assets/main.js'),'utf8'),ctx);
assert.equal(fieldset.disabled,false);
assert.equal(program.value,'Conditioning');assert.equal(day.value,'Sunday');assert.equal(time.value,'Morning (6–10 AM)');assert.equal(plan.value,'All Access');
menu.fire('click');assert.equal(menu.getAttribute('aria-expanded'),'true');doc.fire('keydown',{key:'Escape'});assert.equal(menu.getAttribute('aria-expanded'),'false');
progBtns[4].fire('click');assert.equal(progs.filter(v=>!v.hidden).length,1);progBtns[0].fire('click');assert.equal(progs.filter(v=>!v.hidden).length,4);
assert.match(heading.textContent,/MONDAY/);assert.equal(output.children.length,3);
days[6].fire('click');assert.match(heading.textContent,/SUNDAY/);assert.equal(output.children.length,2);
category.value='Strength';category.fire('change');assert.match(output.children[0].textContent,/No sample/);
category.value='Conditioning';category.fire('change');assert.equal(output.children.length,1);assert.match(output.children[0].children[0].href,/day=Sunday/);
bills[1].fire('click');assert.deepEqual(rateList.map(r=>r.textContent),['1,199','1,999','3,999']);bills[0].fire('click');assert.deepEqual(rateList.map(r=>r.textContent),['1,499','2,499','4,999']);
galleryButtons[3].fire('click');assert.equal(galleryItems.filter(v=>!v.hidden).length,2);galleryItems[1].fire('click');assert.equal(dialog.open,true);assert.equal(dialogTitle.textContent,'Image 1');next.fire('click');assert.equal(dialogTitle.textContent,'Image 2');close.fire('click');assert.equal(dialog.open,false);
name.value='Sample Alex';experience.value='New to training';
let prevented=false;
form.fire('submit',{preventDefault:()=>{prevented=true}});
assert.equal(prevented,true);assert.equal(form.hidden,true);assert.equal(summary.hidden,false);assert.match(summaryTitle.textContent,/Sample Alex/);assert.equal(summaryDetails.children.length,5);
edit.fire('click');assert.equal(form.hidden,false);assert.equal(summary.hidden,true);
name.value=' ';form.fire('submit',{preventDefault:()=>{}});assert.equal(name.validation,'Enter a sample name.');
console.log('PASS JS logic: nav open/close, program filtering, schedule day/type and empty state, price toggles, gallery filtering and lightbox traversal, prefilled trial values, local-only preventDefault preview/edit and invalid blank name.');
