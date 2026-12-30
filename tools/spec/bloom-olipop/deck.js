// /tmp/bloom-deck.html -> assets/Bloom-Spec-Daniel-Kang.pdf, plus slide previews in /tmp/bloom-slides
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const R=path.resolve(__dirname,'../../..'),O='/tmp/bloom-slides/';fs.mkdirSync(O,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file:///tmp/bloom-deck.html');await p.evaluate(()=>document.fonts.ready.then(()=>1));await p.waitForTimeout(400);
const s=await p.$$('.s');for(let i=0;i<s.length;i++)await s[i].screenshot({path:O+(i+1)+'.png'});
await p.pdf({path:R+'/assets/Bloom-Spec-Daniel-Kang.pdf',width:'1920px',height:'1080px',printBackground:true,preferCSSPageSize:true});await b.close()})()
