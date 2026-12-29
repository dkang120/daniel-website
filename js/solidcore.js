/* [solidcore] page only. HOLD, cut into 50 slices: the first 25 never move, the rest shake on load and while you scroll. */
(function(){
var c=document.querySelector('.sk-hold canvas'),t=document.querySelector('.sk-tiles');if(!c)return;
var g=c.getContext('2d'),still=matchMedia('(prefers-reduced-motion:reduce)').matches,N=50,o,w,h,amp=still?1:0,until=0,raf=0,seen=true,off=[];
function roll(){for(var i=0;i<N;i++)off[i]=i<25?0:(Math.random()*2-1)*Math.pow((i-24)/25,1.5)}
function word(){
  var d=Math.min(devicePixelRatio||1,2),r=c.getBoundingClientRect();w=c.width=Math.round(r.width*d);h=c.height=Math.round(r.height*d);
  o=document.createElement('canvas');o.width=Math.round(w*.94);o.height=Math.round(h*.93);var x=o.getContext('2d');x.font='1000px "SK Display"';
  var m=x.measureText('HOLD'),H=m.actualBoundingBoxAscent,L=m.actualBoundingBoxLeft;x.scale(o.width/(m.actualBoundingBoxRight+L),o.height/(H+m.actualBoundingBoxDescent));x.fillStyle='#EEF0F4';x.fillText('HOLD',L,H)}
function draw(){
  g.fillStyle='#036BFE';g.fillRect(0,0,w,h);var x=(w-o.width)/2,y=(h-o.height)/2,p=o.height/N,A=Math.max(w*.05,Math.min(w*.085,90))*amp;
  for(var i=0;i<N;i++){var a=Math.round(i*p),b=Math.round((i+1)*p);g.drawImage(o,0,a,o.width,b-a,x+off[i]*A,y+a,o.width,b-a)}}
var last=0;
function tick(n){raf=0;if(n-last>55){last=n;roll();amp=Math.min(1,amp+.035);draw()}if(n<until&&seen)raf=requestAnimationFrame(tick)}
function shake(ms){if(still||!seen)return;until=Math.max(until,performance.now()+ms);if(!raf)raf=requestAnimationFrame(tick)}
document.fonts.load('100px "SK Display"').then(function(){
  word();roll();draw();setTimeout(function(){shake(3600)},900);
  var W=innerWidth;addEventListener('resize',function(){if(innerWidth===W&&innerWidth<=760)return;W=innerWidth;word();draw()});
  addEventListener('scroll',function(){if(amp)shake(260)},{passive:true});
  c.addEventListener('pointerdown',function(){shake(1200)});
});
if('IntersectionObserver'in window){
  new IntersectionObserver(function(e){seen=e[0].isIntersecting}).observe(c);
  if(t)new IntersectionObserver(function(e,s){if(e[0].isIntersecting){t.classList.add('go');s.disconnect()}},{threshold:.45}).observe(t);
}else if(t)t.classList.add('go');
})();
