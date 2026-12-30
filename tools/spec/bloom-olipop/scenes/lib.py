import bpy,math,random,numpy as np
from mathutils import Vector,Matrix,Euler
MM=0.01  # 1 unit = 100mm
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=18;c.transmission_bounces=16;c.glossy_bounces=6;c.transparent_max_bounces=16; c.caustics_refractive=False;c.caustics_reflective=False; c.sample_clamp_indirect=6
    s.view_settings.view_transform='Standard'; s.render.threads_mode='AUTO'
    return s
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v]+[1]
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items(): b.inputs[a].default_value=v
    return m,b
def lathe(name,prof,n=160,mats=None,uvf=None,midx=None):
    vs=[];fs=[];
    for r,z in prof:
        for i in range(n): t=2*math.pi*i/n; vs.append((r*math.sin(t),-r*math.cos(t),z))
    for j in range(len(prof)-1):
        for i in range(n): k=(i+1)%n; fs.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    uv=me.uv_layers.new()
    for f in me.polygons:
        f.use_smooth=True;j=f.index//n;i=f.index%n
        for li,(jj,ii) in zip(f.loop_indices,((j,i),(j,i+1),(j+1,i+1),(j+1,i))):
            u=(ii/n+.5); u=u-1 if (i/n+.5)>=1 else u
            uv.data[li].uv=(u,uvf(jj) if uvf else 0)
        if midx: f.material_index=midx(j)
    for m in mats or[]: me.materials.append(m)
    return o
PR=np.load('/tmp/w/tex/prof.npy');S=66/718*MM
_c={}
def canmesh(k):
    L,R=PR;rows=[y for y in list(range(6,60,3))+list(range(60,230,8))+list(range(230,1270,60))+list(range(1270,1396,5))]
    hw=(R-L)/2;hw=np.where(np.isnan(hw),0,hw)
    prof=[(hw[y]*S,(1396-y)*S,y) for y in rows][::-1]
    # base dome and lid
    full=[(0,.09,None),(prof[0][0]*.8,.05,None),(prof[0][0]*.93,0,None)]+prof
    rt,zt=prof[-1][0],prof[-1][1]
    full+=[(rt-.012,zt+.012,None),(rt-.03,zt+.006,None),(rt-.04,zt-.05,None),(rt-.06,zt-.062,None),(rt-.08,zt-.045,None),(0.0,zt-.045,None)]
    silver,_=mat('silver',**{'Base Color':(.78,.78,.8,1),'Metallic':1,'Roughness':.24})
    lab,b=mat('lab'+k,**{'Metallic':.28,'Roughness':.3,'Coat Weight':.45,'Coat Roughness':.09})
    t=lab.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/tmp/w/tex/{k}.png');g=lab.node_tree.nodes.new('ShaderNodeGamma');g.inputs[1].default_value=1.18;lab.node_tree.links.new(t.outputs[0],g.inputs[0]);lab.node_tree.links.new(g.outputs[0],b.inputs['Base Color'])
    y=[f[2] for f in full]
    o=lathe('can',[(f[0],f[1]) for f in full],mats=[lab,silver],uvf=lambda j:1-(y[j] or 0)/1402,midx=lambda j:0 if y[j] and y[j+1] and 48<=y[j+1] and y[j]<=1318 else 1)
    return o,[(f[0],f[1]) for f in full if f[2] and 60<f[2]<1310]
def water():
    m,b=mat('water',**{'Base Color':(1,1,1,1),'Roughness':0.0,'IOR':1.33,'Transmission Weight':1})
    nt=m.node_tree;t=nt.nodes.new('ShaderNodeBsdfTransparent');gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;fr=nt.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;a=nt.nodes.new('ShaderNodeMixShader');nt.links.new(fr.outputs[0],a.inputs[0]);nt.links.new(t.outputs[0],a.inputs[1]);nt.links.new(gl.outputs[0],a.inputs[2])
    x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.22;nt.links.new(a.outputs[0],x.inputs[1]);nt.links.new(b.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],nt.nodes['Material Output'].inputs[0]);return m
