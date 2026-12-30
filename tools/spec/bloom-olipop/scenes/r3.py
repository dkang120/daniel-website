import sys;sys.path.insert(0,'/tmp/w/s');from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset();backdrop('#E22B84')
can('rl',(-.42,.25,.92),(0,16,-10),seed=7);can('rl',(.10,-.4,-.05),(0,-6,6),seed=8)
world((1,.88,.94,1),.55);sun((48,0,-38),2.6);area((-3.2,-2.5,2.2),(0,0,.8),1.2,45,sy=3);area((3.2,1.6,1.6),(.2,0,.8),1.6,90,sy=2.6)
cam((0,-6.4,.6),(0,0,1.12),92,1300,2200);shoot(out,spp,pct)
