# AGENT-005 — Commands (exact, in order)

Working dir: `C:\Программы\city3d-skill\skills\city-3d`
Output dir: `C:\Программы\ai-model-tests\results\opencode-cloud\iceman-free\default\default\2026-12-05_0200_opencode\artifacts\agent-005`

1. Doctor:
```powershell
python scripts/doctor.py
```

2. Fetch OSM (Mode A strict target):
```powershell
python scripts/fetch_osm.py --place "Спасская башня, Йошкар-Ола" --radius 150 --out "...\agent-005\map.json"
```
- Nominatim resolved to: Спасская башня, 6, набережная Брюгге, ... Йошкар-Ола, Россия
- Centre: lat 56.632496 lon 47.908975
- Saved 5876 elements -> map.json (615622 bytes). (A transient 502 from overpass was printed but fetch completed and file was saved.)

3. Build base city model:
```powershell
python scripts/osm2city.py "...\agent-005\map.json" --lat 56.632496 --lon 47.908975 --radius 150 --name "Spasskaya Tower, Yoshkar-Ola" --out "...\agent-005\city"
```
- Result: buildings: 16 + parts: 11 (levels from OSM: 11), roads: 80, areas: 17, trees: 15

4. Shot list:
```powershell
python scripts/shotlist.py "...\agent-005\city\city.json" --out "...\agent-005\shotlist"
```
- Result: shot list: 16 to shoot, 0 done

5. Per-building folders:
```powershell
python scripts/house_folders.py init "...\agent-005\city\city.json" --root "...\agent-005\buildings" --lang en
```
- Result: folders: 16 new, 0 existing (en)

6. Blender export:
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b -P scripts/blender_city.py -- "...\agent-005\city\city.json" --out "...\agent-005\build"
```
- Result: city3d: 25 buildings, 80 landscape objects -> build/
- Produced: city.blend, buildings_real.glb, landscape_real.glb, placement.json, sources.json, buildings/*, tiles/*

7. Render screenshot (extra, for deliverable):
```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b "...\build\city.blend" -P "...\agent-005\render.py" -- "...\build\city.blend" "...\agent-005\screenshot.png"
```
- Result: screenshot.png rendered.
