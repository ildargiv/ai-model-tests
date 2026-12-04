#!/usr/bin/env python3
"""
BLENDER-001 - Procedural desk still life (bpy)

Run with:
    blender --background --factory-startup --python desk_scene.py

Builds a complete desk still-life from primitives: desk, mug (body/handle/liquid),
notebook (cover + 10 page layers + bookmark), pencil (body/wood/graphite/eraser),
desk lamp (base/arm/shade/light), potted plant (pot/soil/leaves), floor and wall.

Fully deterministic: no randomness is used anywhere.
Only standard bpy / bmesh / mathutils modules are used.
"""

import math
import os

import bpy
from mathutils import Euler, Vector

try:
    OUT_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:  # pragma: no cover - defensive
    OUT_DIR = os.getcwd()

DESK_TOP_Z = 0.80  # top surface of the desk


# ---------------------------------------------------------------------------
# Generic helpers
# ---------------------------------------------------------------------------
def clear_scene():
    """Remove every object from the factory-startup scene."""
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    for collection in (bpy.data.meshes, bpy.data.materials, bpy.data.lights,
                       bpy.data.cameras, bpy.data.curves):
        for block in list(collection):
            if block.users == 0:
                collection.remove(block)


def make_mat(name, color, metallic=0.0, roughness=0.5, transmission=0.0,
             emission=None, emission_strength=0.0):
    """Create a named Principled material (version tolerant)."""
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
                return True
        return False

    set_input(["Base Color"], (color[0], color[1], color[2], 1.0))
    set_input(["Metallic"], metallic)
    set_input(["Roughness"], roughness)
    if transmission:
        set_input(["Transmission Weight", "Transmission"], transmission)
    if emission is not None:
        set_input(["Emission Color", "Emission"], (emission[0], emission[1], emission[2], 1.0))
        set_input(["Emission Strength"], emission_strength)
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
                 vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius,
                                       depth=depth, location=location,
                                       rotation=rotation)
    return _finish(bpy.context.active_object, name, mat)


def add_cone(name, location, radius1, radius2, depth, mat,
             rotation=(0.0, 0.0, 0.0), vertices=32, end_fill='NGON'):
    # Blender 5.x renamed the open cap enum from 'NONE' to 'NOTHING'
    fill_options = [end_fill]
    if end_fill == 'NONE':
        fill_options = ['NOTHING', 'NONE']
    last_error = None
    for fill in fill_options:
        try:
            bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius1,
                                           radius2=radius2, depth=depth,
                                           end_fill_type=fill,
                                           location=location, rotation=rotation)
            last_error = None
            break
        except TypeError as exc:
            last_error = exc
    if last_error is not None:
        raise last_error
    return _finish(bpy.context.active_object, name, mat)


def add_sphere(name, location, scale, mat, segments=32, rings=16, smooth=True):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings,
                                        radius=1.0, location=location)
    obj = bpy.context.active_object
    obj.scale = scale
    _finish(obj, name, mat)
    if smooth:
        bpy.ops.object.shade_smooth()
    return obj


def add_torus(name, location, major_radius, minor_radius, mat,
              rotation=(0.0, 0.0, 0.0), major_segments=48, minor_segments=12):
    bpy.ops.mesh.primitive_torus_add(major_segments=major_segments,
                                    minor_segments=minor_segments,
                                    major_radius=major_radius,
                                    minor_radius=minor_radius,
                                    location=location)
    obj = bpy.context.active_object
    obj.rotation_euler = rotation
    return _finish(obj, name, mat)


def add_cylinder_between(name, p1, p2, radius, mat, vertices=24):
    p1, p2 = Vector(p1), Vector(p2)
    direction = p2 - p1
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius,
                                       depth=direction.length,
                                       location=(p1 + p2) / 2.0)
    obj = bpy.context.active_object
    obj.rotation_euler = direction.to_track_quat('Z', 'Y').to_euler()
    return _finish(obj, name, mat)


def point_at(obj, target):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


