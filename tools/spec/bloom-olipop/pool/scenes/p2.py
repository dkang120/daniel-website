import sys;sys.path.insert(0,'/tmp/w/s')
from lib import *
pct=int(sys.argv[1]);spp=int(sys.argv[2]);out=sys.argv[3];F=sys.argv[4];which='ABM'
s=reset();s.view_settings.exposure=-1.5;cx,cy,R=962.,1199.,656.;W,H=3600,2998
CX,CY,HT=(2250-cx)/R,-(1499-cy)/R,8.5
# photo plane at z=0: x=(px-cx)/R
m,b=mat('ground',**{'Roughness':1,'Specular IOR Level':0});t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/tmp/w/pl/w_st2.png');m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=1);P=bpy.context.object;P.scale=(W/R,H/R,1);P.location=((W/2-cx)/R,-(H/2-cy)/R,0);P.data.materials.append(m)
objs=[]
def noise(m,b,sc,st,d=.02):
    n=m.node_tree.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=2;c=m.node_tree.nodes.new('ShaderNodeTexCoord');m.node_tree.links.new(c.outputs['Object'],n.inputs[0]);bp=m.node_tree.nodes.new('ShaderNodeBump');bp.inputs[0].default_value=st;bp.inputs[1].default_value=d;m.node_tree.links.new(n.outputs[0],bp.inputs['Height']);m.node_tree.links.new(bp.outputs[0],b.inputs['Normal'])
# vinyl cherry: gores pulled in at the welds
vm,vb=mat('vinyl',**{'Base Color':(.47,.002,.010,1),'Roughness':.24,'Coat Weight':.45,'Coat Roughness':.16,'Subsurface Weight':.12,'Subsurface Radius':(.1,.01,.01),'Subsurface Scale':.3});
gm,gb=mat('stem',**{'Base Color':(.13,.17,.02,1),'Roughness':.22,'Coat Weight':.8});noise(gm,gb,14,.3)
wm,_=mat('weld',**{'Base Color':(.36,.003,.01,1),'Roughness':.3})
def cherry(x,y,r,tilt,seed):
    N=6;n=240;k=90;vs=[];fs=[]
    for j in range(k+1):
        p=math.pi*j/k
        for i in range(n):
            a=2*math.pi*i/n;g=abs(math.sin(N*a/2));w=math.sin(p)
            rr=r*(1-.007*(1-g)**10*w);dim=.24*r*math.exp(-(p/.42)**2)
            wr=.0015*r*math.sin(N*a*7+seed)*(1+.5*math.sin(3*a))*math.exp(-((g)/.35)**2)*w
            vs.append(((rr+wr)*w*math.cos(a),(rr+wr)*w*math.sin(a),rr*.93*math.cos(p)-dim))
    for j in range(k):
        for i in range(n): fs.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    me=bpy.data.meshes.new('c');me.from_pydata(vs,[],fs);me.materials.append(vm);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(o)
    o.location=(x,y,r*.32);o.rotation_euler=tilt;bpy.context.view_layer.update();objs.append(o)
    return o.matrix_world@Vector((0,0,r*.93-.22*r)),(o.matrix_world.to_3x3()@Vector((0,0,1))).normalized()
def wheel2(x,y,r,rot,tilt,cols,z=.09,N=9):
    """puffy vinyl citrus slice: welded rim plus N pillowy segments"""
    n=360;K=70;vs=[];fs=[];col=[]
    rim,pith,flesh=[np.array(c) for c in cols]
    for j in range(K+1):
        u=j/K;
        for i in range(n):
            a=2*math.pi*i/n;q=(a*N/(2*math.pi))%1;w=math.sin(math.pi*q)
            e=min(abs(q-.5)*-1+.5,1)*2*math.pi*u/N      # arc distance to the spoke
            if u>.86: h=.62*math.sqrt(max(0,1-((u-.93)/.07)**2));c=rim if u>.905 else pith
            else:
                dd=min(e-.018,.84-u,1);h=.10+.62*(1-math.exp(-max(0,dd)*13)) ;c=flesh if dd>.012 else pith
                if dd<=0:h=.10
                h+=.02*math.sin(a*N*9)*math.exp(-max(dd,0)*22)
            vs.append((u*r*math.cos(a),u*r*math.sin(a),h*r*.34));col.append((*c,1))
    for j in range(K):
        for i in range(n): fs.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    base=len(vs)
    for i in range(n): a=2*math.pi*i/n;vs.append((.985*r*math.cos(a),.985*r*math.sin(a),-r*.12));col.append((*rim,1))
    for i in range(n): fs.append((K*n+i,base+i,base+(i+1)%n,K*n+(i+1)%n))
    me=bpy.data.meshes.new('w');me.from_pydata(vs,[],fs);ca=me.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.array(col).ravel())
    m,b=mat('wv',**{'Roughness':.14,'Coat Weight':.7,'Coat Roughness':.03});at=m.node_tree.nodes.new('ShaderNodeVertexColor');at.layer_name='c';m.node_tree.links.new(at.outputs[0],b.inputs['Base Color']);noise(m,b,8,.2)
    me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('w',me);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(*tilt,rot);objs.append(o)
