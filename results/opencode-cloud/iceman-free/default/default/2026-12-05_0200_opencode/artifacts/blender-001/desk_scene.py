import bpy, math, os

# 1) clear default scene
bpy.ops.wm.read_factory_settings(use_empty=True)

def ensure_collection(name):
    col = bpy.data.collections.get(name)
    if not col:
        col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(col)
    return col

scene_col = bpy.context.scene.collection

# materials (>=6 named)
def make_mat(name, color, rough=0.5, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = color
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metallic
    return m

mat_wood = make_mat('Wood', (0.45,0.28,0.12,1), rough=0.6)
mat_ceramic = make_mat('Ceramic', (0.9,0.9,0.92,1), rough=0.25)
mat_paper = make_mat('Paper', (0.95,0.93,0.86,1), rough=0.8)
mat_metal = make_mat('Metal', (0.8,0.8,0.82,1), rough=0.25, metallic=1.0)
mat_plant = make_mat('Plant', (0.15,0.45,0.18,1), rough=0.7)
mat_wall = make_mat('Wall', (0.75,0.75,0.78,1), rough=0.9)
mat_liquid = make_mat('Liquid', (0.2,0.08,0.03,1), rough=0.2)
mat_pencil = make_mat('PencilPaint', (0.9,0.6,0.1,1), rough=0.5)
mat_graphite = make_mat('Graphite', (0.1,0.1,0.1,1), rough=0.4, metallic=0.2)
mat_eraser = make_mat('Eraser', (0.9,0.4,0.5,1), rough=0.7)
mat_soil = make_mat('Soil', (0.2,0.12,0.07,1), rough=1.0)

def link_obj(obj):
    scene_col.objects.link(obj)

# 2) desk/table top + 4 legs
bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0,0.75))
top = bpy.context.active_object
top.name = 'DeskTop'
top.scale = (1.6, 0.8, 0.06)
bpy.ops.object.transform_apply(scale=True)
top.data.materials.append(mat_wood)
link_obj(top) if top.name not in scene_col.objects else None

leg_positions = [(-1.45,-0.65,0.35),(1.45,-0.65,0.35),(-1.45,0.65,0.35),(1.45,0.65,0.35)]
for i,(x,y,z) in enumerate(leg_positions, start=1):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x,y,z))
    leg=bpy.context.active_object
    leg.name=f'DeskLeg_{i}'
    leg.scale=(0.08,0.08,0.7)
    bpy.ops.object.transform_apply(scale=True)
    leg.data.materials.append(mat_wood)

# 4) floor plane and backdrop wall
bpy.ops.mesh.primitive_plane_add(size=10, location=(0,0,0))
floor=bpy.context.active_object; floor.name='Floor'
floor.data.materials.append(mat_wall)

bpy.ops.mesh.primitive_plane_add(size=10, location=(0,2,2))
wall=bpy.context.active_object; wall.name='BackdropWall'
wall.rotation_euler[0]=math.radians(90)
bpy.ops.object.transform_apply(rotation=True)
wall.data.materials.append(mat_wall)

# 3a) mug: body + handle + liquid surface
bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.25, location=(-0.7,-0.1,0.935))
mug=bpy.context.active_object; mug.name='MugBody'; mug.data.materials.append(mat_ceramic)
# hollow-ish look via inner cylinder cut not necessary; keep simple
bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.02, location=(-0.82,-0.1,0.94), rotation=(math.radians(90),0,0))
handle=bpy.context.active_object; handle.name='MugHandle'; handle.data.materials.append(mat_ceramic)
bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.01, location=(-0.7,-0.1,1.04))
liquid=bpy.context.active_object; liquid.name='MugLiquid'; liquid.data.materials.append(mat_liquid)

# 3b) notebook: cover + >=8 page layers/edges + bookmark
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.4,0.0,0.83))
cover=bpy.context.active_object; cover.name='NotebookCover'; cover.scale=(0.35,0.5,0.02)
bpy.ops.object.transform_apply(scale=True); cover.data.materials.append(mat_paper)
for i in range(8):
    z = 0.845 + i*0.006
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.4,0.0,z))
    p=bpy.context.active_object; p.name=f'NotebookPage_{i+1}'
    p.scale=(0.33,0.48,0.003)
    bpy.ops.object.transform_apply(scale=True); p.data.materials.append(mat_paper)
# bookmark
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.55,0.0,0.87))
bm=bpy.context.active_object; bm.name='Bookmark'; bm.scale=(0.03,0.55,0.002)
bpy.ops.object.transform_apply(scale=True)
mat_bookmark = make_mat('Bookmark', (0.8,0.1,0.1,1), rough=0.7)
bm.data.materials.append(mat_bookmark)

