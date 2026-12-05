import bpy, math, os, sys
import mathutils
argv = sys.argv
argv = argv[argv.index("--")+1:] if "--" in argv else []
blend, out = argv[0], argv[1]
bpy.ops.wm.open_mainfile(filepath=blend)
scene = bpy.context.scene
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
mins=[1e9,1e9,1e9]; maxs=[-1e9,-1e9,-1e9]
for o in scene.objects:
    if o.type not in {'MESH'}: continue
    for v in o.bound_box:
        w=o.matrix_world @ mathutils.Vector(v)
        for i in range(3): mins[i]=min(mins[i],w[i]); maxs[i]=max(maxs[i],w[i])
center=mathutils.Vector(((mins[0]+maxs[0])/2,(mins[1]+maxs[1])/2,(mins[2]+maxs[2])/2))
size=max(maxs[0]-mins[0], maxs[1]-mins[1], 50)
cam.location = center + mathutils.Vector((size*0.7, -size*0.9, size*0.8))
direction = center - cam.location
rot_quat = direction.to_track_quat('-Z','Y')
cam.rotation_euler = rot_quat.to_euler()
cam.data.lens = 50
light_data=bpy.data.lights.new(name="Sun", type='SUN')
light_data.energy=3
light=bpy.data.objects.new(name="Sun", object_data=light_data)
scene.collection.objects.link(light)
light.rotation_euler=(math.radians(50),math.radians(10),math.radians(35))
scene.render.engine='BLENDER_EEVEE'
scene.render.resolution_x=1600
scene.render.resolution_y=900
scene.render.filepath=out
scene.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
print('rendered', out)
