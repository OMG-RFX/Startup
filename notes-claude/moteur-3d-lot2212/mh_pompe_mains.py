import bpy, math, sys, os
from mathutils import Vector, Matrix
args=sys.argv[sys.argv.index('--')+1:]
P=[float(x) for x in args[0].split(',')]; RES=args[1]; SAMP=int(args[2]); OUT=args[3]
GLOW=float(os.environ.get('GLOW','6')); LENS=float(os.environ.get('LENS','75'))
CAM=eval(os.environ.get('CAM','(-3.0,-3.9,1.05)')); LOOK=Vector(eval(os.environ.get('LOOK','(0,-1.05,0.28)')))
ELEV=float(os.environ.get('ELEV','0')); DEPTH=float(os.environ.get('DEPTH','0.26'))
BOX=os.environ.get('BOX','1')=='1'
HW=float(os.environ.get('HW','0.07')); EBX=float(os.environ.get('EBX','0.75'))  # HW = écart main/épaule (m), EBX = ouverture des coudes
bpy.ops.wm.open_mainfile(filepath='/tmp/mh/rig.blend')
sc=bpy.context.scene; ar=bpy.data.objects['rig']; ob=bpy.data.objects['body']; B=ar.data.bones
def nz(v): v=Vector(v); return v.normalized()
def frame(y,x):
    y=nz(y); x=nz(x-y*x.dot(y)); z=x.cross(y); return Matrix((x,y,z)).transposed()  # columns x,y,z
def Qmap(yr,xr,yd,xd): return frame(yd,xd)@frame(yr,xr).inverted()
# --- rest geometry (armature space)
def head(n): return B[n].head_local.copy()
Lu=(head('upperarm01.L')-head('lowerarm01.L')).length; Ll=(head('lowerarm01.L')-head('wrist.L')).length
hingeS={}
for s in 'LR':
    lr=B['lowerarm01.'+s].matrix_local.to_3x3(); X=lr.col[0]; Y=lr.col[1]
    v=Matrix.Rotation(math.radians(30),3,X)@Y
    hingeS[s]=1 if v.y<Y.y else -1   # flexion moves forearm anterior (-y)
ball=None
R=Matrix.Rotation(math.radians(90),4,'X')
def place(tilt):
    b=R@ball
    return Matrix.Translation(Vector((0,0,ELEV+0.022))) @ Matrix.Rotation(-tilt,4,'X') @ Matrix.Translation(-b) @ R
def setrot(pb,Q):
    bpy.context.view_layer.update()
    rest=pb.bone.matrix_local.to_3x3()
    M=(Q@rest).to_4x4(); M.translation=pb.head.copy(); pb.matrix=M
    bpy.context.view_layer.update()
def legs():
    global ball
    for s,sg in (('L',1),('R',-1)):
        hp=head('upperleg01.'+s); an=head('foot.'+s)
        d=an-hp; dd=Vector((sg*0.105-hp.x, d.y, d.z))
        q=d.normalized().rotation_difference(dd.normalized()).to_matrix()
        setrot(ar.pose.bones['upperleg01.'+s],q)
    bpy.context.view_layer.update()
    b=sum((ar.pose.bones[f'toe{i}-1.L'].head for i in range(1,6)),Vector())/5
    ball=Vector((0,b.y,b.z))
