"""Render preview screenshots of the exported Yoshkar-Ola city.blend.

Run:  blender -b build/city.blend -P scripts/render_scene.py
Writes screenshot.png (district overview) and screenshot_tower.png
(Spasskaya Tower close-up) next to the .blend.
Cycles CPU is used because EEVEE needs a GPU context in background mode.
"""
import math
import os

import bpy
from mathutils import Vector

OUT_DIR = os.path.dirname(bpy.data.filepath)


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def setup_common():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 24
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1000
    scene.render.film_transparent = False
    world = bpy.data.worlds.new("PreviewWorld") if not bpy.data.worlds else bpy.data.worlds[0]
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.62, 0.72, 0.80, 1.0)
        bg.inputs[1].default_value = 1.0
    # sun
    sun_data = bpy.data.lights.new("PreviewSun", "SUN")
    sun_data.energy = 3.0
    sun = bpy.data.objects.new("PreviewSun", sun_data)
    bpy.context.scene.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(50), 0, math.radians(35))
    # camera
    cam_data = bpy.data.cameras.new("PreviewCam")
    cam_data.lens = 35
    cam = bpy.data.objects.new("PreviewCam", cam_data)
    bpy.context.scene.collection.objects.link(cam)
    scene.camera = cam
    return scene, cam


def bounds():
    xs, ys, zs = [], [], []
    for ob in bpy.data.collections["Buildings"].all_objects:
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            xs.append(w.x)
            ys.append(w.y)
            zs.append(w.z)
    return (min(xs), max(xs)), (min(ys), max(ys)), (min(zs), max(zs))


def render(scene, cam, out, loc, target, lens=35):
    cam.location = Vector(loc)
    cam.data.lens = lens
    look_at(cam, target)
    scene.render.filepath = os.path.join(OUT_DIR, out)
    bpy.ops.render.render(write_still=True)
    print("wrote", scene.render.filepath)


scene, cam = setup_common()
(x0, x1), (y0, y1), (z0, z1) = bounds()
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
span = max(x1 - x0, y1 - y0)
print(f"buildings bounds x[{x0:.1f},{x1:.1f}] y[{y0:.1f},{y1:.1f}] z[{z0:.1f},{z1:.1f}]")

# overview: from the south-west, high enough to read the district
render(scene, cam, "screenshot.png",
       (cx - span * 0.9, cy - span * 1.1, span * 0.9 + 60),
       (cx, cy, 0), lens=32)

# Spasskaya Tower: the origin is the tower, it is ~46 m tall
render(scene, cam, "screenshot_tower.png",
       (22, -38, 34), (0, 0, 20), lens=40)