def rasp(x,y,r,rot):
    m,b=mat('rasp',**{'Base Color':(.62,.004,.12,1),'Roughness':.12,'Coat Weight':.6,'Coat Roughness':.03,'Subsurface Weight':.12,'Subsurface Radius':(.1,.01,.03),'Subsurface Scale':.3})
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);q=random.Random(3);k=0
    for row in range(8):
        u=row/7;ax=-.95+u*2.0;R0=math.sqrt(max(0,1-(ax*.80+.08)**2))*.86;nn=max(1,round(2*math.pi*R0/.44))
        for i in range(nn):
            a=2*math.pi*(i+.5*(row%2))/nn;sz=.262*(.85+.2*min(1,R0+.3))
            bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=r*sz*q.uniform(.97,1.05),location=(r*ax*1.12,r*R0*math.cos(a),r*R0*math.sin(a)));o=bpy.context.object;o.data.materials.append(m);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.parent=e;objs.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=60,ring_count=30,radius=r*.82);o=bpy.context.object;o.scale=(1.2,1,1);o.data.materials.append(m);o.parent=e;objs.append(o)
    for i in range(6):   # leaf crown
        a=2*math.pi*i/6+.3;d=Vector((0,math.cos(a),math.sin(a)));p=Vector((r*1.20,0,0))
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=1);o=bpy.context.object;o.scale=(r*.50,r*.19,r*.075);o.data.materials.append(gm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        dr=(d+Vector((-.12,0,0))).normalized();o.rotation_euler=dr.to_track_quat('X','Z').to_euler();o.location=p+dr*r*.40;o.parent=e;objs.append(o)
    e.location=(x,y,r*.66);e.rotation_euler=(.5,-.12,rot)
gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.13,.17,.02,1) if F=='st' else (.05,.22,.04,1)
if F=='rl':
    rasp(-.30,-.10,.33,.75);wheel2(.36,-.40,.42,.3,(.05,-.04),((.95,.62,.01),(1,.93,.62),(.98,.74,.04)),N=9)
if F=='co':
    O=((.90,.20,.004),(1,.80,.45),(.95,.30,.012))
    wheel2(-.34,.14,.44,.2,(.05,.04),O);wheel2(.32,-.44,.40,.9,(-.05,.05),O);wheel2(-.40,-.66,.27,.5,(.04,-.05),O)
if F=='st':
    c1=cherry(-.20,.10,.30,(math.radians(-24),math.radians(22),.3),1)
    c2=cherry(.20,-.34,.28,(math.radians(20),math.radians(38),1.1),2)
    J=Vector((.80,.32,.50))   # stems meet here
    for (p,n),bend in((c1,.55),(c2,.45)):
        objs.append(tube([p-n*.03,p+n*.18,p+n*.36+Vector((.1,.05,.1)),(p+J)/2+Vector((0,.06,.26)),J+Vector((-.12,-.02,.03)),J],.021,gm,res=24))
    def leafknob():
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=.045,location=J);o=bpy.context.object;o.scale=(1.35,.8,.8);o.rotation_euler=(0,0,.6);o.data.materials.append(gm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));objs.append(o)
    leafknob()
