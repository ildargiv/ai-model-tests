# Бизнес-инкубатор
улица Эшкинина 10Б

**Facades to shoot:** north-east (17 m), south-east (64 m), south-west (17 m), north-west (64 m)



How to shoot: walk round 10–20 m away, camera on the facade, a frame every 1–2 steps (or slow 4K video), second lap with the camera higher. Overcast or shade, no panoramas from one spot.

Put the original files, no filters, into `photos` and tell the agent "added".

On the map: https://www.openstreetmap.org/way/361005722

## For a helper

Shoot the facades above and build the model in any tool (this skill, RealityScan, Metashape, Blender). Then:
1. Import `block.obj` from this folder: it is the building's OSM block in metres, standing where the model must stand.
2. Fit your model to it: same size, walls along the block's walls, ground at 0. Delete the ground, cars, people and trees around the building.
3. Export it as `.glb` (textures inside, about 20–80k triangles for a house) into `model/`.
4. Send the folder back without renaming it: the number in [brackets] puts the building on the map.
