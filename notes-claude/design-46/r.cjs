const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1000,height:1000}});p.on('pageerror',e=>console.log(e.message));
await p.goto('http://127.0.0.1:5199/hero.html');await p.waitForFunction('window.ready');
const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
for(const j of jobs){const t=Date.now();const n=await p.evaluate(([i,o])=>go(i,o),[j.id,j.o||{}]);const u=await p.evaluate(f=>shot(f),Math.round((j.f||0)*n));fs.writeFileSync(`/tmp/hero/${j.out}.png`,Buffer.from(u.split(',')[1],'base64'));console.log(j.out,n,Date.now()-t)}
await b.close()})()
