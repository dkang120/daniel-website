import sys;sys.path.insert(0,'/tmp/w/s');from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset();backdrop('#0F5A2F')
can('rl',(-.72,-.1,-.03),(0,4,-7),seed=4);can('st',(0,-.32,.04),(0,2,3),seed=5);can('co',(.72,-.1,-.03),(0,-2,5),seed=6)
world((.86,1,.9,1),.5);sun((48,0,-38),2.6);area((-3.2,-2.5,2.2),(0,0,.8),1.2,45,sy=3);area((3.2,1.6,1.6),(.2,0,.8),1.6,90,sy=2.6)
cam((0,-6.2,.25),(0,0,.72),85,2000,1400);shoot(out,spp,pct)
