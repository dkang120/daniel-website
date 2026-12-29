// Renders the [solidcore] art to PNG. Run from the repo root: node tools/spec/solidcore/render.js <out folder>, then save as WebP.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');const out=process.argv[2];
const only=process.argv[3];const P=[1,2,3,4,5,6].map(i=>['poster-'+i,'p'+i,1600,2400]).concat([['lines-wide','lines',2400,1350],['lines-tall','lines',1080,1620],['plank','plank',1280,1600],['tunnel','tunnel',1280,1600],['swing','swing',1280,1600],['still','still',1280,1600],['hold','hold',1280,1600]]).filter(p=>!only||p[0].startsWith(only));
(async()=>{const s=http.createServer((q,r)=>{try{r.end(fs.readFileSync('.'+q.url))}catch(e){r.statusCode=404;r.end()}}).listen(8124);
const b=await chromium.launch(),p=await b.newPage();await p.goto('http://localhost:8124/tools/spec/solidcore/art.html');
for(const [n,k,w,h] of P){p.once('pageerror',e=>console.log(n,e.message));const u=await p.evaluate(a=>draw(...a),[k,w,h]);fs.writeFileSync(path.join(out,n+'.png'),Buffer.from(u.split(',')[1],'base64'))}
await b.close();s.close()})()
