import sys;sys.path.insert(0,'/tmp/w/s');from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset();backdrop('#E22B84')
can('rl',(0,0,0),(0,5,2),seed=11)
world((1,.88,.94,1),.55);sun((48,0,-38),2.6);area((-3.2,-2.5,2.2),(0,0,.8),1.2,45,sy=3);area((3.2,1.6,1.6),(.2,0,.8),1.6,90,sy=2.6)
cam((0,-6.2,.35),(0,0,.66),105,1100,1700);shoot(out,spp,pct)
