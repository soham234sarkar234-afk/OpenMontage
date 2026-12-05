#!/usr/bin/env python3
"""Render a small library of original stylized 3D salon-business scenes with Blender.
All geometry is procedural; no paid model/video API or unlicensed footage is used.
"""
import bpy, math, os
from mathutils import Vector

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
OUT=os.path.join(ROOT,"remotion-composer","public","salon-3d")
os.makedirs(OUT,exist_ok=True)

PALETTES={
 "hook":("#0E7490","#F59E0B","#F472B6"),
 "market":("#2563EB","#F97316","#22C55E"),
 "location":("#0F766E","#FACC15","#FB7185"),
 "budget":("#7C3AED","#FBBF24","#38BDF8"),
 "expenses":("#EA580C","#FACC15","#14B8A6"),
 "revenue":("#15803D","#F59E0B","#38BDF8"),
 "scenarios":("#DB2777","#F97316","#22C55E"),
 "hairstyle":("#9333EA","#F472B6","#22D3EE"),
 "booking":("#0369A1","#FBBF24","#A3E635"),
 "marketing":("#BE123C","#F59E0B","#38BDF8"),
 "analytics":("#4F46E5","#34D399","#FBBF24"),
 "surprise":("#0F766E","#FB923C","#A78BFA"),
 "risks":("#334155","#F87171","#FACC15"),
 "cta":("#1D4ED8","#F59E0B","#34D399"),
}

def mat(name,color,metal=0.0,rough=.42):
 m=bpy.data.materials.new(name); m.diffuse_color=(*tuple(int(color[i:i+2],16)/255 for i in (1,3,5)),1)
 m.use_nodes=True
 bs=m.node_tree.nodes.get("Principled BSDF"); bs.inputs["Base Color"].default_value=m.diffuse_color
 bs.inputs["Metallic"].default_value=metal; bs.inputs["Roughness"].default_value=rough
 return m

def assign(obj,m):
 if m: obj.data.materials.append(m)
 return obj

def cube(name,loc,scale,m,bevel=.08):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); assign(o,m)
 if bevel:
  mod=o.modifiers.new("Soft bevel","BEVEL"); mod.width=bevel; mod.segments=3
  o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
 return o

def cyl(name,loc,radius,depth,m,vertices=32,rot=None):
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=loc,rotation=rot or (0,0,0))
 o=bpy.context.object; o.name=name; assign(o,m); bevel=o.modifiers.new("Edge softness","BEVEL"); bevel.width=.035; bevel.segments=2
 o.modifiers.new("Weighted normals","WEIGHTED_NORMAL"); return o

