# Vendored libraries

The preview (`../preview.html`) loads these files instead of a CDN, so a built
`city/index.html` works with no internet.

| file | what | version | licence |
| --- | --- | --- | --- |
| `three.min.js` | three.js core | r128 | MIT |
| `OrbitControls.js` | camera controls | three 0.128.0 `examples/js/controls` | MIT |

Update them by downloading the same two paths from a newer release and keeping
the file names; `preview.html` only uses `THREE.Shape`, `ExtrudeGeometry`,
`ShapeGeometry`, `MeshStandardMaterial`, `Raycaster` and `OrbitControls`.

The build copies this whole folder next to `city.json` (`osm2city.py`), so the
preview stays a folder you can carry on a stick.