# clear cubes
im,ib=mat('ice',**{'Base Color':(1,.985,.99,1),'Roughness':.10,'IOR':1.31,'Transmission Weight':1,'Coat Weight':.6});noise(im,ib,4.5,.55,.05)
nt=im.node_tree;lp=nt.nodes.new('ShaderNodeLightPath');tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.84,.70,.74,1);ms=nt.nodes.new('ShaderNodeMixShader');nt.links.new(lp.outputs['Is Shadow Ray'],ms.inputs[0]);lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.42;pw=nt.nodes.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.7;nt.links.new(lw.outputs['Facing'],pw.inputs[0]);ma=nt.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=1.0;ma.inputs[2].default_value=.08;nt.links.new(pw.outputs[0],ma.inputs[0]);df=nt.nodes.new('ShaderNodeBsdfDiffuse');df.inputs[0].default_value={'st':(1,.97,.98,1),'rl':(1,.96,.92,1),'co':(1,.93,.84,1)}[F];tl=nt.nodes.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value={'st':(1,.86,.9,1),'rl':(1,.93,.85,1),'co':(1,.84,.66,1)}[F];ad=nt.nodes.new('ShaderNodeMixShader');ad.inputs[0].default_value=.35;nt.links.new(df.outputs[0],ad.inputs[1]);nt.links.new(tl.outputs[0],ad.inputs[2]);mf=nt.nodes.new('ShaderNodeMixShader');cn=nt.nodes.new('ShaderNodeTexNoise');cn.inputs['Scale'].default_value=9;cn.inputs['Detail'].default_value=6;cn.inputs['Distortion'].default_value=1.4;cr2=nt.nodes.new('ShaderNodeMapRange');cr2.inputs[1].default_value=.50;cr2.inputs[2].default_value=.72;cr2.inputs[3].default_value=.10;cr2.inputs[4].default_value=.60;nt.links.new(cn.outputs[0],cr2.inputs[0]);mxx=nt.nodes.new('ShaderNodeMath');mxx.operation='MAXIMUM';nt.links.new(ma.outputs[0],mxx.inputs[0]);nt.links.new(cr2.outputs[0],mxx.inputs[1]);nt.links.new(mxx.outputs[0],mf.inputs[0]);nt.links.new(ib.outputs[0],mf.inputs[1]);nt.links.new(ad.outputs[0],mf.inputs[2]);nt.links.new(mf.outputs[0],ms.inputs[1]);nt.links.new(tr.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],nt.nodes['Material Output'].inputs[0])
ICE={'st':[(-.62,-.34,.10,.36,(.25,.12,.5)),(-.28,-.70,.08,.33,(-.15,.3,1.2)),(-.52,.52,.09,.35,(.2,-.25,.2)),(-.14,.76,.07,.29,(.1,.3,.9)),(.28,.47,.09,.31,(.3,.12,.75)),(-.80,.10,.06,.27,(.1,.2,1.1))],'rl':[(-.66,.33,.09,.31,(.2,-.25,.3)),(-.22,.62,.08,.33,(.1,.3,.95)),(-.36,-.72,.07,.28,(-.15,.3,1.2)),(.74,.12,.06,.24,(.25,.12,.5)),(.28,.32,.09,.31,(.3,.12,.75))],'co':[(-.10,.72,.08,.32,(.1,.3,.9)),(.28,.32,.09,.31,(.3,.12,.75)),(-.80,-.28,.06,.23,(.1,.2,1.1)),(.74,.12,.06,.25,(.25,.12,.5)),(-.52,.68,.06,.24,(.2,-.25,.2))]}[F]
for i,(x,y,z,sz,r) in enumerate([]):
    o=cube(sz,(x,y,z+.03),r,im,i,.016);o.visible_shadow=True;objs.append(o)
# striped straw leaning on the rim, out over the deck
sm,sb=mat('st',**{'Roughness':.18,'Coat Weight':.8});nt=sm.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Object'],sp.inputs[0])
at=nt.nodes.new('ShaderNodeMath');at.operation='ARCTAN2';nt.links.new(sp.outputs[0],at.inputs[0]);nt.links.new(sp.outputs[1],at.inputs[1])
mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=2/(2*math.pi);nt.links.new(at.outputs[0],mu.inputs[0])
mz=nt.nodes.new('ShaderNodeMath');mz.operation='MULTIPLY_ADD';mz.inputs[1].default_value=5.2;nt.links.new(sp.outputs[2],mz.inputs[0]);nt.links.new(mu.outputs[0],mz.inputs[2])
fr=nt.nodes.new('ShaderNodeMath');fr.operation='FRACT';nt.links.new(mz.outputs[0],fr.inputs[0]);gt=nt.nodes.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.5;nt.links.new(fr.outputs[0],gt.inputs[0])
mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.93,.9,.86,1);mx.inputs[7].default_value={'st':(.78,.03,.10,1),'rl':(.80,.02,.22,1),'co':(.88,.17,.01,1)}[F];nt.links.new(gt.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],sb.inputs['Base Color'])
L=2.15;ro=.085;o=lathe('straw',[(ro,-L/2),(ro,L/2),(ro-.014,L/2),(ro-.014,-L/2)],n=96,mats=[sm]);A=Vector((.22,.32,-.42));B=Vector((1.30,1.52,.86));dr=(B-A).normalized();o.location=A+dr*L/2;o.rotation_euler=dr.to_track_quat('Z','Y').to_euler();objs.append(o)
P2=bpy.data.materials.get('st')
# light: upper-left sun, bright soft sky
l=sun((0,0,0),2.6,8);d=Vector((.62,-.52,-1.0));l.rotation_euler=d.to_track_quat('-Z','Y').to_euler();world((.80,.90,1,1),.55)
area((-3,3.2,5),(0,0,0),1.3,45)
w=2400;rad=1.75
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);s.camera=co;co.location=(CX,CY,HT);c.sensor_fit='HORIZONTAL';c.sensor_width=36
c.lens=36*HT/(2*rad);c.shift_x=(.15-CX)/(2*rad);c.shift_y=(.15-CY)/(2*rad)
s.render.resolution_x=s.render.resolution_y=w;s.render.image_settings.color_depth='16'
if 'A' in which: shoot(out+'_A.png',spp,pct)
if 'B' in which:
    for o in objs:o.hide_render=True
    shoot(out+'_B.png',16,pct)
    for o in objs:o.hide_render=False
P.hide_render=True;s.render.film_transparent=True
shoot(out+'_C.png',max(24,spp//3),pct)
e=emit('w',(1,1,1,1))
for o in objs:
    o.data.materials.clear();o.data.materials.append(e)
shoot(out+'_M.png',24,pct)
P.hide_render=False;P.is_holdout=True
shoot(out+'_T.png',24,pct)
