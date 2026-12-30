import sys;sys.path.insert(0,'/tmp/w/s');from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset();backdrop('#2C9A45')
can('wl',(-.24,-.55,0),(0,5,2),n=2300);e=glass((.42,.12,-.03),rot=(0,2,20),liquid=(1.0,.22,.24),cherry=False,dens=2.2);wheel(e,'/tmp/w/tex/li.png',.36,1.64,R=.2)
world((.93,1,.88,1),.7);card((.45,1.3,.95),1.7,2.6,(1,.95,.92,1),1.2);card((.4,-.2,3.4),3.4,3.4,(1,.95,.92,1),1.1,True);sun((48,0,-38),2.6);area((-3,-2.5,2.2),(0,0,.8),1.2,40,sy=3);area((2.6,1.6,1.6),(.2,0,.8),1.6,90,sy=2.6)
cam((0,-6.2,.25),(0.05,0,.98),78,1600,2200);shoot(out,spp,pct)