# ---------------------------------------------------------------------------
# Scene parts
# ---------------------------------------------------------------------------
def build_materials():
    return {
        "wood_desk": make_mat("Wood_Desk", (0.28, 0.14, 0.06), roughness=0.55),
        "wood_floor": make_mat("Floor_Wood", (0.33, 0.20, 0.10), roughness=0.8),
        "wall": make_mat("Wall_Plaster", (0.72, 0.68, 0.60), roughness=0.9),
        "ceramic": make_mat("Ceramic_Mug", (0.85, 0.80, 0.72), roughness=0.15),
        "coffee": make_mat("Coffee_Liquid", (0.06, 0.025, 0.01), roughness=0.1),
        "notebook": make_mat("Notebook_Cover", (0.05, 0.10, 0.22), roughness=0.5),
        "paper": make_mat("Paper_Pages", (0.92, 0.89, 0.80), roughness=0.9),
        "bookmark": make_mat("Bookmark_Red", (0.55, 0.02, 0.03), roughness=0.5),
        "pencil": make_mat("Pencil_Yellow", (0.85, 0.55, 0.02), roughness=0.35),
        "wood_light": make_mat("Wood_Sharpened", (0.65, 0.45, 0.22), roughness=0.8),
        "graphite": make_mat("Graphite", (0.02, 0.02, 0.02), metallic=0.3, roughness=0.3),
        "metal_silver": make_mat("Metal_Silver", (0.60, 0.60, 0.62), metallic=1.0,
                                 roughness=0.25),
        "eraser": make_mat("Eraser_Pink", (0.75, 0.25, 0.30), roughness=0.8),
        "lamp_metal": make_mat("Metal_Lamp", (0.10, 0.11, 0.12), metallic=0.8,
                               roughness=0.35),
        "bulb": make_mat("Bulb_Warm", (0.2, 0.15, 0.1), emission=(1.0, 0.7, 0.35),
                         emission_strength=12.0),
        "terracotta": make_mat("Terracotta_Pot", (0.45, 0.16, 0.07), roughness=0.8),
        "soil": make_mat("Soil_Dark", (0.05, 0.035, 0.02), roughness=1.0),
        "leaf": make_mat("Plant_Green", (0.06, 0.28, 0.05), roughness=0.5),
        "leaf_dark": make_mat("Plant_Green_Dark", (0.03, 0.16, 0.03), roughness=0.5),
    }


def build_room(mats):
    # Floor
    bpy.ops.mesh.primitive_plane_add(size=14.0, location=(0.0, 0.0, 0.0))
    _finish(bpy.context.active_object, "Floor", mats["wood_floor"])
    # Backdrop wall behind the desk
    add_cube("Backdrop_Wall", (0.0, 1.10, 2.0), (12.0, 0.15, 4.0), mats["wall"])


def build_desk(mats):
    add_cube("Desk_Top", (0.0, 0.0, 0.77), (2.2, 1.1, 0.06), mats["wood_desk"])
    for i, (x, y) in enumerate([(-0.98, -0.46), (0.98, -0.46),
                               (-0.98, 0.46), (0.98, 0.46)], start=1):
        add_cube("Desk_Leg_%d" % i, (x, y, 0.37), (0.07, 0.07, 0.74),
                 mats["wood_desk"])


def build_mug(mats, x, y):
    z_body = DESK_TOP_Z + 0.075
    add_cylinder("Mug_Body", (x, y, z_body), 0.075, 0.15, mats["ceramic"],
                 vertices=48)
    add_torus("Mug_Handle", (x + 0.10, y, z_body), 0.05, 0.013, mats["ceramic"],
              rotation=(math.pi / 2.0, 0.0, 0.0))
    add_cylinder("Mug_Liquid", (x, y, DESK_TOP_Z + 0.141), 0.066, 0.008,
                 mats["coffee"], vertices=48)