def card(loc,w,h,col,e,flat=False):
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc,rotation=(0 if flat else math.pi/2,0,0));o=bpy.context.object;o.scale=(w,h,1);o.data.materials.append(emit('card',col,e));o.visible_camera=False;o.visible_shadow=False;o.visible_diffuse=False;return o
def drops(o,prof,n,seed,rmax=.021):
    """condensation: flattened domes, power-law size, denser sizes small"""
    q=random.Random(seed);bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=1);d=bpy.context.object;d.data.polygons.foreach_set('use_smooth',[True]*len(d.data.polygons));d.data.materials.append(water())
    base=d.data;V=np.array([v.co for v in base.vertices]);F=[tuple(p.vertices) for p in base.polygons]
    vs=[];fs=[];zs=np.array([p[1] for p in prof]);rs=np.array([p[0] for p in prof]);i=np.argsort(zs);zs=zs[i];rs=rs[i];put=[]
    c=0
    while c<n:
        z=q.uniform(zs[0],zs[-1]);t=q.uniform(-1.9,1.9);s=.0022+rmax*q.random()**7
        if any(abs(z-a)<(s+e)*.95 and abs(t-b)*.33<(s+e)*.95 for a,b,e in put[-1500:] if e>.005 or s>.005): 
            c+=1; continue
        put.append((z,t,s));r=np.interp(z,zs,rs);dr=(np.interp(z+.01,zs,rs)-np.interp(z-.01,zs,rs))/.02
        nrm=Vector((math.sin(t),-math.cos(t),-dr)).normalized();p=Vector((r*math.sin(t),-r*math.cos(t),z))
        rot=nrm.to_track_quat('Z','Y').to_matrix();A=np.array(rot);sx=s*q.uniform(.85,1.15);sy=s*q.uniform(.85,1.35)
        W=(V*[sx,sy,s*.42])@A.T+np.array(p);k=len(vs);vs+=W.tolist();fs+=[tuple(x+k for x in f) for f in F];c+=1
    bpy.data.objects.remove(d);me=bpy.data.meshes.new('drops');me.from_pydata(vs,[],fs);me.materials.append(bpy.data.materials['water']);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    x=bpy.data.objects.new('drops',me);x.visible_shadow=False;bpy.context.collection.objects.link(x);x.parent=o;return x
def can(k,loc,rot=(0,0,0),n=2200,seed=1,rmax=.021):
    o,p=canmesh(k);o.location=loc;o.rotation_euler=[math.radians(a) for a in rot]
    if n: drops(o,p,n,seed,rmax)
    return o
def cube(s,loc,rot,m,seed=0,dis=.03):
    bpy.ops.mesh.primitive_cube_add(size=s);o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=s*.16;b.segments=4
    u=o.modifiers.new('s','SUBSURF');u.levels=u.render_levels=2
    t=bpy.data.textures.new('n','CLOUDS');t.noise_scale=.28;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=dis;d.texture_coords='GLOBAL'
    o.location=loc;o.rotation_euler=rot;bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
    n=bpy.data.objects.new('ice',me);bpy.context.collection.objects.link(n);n.location=loc;n.rotation_euler=rot;n.visible_shadow=False;me.materials.clear();me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return n