# 3c) pencil: body + sharpened wood tip + graphite tip + eraser end; >=3 materials
bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=0.6, location=(0.0,-0.35,0.83), rotation=(0,math.radians(90),0))
body=bpy.context.active_object; body.name='PencilBody'; body.data.materials.append(mat_pencil)
bpy.ops.mesh.primitive_cone_add(radius1=0.02, radius2=0.008, depth=0.08, location=(0.34,-0.35,0.83), rotation=(0,math.radians(90),0))
wood_tip=bpy.context.active_object; wood_tip.name='PencilWoodTip'; wood_tip.data.materials.append(mat_wood)
bpy.ops.mesh.primitive_cone_add(radius1=0.008, radius2=0.001, depth=0.04, location=(0.40,-0.35,0.83), rotation=(0,math.radians(90),0))
graph=bpy.context.active_object; graph.name='PencilGraphiteTip'; graph.data.materials.append(mat_graphite)
bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=0.04, location=(-0.32,-0.35,0.83), rotation=(0,math.radians(90),0))
eraser=bpy.context.active_object; eraser.name='PencilEraser'; eraser.data.materials.append(mat_eraser)

# 3d) desk lamp: base + arm/stand + lampshade + actual light source inside
bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.04, location=(1.0,0.2,0.83))
base=bpy.context.active_object; base.name='LampBase'; base.data.materials.append(mat_metal)
bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=0.7, location=(1.0,0.2,1.2))
arm=bpy.context.active_object; arm.name='LampArm'; arm.data.materials.append(mat_metal)
bpy.ops.mesh.primitive_cone_add(radius1=0.25, radius2=0.12, depth=0.3, location=(1.0,0.2,1.6))
shade=bpy.context.active_object; shade.name='LampShade'; shade.data.materials.append(mat_ceramic)
# actual light source inside shade
light_data = bpy.data.lights.new(name='LampLightData', type='POINT')
light_data.energy = 300
light_obj = bpy.data.objects.new(name='LampLight', object_data=light_data)
light_obj.location = (1.0,0.2,1.55)
scene_col.objects.link(light_obj)

# 3e) plant: pot + soil + >=3 leaves
bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.25, location=(-1.1,0.35,0.935))
pot=bpy.context.active_object; pot.name='PlantPot'; pot.data.materials.append(mat_ceramic)
bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.03, location=(-1.1,0.35,1.05))
soil=bpy.context.active_object; soil.name='PlantSoil'; soil.data.materials.append(mat_soil)
leaf_positions = [(-1.1,0.35,1.25), (-1.18,0.30,1.2), (-1.02,0.40,1.22), (-1.12,0.42,1.18)]
for i,(x,y,z) in enumerate(leaf_positions, start=1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(x,y,z))
    leaf=bpy.context.active_object; leaf.name=f'Leaf_{i}'
    leaf.scale=(0.5,0.5,1.6)
    bpy.ops.object.transform_apply(scale=True)
    leaf.data.materials.append(mat_plant)

# 6) Lighting: key, fill, rim/back
key_data=bpy.data.lights.new('KeyLight', type='AREA'); key_data.energy=800
key=bpy.data.objects.new('KeyLight', key_data); key.location=(3,-3,4); key.rotation_euler=(math.radians(55),0,math.radians(45))
scene_col.objects.link(key)
fill_data=bpy.data.lights.new('FillLight', type='AREA'); fill_data.energy=250
fill=bpy.data.objects.new('FillLight', fill_data); fill.location=(-3,-2,3); fill.rotation_euler=(math.radians(60),0,math.radians(-35))
scene_col.objects.link(fill)
rim_data=bpy.data.lights.new('RimLight', type='POINT'); rim_data.energy=500
rim=bpy.data.objects.new('RimLight', rim_data); rim.location=(-2,3,4)
scene_col.objects.link(rim)

# 7) Camera framed to show full desk composition
cam_data=bpy.data.cameras.new('Camera')
cam=bpy.data.objects.new('Camera', cam_data)
cam.location=(4.5,-4.5,3.2)
cam.rotation_euler=(math.radians(65),0,math.radians(45))
scene_col.objects.link(cam)
bpy.context.scene.camera = cam

# 8) Render settings
scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE'
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=50

# 9) Save outputs
out_dir = os.path.dirname(os.path.abspath(__file__))
blend_path = os.path.join(out_dir, 'desk_scene.blend')
png_path = os.path.join(out_dir, 'desk_scene.png')
bpy.ops.wm.save_as_mainfile(filepath=blend_path)
scene.render.filepath = png_path
bpy.ops.render.render(write_still=True)
print('DONE')
