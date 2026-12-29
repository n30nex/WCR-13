"""Physical envelopes for the two WCR carriers. Positions are in mm from top left.
These are original, simplified mechanical stand-ins. The green surface is a KiCad plot.
"""
import bpy, csv, sys, math, json
from pathlib import Path
from mathutils import Vector
from collections import defaultdict
from math import sin,cos,pi
from itertools import product
out=Path('/tmp/report')
cache=Path('/tmp/render')
def data(p):
    with open(p,encoding='utf8') as f: return list(csv.reader(f))[1:]
def color(s):
    return tuple(((int(s[j:j+2],16)/255+.055)/1.055)**2.4 for j in (0,2,4))+(1.0,)
def material(name,col,metal=0,rough=.43):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=color(col)
    b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=m.diffuse_color
    b.inputs['Roughness'].default_value=rough
    b.inputs['Metallic'].default_value=metal
    mats[name]=m
    return m
def paint():
    for n,c,m,r in [
        ('substrate','07392a',0,.48),('socket','151d26',0,.35),('void','04070b',0,.7),
        ('black','282d35',0,.41),('gold','e3ad5b',.78,.31),('silver','bec8d2',.76,.29),
        ('alloy','aab5bf',.6,.35),('ink','535f6b',.1,.55),('solder','b7c6ca',.85,.36),
        ('cap','b79872',.1,.4),('red','ae3924',.1,.28),('wio','036750',.1,.38),
        ('chip','111b24',.08,.4),('navy','193044',.45,.35),('yellow','ebae2d',.08,.52),
        ('port','216497',.02,.35),('ptc','3a8547',.01,.44),('green','245936',0,.55),
        ('floor','e8eeef',0,.8),('legend','ced6cf',0,.56),('darkmetal','505d68',.55,.42)]:
        material(n,c,m,r)
def vertex(x,y,z):
    return (x-W/2,H/2-y,z)
def geom(name,verts,faces,bevel=0):
    vv,ff=groups[name,bevel]
    offset=len(vv)
    vv.extend(verts)
    ff.extend(tuple(a+offset for a in poly) for poly in faces)
def rect(x,y,z,a,b,h,n,bevel=.045):
    cen=vertex(x,y,z)
    verts=[(cen[0]+a*dx/2,cen[1]+b*dy/2,z+dz*h) for dz in (0,1) for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    geom(n,verts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],min(bevel,h*.35,a*.32,b*.32))
def disc(x,y,z,r,h,n,N=24):
    cx,cy,_=vertex(x,y,z)
    v=[(cx+r*cos(i*2*pi/N),cy+r*sin(i*2*pi/N),zz) for zz in (z,z+h) for i in range(N)]
    f=[tuple(range(N-1,-1,-1)),tuple(range(N,N*2))]
    f.extend((i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N))
    geom(n,v,f,0)
def label(x,y,z,word,size,n='ink',angle=0):
    cu=bpy.data.curves.new('Print','FONT')
    cu.align_x='CENTER'
    cu.align_y='CENTER'
    cu.body=word
    cu.size=size
    obj=bpy.data.objects.new('Print',cu)
    obj.location=vertex(x,y,z)
    obj.rotation_euler.z=angle
    obj.data.materials.append(mats[n])
    bpy.context.collection.objects.link(obj)
def flush():
    for (n,bev),(v,f) in groups.items():
        mesh=bpy.data.meshes.new(n)
        mesh.from_pydata(v,[],f)
        mesh.update()
        obj=bpy.data.objects.new(n,mesh)
        obj.data.materials.append(mats[n])
        bpy.context.collection.objects.link(obj)
        if bev:
            mod=obj.modifiers.new('Moulded edge','BEVEL')
            mod.width=bev
            mod.segments=2 if bev>.06 else 1
            mod.limit_method='ANGLE'
            mod.use_clamp_overlap=False
            mod.harden_normals=True
    groups.clear()
def board():
    rect(W/2,H/2,-1.6,W,H,1.59,'substrate',.09)
    mat=material('Mask','0b744f',.085,.39)
    nodes=mat.node_tree.nodes
    tex=nodes.new("ShaderNodeTexImage")
    tex.image=bpy.data.images.load(str(cache/(tag+'-texture.png')))
    mat.node_tree.links.new(tex.outputs[0],nodes.get('Principled BSDF').inputs['Base Color'])
    mesh=bpy.data.meshes.new('PCB')
    mesh.from_pydata([vertex(x,y,0) for x,y in [(0,H),(W,H),(W,0),(0,0)]],[],[(0,1,2,3)])
    mesh.update()
    obj=bpy.data.objects.new('KiCad surface',mesh)
    uv=mesh.uv_layers.new(name='UVMap')
    for i,uvs in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=uvs
    obj.data.materials.append(mat)
    bpy.context.collection.objects.link(obj)
    for x,y,dx,dy in json.loads((cache/(tag+'-holes.json')).read_text()):
        if dx>3:
            disc(x,y,.01,1.62,.018,'darkmetal')
            disc(x,y,.03,1.39,.018,'void')
