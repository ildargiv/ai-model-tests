import bpy, math, os
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene; col=scene.collection
def mat(name,color,rough=0.4,metallic=0.2):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=color
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metallic; return m
wood=mat('Wood',(0.45,0.28,0.12,1),0.6,0)
metal=mat('Metal',(0.8,0.8,0.85,1),0.25,1)
glass=mat('Glass',(0.8,0.9,1,0.2),0.1,0)
black=mat('BlackMat',(0.05,0.05,0.05,1),0.5,0.1)
red=mat('RedMat',(0.8,0.1,0.1,1),0.4,0.1)

# clock body
bpy.ops.mesh.primitive_cylinder_add(radius=1.2, depth=0.2, location=(0,0,0), rotation=(math.radians(90),0,0))
body=bpy.context.active_object; body.name='ClockBody'; body.data.materials.append(wood)
bpy.ops.mesh.primitive_cylinder_add(radius=1.05, depth=0.05, location=(0,-0.08,0), rotation=(math.radians(90),0,0))
face=bpy.context.active_object; face.name='ClockFace'; face.data.materials.append(mat('Face',(0.95,0.95,0.9,1),0.8,0))
# glass front
bpy.ops.mesh.primitive_cylinder_add(radius=1.0, depth=0.02, location=(0,-0.12,0), rotation=(math.radians(90),0,0))
g=bpy.context.active_object; g.name='Glass'; g.data.materials.append(glass)
# ticks and numbers as small objects
for i in range(12):
    ang=math.radians(i*30)
    x=0.85*math.sin(ang); z=0.85*math.cos(ang)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x,-0.11,z))
    t=bpy.context.active_object; t.name=f'Tick_{i+1}'; t.scale=(0.03,0.01,0.1 if i%3==0 else 0.06)
    bpy.ops.object.transform_apply(scale=True); t.data.materials.append(black)
# hands (hour, minute, second) - animated
def hand(name, length, width, zoff, rotz, material):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0,-0.14-zoff,length/2))
    h=bpy.context.active_object; h.name=name; h.scale=(width,0.01,length)
    bpy.ops.object.transform_apply(scale=True); h.data.materials.append(material)
    # pivot at center
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=(0,-0.14-zoff,0))
    pivot=bpy.context.active_object; pivot.name=name+'_Pivot'
    h.parent=pivot; h.matrix_parent_inverse=pivot.matrix_world.inverted()
    pivot.rotation_euler[1]=rotz
    return pivot
hour=hand('HourHand',0.5,0.06,0.0,math.radians(-300),black) # 10:00-ish
minute=hand('MinuteHand',0.75,0.04,0.01,math.radians(-60),black)
second=hand('SecondHand',0.85,0.015,0.02,math.radians(-180),red)
# simple gears behind
for i,(r,loc) in enumerate([(0.25,(0.2,0.12,-0.2)),(0.18,(-0.25,0.12,-0.1)),(0.12,(0.0,0.12,0.15))], start=1):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=0.03, location=loc, rotation=(math.radians(90),0,0))
    gear=bpy.context.active_object; gear.name=f'Gear_{i}'; gear.data.materials.append(metal)
# animation: rotate second hand
scene.frame_start=1; scene.frame_end=120
second.rotation_mode='XYZ'
second.keyframe_insert(data_path='rotation_euler', frame=1)
second.rotation_euler[1]=second.rotation_euler[1]-math.radians(360)
second.keyframe_insert(data_path='rotation_euler', frame=120)
try:
    action=second.animation_data.action
    curves=getattr(action,'fcurves',None)
    if curves is None:
        curves=[]
        slot=action.slots[0] if len(action.slots) else None
        for layer in action.layers:
            for strip in layer.strips:
                if slot:
                    cb=strip.channelbag(slot)
                    if cb: curves.extend(list(cb.fcurves))
    for fc in curves:
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
except Exception as e:
    print('anim skip',e)
# camera & lights
bpy.ops.object.camera_add(location=(0,-4,0), rotation=(math.radians(90),0,0))
cam=bpy.context.active_object; scene.camera=cam
ld=bpy.data.lights.new('Key','AREA'); ld.energy=500; lo=bpy.data.objects.new('Key',ld); lo.location=(2,-3,2); lo.rotation_euler=(math.radians(70),0,math.radians(30)); col.objects.link(lo)
ld2=bpy.data.lights.new('Fill','POINT'); ld2.energy=300; lo2=bpy.data.objects.new('Fill',ld2); lo2.location=(-2,-2,1); col.objects.link(lo2)
ld3=bpy.data.lights.new('Rim','POINT'); ld3.energy=400; lo3=bpy.data.objects.new('Rim',ld3); lo3.location=(0,2,2); col.objects.link(lo3)
scene.render.engine='BLENDER_EEVEE'; scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=50
out=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,'clock_scene.blend'))
scene.render.filepath=os.path.join(out,'clock_scene.png')
bpy.ops.render.render(write_still=True)
print('DONE')


