import sys;sys.path.insert(0,'/tmp/w/s')
from lib import *
pct,spp,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset();s.view_settings.exposure=-1.5
src=open('/tmp/w/s/p2.py').read();F='st';objs=[]
exec(src[src.index("def noise("):src.index("def cherry(")])
vm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.16
exec("def cherry("+src.split("def cherry(")[1].split("def wheel2(")[0])
def giant(x,y,r,tilt,sd,sink=.30): 
    p,n=cherry(0,0,r,tilt,sd);o=objs[-1];dz=r*(1-sink)*.93-o.location.z;o.location=(x,y,o.location.z+dz);v=Vector((x,y,dz));return p+v,n
c1=giant(-1.55,6.3,1.22,(math.radians(-14),math.radians(20),.4),1)
c2=giant(.75,7.9,1.18,(math.radians(10),math.radians(-18),1.2),2)
fr=objs[0];vm2=vm.copy();fr.data.materials[0]=vm2;nt=vm2.node_tree;ge=nt.nodes.new('ShaderNodeNewGeometry');mp=nt.nodes.new('ShaderNodeMapping');mp.vector_type='POINT'
LW=1.55;AR=3.3;cxy=(-1.38,1.12);sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(ge.outputs['Position'],sx.inputs[0]);cb=nt.nodes.new('ShaderNodeCombineXYZ')
def lk(out,c0,span,inp):
    m=nt.nodes.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=1/span;m.inputs[2].default_value=.5-c0/span;nt.links.new(sx.outputs[out],m.inputs[0]);nt.links.new(m.outputs[0],cb.inputs[inp])
lk(0,cxy[0],LW,0);lk(2,cxy[1],LW/AR,1)
ti=nt.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load('/tmp/w/lgw.png');ti.extension='CLIP';nt.links.new(cb.outputs[0],ti.inputs[0]);mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.47,.002,.010,1);mx.inputs[7].default_value=(.90,.84,.76,1);nt.links.new(ti.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color'])
J=Vector((-.10,7.1,4.35))
for (p,n) in (c1,c2): objs.append(tube([p-n*.12,p+n*.5,p+n*1.0+Vector((0,0,.2)),(p+J)/2+Vector((0,0,.25)),J+(p-J)*.16,J],.085,gm,res=24))
bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=.13,location=J);o=bpy.context.object;o.scale=(1.3,1,.75);o.data.materials.append(gm);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));objs.append(o)
# ice and straw reuse the overhead's materials
a=src.index("im,ib=mat('ice'");b=src.index("ICE={");exec(src[a:b])
a=src.index("sm,sb=mat('st'");b=src.index("L=2.15");exec(src[a:b].replace("default_value=5.2","default_value=1.25"))
L=9.5;ro=.34;o=lathe('straw',[(ro,-L/2),(ro,L/2),(ro-.05,L/2),(ro-.05,-L/2)],n=96,mats=[sm]);A=Vector((2.1,9.0,-.8));dr=Vector((.42,.12,1)).normalized();o.location=A+dr*L/2;o.rotation_euler=dr.to_track_quat('Z','Y').to_euler();objs.append(o)
# mooring lines
rp,_=mat('rope',**{'Base Color':(.72,.68,.60,1),'Roughness':.8})
def rope(p,q,sag): objs.append(tube([Vector(p),Vector(p)*.67+Vector(q)*.33+Vector((0,0,-sag)),Vector(p)*.33+Vector(q)*.67+Vector((0,0,-sag)),Vector(q)],.022,rp,res=20))
rope((-2.62,6.2,.95),(-7.2,9.4,.16),.26)
for p in((-2.62,6.2,.95),):
    bpy.ops.mesh.primitive_torus_add(location=p,rotation=(0,math.radians(90),0),major_radius=.075,minor_radius=.02);o=bpy.context.object;o.data.materials.append(rp);objs.append(o)
# mirror water
wm,wb=mat('water2',**{'Base Color':(1,1,1,1),'Metallic':1,'Roughness':.015});nn=wm.node_tree.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=2.2;nn.inputs['Detail'].default_value=1;mp=wm.node_tree.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.45,1);cc=wm.node_tree.nodes.new('ShaderNodeTexCoord');wm.node_tree.links.new(cc.outputs['Object'],mp.inputs[0]);wm.node_tree.links.new(mp.outputs[0],nn.inputs[0]);bp=wm.node_tree.nodes.new('ShaderNodeBump');bp.inputs[0].default_value=.30;bp.inputs[1].default_value=.10;wm.node_tree.links.new(nn.outputs[0],bp.inputs['Height']);wm.node_tree.links.new(bp.outputs[0],wb.inputs['Normal'])
pk,_=mat('pk',**{'Base Color':(.70,.03,.11,1),'Roughness':.5,'Specular IOR Level':0})
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,20,0));P=bpy.context.object;P.data.materials.append(pk)
# light: low warm sun from the left behind camera, sky dome
l=sun((0,0,0),3.3,4,(1,.80,.55));l.rotation_euler=Vector((.62,.62,-.62)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sx.inputs[0]);nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=7;nz.inputs['Detail'].default_value=4;nt.links.new(tc.outputs['Generated'],nz.inputs[0]);ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.35;nt.links.new(nz.outputs[0],ad.inputs[0]);sb=nt.nodes.new('ShaderNodeMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=.175;nt.links.new(sx.outputs[2],ad.inputs[2]);nt.links.new(ad.outputs[0],sb.inputs[0])
cr=nt.nodes.new('ShaderNodeValToRGB');E=cr.color_ramp.elements;E[0].position=0;E[0].color=(.16,.15,.09,1);E[1].position=1;E[1].color=(.26,.44,.78,1);q=E.new(.13);q.color=(.12,.15,.06,1);q=E.new(.24);q.color=(.20,.22,.14,1);q=E.new(.32);q.color=(.80,.84,.92,1);q=E.new(.55);q.color=(.48,.64,.92,1);nt.links.new(sb.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.8
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);s.camera=co;c.sensor_width=36;c.sensor_fit='HORIZONTAL';c.lens=24;co.location=(0,0,1.75);co.rotation_euler=(math.radians(92.5),0,0)
s.render.resolution_x,s.render.resolution_y=3000,2001;s.render.image_settings.color_depth='16';s.render.film_transparent=True
e=emit('w1',(1,1,1,1))
P.visible_camera=False                      # objects lit by pink bounce, no plane
shoot(out+'_C.png',spp,pct)
# alpha above water
P.visible_camera=True;P.is_holdout=True;shoot(out+'_T.png',24,pct);P.is_holdout=False
P.data.materials.clear();P.data.materials.append(wm)
for o in objs:o.visible_camera=False
shoot(out+'_R.png',max(24,spp//2),pct)
bg.inputs[1].default_value=0
for o in objs:o.data.materials.clear();o.data.materials.append(e)
shoot(out+'_K.png',32,pct)
