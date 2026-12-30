import sys;sys.path.insert(0,'/tmp/w/s')
from lib import *
sc,pct,spp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
s=reset();s.view_settings.exposure=-1.5
plate,W,H,PU={'can':('mac.png',2400,1800,700.),'post':('macp.png',1800,2400,860.),'hat':('hat.png',3000,2000,305.),'wide':('macw.png',3360,1000,560.),'trio':('mact.png',3200,1800,800.)}[sc]
m,b=mat('ground',**{'Roughness':1,'Specular IOR Level':0});t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/tmp/w/pl/'+plate);m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=1);P=bpy.context.object;P.scale=(W/PU,H/PU,1);P.data.materials.append(m)
px=lambda x,y:((x-W/2)/PU,(H/2-y)/PU);R=math.radians;before=set(bpy.data.objects)
src=open('/tmp/w/s/p2.py').read();F='st';objs=[];exec(src[src.index("def noise("):src.index("def cherry(")]);exec(src[src.index("def cherry("):src.index("def wheel2(")])
def lay(k,x,y,z,a,seed=1,roll=0,tip=0,n=1500):
    o=can(k,(0,0,0),n=n,seed=seed,rmax=.016);h=1.23/2;o.rotation_euler=(Euler((0,0,R(a)))).to_matrix().to_4x4().to_euler();M=Euler((0,0,R(a))).to_matrix()@Euler((R(-90+tip),0,0)).to_matrix()@Euler((0,0,R(roll))).to_matrix();o.rotation_euler=M.to_euler();d=M@Vector((0,0,h));o.location=Vector((x,y,z))-d;return o
CH={'can':[(1760,1130,.165,(R(-28),R(24),.2)),(1935,820,.155,(R(30),R(34),1.3))],'post':[(345,1440,.165,(R(-24),R(-20),.2)),(270,1835,.158,(R(-30),R(22),1.3))],'wide':[(3010,640,.165,(R(-24),R(-26),.2)),(3185,415,.155,(R(-34),R(16),1.3))],'trio':[]}
JJ={'can':(2215,1190),'post':(640,2110),'wide':(3300,830),'trio':(0,0)}
LAY={'can':[('st',1080,930,27,6,1500)],'post':[('st',1060,1440,-17,6,0)],'wide':[('st',2440,520,-62,6,0)],'trio':[('st',1010,1190,-24,6,0),('rl',1690,1080,11,-2,0),('co',2440,1210,38,4,0)]}
if sc in CH:
    for (k_,X,Y,an,ro,nn) in LAY[sc]:
        x,y=px(X,Y);lay(k_,x,y,-.02,an,roll=ro,tip=5,n=nn)
    cm,cb=mat('rc',**{'Base Color':(.27,.001,.008,1),'Roughness':.11,'Coat Weight':.8,'Coat Roughness':.03,'Subsurface Weight':.12,'Subsurface Radius':(.1,.01,.01),'Subsurface Scale':.35});noise(cm,cb,5,.03)
    sm,sbb=mat('stm',**{'Base Color':(.17,.15,.03,1),'Roughness':.5,'Coat Weight':.2});noise(sm,sbb,30,.4)
    ends=[]
    for (X,Y,r,tl) in CH[sc]:
        qx,qy=px(X,Y);pr=[(max(0,r*math.sin(t))*(1+.04*math.sin(t)),-r*.93*math.cos(t)-(r*.20*max(0,math.cos(math.pi-t))**9 if t>1.7 else 0)) for t in np.linspace(0,math.pi,80)]
        c=lathe('ch',pr,mats=[cm]);c.scale=(1.05,.95,1);c.location=(qx,qy,r*.42);c.rotation_euler=tl;bpy.context.view_layer.update();ends.append((c.matrix_world@Vector((0,0,r*.70)),(c.matrix_world.to_3x3()@Vector((0,0,1))).normalized()))
    J=Vector((*px(*JJ[sc]),.30))
    for i_,(p,n_) in enumerate(ends):
        d_=(J-p);pp=Vector((-d_.y,d_.x,0)).normalized()*(.13 if i_==0 else -.05);tube([p,p+n_*.10,p+d_*.30+pp+Vector((0,0,.10)),p+d_*.65+pp*.9+Vector((0,0,.10)),J-d_*.06,J],.0105,sm,res=28)
    if ends:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.019,location=J);o=bpy.context.object;o.scale=(1.5,.9,.9);o.data.materials.append(sm)
if sc=='hat':
    x,y=px(1370,1690);lay('st',x,y,.0,-38,roll=-4,tip=4,n=700)
new=[o for o in bpy.data.objects if o not in before and o!=P]
l=sun((0,0,0),3.6 if sc in('post','wide','trio') else 2.7,2.0 if sc!='hat' else 5);l.rotation_euler=Vector((.62,-.52,-1.0) if sc not in('post','wide','trio') else (.85,-.72,-.95)).to_track_quat('-Z','Y').to_euler();world((.86,.90,1,1),.30 if sc in('post','wide','trio') else .55)
if sc!='hat': area((-2.2,2.4,4),(0,0,0),.9,26 if sc in('post','wide','trio') else 60)
else: area((x-2.2,y+2.4,4),(x,y,0),.9,75)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);s.camera=co;HT=9. if sc!='hat' else 40.;co.location=(0,0,HT);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*HT/(W/PU);c.clip_end=500
s.render.resolution_x,s.render.resolution_y=W,H;s.render.image_settings.color_depth='16'
shoot(out+'_A.png',spp,pct)
for o in new:o.hide_render=True
shoot(out+'_B.png',16,pct)
for o in new:o.hide_render=False
P.hide_render=True;s.render.film_transparent=True;shoot(out+'_C.png',max(24,spp//2),pct)
e=emit('w',(1,1,1,1))
for o in new:
    if hasattr(o.data,'materials'):o.data.materials.clear();o.data.materials.append(e)
shoot(out+'_M.png',24,pct);P.hide_render=False;P.is_holdout=True;shoot(out+'_T.png',24,pct)
