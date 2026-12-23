# KIET Atlas V22

The complete browser application is in index.html. It includes HTML, CSS, JavaScript, WebGL shaders, the software renderer, routing data, and the compressed campus model with its terrain texture.

## Publish
Extract the ZIP. Upload index.html to the root of your GitHub Pages publishing branch. No installation or build is required. Satellite imagery needs an internet connection. Live GPS needs a secure context such as HTTPS or localhost and browser location permission.

## Optional development workflow
Use Python 3.9 or later from this folder. No extra packages are required.

1. Run `python atlas.py unpack` once to create source/atlas.html and source/campus.glb. The unpack command stops if source already exists.
2. Edit the HTML, CSS and JavaScript in source/atlas.html. Keep the model placeholder intact. The renderer depends on the original GLB node order and vertex layout.
3. Run `python atlas.py build` to generate dist/index.html. This overwrites only the generated file in dist.
4. Run `python -m http.server 8000 --directory dist` and open http://localhost:8000/ to test. Upload the generated index.html for updates.

Campus paths and water connections are estimates. The optional satellite layer requests external Esri imagery. The ZIP does not include third-party satellite tiles.

live deployment<br>

kiet-3d-campus.vercel.app
