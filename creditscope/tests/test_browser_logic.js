// Isolated render + scoring tests; no live browser dependency.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../static');
const bundle=JSON.parse(fs.readFileSync(path.join(root,'research.json'),'utf8'));
const dom={innerHTML:''};
const context=vm.createContext({console,document:{querySelector:()=>dom,querySelectorAll:()=>[],getElementById:()=>null},window:{addEventListener(){},scrollTo(){}},location:{hash:''},fetch:()=>new Promise(()=>{}),requestAnimationFrame:()=>{},Intl,URL,Blob,devicePixelRatio:1,seed:bundle});
vm.runInContext(fs.readFileSync(path.join(root,'app.js'),'utf8'),context);
vm.runInContext('data=seed;rows=data.rows.map(r=>Object.fromEntries(data.fields.map((k,i)=>[k,r[i]])));',context);
for (const [r,title] of [['','Risk, seen'],['overview','Portfolio overview'],['portfolio','Case explorer'],['scenario','Scenario studio'],['models','Model evidence'],['report','Research report']]){
  vm.runInContext('location.hash='+JSON.stringify(r)+';render();',context);
  assert(dom.innerHTML.includes(title),r);
  if(r===''){assert.equal((dom.innerHTML.match(/href="#overview"/g)||[]).length,1);assert.equal((dom.innerHTML.match(/github\.com/g)||[]).length,1);assert(!dom.innerHTML.split('</header>')[0].includes('github.com'));assert(dom.innerHTML.split('<footer')[1].includes('github.com'));assert(dom.innerHTML.includes('media/credit-portfolio-review.webp'));assert(!dom.innerHTML.includes('data-risk-bin='));}
  assert(!dom.innerHTML.includes('undefined')&&!dom.innerHTML.includes('NaN'),r);
}
const scores=vm.runInContext('rows.map(r=>Math.abs(getScore(r).p-r.probability))',context);
assert(Math.max(...scores)<0.000003);
const base=vm.runInContext('getScore(defaultCase).p',context);
const changed=vm.runInContext('getScore({...defaultCase,credit_score:480}).p',context);
assert(changed>base);
vm.runInContext('query="NONEXISTENT";location.hash="portfolio";render()',context);
assert(dom.innerHTML.includes('No matching synthetic cases'));
vm.runInContext('query="";band="Higher";location.hash="portfolio";render()',context);
assert(!dom.innerHTML.includes('No matching synthetic cases'));
console.log('6 route renders, 1250 prediction parity checks, scenario sensitivity, and filtering passed.');
