#!/usr/bin/env python3
"""
BLENDER-002 - Mechanical wall clock (bpy, animated)

Run with:
    blender --background --factory-startup --python mechanical_clock.py

Builds a wall clock with a round case, back plate, glass front, 12 hour markers,
numbers 12/3/6/9, three hands (10:10:30 at frame 1), an open dial showing three
interlocking gears on shafts, and animates the hands (second hand = 1 turn per
60 frames, minute/hour hands consistent with real clock ratios).

Deterministic: no randomness. Standard bpy / mathutils only.
"""

import math
import os

import bpy
from mathutils import Euler, Vector

try:
    OUT_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:  # pragma: no cover - defensive
    OUT_DIR = os.getcwd()

CLOCK_CENTER = Vector((0.0, 0.0, 1.55))
CLOCK_RADIUS = 0.50
FPS = 24
FRAME_START = 1
FRAME_END = 240

# Time displayed at frame 1
HOURS, MINUTES, SECONDS = 10, 10, 30


# ---------------------------------------------------------------------------
# Generic helpers
# ---------------------------------------------------------------------------
def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for collection in (bpy.data.meshes, bpy.data.materials, bpy.data.lights,
                       bpy.data.cameras, bpy.data.curves):
        for block in list(collection):
            if block.users == 0:
                collection.remove(block)


def make_mat(name, color, metallic=0.0, roughness=0.5, transmission=0.0,
             ior=1.45):
    mat = bpy.data.materials.new(name)
    try:
        mat.use_nodes = True
    except Exception:
        pass
    node_tree = mat.node_tree
    bsdf = node_tree.nodes.get("Principled BSDF") if node_tree else None
    if bsdf is None and node_tree is not None:
        bsdf = node_tree.nodes.new("ShaderNodeBsdfPrincipled")
        out = node_tree.nodes.get("Material Output")
        if out is None:
            out = node_tree.nodes.new("ShaderNodeOutputMaterial")
        node_tree.links.new(bsdf.outputs[0], out.inputs[0])

    def set_input(names, value):
        for input_name in names:
            if input_name in bsdf.inputs:
                bsdf.inputs[input_name].default_value = value
                return

    set_input(["Base Color"], (color[0], color[1], color[2], 1.0))
    set_input(["Metallic"], metallic)
    set_input(["Roughness"], roughness)
    set_input(["IOR"], ior)
    if transmission:
        set_input(["Transmission Weight", "Transmission"], transmission)
        set_input(["Alpha"], 0.25)
    return mat


def _finish(obj, name, mat):
    obj.name = name
    if mat is not None:
        obj.data.materials.append(mat)
    return obj


def add_cube(name, location, scale, mat, rotation=(0.0, 0.0, 0.0)):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.scale = scale
    return _finish(obj, name, mat)


def add_cylinder(name, location, radius, depth, mat, rotation=(0.0, 0.0, 0.0),
                 vertices=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius,
                                       depth=depth, location=location,
                                       rotation=rotation)
    return _finish(bpy.context.active_object, name, mat)


def add_torus(name, location, major_radius, minor_radius, mat,
              rotation=(0.0, 0.0, 0.0), major_segments=96, minor_segments=16):
    bpy.ops.mesh.primitive_torus_add(major_segments=major_segments,
                                    minor_segments=minor_segments,
                                    major_radius=major_radius,
                                    minor_radius=minor_radius,
                                    location=location)
    obj = bpy.context.active_object
    obj.rotation_euler = rotation
    return _finish(obj, name, mat)


def add_text(name, body, location, size, mat, extrude=0.004):
    curve = bpy.data.curves.new(name, type='FONT')
    curve.body = body
    curve.size = size
    curve.align_x = 'CENTER'
    curve.align_y = 'CENTER'
    curve.extrude = extrude
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (math.pi / 2.0, 0.0, 0.0)  # face -Y (towards camera)
    if mat is not None:
        obj.data.materials.append(mat)
    return obj


def add_annulus(name, r_out, r_in, location, mat, segments=96, rotation=(0.0, 0.0, 0.0)):
    """Flat ring mesh (solidified later), lying in XY before rotation."""
    verts, faces = [], []
    for i in range(segments):
        a = 2.0 * math.pi * i / segments
        verts.append((r_out * math.cos(a), r_out * math.sin(a), 0.0))
        verts.append((r_in * math.cos(a), r_in * math.sin(a), 0.0))
    for i in range(segments):
        j = (i + 1) % segments
        faces.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = rotation
    obj.data.materials.append(mat)
    solidify = obj.modifiers.new("Solidify", 'SOLIDIFY')
    solidify.thickness = 0.015
    solidify.offset = 0.0
    return obj


