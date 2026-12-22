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


def setrot(pb,Q):
    bpy.context.view_layer.update()
    rest=pb.bone.matrix_local.to_3x3()
    M=(Q@rest).to_4x4(); M.translation=pb.head.copy(); pb.matrix=M
    bpy.context.view_layer.update()
# --- DIPS aux barres parallèles (buste penché) : p=0 bras tendus en haut, p=1 coudes ~90° en bas
L0=math.radians(float(os.environ.get('LEAN0','14'))); L1=math.radians(float(os.environ.get('LEAN1','30')))
BXO=float(os.environ.get('BXO','0.07')); FING=float(os.environ.get('FING','55')); NECK=float(os.environ.get('NECK','-8'))
Hc=(head('upperleg01.L')+head('upperleg01.R'))/2
Ltot=Lu+Ll; DBOT=math.sqrt(Lu*Lu+Ll*Ll)
def Mroot(hz,lean): return Matrix.Translation(Vector((0,0,hz)))@Matrix.Rotation(lean,4,'X')@Matrix.Translation(-Hc)
# poignées fixes : sous les épaules en position haute
HZ0=float(os.environ.get('HZ0','1.15')); _M=Mroot(HZ0,L0); _S={s:_M@head('upperarm01.'+s) for s in 'LR'}
W={}
for s,sg in (('L',1),('R',-1)):
    S=_S[s]; W[s]=Vector((sg*(abs(S.x)+BXO), S.y+0.03, S.z-0.97*Ltot))
BZ=W['L'].z
def hz_for(lean,target):
    lo,hi=HZ0-0.6,HZ0+0.3
    for _ in range(60):
        m=(lo+hi)/2; S=Mroot(m,lean)@head('upperarm01.L')
        if (S-W['L']).length<target: lo=m
        else: hi=m
    return (lo+hi)/2
def legs_arm():
    # jambes fléchies, pieds derrière (en repère armature, corps droit)
    for s,sg in (('L',1),('R',-1)):
        Lt=(head('lowerleg01.'+s)-head('upperleg01.'+s)).length; Ls=(head('foot.'+s)-head('lowerleg01.'+s)).length
        H=head('upperleg01.'+s); dt=nz(Vector((sg*0.04,-0.32,-1))); ds=nz(Vector((-sg*0.03,0.95,-0.45)))
        K=H+dt*Lt; A=K+ds*Ls; u=nz(A-H); bp=nz((K-H)-u*(K-H).dot(u)); hd=nz(u.cross(-bp))
        tr=head('lowerleg01.'+s)-head('upperleg01.'+s); sr=head('foot.'+s)-head('lowerleg01.'+s)
        hr=tr.cross(nz(sr.normalized()+Vector((0,0.1,0))))
        for n in ('upperleg01.','upperleg02.'): setrot(ar.pose.bones[n+s],Qmap(tr,hr,K-H,hd))
        for n in ('lowerleg01.','lowerleg02.'): setrot(ar.pose.bones[n+s],Qmap(sr,hr,A-K,hd))
        fm=B['foot.'+s].matrix_local.to_3x3(); fd=nz(ds+Vector((0,0.25,-0.35)))
        setrot(ar.pose.bones['foot.'+s],Qmap(fm.col[1],fm.col[0],fd,fm.col[0]))
def pose(p):
    for pb in ar.pose.bones: pb.matrix_basis=Matrix()
    lean=L0+(L1-L0)*p; tgt=0.97*Ltot+(DBOT-0.97*Ltot)*p
    hz=hz_for(lean,tgt); Mw=Mroot(hz,lean); ar.matrix_world=Mw; bpy.context.view_layer.update()
    Minv=Mw.inverted(); Rinv=Minv.to_3x3()
    legs_arm()
    for s,sg in (('L',1),('R',-1)):
        S=Mw@head('upperarm01.'+s); Wt=W[s]
        d=Wt-S; dl=min(d.length,0.999*Ltot); u=d.normalized()
        a=(Lu*Lu-Ll*Ll+dl*dl)/(2*dl); h=math.sqrt(max(Lu*Lu-a*a,0))
        bend=nz(Vector((sg*0.22,1.0,0.0))); bp=nz(bend-u*bend.dot(u))
        E=S+u*a+bp*h
        Sa,Ea,Wa=Minv@S,Minv@E,Minv@(S+u*dl)
        yu=Ea-Sa; yl=Wa-Ea; hd=yu.cross(yl)
        hd=hd.normalized() if hd.length>1e-6 else Rinv@Vector((sg,0,0))
        lr=B['lowerarm01.'+s].matrix_local.to_3x3(); ur=B['upperarm01.'+s].matrix_local.to_3x3()
        hr=lr.col[0]*hingeS[s]
        for n in ('upperarm01.','upperarm02.'): setrot(ar.pose.bones[n+s],Qmap(ur.col[1],hr,yu,hd))
        for n in ('lowerarm01.','lowerarm02.'): setrot(ar.pose.bones[n+s],Qmap(lr.col[1],hr,yl,hd))
        hy=head('finger3-1.'+s)-head('wrist.'+s); hx=head('finger2-1.'+s)-head('finger5-1.'+s)
        fwd=Rinv@nz(Vector((sg*0.10,-1,-0.25))); lat=Rinv@Vector((-sg,0,0))
        setrot(ar.pose.bones['wrist.'+s],Qmap(hy,hx,fwd,lat))
        for f in ('finger2','finger3','finger4','finger5'):
            for j in ('-1','-2','-3'):
                nm=f+j+'.'+s
                if nm in ar.pose.bones:
                    pb=ar.pose.bones[nm]; pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(FING),0,0)
    for n_ in ('neck01','neck02'):
        pb=ar.pose.bones[n_]; pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(NECK/2),0,0)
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
GS=os.environ.get('GLOWSET','lowchest')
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
for s_ in ('LR' if GS=='lowchest' else ''):
    wb=np.clip(W_['breast.'+s_]*1.7,0,1); mb=W_['breast.'+s_]>0.3; zc=co[mb,2].mean()
    low=np.clip((zc+0.015-co[:,2])/0.05,0,1)
    g=np.maximum(g,wb*(0.25+0.75*low))
    g=np.maximum(g,(W_['upperarm01.'+s_]+W_['upperarm02.'+s_])*back*0.7)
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
dm=bpy.data.materials.new('bar'); dm.use_nodes=True; d2=dm.node_tree.nodes['Principled BSDF']
d2.inputs['Base Color'].default_value=(0.03,0.03,0.035,1); d2.inputs['Metallic'].default_value=0.9; d2.inputs['Roughness'].default_value=0.3
for s,sg in (('L',1),('R',-1)):
    x=W[s].x; z=BZ-0.035
    bpy.ops.mesh.primitive_cylinder_add(radius=0.022,depth=0.95,location=(x,W[s].y+0.05,z),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(dm)
    for yy in (W[s].y-0.35,W[s].y+0.45):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.026,depth=z,location=(x,yy,z/2)); bpy.context.object.data.materials.append(dm)
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,0)); fl=bpy.context.object; fl.is_shadow_catcher=True
if False:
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
