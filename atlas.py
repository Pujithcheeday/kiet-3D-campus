from pathlib import Path
import base64, gzip, re, sys

root = Path(__file__).resolve().parent
src = root / 'source'
page = root / 'index.html'
token = b'__ATLAS_MODEL_BASE64__'
if sys.argv[1:] == ['unpack']:
    data = page.read_bytes()
    payload = data.split(b"atob('", 1)[1].split(b"'", 1)[0]
    model = gzip.decompress(base64.b64decode(payload, validate=True))
    if model[:4] != b'glTF':
        raise SystemExit('Expected a GLB model.')
    src.mkdir(exist_ok=False)
    (src / 'campus.glb').write_bytes(model)
    (src / 'atlas.html').write_bytes(data.replace(payload, token, 1))
    print('Extracted source/atlas.html and source/campus.glb')
elif sys.argv[1:] == ['build']:
    data = (src / 'atlas.html').read_bytes()
    model = (src / 'campus.glb').read_bytes()
    if data.count(token) != 1 or model[:4] != b'glTF':
        raise SystemExit('Check the model and the template placeholder.')
    dist = root / 'dist'
    dist.mkdir(exist_ok=True)
    (dist / 'index.html').write_bytes(data.replace(token, base64.b64encode(gzip.compress(model,mtime=0))))
    print('Built dist/index.html')
else:
    raise SystemExit('Run python atlas.py unpack or python atlas.py build')