def add_gear(name, teeth, r_root, r_tip, thickness, location, mat):
    """Gear with real teeth, built directly in the XZ plane (axis along Y)."""
    step = 2.0 * math.pi / teeth
    profile = []
    for i in range(teeth):
        a = i * step
        profile.append((r_root, a + 0.00 * step))
        profile.append((r_tip, a + 0.18 * step))
        profile.append((r_tip, a + 0.42 * step))
        profile.append((r_root, a + 0.60 * step))
    n = len(profile)
    half = thickness / 2.0
    verts = [(r * math.sin(a), -half, r * math.cos(a)) for r, a in profile]
    verts += [(r * math.sin(a), half, r * math.cos(a)) for r, a in profile]
    faces = [list(range(n - 1, -1, -1)), list(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.data.materials.append(mat)
    return obj


def point_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


# ---------------------------------------------------------------------------
# Clock
# ---------------------------------------------------------------------------
def build_materials():
    return {
        "wood": make_mat("DarkWood", (0.16, 0.07, 0.03), roughness=0.55),
        "dial": make_mat("Dial", (0.90, 0.86, 0.75), roughness=0.35),
        "brass": make_mat("Brass", (0.75, 0.55, 0.18), metallic=1.0, roughness=0.25),
        "glass": make_mat("Glass", (0.90, 0.95, 1.00), roughness=0.02,
                          transmission=1.0, ior=1.45),
        "steel": make_mat("Steel", (0.55, 0.56, 0.60), metallic=1.0, roughness=0.3),
        "ink": make_mat("Ink", (0.02, 0.02, 0.02), roughness=0.4),
        "red": make_mat("Hand_Red", (0.60, 0.03, 0.03), roughness=0.4),
        "wall": make_mat("Wall_Warm", (0.20, 0.16, 0.12), roughness=0.9),
    }


def build_clock_body(mats):
    cx, cz = CLOCK_CENTER.x, CLOCK_CENTER.z
    # Back plate
    add_cylinder("Clock_BackPlate", (cx, 0.06, cz), CLOCK_RADIUS, 0.03,
                 mats["wood"], rotation=(math.pi / 2.0, 0.0, 0.0), vertices=96)
    # Case ring
    add_torus("Clock_Case", (cx, -0.01, cz), CLOCK_RADIUS, 0.05, mats["wood"],
              rotation=(math.pi / 2.0, 0.0, 0.0))
    # Open dial ring (the mechanism stays visible through the middle)
    add_annulus("Clock_Dial", 0.47, 0.30, (cx, 0.0, cz), mats["dial"],
                rotation=(math.pi / 2.0, 0.0, 0.0))
    # Glass front
    add_cylinder("Clock_Glass", (cx, -0.055, cz), 0.46, 0.006, mats["glass"],
                 rotation=(math.pi / 2.0, 0.0, 0.0), vertices=96)

    # 12 hour markers
    for i in range(12):
        angle = math.radians(i * 30.0)
        x = cx + 0.425 * math.sin(angle)
        z = cz + 0.425 * math.cos(angle)
        add_cube("Hour_Marker_%02d" % (i + 1), (x, -0.012, z),
                 (0.012, 0.008, 0.055), mats["brass"], rotation=(0.0, angle, 0.0))

    # Numbers 12 / 3 / 6 / 9
    for label, angle_deg in (("12", 0.0), ("3", 90.0), ("6", 180.0), ("9", 270.0)):
        angle = math.radians(angle_deg)
        x = cx + 0.36 * math.sin(angle)
        z = cz + 0.36 * math.cos(angle)
        add_text("Number_%s" % label, label, (x, -0.012, z), 0.10, mats["ink"])


def build_hands(mats):
    """Hands whose origin is the clock centre, so rotating about Y works."""
    cx, cz = CLOCK_CENTER.x, CLOCK_CENTER.z
    specs = [
        ("Hand_Hour", 0.28, 0.036, 0.012, -0.022, mats["brass"]),
        ("Hand_Minute", 0.40, 0.026, 0.010, -0.032, mats["steel"]),
        ("Hand_Second", 0.44, 0.012, 0.008, -0.042, mats["red"]),
    ]
    hands = {}
    for name, length, width, thick, y, mat in specs:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.0))
        obj = bpy.context.active_object
        obj.name = name
        obj.scale = (width, thick, length)
        obj.data.transform(__import__("mathutils").Matrix.Translation((0.0, 0.0, 0.5)))
        obj.location = (cx, y, cz)
        obj.data.materials.append(mat)
        hands[name] = obj
    # Center pin / cap
    add_cylinder("Center_Pin", (cx, -0.030, cz), 0.018, 0.04, mats["brass"],
                 rotation=(math.pi / 2.0, 0.0, 0.0), vertices=32)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.022,
                                        location=(cx, -0.052, cz))
    cap = bpy.context.active_object
    cap.name = "Center_Cap"
    cap.data.materials.append(mats["brass"])
    return hands


