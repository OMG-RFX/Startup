import bpy, math, sys, os
from mathutils import Vector, Matrix
args=sys.argv[sys.argv.index('--')+1:]
P=[float(x) for x in args[0].split(',')]; RES=args[1]; SAMP=int(args[2]); OUT=args[3]
GLOW=float(os.environ.get('GLOW','6')); LENS=float(os.environ.get('LENS','75'))
CAM=eval(os.environ.get('CAM','(-3.0,-3.9,1.05)')); LOOK=Vector(eval(os.environ.get('LOOK','(0,-1.05,0.28)')))
ELEV=float(os.environ.get('ELEV','0')); DEPTH=float(os.environ.get('DEPTH','0.26'))
BOX=os.environ.get('BOX','1')=='1'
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

ZOFF=0.819
def setrot(pb,Q):
    bpy.context.view_layer.update()
    rest=pb.bone.matrix_local.to_3x3()
    M=(Q@rest).to_4x4(); M.translation=pb.head.copy(); pb.matrix=M
    bpy.context.view_layer.update()
def Hc(): return Vector((0,0.005,0.099))
LEAN=float(os.environ.get('LEAN','42')); DY=float(os.environ.get('DY','0.22')); DZ=float(os.environ.get('DZ','0.46'))
STRIDE=float(os.environ.get('STRIDE','0.22')); LIFT=float(os.environ.get('LIFT','0.09')); DROP=float(os.environ.get('DROP','0.035')); BOB=float(os.environ.get('BOB','0.012')); ARM=float(os.environ.get('ARM','0.24'))
CURLMAX=float(os.environ.get('CURLMAX','135')); UPX=float(os.environ.get('UPX','0.10')); LATS=float(os.environ.get('LATS','1')); FING=float(os.environ.get('FING','40'))
TOE=float(os.environ.get('TOE','15')); KNEEOUT=float(os.environ.get('KNEEOUT','0.3'))
def pose(p):
    for pb in ar.pose.bones: pb.matrix_basis=Matrix()
    ph=2*math.pi*p
    hw=Vector((0,0.005,0.099+ZOFF-DROP-BOB*math.cos(2*ph)))
    Mw=Matrix.Translation(hw)@Matrix.Rotation(math.radians(3),4,'X')@Matrix.Translation(-Hc())
    ar.matrix_world=Mw; bpy.context.view_layer.update()
    Rinv=Mw.inverted().to_3x3()
    Lt=(head('lowerleg01.L')-head('upperleg01.L')).length; Ls=(head('foot.L')-head('lowerleg01.L')).length
    for s,sg in (('L',1),('R',-1)):
        u=ph+(0 if s=='L' else math.pi)
        f=STRIDE*math.cos(u); lift=LIFT*max(0,-math.sin(u))
        H=Mw@head('upperleg01.'+s)
        A=Vector((sg*0.10,-0.015-f,head('foot.L').z+ZOFF+lift))
        d=A-H; dl=min(d.length,0.995*(Lt+Ls)); uu=d.normalized()
        a=(Lt*Lt-Ls*Ls+dl*dl)/(2*dl); h=math.sqrt(max(Lt*Lt-a*a,0))
        bend=nz(Vector((sg*0.05,-1,0.1))); bp=nz(bend-uu*bend.dot(uu))
        E=H+uu*a+bp*h; Aw=H+uu*dl
        hdw=nz(uu.cross(-bp))
        tr=head('lowerleg01.'+s)-head('upperleg01.'+s); sr=head('foot.'+s)-head('lowerleg01.'+s)
        hr=tr.cross(nz(sr.normalized()+Vector((0,0.1,0))))
        Qt=Qmap(tr,hr,Rinv@(E-H),Rinv@hdw)
        for n in ('upperleg01.','upperleg02.'): setrot(ar.pose.bones[n+s],Qt)
        Qs=Qmap(sr,hr,Rinv@(Aw-E),Rinv@hdw)
        for n in ('lowerleg01.','lowerleg02.'): setrot(ar.pose.bones[n+s],Qs)
        pitch=math.radians(-25*max(0,-math.sin(u))*(1 if math.cos(u)<0 else 0.3))
        fm=B['foot.'+s].matrix_local.to_3x3(); Rz=Matrix.Rotation(math.radians(sg*6),3,'Z')@Matrix.Rotation(pitch,3,'X')
        setrot(ar.pose.bones['foot.'+s],Qmap(fm.col[1],fm.col[0],Rinv@(Rz@fm.col[1]),Rinv@(Rz@fm.col[0])))
        fa=-ARM*math.cos(u)
        du=nz(Vector((sg*0.10,-fa,-1)))
        ant=Vector((0,-1,0)); ant=nz(ant-du*ant.dot(du))
        th=math.radians(10+14*max(0,fa/ARM))
        df=nz(du*math.cos(th)+ant*math.sin(th))
        ur=head('lowerarm01.'+s)-head('upperarm01.'+s); lr_=head('wrist.'+s)-head('lowerarm01.'+s)
        ha=ur.cross(nz(lr_.normalized()+Vector((0,-0.1,0))))
        hdA=nz(du.cross(ant))
        Qa=Qmap(ur,ha,Rinv@du,Rinv@hdA)
        for n in ('upperarm01.','upperarm02.'): setrot(ar.pose.bones[n+s],Qa)
        Qb=Qmap(lr_,ha,Rinv@df,Rinv@hdA)
        for n in ('lowerarm01.','lowerarm02.'): setrot(ar.pose.bones[n+s],Qb)
        hy=head('finger3-1.'+s)-head('wrist.'+s); hx=head('finger2-1.'+s)-head('finger5-1.'+s)
        setrot(ar.pose.bones['wrist.'+s],Qmap(hy,hx,Rinv@df,Rinv@Vector((0,-1,0))))
        for fn in ('finger2','finger3','finger4','finger5'):
            for j in ('-1','-2','-3'):
                nm=fn+j+'.'+s
                if nm in ar.pose.bones:
                    pb=ar.pose.bones[nm]; pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(14),0,0)
        bpy.context.view_layer.update()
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
GS=os.environ.get('GLOWSET','legs')
for s_ in ('LR' if GS=='legs' else ''):
    g=np.maximum(g,(W_['upperleg01.'+s_]+W_['upperleg02.'+s_])*front*0.95)
    g=np.maximum(g,np.clip(W_['pelvis.'+s_]*1.0,0,1)*back*0.8)
for s_ in ('LR' if GS=='biceps' else ''):
    wa=W_['upperarm01.'+s_]+W_['upperarm02.'+s_]; m=wa>0.6
    yc=co[m,1].mean(); zr=co[m,2]; xr=co[m,0]
    fr=np.clip((yc-co[:,1])/0.03,0,1)
    # exclude deltoid: distance from the shoulder joint along the arm
    sh=np.array(B['upperarm01.'+s_].head_local[:]); el=np.array(B['lowerarm01.'+s_].head_local[:])
    ax=el-sh; tt=np.clip(((co-sh)@ax)/(ax@ax),0,1.2)
    along=np.clip((tt-0.28)/0.15,0,1)*np.clip((1.08-tt)/0.1,0,1)
    g=np.maximum(g,np.clip(wa,0,1)*fr*along)
for s_ in ('LR' if GS=='chest' else ''):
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
