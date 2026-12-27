const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1320,height:2868}});
for(const f of process.argv.slice(2)){await p.goto('file:///tmp/ps/'+f+'.html');await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>[...document.querySelectorAll('h1 span')].map(s=>{const r=document.createRange();r.selectNodeContents(s);return Math.round(r.getBoundingClientRect().right)}));
await p.screenshot({path:'/tmp/ps/out/'+f+'.png'});console.log(f,o.join(' '))}await b.close()})()