def strip(x,y,m,horizontal=False):
    L=2.54*m
    a,b=(L,2.5) if horizontal else (2.5,L)
    rect(x,y,.18,a,b,7.71,'socket',.095)
    for i in range(m):
        off=2.54*(i-(m-1)/2)
        X=x+off if horizontal else x
        Y=y if horizontal else y+off
        # Gold spring in a recessed, tapered square aperture.
        for dx,dy in [(-.48,0),(.48,0)]:
            rect(X+dx,Y+dy,7.88,.13,.89,.154,'gold',.02)
        rect(X,Y,7.889,.77,1,.02,'void',0)
        v=[]
        for s,z in [(1.25,7.89),(1.25,8.48),(.87,8.48),(.545,8.04),(.545,7.89)]:
            v.extend(vertex(X+dx*s,Y-dy*s,z) for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)])
        geom('socket',v,[(4*t+j,4*t+(j+1)%4,4*t+(j+1)%4+4,4*t+j+4) for t in range(4) for j in range(4)],.016)
        disc(X,Y,-1.83,.73,.23,'solder',10)
        rect(X,Y,-2.92,.62,.4,3.15,'alloy',.035)
def passive(x,y,a,b,h,n,vert=False,z=.025):
    def body(u,l,t,mat):
        rect(x if vert else x+u,y+u if vert else y,z,b if vert else l,l if vert else b,t,mat,.032)
    body(0,a*.7,h,n)
    for k in [-1,1]:body(k*a*.411,a*.19,h+.028,'alloy')
def chip(x,y,a,b,h,pins,span,pitch,z=0):
    rect(x,y,z+.10,a,b,h,'black',.09)
    disc(x-a*.28,y-b*.29,z+h+.104,.135,.012,'ink')
    for k in [-1,1]:
        for i in range(pins):
            rect(x+k*(span+a)*.25,y+(i-(pins-1)/2)*pitch,z+.02,(span-a)/2+.2,pitch*.49,.28,'silver',.04)
def connectorC(x,y,k=1,z=0,alongx=True):
    def part(dx,dy,dz,a,b,h,n,r=.10):
        rect(x+dx*(0 if alongx else k),y+dx*(k if alongx else 0),z+dz,a if alongx else b,b if alongx else a,h,n,r)
    part(0,0,0,8.94,7.3,3.40,'silver',.46)
    part(3.56,0,.43,8.12,.28,2.58,'void',.123)
    part(3.74,0,1.40,6.32,.27,.57,'socket',.07)
    for off in (-1.7,1.7):
        rect(x+(off if alongx else 0),y+(0 if alongx else off),z+3.398,1.05,1.04,.018,'ink',.01)

