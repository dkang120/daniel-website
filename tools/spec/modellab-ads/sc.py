import bpy,sys,math
from mathutils import Vector
kind,wall,scale,spp,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(n,h,rough=.6,img=None,bump=0,coat=0):
    m=D.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat
    if img:
        t=N.new('ShaderNodeTexImage');t.image=D.images.load(img);m.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
    else:b.inputs['Base Color'].default_value=lin(h)
    if bump:
        z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=9;z.inputs['Detail'].default_value=8;u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02
        m.node_tree.links.new(z.outputs['Fac'],u.inputs['Height']);m.node_tree.links.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
def box(n,x,y,z,sx,sy,sz,m,bev=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;return o
def mesh(n,v,f,m,uv=None,smooth=True):
    me=D.meshes.new(n);me.from_pydata(v,[],f);o=D.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m)
    if uv:
        l=me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices:l.data[li].uv=uv[me.loops[li].vertex_index]
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
RED='e8351c'
W=mat('wall',wall,.85,bump=.12);P=mat('pl','efe7d8',.75,bump=.06);R=mat('red',RED,.28,coat=.5)
box('wall',0,1.9,1,14,.1,12,W);box('plinth',0,0,-1.5,1.78,1.1,3,P)
if kind=='dip':
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=.044;c.bevel_resolution=12
    pts=[(-.8,.7),(-.6,.53),(-.47,.63),(-.27,.31),(-.13,.42),(.13,.0),(.27,.17),(.41,.09),(.7,.38)]
    q=[]
    for i,p in enumerate(pts):
        p=Vector((p[0],0,p[1]+.044))
        if 0<i<len(pts)-1:
            A=Vector((pts[i-1][0],0,pts[i-1][1]+.044));B=Vector((pts[i+1][0],0,pts[i+1][1]+.044));r=.028
            u=p+(A-p).normalized()*r;w=p+(B-p).normalized()*r
            q+=[(1-t)**2*u+2*t*(1-t)*p+t*t*w for t in(0,.17,.33,.5,.67,.83,1)]
        else:q.append(p)
    s=c.splines.new('POLY');s.points.add(len(q)-1)
    for P_,p in zip(s.points,q):P_.co=(*p,1)
    o=D.objects.new('curve',c);S.collection.objects.link(o);c.materials.append(R)
    for p in(q[0],q[-1]):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.09,location=p);bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(R)
    s=box('sign',0,-.585,-.455,1.32,.04,.74,mat('edge','fbf8f1',.6),.004)
    mesh('face',[(-.655,-.6065,-.82),(.655,-.6065,-.82),(.655,-.6065,-.09),(-.655,-.6065,-.09)],[(0,1,2,3)],mat('st','',.6,'/tmp/w/r/sign.png'),[(0,0),(1,0),(1,1),(0,1)],False)
else:
    # bag
    w,d,h=.8,.34,.68;n=14
    B=mat('bag',RED,.5)
    v=[];f=[]
    def pt(u,t):
        # u 0..4 round, t 0..1 up; gusset pinch
        s=int(u)%4;q=u-int(u)
        c=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)];a,b=c[s],c[(s+1)%4]
        x=a[0]+(b[0]-a[0])*q;y=a[1]+(b[1]-a[1])*q
        if s%2:x-=(1 if s==1 else -1)*.12*t*(1-abs(2*q-1))
        y*=1-.25*t;x*=1+.02*math.sin(t*7);return(x,y+.08,.004+t*h)
    U=40
    for i in range(n+1):
        for j in range(U):v.append(pt(j*4/U,i/n))
    for i in range(n):
        for j in range(U):f.append((i*U+j,i*U+(j+1)%U,(i+1)*U+(j+1)%U,(i+1)*U+j))
    f.append(tuple(range(U)));b=mesh('bag',v,f,B,smooth=False);m=b.modifiers.new('s','SOLIDIFY');m.thickness=.008
    for y in(-.055,.215):
        c=D.curves.new('h','CURVE');c.dimensions='3D';c.bevel_depth=.013;s=c.splines.new('BEZIER');s.bezier_points.add(2)
        for b_,(x,z) in zip(s.bezier_points,((-.19,h-.03),(0,h+.25),(.19,h-.03))):b_.co=(x,y+(.03 if x==0 else 0),z);b_.handle_left_type=b_.handle_right_type='AUTO'
        o=D.objects.new('h',c);S.collection.objects.link(o);c.materials.append(mat('cord','efe7d8',.8))
    t=D.curves.new('sale','FONT');t.body='SALE';t.font=D.fonts.load('/tmp/w/is700.ttf');t.size=.29;t.align_x='CENTER';t.extrude=.002;t.space_character=.94
    o=D.objects.new('sale',t);S.collection.objects.link(o);o.location=(0,-.0785,.24);o.rotation_euler=(math.radians(86.5),0,0);t.materials.append(mat('ink','f8f0e2',.6))
    E=D.objects.new('e',None);S.collection.objects.link(E)
    for o in list(S.objects):
        if o.name.split('.')[0] in('bag','h','sale'):o.parent=E
    E.rotation_euler=(0,0,math.radians(24));E.location=(.02,.02,0)
    # receipt: path over edge
    L=1.2;path=[];m=90;ed=.555;top=.33;rad=.05
    for i in range(m+1):
        s_=L*i/m
        if s_<top:y,z=-(ed-rad)-0+(top-s_)*1.0,.012+.02*math.sin(s_*14)*(1-s_/top)
        elif s_<top+rad*math.pi/2:
            a=(s_-top)/rad;y=-(ed-rad)-(rad+.012)*math.sin(a);z=.012-rad+rad*math.cos(a)
        else:
            q=s_-top-rad*math.pi/2;y=-(ed+.014)-.05*(q/1.05)**2-.018*math.sin(q*5);z=.012-rad-q
            e=max(0,q-.66);y-=e*e*7
        path.append((y,z))
    v=[];uv=[];f=[];C=16;rw=1.3
    for i,(y,z) in enumerate(path):
        for j in range(C+1):
            t=j/C;v.append(((t-.5)*rw,y-.012*math.cos((t-.5)*math.pi)*(i/m),z));uv.append((t,1-i/m))
    for i in range(m):
        for j in range(C):a=i*(C+1)+j;f.append((a,a+C+1,a+C+2,a+1))
    mesh('rec',v,f,mat('rt','',.7,'/tmp/w/r/receipt.png'),uv)
def light(x,y,z,tx,ty,tz,e,sz,col):
    l=D.lights.new('a','AREA');l.energy=e;l.size=sz;l.color=col;o=D.objects.new('a',l);o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
light(-3.6,-4.2,4.2,0,0,.1,430,.7,(1,.95,.88));light(4,-5,1.5,0,0,0,70,4,(1,.93,.88));light(0,.2,4.5,0,1.8,1.6,45,2,(1,.9,.82));light(0,1.0,-.1,0,1.85,.5,9,.5,(1,.8,.7))
wd=D.worlds.new('w');S.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(1,.95,.9,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.16
cam=D.cameras.new('c');cam.sensor_fit='HORIZONTAL';o=D.objects.new('c',cam);S.collection.objects.link(o);S.camera=o
o.location=(0,-11,1.15);o.rotation_euler=(math.radians(90),0,0);cam.lens=36*10.45/2.42;cam.shift_y=(.30-1.15)/2.42
S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_denoising=True;S.view_settings.view_transform='Standard'
S.render.resolution_x=1080;S.render.resolution_y=1350;S.render.resolution_percentage=scale;S.render.filepath=out;S.render.threads_mode='AUTO'
bpy.ops.render.render(write_still=True)