def pose(p):
    for pb in ar.pose.bones: pb.matrix_basis=Matrix()
    ar.matrix_world=Matrix(); bpy.context.view_layer.update()
    legs()
    Ltot=Lu+Ll
    # solve tilt: top -> shoulder-to-wrist distance 0.985*Ltot ; bottom -> shoulder height DEPTH
    def shoulder_h_for(tilt):
        return (place(tilt)@head('upperarm01.L')).z
    def wrist_target(Mw,s,sg):
        S=Mw@head('upperarm01.'+s)
        return S, Vector((sg*max(abs(S.x)+HW,0.06), S.y+0.06, 0.05))
    def dist(tilt):
        Mw=place(tilt); S,W=wrist_target(Mw,'L',1); return (S-W).length
    # find tilt where dist = 0.985 Ltot (top) and where shoulder z = DEPTH (bottom)
    def solve(f,target):
        lo,hi=-0.3,0.7
        for _ in range(50):
            m=(lo+hi)/2
            if f(m)<target: lo=m
            else: hi=m
        return (lo+hi)/2
    ttop=solve(dist,0.985*Ltot); tbot=solve(shoulder_h_for,DEPTH+ELEV*0)
    tilt=ttop*(1-p)+tbot*p
    Mw=place(tilt); ar.matrix_world=Mw; bpy.context.view_layer.update()
    Minv=Mw.inverted(); Rinv=Minv.to_3x3()
    for s,sg in (('L',1),('R',-1)):
        S,W=wrist_target(Mw,s,sg)
        d=(W-S); dl=min(d.length,0.999*Ltot); u=d.normalized()
        a=(Lu*Lu-Ll*Ll+dl*dl)/(2*dl); h=math.sqrt(max(Lu*Lu-a*a,0))
        bend=nz(Vector((sg*EBX,1.0,0.35)))  # elbows back toward feet and out (~40 deg)
        bp=nz(bend-u*bend.dot(u))
        E=S+u*a+bp*h
        # to armature space
        Sa,Ea,Wa=Minv@S,Minv@E,Minv@(S+u*dl)
        yu=Ea-Sa; yl=Wa-Ea; hd=yu.cross(yl).normalized()
        if hd.length<1e-6: hd=Rinv@Vector((sg,0,0))
        lr=B['lowerarm01.'+s].matrix_local.to_3x3(); ur=B['upperarm01.'+s].matrix_local.to_3x3()
        hr=lr.col[0]*hingeS[s]
        Qu=Qmap(ur.col[1],hr,yu,hd)
        for n in ('upperarm01.','upperarm02.'): setrot(ar.pose.bones[n+s],Qu)
        Ql=Qmap(lr.col[1],hr,yl,hd)
        for n in ('lowerarm01.','lowerarm02.'): setrot(ar.pose.bones[n+s],Ql)
        # hand: along = wrist->middle knuckle ; lateral = pinky->index knuckle
        hy=head('finger3-1.'+s)-head('wrist.'+s); hx=head('finger2-1.'+s)-head('finger5-1.'+s)
        fwd=Rinv@nz(Vector((sg*0.18,-1,0))); lat=Rinv@Vector((-sg,0,0))
        Qh=Qmap(hy,hx,fwd,lat)
        setrot(ar.pose.bones['wrist.'+s],Qh)
        # check palm side: thumb tip should be medial; palm normal down
        # toes: point toward head along floor
        for i in range(1,6):
            pb=ar.pose.bones[f'toe{i}-1.{s}']; ty=pb.bone.matrix_local.to_3x3().col[1]
            tgt=Rinv@nz(Vector((0,-1,-0.15)))
            setrot(pb, ty.rotation_difference(tgt).to_matrix())
    nk=float(os.environ.get('NECK','-15'))
    for n_ in ('neck01','neck02'):
        pb=ar.pose.bones[n_]; pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(nk/2),0,0)
    bpy.context.view_layer.update()