def emit(name,col,strength=1):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=col;e.inputs[1].default_value=strength;o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],o.inputs[0]);return m
def backdrop(col,y=4,s=40):
    bpy.ops.mesh.primitive_plane_add(size=s,location=(0,y,1),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(emit('bg',lin(col)));o.visible_shadow=False;return o
def area(loc,to,size,e,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=col;l.size=size
    if sy: l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_transmission=False;return o
def sun(rot,e,ang=1.2,col=(1,.97,.92)):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=math.radians(ang);l.color=col;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=[math.radians(a) for a in rot];return o
def world(col,s):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=col;b.inputs[1].default_value=s
def cam(loc,to,lens,w,h):
    c=bpy.data.cameras.new('c');c.lens=lens;c.sensor_width=36;c.sensor_fit='VERTICAL' if h>w else 'HORIZONTAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s=bpy.context.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h;return o
def shoot(p,spp,pct=100):
    s=bpy.context.scene;s.cycles.samples=spp;s.render.resolution_percentage=pct;s.render.filepath=p;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
def glass(loc,liquid=(1.0,.12,.16),dens=2.6,seed=3,H=1.62,rt=.43,rb=.33,rot=(0,0,0),fill=.93,cherry=True,nice=13):
    q=random.Random(seed);wall=.022
    g,_=mat('glass',**{'Base Color':(1,1,1,1),'Roughness':0.0,'IOR':1.47,'Transmission Weight':1})
    R=lambda z:rb+(rt-rb)*(z/H)**.8
    zs=[H*i/40 for i in range(41)]
    pr=[(0,0),(rb*.9,0),(rb,.02)]+[(R(z),z) for z in zs[1:]]+[(R(H)-wall*.5,H+.012),(R(H)-wall,H)]+[(R(z)-wall,z) for z in zs[-2:2:-1]]+[(R(.12)-wall-.03,.10),(0,.09)]
    G=lathe('glass',pr,mats=[g]);G.visible_shadow=False;objs=[G]
    top=H*fill;eps=.004
    lm,b=mat('liq',**{'Base Color':(1,1,1,1),'Roughness':0.0,'IOR':1.33,'Transmission Weight':1})
    nt=lm.node_tree;va=nt.nodes.new('ShaderNodeVolumeAbsorption');va.inputs[0].default_value=(*liquid,1);va.inputs[1].default_value=dens
    # paler toward the top, like syrup settling
    tc=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.1;mr.inputs[2].default_value=top;mr.inputs[3].default_value=dens*2.1;mr.inputs[4].default_value=dens*.22
    nt.links.new(tc.outputs['Object'],sep.inputs[0]);nt.links.new(sep.outputs[2],mr.inputs[0]);nt.links.new(mr.outputs[0],va.inputs[1]);nt.links.new(va.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
    lz=[z for z in zs if .1<z<top]
    LQ=lathe('liquid',[(0,.095),(R(.12)-wall-.03+eps,.105)]+[(R(z)-wall+eps,z) for z in lz[1:]]+[(R(top)-wall+eps,top),(0,top)],mats=[lm]);objs.append(LQ)
    im,ib=mat('ice',**{'Base Color':(1,.9,.92,1),'Roughness':.04,'IOR':1.31,'Transmission Weight':1})
    n=im.node_tree.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;bp=im.node_tree.nodes.new('ShaderNodeBump');bp.inputs[0].default_value=.35;bp.inputs[1].default_value=.05;im.node_tree.links.new(n.outputs[0],bp.inputs['Height']);im.node_tree.links.new(bp.outputs[0],ib.inputs['Normal'])
    pts=[];tries=0
    while len(pts)<nice and tries<20000:
        tries+=1;z=q.uniform(top*.42,top+.02);a=q.uniform(0,6.28);rr=(R(z)-wall-.17)*math.sqrt(q.random());p=Vector((rr*math.cos(a),rr*math.sin(a),z))
        if all((p-o).length>.235 for o in pts): pts.append(p)
    ices=[cube(q.uniform(.22,.27),p,[q.uniform(0,3) for _ in range(3)],im,i) for i,p in enumerate(pts)]
    bpy.context.view_layer.update()
    for x in ices:
        m=LQ.modifiers.new('b','BOOLEAN');m.operation='DIFFERENCE';m.object=x;m.solver='EXACT'
        x.scale=(1.004,)*3
    objs+=ices
    # bubbles and froth
    bm,_=mat('bub',**{'Base Color':(1,.93,.94,1),'Roughness':.05,'IOR':1.12,'Transmission Weight':.35})
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1);B=bpy.context.object;V=np.array([v.co for v in B.data.vertices]);F=[tuple(p.vertices) for p in B.data.polygons];bpy.data.objects.remove(B);vs=[];fs=[]
    def put(x,y,z,s):
        k=len(vs);vs.extend((V*s+[x,y,z]).tolist());fs.extend([tuple(a+k for a in f) for f in F])
    for _ in range(0):
        a=q.uniform(0,6.28);r=(R(top)-wall-.012)*(1-q.random()**2*.9);put(r*math.cos(a),r*math.sin(a),top+q.uniform(-.004,.014)+.012*(r/R(top))**6,.005+.017*q.random()**3)
    for _ in range(170):
        z=q.uniform(.15,top);a=q.uniform(3.3,6.1);r=R(z)-wall-.012;put(r*math.cos(a),r*math.sin(a),z,.003+.005*q.random()**2)
    me=bpy.data.meshes.new('bub');me.from_pydata(vs,[],fs);me.materials.append(bpy.data.materials['water']);O_=0;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));O=bpy.data.objects.new('bub',me);O.visible_shadow=False;bpy.context.collection.objects.link(O);objs.append(O)
    if cherry:
        cm,cb=mat('cherry',**{'Base Color':(.42,.004,.012,1),'Roughness':.12,'Coat Weight':1,'Coat Roughness':.03,'Subsurface Weight':.25,'Subsurface Radius':(.1,.01,.01),'Subsurface Scale':.5})
        sm,_=mat('stem',**{'Base Color':(.16,.07,.02,1),'Roughness':.5})
        for (x,y,z,bend) in(((-.17,-.12,H+.05,-.10),) if cherry=='one' else ((-.13,-.10,H+.055,.10),(.12,-.02,H+.075,.16))):
            c=lathe('ch',[(.118*math.sin(t)*(1+.05*math.sin(t)),-.112*math.cos(t)-(.035*max(0,math.cos(math.pi-t))**6 if t>2 else 0)) for t in np.linspace(0,math.pi,40)],mats=[cm]);c.location=(x,y,z);c.rotation_euler=(.25,bend*2,0);c.scale=(1.12,)*3;objs.append(c)
            cu=bpy.data.curves.new('st','CURVE');cu.dimensions='3D';cu.bevel_depth=.0075;cu.bevel_resolution=4;sp=cu.splines.new('BEZIER');sp.bezier_points.add(1);p0,p1=sp.bezier_points;p0.co=(x+bend*.15,y,z+.08);p1.co=(x+bend*1.7,y+.03,z+.50);p0.handle_right=(x+bend*.1,y,z+.25);p1.handle_left=(x+bend*.9,y,z+.42);p0.handle_left=p0.co;p1.handle_right=p1.co
            so=bpy.data.objects.new('st',cu);cu.materials.append(sm);bpy.context.collection.objects.link(so);objs.append(so)
    drops(G,[(R(z),z) for z in zs[1:]],1300,seed+9,.016)
    e=bpy.data.objects.new('E',None);bpy.context.collection.objects.link(e)
    for o in objs: o.parent=e
    e.location=loc;e.rotation_euler=[math.radians(a) for a in rot];return e

