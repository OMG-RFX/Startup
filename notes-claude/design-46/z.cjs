const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:900}});p.on('pageerror',e=>console.log(e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto('http://127.0.0.1:5199/zones.html');await p.waitForFunction('window.ready');fs.mkdirSync('/tmp/hero/z',{recursive:true});
for(const j of JSON.parse(fs.readFileSync(process.argv[2]))){try{const [u,mn,mx,n,s]=await p.evaluate(o=>zone(o),j);fs.writeFileSync(`/tmp/hero/z/${j.out}.png`,Buffer.from(u.split(',')[1],'base64'));console.log(j.out,mn.map(x=>x.toFixed(2)),mx.map(x=>x.toFixed(2)),n,s)}catch(e){console.log(j.out,'ERR',e.message.slice(0,300))}}
await b.close()})()