# --- material
mat=bpy.data.materials.new('skin'); mat.use_nodes=True; nt=mat.node_tree; bs=nt.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value=(0.01,0.0105,0.012,1); bs.inputs['Metallic'].default_value=0.0
bs.inputs['Roughness'].default_value=0.32; bs.inputs['Specular IOR Level'].default_value=0.3
bs.inputs['Coat Weight'].default_value=0.12; bs.inputs['Coat Roughness'].default_value=0.15
ob.data.materials.append(mat)
geo=nt.nodes.new('ShaderNodeNewGeometry'); cr=nt.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].position=0.45; cr.color_ramp.elements[0].color=(0.0,0.0,0.0,1)
cr.color_ramp.elements[1].position=0.53; cr.color_ramp.elements[1].color=(0.05,0.052,0.058,1)
nt.links.new(geo.outputs['Pointiness'],cr.inputs[0]); nt.links.new(cr.outputs['Color'],bs.inputs['Base Color'])
import numpy as np
me=ob.data; n=len(me.vertices); g=np.zeros(n)
gidx={vg.name:vg.index for vg in ob.vertex_groups}
W_={k:np.zeros(n) for k in gidx}
for v in me.vertices:
    for e in v.groups: W_[ob.vertex_groups[e.group].name][v.index]=e.weight
co=np.array([v.co[:] for v in me.vertices]); back=np.clip(co[:,1]/0.04,0,1); front=1-back
for s_ in 'LR':
    g=np.maximum(g,np.clip(W_['breast.'+s_]*1.6,0,1))
    g=np.maximum(g,(W_['upperarm01.'+s_]+W_['upperarm02.'+s_])*back*0.95)
    g=np.maximum(g,W_['shoulder01.'+s_]*front*0.9)
g=np.clip(g,0,1); g=g*g*(3-2*g)
at=me.color_attributes.new('glow','FLOAT_COLOR','POINT')
at.data.foreach_set('color',np.repeat(g,4).reshape(-1,4).ravel()*np.tile([1,1,1,0],n)+np.tile([0,0,0,1],n))
ca=nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name='glow'
mul=nt.nodes.new('ShaderNodeMath'); mul.operation='MULTIPLY'; mul.inputs[1].default_value=GLOW
nt.links.new(ca.outputs['Color'],mul.inputs[0]); bs.inputs['Emission Color'].default_value=(0.45,1,0.03,1)
nt.links.new(mul.outputs[0],bs.inputs['Emission Strength'])
sub=ob.modifiers.new('sub','SUBSURF'); sub.levels=1; sub.render_levels=2
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,0)); fl=bpy.context.object; fl.is_shadow_catcher=True
if ELEV>0 and BOX:
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0.02,ELEV/2)); bx=bpy.context.object; bx.scale=(0.9,0.42,ELEV)
    bm=bpy.data.materials.new('box'); bm.use_nodes=True; b2=bm.node_tree.nodes['Principled BSDF']
    b2.inputs['Base Color'].default_value=(0.0025,0.0027,0.003,1); b2.inputs['Roughness'].default_value=0.8
    bx.data.materials.append(bm); bv=bx.modifiers.new('bev','BEVEL'); bv.width=0.02; bv.segments=3
def area(nm,loc,e,size,col=(1,1,1),aim=(0,-0.9,0.3)):
    l=bpy.data.lights.new(nm,'AREA'); l.energy=e; l.size=size; l.color=col
    o=bpy.data.objects.new(nm,l); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area('key',(-2.5,-1.5,3.0),110,2.5)
area('rim',(2.2,-0.8,0.9),260,1.0)
area('rim2',(1.8,1.2,0.7),380,1.0,(0.7,1,0.25))
area('fill',(-3,0.5,0.5),40,3)
cam=bpy.data.cameras.new('c'); cam.lens=LENS; co_=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co_)
co_.location=CAM; co_.rotation_euler=(LOOK-Vector(CAM)).to_track_quat('-Z','Y').to_euler(); sc.camera=co_
sc.render.engine='CYCLES'; sc.cycles.samples=SAMP; sc.cycles.use_denoising=True; sc.cycles.device='CPU'
sc.render.film_transparent=True; sc.view_settings.view_transform='AgX'
w,h=[int(x) for x in RES.split('x')]; sc.render.resolution_x=w; sc.render.resolution_y=h
sc.world=bpy.data.worlds.new('w'); sc.world.color=(0.005,0.005,0.006)
for i,p in enumerate(P):
    pose(p); sc.render.filepath=OUT%i; bpy.ops.render.render(write_still=True)