def build_notebook(mats, x, y):
    z0 = DESK_TOP_Z
    add_cube("Notebook_Cover_Bottom", (x, y, z0 + 0.006), (0.44, 0.32, 0.012),
             mats["notebook"])
    for i in range(10):
        offset = 0.0015 if i % 2 == 0 else -0.0015
        add_cube("Notebook_Page_%02d" % (i + 1),
                 (x + offset, y - offset, z0 + 0.0125 + i * 0.0032 + 0.0016),
                 (0.41, 0.295, 0.0032), mats["paper"])
    top_z = z0 + 0.0125 + 10 * 0.0032
    add_cube("Notebook_Cover_Top", (x, y, top_z + 0.003), (0.44, 0.32, 0.006),
             mats["notebook"])
    add_cube("Notebook_Bookmark", (x + 0.235, y + 0.02, top_z - 0.006),
             (0.05, 0.028, 0.0015), mats["bookmark"])


def build_pencil(mats, x, y):
    z = DESK_TOP_Z + 0.012
    half = 0.13
    rot = (0.0, math.pi / 2.0, 0.0)
    add_cylinder("Pencil_Body", (x, y, z), 0.012, 2 * half, mats["pencil"],
                 rotation=rot, vertices=6)
    # sharpened wood cone (tip towards +X)
    wood_center = x + half + 0.0225
    add_cone("Pencil_Wood_Tip", (wood_center, y, z), 0.012, 0.0, 0.045,
             mats["wood_light"], rotation=rot, vertices=12)
    add_cone("Pencil_Graphite_Tip", (wood_center + 0.0225 + 0.005, y, z),
             0.004, 0.0, 0.014, mats["graphite"], rotation=rot, vertices=8)
    # eraser end
    ferrule_center = x - half - 0.009
    add_cylinder("Pencil_Ferrule", (ferrule_center, y, z), 0.0125, 0.018,
                 mats["metal_silver"], rotation=rot, vertices=12)
    add_cylinder("Pencil_Eraser", (ferrule_center - 0.009 - 0.01, y, z), 0.011,
                 0.02, mats["eraser"], rotation=rot, vertices=12)


def build_lamp(mats, x, y):
    z0 = DESK_TOP_Z
    add_cylinder("Lamp_Base", (x, y, z0 + 0.0125), 0.11, 0.025,
                 mats["lamp_metal"], vertices=48)
    add_cylinder("Lamp_Pole", (x, y, z0 + 0.17), 0.012, 0.34, mats["lamp_metal"],
                 vertices=16)
    add_cylinder_between("Lamp_Arm", (x, y, z0 + 0.34), (x - 0.19, y - 0.08, z0 + 0.47),
                         0.009, mats["lamp_metal"])
    shade_center = (x - 0.20, y - 0.08, z0 + 0.52)
    add_cone("Lamp_Shade", shade_center, 0.16, 0.05, 0.14, mats["lamp_metal"],
             rotation=(0.18, -0.22, 0.0), vertices=48, end_fill='NONE')
    add_sphere("Lamp_Bulb", (x - 0.20, y - 0.08, z0 + 0.47), (0.032, 0.032, 0.032),
               mats["bulb"], smooth=True)
    # Actual light source inside the shade
    light_data = bpy.data.lights.new("Lamp_Light", type='POINT')
    light_data.energy = 40.0
    light_data.color = (1.0, 0.85, 0.6)
    light_data.shadow_soft_size = 0.04
    light_obj = bpy.data.objects.new("Lamp_Light", light_data)
    bpy.context.collection.objects.link(light_obj)
    light_obj.location = (x - 0.20, y - 0.08, z0 + 0.46)


def build_plant(mats, x, y):
    z0 = DESK_TOP_Z
    add_cone("Plant_Pot", (x, y, z0 + 0.075), 0.07, 0.095, 0.15,
             mats["terracotta"], vertices=32)
    add_cylinder("Plant_Soil", (x, y, z0 + 0.144), 0.088, 0.012, mats["soil"],
                 vertices=32)
    leaf_mats = [mats["leaf"], mats["leaf_dark"]]
    base = Vector((x, y, z0 + 0.15))
    for i in range(6):
        azimuth = math.radians(i * 60.0)
        tilt = math.radians(30.0 + (i % 2) * 15.0)
        direction = Euler((tilt, 0.0, azimuth), 'XYZ').to_matrix() @ Vector((0, 0, 1))
        center = base + direction * 0.095
        add_sphere("Plant_Leaf_%d" % (i + 1), center, (0.028, 0.012, 0.11),
                   leaf_mats[i % 2], segments=24, rings=12, smooth=True)
    for i in range(2):
        azimuth = math.radians(25.0 + i * 180.0)
        direction = Euler((math.radians(12.0), 0.0, azimuth), 'XYZ').to_matrix() @ Vector((0, 0, 1))
        center = base + direction * 0.07
        add_sphere("Plant_Leaf_Inner_%d" % (i + 1), center, (0.02, 0.01, 0.09),
                   mats["leaf"], segments=24, rings=12, smooth=True)


