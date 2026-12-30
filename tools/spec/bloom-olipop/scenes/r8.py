import sys;sys.path.insert(0,'/tmp/w/s');from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset();backdrop('#E22B84')
can('rl',(-.44,.3,1.02),(0,14,-8),seed=12);can('rl',(.40,.05,.62),(0,-13,10),seed=13);can('rl',(-.08,-.42,-.22),(0,5,2),seed=14)
world((1,.88,.94,1),.55);sun((48,0,-38),2.6);area((-3.2,-2.5,2.2),(0,0,.8),1.2,45,sy=3);area((3.2,1.6,1.6),(.2,0,.8),1.6,90,sy=2.6)
cam((0,-6.4,.6),(0,0,1.0),84,1500,2100);shoot(out,spp,pct)