def build_mechanism(mats):
    cx, cz = CLOCK_CENTER.x, CLOCK_CENTER.z
    # Gear specs: (name, teeth, r_root, r_tip)
    gears = [
        ("Gear_A", 18, 0.115, 0.135),
        ("Gear_B", 12, 0.075, 0.092),
        ("Gear_C", 10, 0.060, 0.075),
    ]
    pitch = {name: (r_root + r_tip) / 2.0 for name, _t, r_root, r_tip in gears}

    positions = {}
    positions["Gear_A"] = Vector((cx - 0.07, 0.02, cz - 0.05))
    angle_ab = math.radians(30.0)
    positions["Gear_B"] = positions["Gear_A"] + Vector(
        (math.sin(angle_ab) * (pitch["Gear_A"] + pitch["Gear_B"]), 0.0,
         math.cos(angle_ab) * (pitch["Gear_A"] + pitch["Gear_B"])))
    angle_bc = math.radians(-60.0)
    positions["Gear_C"] = positions["Gear_B"] + Vector(
        (math.sin(angle_bc) * (pitch["Gear_B"] + pitch["Gear_C"]), 0.0,
         math.cos(angle_bc) * (pitch["Gear_B"] + pitch["Gear_C"])))

    gear_mats = {"Gear_A": mats["brass"], "Gear_B": mats["steel"],
                 "Gear_C": mats["brass"]}
    for name, teeth, r_root, r_tip in gears:
        add_gear(name, teeth, r_root, r_tip, 0.02, positions[name], gear_mats[name])
        hub = add_cylinder(name + "_Hub", positions[name], 0.02, 0.05,
                           gear_mats[name], rotation=(math.pi / 2.0, 0.0, 0.0),
                           vertices=24)
        # Shaft / axle through the gear
        add_cylinder(name + "_Shaft", (positions[name].x, 0.01, positions[name].z),
                     0.010, 0.10, mats["steel"],
                     rotation=(math.pi / 2.0, 0.0, 0.0), vertices=16)
        print("MECHANISM:", name, "teeth=%d" % teeth, "center=(%.3f, %.3f)"
              % (positions[name].x, positions[name].z))


def animate_hands(hands):
    scene = bpy.context.scene
    scene.frame_start = FRAME_START
    scene.frame_end = FRAME_END
    scene.render.fps = FPS
    try:
        bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    except Exception as exc:  # pragma: no cover - defensive
        print("WARN: preference not set:", exc)

    # Exact pose at 10:10:30
    hour_deg = (((HOURS % 12) + MINUTES / 60.0 + SECONDS / 3600.0) / 12.0) * 360.0
    minute_deg = ((MINUTES + SECONDS / 60.0) / 60.0) * 360.0
    second_deg = (SECONDS / 60.0) * 360.0
    print("POSE frame 1: hour=%.2f deg, minute=%.2f deg, second=%.2f deg"
          % (hour_deg, minute_deg, second_deg))

    def key_hand(obj, start_deg, deg_per_frame, frames):
        for frame in frames:
            delta = (frame - FRAME_START) * deg_per_frame
            obj.rotation_euler = (0.0, math.radians(start_deg + delta), 0.0)
            obj.keyframe_insert(data_path="rotation_euler", index=1, frame=frame)

    # Second hand: exactly one full turn every 60 frames
    second_frames = [1, 61, 121, 181, 241]
    for frame in second_frames:
        turns = (frame - FRAME_START) / 60.0
        obj = hands["Hand_Second"]
        obj.rotation_euler = (0.0, math.radians(second_deg) + turns * 2.0 * math.pi, 0.0)
        obj.keyframe_insert(data_path="rotation_euler", index=1, frame=frame)

    # Minute hand: 360 deg per 60 minutes of clock time (60 frames = 1 minute)
    key_hand(hands["Hand_Minute"], minute_deg, 360.0 / 3600.0, [1, 241])
    # Hour hand: 360 deg per 12 hours
    key_hand(hands["Hand_Hour"], hour_deg, 360.0 / 43200.0, [1, 241])

    # Force LINEAR interpolation so hand speeds stay constant and consistent.
    # Blender 5.x uses layered actions, so walk both the legacy and new API.
    def action_fcurves(action):
        try:
            legacy = list(action.fcurves)
            if legacy:
                return legacy
        except Exception:
            pass
        curves = []
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    curves.extend(bag.fcurves)
        return curves

    for name in ("Hand_Hour", "Hand_Minute", "Hand_Second"):
        obj = hands[name]
        if obj.animation_data and obj.animation_data.action:
            for fc in action_fcurves(obj.animation_data.action):
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'
                fc.update()

    scene.frame_set(1)
    for name in ("Hand_Hour", "Hand_Minute", "Hand_Second"):
        obj = hands[name]
        try:
            fcurves = obj.animation_data.action.fcurves
            nkeys = sum(len(fc.keyframe_points) for fc in fcurves)
        except Exception:
            nkeys = "n/a"
        print("ANIM:", name, "keys=%s" % nkeys,
              "frame1_rot_y=%.2f deg" % math.degrees(obj.rotation_euler.y))