def fitted():
    if tag=='P1':
        for r,x,y,_,angle in data('C5-Power/fitted/CPL.csv'):
            x,y=float(x[:-2]),H-float(y[:-2])
            if r=='J1':
                rect(x,y,.03,10,10.2,12.42,'port',.42)
                for v in (y-2.54,y+2.54):
                    rect(x,v,10.65,9.6,4.92,3.4,'port',.34)
                    disc(x,v,14.01,1.86,.08,'void')
                    disc(x,v,14.10,1.56,.122,'silver')
                    rect(x,v,14.221,2.67,.375,.042,'socket',.02)
                    rect(x-5,v,3, .23,3.65,4.65,'void',.055)
                    rect(x-5.08,v,3.4,.10,3,1.1,'gold')
            elif r.startswith('F'): passive(x,y,3.2,1.6,.82,'ptc')
            else: strip(x,y,16)
    else:
        for n,m,span,pitch,x,y,axis,_ in data('quote/strip-map.csv'):
            strip(float(x),float(y),16 if m[0]=='M' else 7,axis=='horizontal')
        included={r for r,*_ in data('quote/unfitted/CPL.csv')}
        for r,role,x,y,group,pkg,v in data('placement.csv'):
            if r not in included:continue
            x,y=float(x),float(y)
            if r in ('J1','J2'): connectorC(x,y,-1 if r=='J1' else 1,0,False)
            elif r=='J3':
                rect(x,y,.15,7,14.65,13.55,'silver',.32)
                rect(x,y,13.68,6.27,13.78,.05,'void',.02)
                rect(x-1.91,y,13.74,1.92,11.89,.07,'socket',.02)
                for t in (-3.5,-1,1,3.5):rect(x-1.06,y+t,13.81,.38,.79,.05,'gold',.012)
                for t in (-3.2,3.2):rect(x+3.5,y+t,3,.08,1.68,5,'ink',0)
            elif r=='SW1':
                rect(x,y,.05,8.8,3.9,4,'silver',.18)
                rect(x,y,4.07,6.4,2.38,.07,'socket',.01)
                rect(x-1.4,y,4.12,2.77,2.18,2.97,'black',.12)
            elif r=='C50':
                rect(x,y,.04,5.24,5.24,.77,'socket')
                disc(x,y,.8,2.5,5,'alloy',44)
                label(x,y,5.82,'150',1.28)
            elif r in ('U1','U3','U4','U5','U6'):
                a=6 if r=='U1' else 4 if r=='U3' else 3
                rect(x,y,.09,a,a,.98,'black',.08)
                disc(x-a*.37,y+a*(.39 if r=='U1' else -.39),1.08,.154,.012,'ink')
                if r=='U1':label(x,y,1.082,'2514B',1.13,'ink')
            elif r.startswith('U') or r in ['D1','D2'] or r.startswith('Q'):
                if r in ['U24','U25','Q1','Q2']:chip(x,y,3.89,4.9,1.52,4,5.96,1.27)
                else:chip(x,y,1.61,2.87,1.06,3,3.04,.95)
            elif r.startswith('L'):
                rect(x,y,.09,6.87,6.42,3.19,'ink',.48)
                label(x,y,3.3,'2R2' if r=='L3' else '3R3',1.91,'black')
            elif r=='Y1':rect(x,y,.05,3.2,2.5,.85,'silver',.25)
            elif r in ('D5','D6'):passive(x,y,3.7,1.42,1.24,'black')
            else:
                a,b,h=((3.2,1.6,1.31) if '1206' in pkg else (2,1.25,.91) if '0805' in pkg else (1,.5,.43) if '0402' in pkg else (1.6,.81,.59))
                passive(x,y,a,b,h,'cap' if r[0]=='C' else 'red' if r[0]=='D' else 'socket',pkg.endswith('V'))
def module(x,y,s):
    # Removable DevKit envelope and representative package details.
    rect(x,y+s*6.175,9.55,25.4,53.6,1.6,'chip',.19)
    for t in (-1,1):
        rect(x+t*11.43,y,8.49,2.46,40.64,1.06,'socket',.1)
        for p in range(16):
            xx,yy=x+t*11.43,y+2.54*(p-7.5)
            disc(xx,yy,11.14,.79,.09,'solder',12)
            rect(xx,yy,11.20,.57,.57,.79,'alloy')
            rect(x+9.61*t,yy,11.15,.65,.18,.03,'legend',0)
    rect(x,y-14.51*s,11.15,18,25.48,.87,'green',.1)
    rect(x,y-11.48*s,12.02,17.77,18.68,2.11,'silver',.39)
    rect(x,y-11.48*s,14.12,15.98,16.7,.06,'alloy',.017)
    label(x,y-11.25*s,14.21,'ESP32-C5',2.37,'ink',pi if s<0 else 0)
    label(x,y-8.36*s,14.21,'DEVKIT',1.01,'ink',pi if s<0 else 0)
    for i in range(7):
        rect(x+(-6+i*2)*s,y-23.78*s,12.028,.48,3.65,.06,'gold',.01)
        if i<6:rect(x+(-5+i*2)*s,y-(22.20 if i%2 else 25.36)*s,12.028,2.43,.48,.06,'gold',.01)
    for t in (-1,1):
        for p in range(11): rect(x+9*t,y-(3.4+p*1.45)*s,11.61,.64,.75,.33,'alloy')
        connectorC(x+6*t,y+29.5*s,s,11.16)
        rect(x+t*6.2,y+21.63*s,11.18,4.6,3.9,1.24,'silver',.21)
        disc(x+t*6.2,y+21.63*s,12.44,1.33,1.16,'socket')
        for j in range(5):passive(x+t*6.7,y+s*(3.52+j*2.17),1.59,.86,.66,'cap' if j%2 else 'black',False,11.16)
    chip(x,y+7.4*s,3.99,5.2,1.4,5,5.94,1.04,11.18)
    rect(x,y+16*s,11.16,3.4,3.4,1.04,'legend')
    disc(x,y+16*s,12.21,1.22,.12,'yellow')
    for j in range(4):passive(x-3.8+2.48*j,y+.44*s,1.71,1,.43,'cap',False,11.16)
