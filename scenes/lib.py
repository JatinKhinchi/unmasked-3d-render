import bpy,math,random
from mathutils import Vector,Euler
FPS=24
def M(name,col,rough=0.5,metal=0.0,emit=None,es=5.0,alpha=1.0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit:
        b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    return m
_c={}
def mat(name,*a,**k):
    if name not in _c:_c[name]=M(name,*a,**k)
    return _c[name]
def _fin(o,m,sub=0,bevel=0,smooth=True,parent=None):
    if m: o.data.materials.append(m)
    bpy.context.view_layer.objects.active=o
    if bevel:
        b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=3
    if smooth: bpy.ops.object.shade_smooth()
    if sub: s=o.modifiers.new('s','SUBSURF');s.levels=1;s.render_levels=sub
    if parent: o.parent=parent
    return o
def cube(loc,size,m,rot=(0,0,0),bevel=0.02,parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot);o=bpy.context.object;o.scale=size;bpy.ops.object.transform_apply(scale=True);return _fin(o,m,bevel=bevel,parent=parent)
def sph(loc,size,m,sub=1,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc,rotation=rot,segments=32,ring_count=16);o=bpy.context.object;o.scale=size;bpy.ops.object.transform_apply(scale=True);return _fin(o,m,parent=parent)
def cyl(loc,r,d,m,rot=(0,0,0),parent=None,v=32):
    bpy.ops.mesh.primitive_cylinder_add(location=loc,radius=r,depth=d,rotation=rot,vertices=v);o=bpy.context.object;return _fin(o,m,parent=parent)
def cone(loc,r1,r2,d,m,rot=(0,0,0),parent=None,v=32):
    bpy.ops.mesh.primitive_cone_add(location=loc,radius1=r1,radius2=r2,depth=d,rotation=rot,vertices=v);o=bpy.context.object;return _fin(o,m,parent=parent)
def empty(loc=(0,0,0),name='E'):
    o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.location=loc;return o
def kf(o,path,frame,val,interp='BEZIER'):
    setattr(o,path,val);o.keyframe_insert(data_path=path,frame=frame)
    if o.animation_data and o.animation_data.action:
        try:
            for fc in o.animation_data.action.fcurves:
                for p in fc.keyframe_points:
                    if abs(p.co[0]-frame)<1e-3:p.interpolation=interp
        except Exception: pass
def lin(o):
    pass
def text(s,loc,size,col=(1,1,1),rot=(math.pi/2,0,0),es=3.0,name='T',extrude=0.0):
    bpy.ops.object.text_add(location=loc,rotation=rot);o=bpy.context.object;o.data.body=s;o.data.size=size;o.data.align_x='CENTER';o.data.extrude=extrude
    o.data.materials.append(M('t'+name,col,0.5,emit=col,es=es));return o
def sun(rot,energy,col=(1,1,1),angle=0.01):
    bpy.ops.object.light_add(type='SUN',rotation=rot);l=bpy.context.object;l.data.energy=energy;l.data.color=col;l.data.angle=angle;return l
def area(loc,rot,energy,size,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc,rotation=rot);l=bpy.context.object;l.data.energy=energy;l.data.size=size;l.data.color=col;return l
def point(loc,energy,col=(1,1,1),r=0.2):
    bpy.ops.object.light_add(type='POINT',location=loc);l=bpy.context.object;l.data.energy=energy;l.data.color=col;l.data.shadow_soft_size=r;return l
def spot(loc,rot,energy,angle,col=(1,1,1),blend=0.4):
    bpy.ops.object.light_add(type='SPOT',location=loc,rotation=rot);l=bpy.context.object;l.data.energy=energy;l.data.spot_size=angle;l.data.spot_blend=blend;l.data.color=col;return l
def world(col,strength=1.0,top=None):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;nt=w.node_tree
    bg=nt.nodes['Background']
    if top is None:
        bg.inputs[0].default_value=(*col,1);bg.inputs[1].default_value=strength
    else:
        tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');mp=nt.nodes.new('ShaderNodeMapRange');ramp=nt.nodes.new('ShaderNodeValToRGB')
        nt.links.new(tc.outputs['Generated'] if False else tc.outputs['Window'],sp.inputs[0]) if False else None
        gen=nt.nodes.new('ShaderNodeNewGeometry')
        nt.links.new(gen.outputs['Incoming'],sp.inputs[0]);mp.inputs[1].default_value=-1;mp.inputs[2].default_value=0.2;mp.inputs[3].default_value=0;mp.inputs[4].default_value=1
        nt.links.new(sp.outputs['Z'],mp.inputs[0])
        ramp.color_ramp.elements[0].color=(*col,1);ramp.color_ramp.elements[1].color=(*top,1)
        nt.links.new(mp.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=strength
CAM=None
def camera(name='cam'):
    global CAM
    bpy.ops.object.camera_add();c=bpy.context.object;c.name=name;bpy.context.scene.camera=c;CAM=c
    c.data.dof.use_dof=True;c.data.sensor_width=36;return c
def aim(cam,loc,target,lens=35,frame=None,fd=None,fs=2.8,roll=0):
    cam.location=loc;d=Vector(target)-Vector(loc);cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler();cam.rotation_euler.y+=roll
    cam.data.lens=lens;cam.data.dof.focus_distance=fd if fd else d.length;cam.data.dof.aperture_fstop=fs
    if frame is not None:
        cam.keyframe_insert('location',frame=frame);cam.keyframe_insert('rotation_euler',frame=frame)
        cam.data.keyframe_insert('lens',frame=frame);cam.data.dof.keyframe_insert('focus_distance',frame=frame)
# ---- people ----
def person(loc,col,h=1.75,rot=0,hair=(0.03,0.02,0.015),skin=(0.55,0.36,0.26),suitcase=False,name='p'):
    root=empty(loc,name);root.rotation_euler=(0,0,rot)
    sc_=h/1.75
    body=mat('b%s'%str(col),col,0.7);sk=mat('sk%s'%str(skin),skin,0.55);hr=mat('hr%s'%str(hair),hair,0.7);pants=mat('pt',(0.04,0.04,0.06),0.7)
    legL=cyl((0.09*sc_,0,0.45*sc_),0.075*sc_,0.9*sc_,pants,parent=root);legR=cyl((-0.09*sc_,0,0.45*sc_),0.075*sc_,0.9*sc_,pants,parent=root)
    tor=sph((0,0,1.18*sc_),(0.2*sc_,0.13*sc_,0.3*sc_),body,parent=root)
    sh=sph((0,0,1.4*sc_),(0.27*sc_,0.12*sc_,0.07*sc_),body,parent=root)
    hd=sph((0,0,1.62*sc_),(0.095*sc_,0.1*sc_,0.12*sc_),sk,parent=root)
    ha=sph((0,0.015,1.68*sc_),(0.1*sc_,0.1*sc_,0.09*sc_),hr,parent=root)
    aL=cyl((0.27*sc_,0,1.15*sc_),0.045*sc_,0.55*sc_,body,parent=root);aR=cyl((-0.27*sc_,0,1.15*sc_),0.045*sc_,0.55*sc_,body,parent=root)
    if suitcase:
        cube((-0.32*sc_,0,0.55*sc_),(0.2*sc_,0.07*sc_,0.15*sc_),mat('case',(0.25,0.12,0.06),0.5),parent=root)
    return root,legL,legR,aL,aR
def walk(parts,f0,f1,start,end,step=0.45,rotz=None):
    root,legL,legR,aL,aR=parts
    kf(root,'location',f0,start,'LINEAR');kf(root,'location',f1,end,'LINEAR')
    n=max(2,int((f1-f0)/10))
    for i in range(n+1):
        f=f0+(f1-f0)*i/n;a=math.sin(i*math.pi)*0.5
        for L,s in((legL,1),(legR,-1)):
            kf(L,'rotation_euler',f,(a*s,0,0),'BEZIER')
        for A,s in((aL,-1),(aR,1)):
            kf(A,'rotation_euler',f,(a*s*0.8,0,0),'BEZIER')
def setup_render(res=(1920,1080),samples=64,engine='EEVEE',fps=24,frames=(1,100)):
    sc=bpy.context.scene;r=sc.render;r.resolution_x,r.resolution_y=res;r.resolution_percentage=100;r.fps=fps
    sc.frame_start,sc.frame_end=frames
    ids=[e.identifier for e in r.bl_rna.properties['engine'].enum_items]
    if engine=='CYCLES':
        r.engine='CYCLES';sc.cycles.samples=samples;sc.cycles.use_denoising=True
    else:
        r.engine='BLENDER_EEVEE' if 'BLENDER_EEVEE' in ids else 'BLENDER_EEVEE_NEXT'
        try: sc.eevee.taa_render_samples=samples
        except Exception: pass
    sc.view_settings.view_transform='AgX'
    r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
