import bpy, math, os, random
random.seed(42)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; col=scene.collection
def mat(name,color,rough=0.5,metallic=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=color
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metallic; return m
mat_bowl=mat('Bowl',(0.7,0.7,0.75,1),0.2,0.8)
mat_floor=mat('Floor',(0.5,0.5,0.5,1),0.8,0)
mat_ball=mat('Ball',(0.8,0.2,0.1,1),0.3,0.1)
# floor
bpy.ops.mesh.primitive_plane_add(size=10, location=(0,0,0))
floor=bpy.context.active_object; floor.name='Floor'; floor.data.materials.append(mat_floor)
bpy.ops.rigidbody.object_add(); floor.rigid_body.type='PASSIVE'
# bowl (simple hollow via boolean)
bpy.ops.mesh.primitive_uv_sphere_add(radius=2, location=(0,0,2))
bowl=bpy.context.active_object; bowl.name='Bowl'; bowl.data.materials.append(mat_bowl)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.8, location=(0,0,2.2))
inner=bpy.context.active_object; inner.name='BowlInner'
bool_mod=bowl.modifiers.new('Hole','BOOLEAN'); bool_mod.object=inner; bool_mod.operation='DIFFERENCE'
bpy.context.view_layer.objects.active=bowl; bowl.select_set(True)
bpy.ops.object.modifier_apply(modifier='Hole')
bpy.data.objects.remove(inner, do_unlink=True)
# cut top
bpy.ops.mesh.primitive_cube_add(size=4, location=(0,0,4.2))
cutter=bpy.context.active_object; cutter.name='Cutter'
bool2=bowl.modifiers.new('Cut','BOOLEAN'); bool2.object=cutter; bool2.operation='DIFFERENCE'
bpy.context.view_layer.objects.active=bowl; bowl.select_set(True)
bpy.ops.object.modifier_apply(modifier='Cut')
bpy.data.objects.remove(cutter, do_unlink=True)
bpy.ops.rigidbody.object_add(); bowl.rigid_body.type='PASSIVE'; bowl.rigid_body.collision_shape='MESH'
# 100 spheres
for i in range(100):
    x=random.uniform(-0.8,0.8); y=random.uniform(-0.8,0.8); z=3 + i*0.05
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(x,y,z))
    s=bpy.context.active_object; s.name=f'Sphere_{i+1}'; s.data.materials.append(mat_ball)
    bpy.ops.rigidbody.object_add(); s.rigid_body.type='ACTIVE'; s.rigid_body.collision_shape='SPHERE'
# bake
scene.frame_start=1; scene.frame_end=120
scene.rigidbody_world.point_cache.frame_end=120
bpy.ops.ptcache.bake_all(bake=True)
# camera & light
bpy.ops.object.camera_add(location=(6,-6,6), rotation=(math.radians(60),0,math.radians(45)))
cam=bpy.context.active_object; scene.camera=cam
ld=bpy.data.lights.new('Key','SUN'); ld.energy=3; lo=bpy.data.objects.new('Key',ld); lo.rotation_euler=(math.radians(50),0,math.radians(30)); col.objects.link(lo)
ld2=bpy.data.lights.new('Fill','POINT'); ld2.energy=500; lo2=bpy.data.objects.new('Fill',ld2); lo2.location=(-3,-2,5); col.objects.link(lo2)
ld3=bpy.data.lights.new('Rim','POINT'); ld3.energy=300; lo3=bpy.data.objects.new('Rim',ld3); lo3.location=(2,3,4); col.objects.link(lo3)
scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=50
out=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,'physics_scene.blend'))
scene.frame_set(120)
scene.render.filepath=os.path.join(out,'physics_scene.png')
bpy.ops.render.render(write_still=True)
print('DONE')