def setup_scene(mats):
    # Wall behind the clock
    add_cube("Backdrop_Wall", (0.0, 0.40, 1.55), (5.0, 0.10, 5.0), mats["wall"])

    # World: intentionally dark blue, not the default gray
    world = bpy.data.worlds.new("ClockWorld")
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background is not None:
        background.inputs[0].default_value = (0.02, 0.03, 0.05, 1.0)
        background.inputs[1].default_value = 0.8
    bpy.context.scene.world = world

    # Lights (>= 2)
    def area(name, loc, energy, color, size, target):
        data = bpy.data.lights.new(name, type='AREA')
        data.energy = energy
        data.color = color
        data.size = size
        obj = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(obj)
        obj.location = loc
        point_at(obj, target)

    area("Light_Key", (1.5, -1.8, 2.4), 220.0, (1.0, 0.93, 0.82), 1.2,
         (0.0, 0.0, 1.6))
    area("Light_Fill", (-1.7, -1.3, 1.0), 90.0, (0.70, 0.82, 1.0), 2.0,
         (0.0, 0.0, 1.5))

    # Camera framed on the clock face
    cam_data = bpy.data.cameras.new("Camera")
    cam_data.lens = 70.0
    cam_data.clip_start = 0.05
    cam_data.clip_end = 100.0
    cam_obj = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = (0.28, -2.9, 1.62)
    point_at(cam_obj, (0.0, 0.0, 1.55))
    bpy.context.scene.camera = cam_obj


def setup_render():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 50
    scene.render.image_settings.file_format = 'PNG'
    engine_used = None
    for engine in ('CYCLES', 'BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
        try:
            scene.render.engine = engine
            engine_used = engine
            break
        except Exception:
            continue
    if engine_used == 'CYCLES':
        try:
            scene.cycles.device = 'CPU'
            scene.cycles.samples = 32
            scene.cycles.use_denoising = True
        except Exception as exc:  # pragma: no cover - defensive
            print("WARN: cycles settings:", exc)
    print("RENDER ENGINE:", scene.render.engine,
          "| resolution:", scene.render.resolution_x, "x",
          scene.render.resolution_y, "@", scene.render.resolution_percentage, "%")


def save_outputs():
    blend_path = os.path.join(OUT_DIR, "mechanical_clock.blend")
    png_path = os.path.join(OUT_DIR, "mechanical_clock.png")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print("SAVED BLEND:", blend_path, os.path.exists(blend_path))
    bpy.context.scene.frame_set(1)
    bpy.context.scene.render.filepath = png_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED PNG:", png_path, os.path.exists(png_path))


def main():
    clear_scene()
    mats = build_materials()
    build_clock_body(mats)
    hands = build_hands(mats)
    build_mechanism(mats)
    animate_hands(hands)
    setup_scene(mats)
    setup_render()

    n_materials = len([m for m in bpy.data.materials if m.name])
    n_lights = len([o for o in bpy.data.objects if o.type == 'LIGHT'])
    print("SCENE STATS: materials=%d, lights=%d, frame_range=%d..%d @ %d fps"
          % (n_materials, n_lights, bpy.context.scene.frame_start,
             bpy.context.scene.frame_end, bpy.context.scene.render.fps))
    print("BUILD OK")
    save_outputs()
    print("DONE")


main()