def loaded():
    for i in range(5):
        x=36+34*i if tag=='A4' else 21+32*i
        module(x,21.25,1)
        module(x,H-21.25,-1)
    if tag=='A4':
        for y in [22,138]:
            for z in (8.58,18.1):
                rect(11,y,z,21,17.8,1.6,'wio',.23)
                for i in range(7):
                    for side in (-1,1):
                        disc(11+(i-3)*2.54,y+7.62*side,z+1.6,.83,.21,'gold',16)
                        if z>16:disc(11+(i-3)*2.54,y+7.62*side,z+1.82,.54,.4,'silver',12)
            for side in (-1,1):rect(11,y+7.62*side,10.1,17.8,2.54,8,'socket')
            rect(11,y,10.25,16,12,2.21,'silver',.24)
            rect(13.5,y,19.72,10,10.3,1.15,'silver',.29)
            label(13.5,y,20.89,'XIAO',1.95)
            connectorC(3.55,y,-1,19.7,False)
            disc(6.55,y-5.42,19.75,1.21,.87,'gold')
        x,y=81.65,81.5
        rect(x,y,13.76,18,30,80,'navy',1.8)
        for z in (14.0,90.8):rect(x,y,z,18.38,30.38,3.1,'darkmetal',.81)
        for j in range(6):rect(x+8.94,y-10+4*j,19,.57,1.18,69,'ink',.18)
        for j in range(4):rect(x-5.25+3.5*j,y+14.95,21,.67,.29,66,'ink',.06)
        for t in (-1,1):disc(x,y+12*t,93.91,1.16,.22,'silver')
        disc(x,y,93.88,5.03,3.5,'gold',6)
        disc(x,y,97.38,3.71,4.73,'gold')
        disc(x,y,102.1,3.46,10.2,'socket')
        disc(x,y,112.29,1.75,57.65,'black')

def setup():
    global scene
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.render.engine='CYCLES'
    scene.cycles.samples=8
    scene.cycles.max_bounces=3
    scene.cycles.diffuse_bounces=1
    scene.cycles.glossy_bounces=2
    scene.cycles.use_denoising=True
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'
    scene.render.film_transparent=False
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.view_settings.exposure=.28
    world=bpy.data.worlds.new('Daylight')
    world.use_nodes=True
    world.node_tree.nodes['Background'].inputs[0].default_value=(.76,.838,.94,1)
    world.node_tree.nodes['Background'].inputs[1].default_value=.67
    scene.world=world
    for loc,powr,radius,col in [
        ((-130,-140,290),1070000,205,(1,.96,.9)),
        ((175,140,196),730000,164,(.82,.94,1)),
        ((-10,230,110),410000,132,(1,.93,.83))]:
        light=bpy.data.lights.new('Softbox','AREA')
        light.energy=powr
        light.color=col
        light.shape='DISK'
        light.size=radius
        ob=bpy.data.objects.new('Softbox',light)
        bpy.context.collection.objects.link(ob)
        ob.location=loc
        ob.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    cam=bpy.data.cameras.new('Studio')
    obj=bpy.data.objects.new('Studio',cam)
    bpy.context.collection.objects.link(obj)
    cam.type='ORTHO'
    cam.clip_end=1800
    scene.camera=obj
    paint()
    rect(W/2,H/2,-5.65,1350,1350,2.61,'floor',0)
def view(version,azimuth,altitude):
    flush()
    cam=scene.camera
    a=math.radians(azimuth)
    h=math.radians(altitude)
    d=Vector((cos(h)*sin(a),-cos(h)*cos(a),sin(h)))
    q=(-d).to_track_quat('-Z','Y')
    cam.rotation_euler=q.to_euler()
    basis=q.inverted()
    pts=[]
    for obj in scene.objects:
        if obj.type!='MESH' or obj.name.startswith('floor'):continue
        points=obj.data.vertices
        pts.extend(basis @ v.co for v in points)
    mnx=min(v.x for v in pts)
    mxx=max(v.x for v in pts)
    mny=min(v.y for v in pts)
    mxy=max(v.y for v in pts)
    focus=q@Vector(((mnx+mxx)/2,(mny+mxy)/2,0))
    cam.location=focus+d*570
    cam.data.ortho_scale=(mxx-mnx)*1.118
    aspect=(mxy-mny)/(mxx-mnx)
    if aspect>1:
        cam.data.ortho_scale*=aspect
    scene.render.resolution_x=1750
    scene.render.resolution_y=int(1750*aspect)
    scene.render.resolution_percentage=100
    scene.render.filepath=str(cache/(tag+'-'+version+'.png'))
    print('PCB rendering',scene.render.filepath,aspect,len(pts),flush=True)
    try:bpy.ops.render.render(write_still=True)
    except RuntimeError as ex:
        print('PCB denoise fallback',ex,flush=True)
        scene.cycles.use_denoising=False
        scene.cycles.samples=13
        bpy.ops.render.render(write_still=True)
for tag,W,H in [('P1',170,122),('A4',202,160)]:
    groups=defaultdict(lambda:([],[]))
    mats={}
    setup()
    board()
    fitted()
    view('fitted',-23 if tag=='P1' else 20,49)
    loaded()
    view('loaded',22 if tag=='P1' else -30,36 if tag=='P1' else 41)