def add_area_light(name, location, energy, color, size, target):
    light_data = bpy.data.lights.new(name, type='AREA')
    light_data.energy = energy
    light_data.color = color
    light_data.size = size
    light_obj = bpy.data.objects.new(name, light_data)
    bpy.context.collection.objects.link(light_obj)
    light_obj.location = location
    point_at(light_obj, target)
    return light_obj


def setup_lights():
    add_area_light("Light_Key", (2.2, -2.2, 3.2), 400.0, (1.0, 0.95, 0.88), 2.0,
                   (0.0, 0.0, 0.9))
    add_area_light("Light_Fill", (-2.8, -1.8, 2.2), 150.0, (0.75, 0.85, 1.0), 3.0,
                   (0.0, 0.0, 0.9))
    add_area_light("Light_Rim", (0.5, 2.4, 2.8), 300.0, (1.0, 0.9, 0.75), 1.2,
                   (0.0, 0.0, 1.0))


def setup_camera():
    cam_data = bpy.data.cameras.new("Camera")
    cam_data.lens = 40.0
    cam_data.clip_start = 0.05
    cam_data.clip_end = 200.0
    cam_obj = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = (0.9, -2.9, 1.9)
    point_at(cam_obj, (0.0, 0.0, 0.95))
    bpy.context.scene.camera = cam_obj


def setup_world():
    world = bpy.data.worlds.new("DeskWorld")
    world.use_nodes = True
    background = world.node_tree.nodes.get("Background")
    if background is not None:
        background.inputs[0].default_value = (0.18, 0.20, 0.24, 1.0)
        background.inputs[1].default_value = 0.35
    bpy.context.scene.world = world


def setup_render():
    scene = bpy.context.scene
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 50
    scene.render.image_settings.file_format = 'PNG'
    scene.render.film_transparent = False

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
            scene.cycles.samples = 24
            scene.cycles.use_denoising = True
        except Exception as exc:  # pragma: no cover - defensive
            print("WARN: could not apply cycles settings:", exc)
    print("RENDER ENGINE:", scene.render.engine,
          "| resolution:", scene.render.resolution_x, "x",
          scene.render.resolution_y,
          "@", scene.render.resolution_percentage, "%")


def save_outputs():
    blend_path = os.path.join(OUT_DIR, "desk_scene.blend")
    png_path = os.path.join(OUT_DIR, "desk_scene.png")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)
    print("SAVED BLEND:", blend_path, os.path.exists(blend_path))
    bpy.context.scene.render.filepath = png_path
    bpy.ops.render.render(write_still=True)
    print("RENDERED PNG:", png_path, os.path.exists(png_path))


def main():
    clear_scene()
    mats = build_materials()
    build_room(mats)
    build_desk(mats)
    build_mug(mats, -0.50, 0.18)
    build_notebook(mats, 0.32, -0.20)
    build_pencil(mats, 0.02, 0.36)
    build_lamp(mats, 0.75, 0.28)
    build_plant(mats, -0.85, -0.32)
    setup_lights()
    setup_camera()
    setup_world()
    setup_render()

    n_objects = len([o for o in bpy.data.objects if o.type == 'MESH'])
    n_materials = len([m for m in bpy.data.materials if m.name])
    n_lights = len([o for o in bpy.data.objects if o.type == 'LIGHT'])
    print("SCENE STATS: mesh objects=%d, materials=%d, lights=%d"
          % (n_objects, n_materials, n_lights))
    print("BUILD OK")
    save_outputs()
    print("DONE")


main()
