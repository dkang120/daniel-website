// Renders the [solidcore] campaign to PNG. Run from the repo root: node tools/spec/solidcore/render.js <out folder> [name], then save as WebP.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');const [,,out,only]=process.argv;
const P=[...['empty','wide','lunge','tall','back'].map(k=>['y-'+k,k,1600,2400]),['y-plank','plank',2600,1000],['y-og','og',1200,630],['y-door','door',2400,1350],['y-door-tall','door',1290,1720],['y-board','board',2400,1250],['y-board-tall','board',1290,1500]].filter(p=>!only||p[0]===only);
(async()=>{const s=http.createServer((q,r)=>{try{r.end(fs.readFileSync('.'+q.url))}catch(e){r.statusCode=404;r.end()}}).listen(8124);
const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto('http://localhost:8124/tools/spec/solidcore/art.html');
for(const [n,k,w,h] of P){const u=await p.evaluate(a=>draw(...a),[k,w,h]);fs.writeFileSync(path.join(out,n+'.png'),Buffer.from(u.split(',')[1],'base64'))}
await b.close();s.close()})()
