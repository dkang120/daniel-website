// Draws the work page's two made pictures. Run from this folder: node make.js (needs Playwright); it writes sq-f19card.webp and sq-research.webp to images/.
const {chromium}=require('playwright'),{execFileSync}=require('child_process'),path=require('path');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:720,height:720},deviceScaleFactor:1.5});
for(const [f,o] of [['f19','sq-f19card'],['research','sq-research']]){await p.goto('file://'+path.join(__dirname,f+'.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:'/tmp/'+o+'.png'});
execFileSync('python3',['-c',`from PIL import Image;Image.open('/tmp/${o}.png').convert('RGB').save('${path.join(__dirname,'../../../images/'+o+'.webp')}',quality=88,method=6)`])}
await b.close()})();