def sphere(name,loc,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=1,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; assign(o,m); bpy.ops.object.shade_smooth(); return o

def text3d(body,loc,size,m,rot=(math.radians(90),0,0)):
 cu=bpy.data.curves.new("3D label","FONT"); cu.body=body; cu.size=size; cu.extrude=.012; cu.bevel_depth=.003
 ob=bpy.data.objects.new(body,cu); bpy.context.collection.objects.link(ob); ob.location=loc; ob.rotation_euler=rot; assign(ob,m); return ob

def point_camera(cam,target):
 cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()

def setup(kind):
 bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
 for datablocks in (bpy.data.meshes,bpy.data.curves,bpy.data.materials,bpy.data.cameras,bpy.data.lights):
  pass
 a,b,c=[mat(kind+"_"+str(i),v,metal=.18 if i==1 else .02) for i,v in enumerate(PALETTES[kind])]
 dark=mat("Deep navy","#101B2C"); cream=mat("Warm ivory","#FFF1D6"); steel=mat("Brushed steel","#A9BBCB",.75,.22)
 floor=mat("Floor "+kind,PALETTES[kind][0])
 cube("Stage floor",(0,0,-.22),(16,12,.4),dark,.12)
 # gradient-like colored backdrop panels
 cube("Color panel",(0,3,3),(16,.3,7),floor,.12)
 world=bpy.context.scene.world or bpy.data.worlds.new("World"); bpy.context.scene.world=world
 world.use_nodes=True; world.node_tree.nodes["Background"].inputs[0].default_value=(.018,.028,.055,1); world.node_tree.nodes["Background"].inputs[1].default_value=.45
 bpy.ops.object.camera_add(location=(8,-12,8)); cam=bpy.context.object; cam.data.lens=45; point_camera(cam,(0,0,1.4)); bpy.context.scene.camera=cam
 for loc,power,size,color in [((1,-6,9),1700,7,(.72,.84,1)),((-7,-1,5),1100,6,(1,.48,.22)),((5,5,7),1900,5,(.28,.75,1))]:
  bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object; l.data.energy=power; l.data.shape="DISK"; l.data.size=size; l.data.color=color; point_camera(l,(0,0,1))
 sc=bpy.context.scene; sc.render.engine="BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"
 sc.eevee.taa_render_samples=48 if hasattr(sc,"eevee") else 16
 sc.render.resolution_x=1280; sc.render.resolution_y=720; sc.render.resolution_percentage=100
 sc.render.image_settings.file_format="PNG"; sc.render.film_transparent=False
 sc.view_settings.view_transform="AgX"
 return cam,a,b,c,dark,cream,steel

def chair(x,y,a,steel,dark):
 cyl("Chair base",(x,y,.18),.58,.18,steel)
 cyl("Chair stem",(x,y,.75),.13,1.0,steel)
 cube("Chair seat",(x,y,1.35),(1.5,1.15,.28),a,.16)
 cube("Chair back",(x,y+.48,2.05),(1.5,.28,1.45),dark,.18)
 cube("Headrest",(x,y+.48,2.88),(.52,.3,.28),a,.12)
 for side in (-1,1): cube("Arm rest",(x+side*.82,y,1.75),(.18,1.0,.18),steel,.08)

def person(x,y,a,b,cream,dark):
 # intentionally stylized toy-like 3D human, not a realistic identity
 cyl("Leg L",(x-.2,y,.58),.13,1.05,dark); cyl("Leg R",(x+.2,y,.58),.13,1.05,dark)
 cube("Torso",(x,y,1.55),(.72,.42,1.05),a,.2)
 sphere("Head",(x,y,2.45),(.42,.39,.48),cream)
 sphere("Hair",(x,y-.02,2.75),(.44,.4,.22),dark)
 for side in (-1,1):
  arm=cyl("Arm",(x+side*.52,y,1.6),.12,.85,b,rot=(0,side*.4,0))
 return

def salon_set(kind,a,b,c,dark,cream,steel):
 # storefront-like room with distinct colored fixtures
 cube("Back wall",(0,2,2.7),(10,.25,5.5),a,.08)
 cube("Front counter",(-2,-.6,1),(2.5,.9,1.8),b,.14)
 cube("Counter top",(-2,-.6,1.95),(2.7,1.0,.16),cream,.06)
 for x in (-2.5,-.8):
  cube("Mirror frame",(x,1.82,3.15),(1.2,.18,1.8),steel,.1)
  cube("Mirror glass",(x,1.70,3.15),(1.0,.05,1.6),cream,.04)
  chair(x,-1.3,a,steel,dark)
 for i in range(5):
  cube("Shelf bottle",(-3.6+i*.45,1.25,2.0),(.22,.22,.5),[a,b,c][i%3],.07)
 cyl("Ceiling pendant",(2,0,4.9),.22,.55,b)
 sphere("Pendant glow",(2,0,4.58),(.34,.34,.18),cream)
 person(1.7,-1.1,c,b,cream,dark)

def render(kind,variant):
 cam,a,b,c,dark,cream,steel=setup(kind)
 sc=bpy.context.scene
 if kind in ("hook","cta","risks"):
  salon_set(kind,a,b,c,dark,cream,steel)
  if kind=="hook": text3d("SALON",( -1.0,2.15,4.1),.55,cream)
  if kind=="cta":
   for i,(label,col) in enumerate([("BUDGET",a),("CHECKLIST",b),("PLAN",c)]):
    cube("Report card",(2.2+i*.12,-.2+i*.15,1.0+i*.9),(2.0,.18,1.25),col,.12)
    text3d(label,(1.55+i*.12,-.32+i*.15,1.0+i*.9),.22,dark)
 elif kind=="market":
  for i in range(9):
   x=(i%3-1)*2.7; y=(i//3)*1.8-.8
   cube("Shop plinth",(x,y,.25),(1.9,1.35,.5),dark,.12)
   cube("Shop body",(x,y,1.25),(1.55,1.0,1.55),[a,b,c][i%3],.1)
   cube("Shop awning",(x,y-.08,2.12),(1.8,1.2,.18),cream,.06)
   text3d("SALON",(x-.5,y-.62,1.35),.2,dark)
  text3d("INDIA'S SALON MARKET",(-4.3,2.1,4.1),.42,cream)
 elif kind=="location":
  cube("Map base",(0,0,.12),(8,6,.25),cream,.12)
  for i in range(8):
   x=-3.1+(i%4)*2.05; y=-1.8+(i//4)*3.2
   cube("City block",(x,y,.55),(1.4,1.35,.65),[a,b,c][i%3],.08)
   cyl("Map pin",(x,y,1.25),.22,.6,b,vertices=16)
  for x in (-3,0,3): cyl("Footfall node",(x,-.2,1.2),.17,.5,a)
  text3d("LOCATION MATTERS",(-3.2,2.45,2.3),.4,dark)
 elif kind=="budget":
  salon_set(kind,a,b,c,dark,cream,steel)
  for i in range(6):
   cyl("Coin stack",(-3.4+i*1.25,-2.6,.25+i*.16),.34,.16,[a,b,c][i%3],vertices=48)
  text3d("₹2–4 LAKH",(-2.7,-2.0,2.2),.58,cream)
 elif kind in ("expenses","revenue","scenarios","analytics"):
  vals={"expenses":[2.3,1.8,1.1,.7],"revenue":[3.0,1.8,1.1],"scenarios":[.9,1.8,3.0],"analytics":[1.2,2.5,1.7,3.1]}[kind]
  labels={"expenses":["RENT","STAFF","STOCK","OTHER"],"revenue":["SALES","COSTS","LEFT"],"scenarios":["7 / DAY","12 / DAY","18 / DAY"],"analytics":["SERVICE","VISITS","STOCK","TIME"]}[kind]
  for i,h in enumerate(vals):
   x=(i-(len(vals)-1)/2)*1.8
   cube("3D data column",(x,0,h/2),(1.0,1.05,h),[a,b,c,cream][i%4],.1)
   cyl("Column cap",(x,0,h),.52,.1,[a,b,c,cream][i%4],vertices=48)
   text3d(labels[i],(x-.55,-.72,.25),.22,cream)
  text3d({"expenses":"MONTHLY COSTS","revenue":"REVENUE MODEL","scenarios":"CUSTOMER SCENARIOS","analytics":"BUSINESS SIGNALS"}[kind],(-3.6,2.1,4.0),.42,cream)
 elif kind in ("hairstyle","booking","marketing"):
  cube("Phone body",(0,0,1.7),(2.2,.4,3.9),dark,.28)
  cube("Phone screen",(0,-.24,1.75),(1.9,.06,3.5),cream,.15)
  cube("Screen header",(0,-.29,3.05),(1.55,.04,.48),a,.08)
  for i in range(3):
   cube("App card",(0,-.34,2.35-i*.82),(1.45,.06,.55),[b,c,a][i],.08)
  if kind=="hairstyle":
   sphere("Preview head",(2.4,.3,2.1),(.7,.55,.85),cream); sphere("Hair",(2.4,.25,2.72),(.72,.58,.3),dark)
   text3d("STYLE PREVIEW",(-3.4,2.0,4.1),.4,cream)
  elif kind=="booking":
   for i in range(3): cyl("Time slot",(2.4,-.2,1+i*.8),.3,.16,[a,b,c][i],vertices=32)
   text3d("BOOK A SLOT",(-3.1,2.0,4.1),.4,cream)
  else:
   for i in range(3): cube("Poster tile",(2.5+i*.45,.2+i*.1,1+i*.85),(.8,.18,.9),[a,b,c][i],.1)
   text3d("LOCAL CAMPAIGN",(-3.6,2.0,4.1),.4,cream)
 elif kind=="surprise":
  cyl("Radar base",(0,0,.25),2.4,.4,a,vertices=64)
  for r in (1.8,1.25,.7): cyl("Radar ring",(0,0,.5),r,.06,cream,vertices=64)
  cube("Radar sweep",(0,0,1.0),(.12,2.2,.08),b,.03)
  for x,y in [(-1.2,.7),(.8,1.2),(1.4,-.6),(-.7,-1.2)]: sphere("Demand signal",(x,y,.9),(.18,.18,.18),c)
  text3d("FIND THE GAP",(-2.5,2.1,3.7),.5,cream)
 # Camera composition differs by topic; animate-like depth from perspective and shadow.
 angles=[(7.8,-11.8,7.0),(-8.8,-10.5,6.6),(0.0,-14.0,9.2)]
 cam.location=angles[variant]
 if kind in ("market","location"): cam.location=[(8,-13,9),(-9,-11,7),(0,-15,10)][variant]
 if kind in ("expenses","revenue","scenarios","analytics","budget"): cam.location=[(6,-12,7.8),(-7,-11,6.2),(0,-14,9.5)][variant]
 point_camera(cam,(0,0,1.35))
 sc.render.filepath=os.path.join(OUT,f"{kind}-{variant+1}.png")
 sc.render.image_settings.file_format="PNG"
 bpy.ops.render.render(write_still=True)
 print("Rendered",kind,sc.render.filepath)

for name in PALETTES:
 for variant in range(3): render(name,variant)