def tube(pts,r,m,parent=None,res=10):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=8;cu.resolution_u=res;cu.use_fill_caps=True;sp=cu.splines.new('NURBS');sp.points.add(len(pts)-1)
    for p,c in zip(sp.points,pts): p.co=(*c,1)
    sp.use_endpoint_u=True;sp.order_u=4;o=bpy.data.objects.new('t',cu);cu.materials.append(m);bpy.context.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def crazy(e,x=.12,y=-.02,z0=.5,z1=1.62,col=(.95,.02,.12,1),r=.024):
    """swirly kids' straw standing in the glass: two loops, then a bend to the mouth"""
    m,b=mat('straw',**{'Base Color':col,'Roughness':.08,'Transmission Weight':.45,'IOR':1.3,'Coat Weight':1})
    P=[(x-.10,y,z0),(x-.07,y,(z0+z1)/2),(x-.03,y,z1)]
    zc=z1+.30;R=.15
    for i in range(49): 
        a=-math.pi/2+i/48*4*math.pi;P.append((x+.0+R*math.cos(a),y-.0-.10*(i/48),zc+R*math.sin(a)+.0062*i))
    P+= [(x+.12,y-.10,zc+.19),(x+.22,y-.1,zc+.34),(x+.24,y-.1,zc+.50),(x+.28,y-.1,zc+.62),(x+.36,y-.1,zc+.67),(x+.44,y-.1,zc+.68)]
    return tube(P,r,m,e)
def wheel(e,png,x,z,y=-.05,R=.24,rot=(8,18,10)):
    """citrus wheel on the rim"""
    m,b=mat('wh',**{'Roughness':.18,'Coat Weight':.8,'Subsurface Weight':.2,'Subsurface Scale':.05});t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(png);m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    k,_=mat('rind',**{'Roughness':.35,'Base Color':(.9,.28,.01,1) if 'or' in png else (.12,.42,.03,1)})
    n=96;vs=[];fs=[];uv=[]
    for yy in(-.028,.028): vs+=[(R*math.cos(2*math.pi*i/n),yy,R*math.sin(2*math.pi*i/n)) for i in range(n)]
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i)[::-1] for i in range(n)]
    me=bpy.data.meshes.new('w');me.from_pydata(vs,[],fs);me.materials.append(m);me.materials.append(k);u=me.uv_layers.new()
    for f in me.polygons:
        f.material_index=0 if f.index<2 else 1
        for l in f.loop_indices: v=me.vertices[me.loops[l].vertex_index].co;u.data[l].uv=(.5+v.x/R*.5,.5+v.z/R*.5)
    o=bpy.data.objects.new('w',me);bpy.context.collection.objects.link(o);o.parent=e;o.location=(x,y,z);o.rotation_euler=[math.radians(a) for a in rot];return o
