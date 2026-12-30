import sys;sys.path.insert(0,'/tmp/w/s');from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
gap=len(sys.argv)>4;s=reset()
wm,_=mat('wall',**{'Base Color':(.80,.83,.85,1),'Roughness':.32,'Coat Weight':.3})
gm,_=mat('trim',**{'Base Color':(.62,.66,.69,1),'Roughness':.4})
sg,_=mat('shelf',**{'Base Color':(.86,.95,.93,1),'Roughness':.03,'Transmission Weight':.92,'IOR':1.25})
def box(l,d,m,bv=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=4;o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));return o
box((0,2.6,1),(8,.1,8),wm);box((-2.35,.9,1),(.1,3.6,8),wm);box((2.35,.9,1),(.1,3.6,8),wm)
for z in(-.03,2.35,-2.4): box((0,.9,z),(4.55,3.3,.05),sg,.015);box((0,-.76,z),(4.58,.07,.13),gm,.02)
for z in(-.13,2.25,-2.5):
    for x in(-2.27,2.27): box((x,.9,z),(.1,3.2,.09),gm,.02)
for z in range(-3,7): box((0,2.54,z*.62),(4.6,.02,.02),gm,.008)
q=random.Random(5)
X=[-1.62,-.81,0,.81,1.62]
for i,k in enumerate(['wl','st','rl','co','st']):
    r3=(q.uniform(-.02,.02),q.uniform(-.05,.05),q.uniform(-9,9))
    if not(gap and i==1): can(k,(X[i]+r3[0],-.28+r3[1],0),(0,0,r3[2]),n=1500,seed=40+i)
for i,k in enumerate(['co','rl','wl','rl','wl']):
    r3=(q.uniform(-.03,.03),q.uniform(-30,30))
    if not(gap and i==1): can(k,(X[i]+r3[0],.62,0),(0,0,r3[1]),n=0)
for i,k in enumerate(['rl','co','st','wl','rl']): can(k,(X[i],-.2,-2.38),(0,0,q.uniform(-20,20)),n=0)
# sticky note, curled at the bottom, on the middle can
n=24;w=.60;vs=[];fs=[];uv=[]
for j in range(n+1):
    for i in range(n+1):
        u=i/n;v=j/n;x=(u-.5)*w;z=(v-.5)*w;vs.append((x,-.012-.10*(1-v)**2.2-.5*0,z));uv.append((u,v))
for j in range(n):
    for i in range(n): a=j*(n+1)+i;fs.append((a,a+1,a+n+2,a+n+1))
me=bpy.data.meshes.new('n');me.from_pydata(vs,[],fs);u=me.uv_layers.new()
for l in me.loops:u.data[l.index].uv=uv[l.vertex_index]
nm,b=mat('note',**{'Roughness':.8});t=nm.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/tmp/w/tex/note.png');nm.node_tree.links.new(t.outputs[0],b.inputs['Base Color']);me.materials.append(nm);me.polygons.foreach_set('use_smooth',[True]*len(fs))
o=bpy.data.objects.new('n',me);bpy.context.collection.objects.link(o);o.location=(0,-.28-.375,.80);o.rotation_euler=(0,math.radians(-4),0)
world((.86,.93,1,1),.28)
area((0,.5,3.6),(0,.3,0),2.6,34,(.9,.96,1),sy=1.6)          # fridge bulb
area((.35,-6.6,2.4),(0,0,.7),.16,520,(1,.97,.93))             # phone flash
cam((.12,-6.1,1.25),(0,0,.72),50,1080,1920);shoot(out,spp,pct)
