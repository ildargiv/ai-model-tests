# Building
Воскресенский проспект 15

**Facades to shoot:** north (13 m), east (119 m), south (13 m), west (119 m)



How to shoot: walk round 10–20 m away, camera on the facade, a frame every 1–2 steps (or slow 4K video), second lap with the camera higher. Overcast or shade, no panoramas from one spot.

Put the original files, no filters, into `photos` and tell the agent "added".

On the map: https://www.openstreetmap.org/relation/12219036

## For a helper

Shoot the facades above and build the model in any tool (this skill, RealityScan, Metashape, Blender). Then:
1. Import `block.obj` from this folder: it is the building's OSM block in metres, standing where the model must stand.
2. Fit your model to it: same size, walls along the block's walls, ground at 0. Delete the ground, cars, people and trees around the building.
3. Export it as `.glb` (textures inside, about 20–80k triangles for a house) into `model/`.
4. Send the folder back without renaming it: the number in [brackets] puts the building on the map.
