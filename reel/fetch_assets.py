"""Download CC0 assets from Poly Haven (polyhaven.com, CC0) into engine/assets/ (git-ignored).
usage: python3 fetch_assets.py hdri:NAME:2k tex:NAME:1k model:NAME:1k ...   (skips files already there)"""
import json, os, sys, urllib.request, pathlib, shutil
UA = {"User-Agent": "ezox-reel/1.0 (asset fetch)"}
ROOT = pathlib.Path(__file__).parent / "engine" / "assets"
def get(url, dst):
    dst = pathlib.Path(dst); dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.stat().st_size > 0: return
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(dst, "wb") as o: shutil.copyfileobj(r, o)
def files(name): return json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.polyhaven.com/files/{name}", headers=UA), timeout=30))
for spec in sys.argv[1:]:
    kind, name, res = (spec.split(":") + ["1k"])[:3]
    f = files(name)
    if kind == "hdri":
        get(f["hdri"][res]["hdr"]["url"], ROOT / "hdri" / f"{name}.hdr")
    elif kind == "tex":
        maps = {"diff": ["Diffuse", "diff"], "nor": ["nor_gl"], "rough": ["Rough", "rough"], "arm": ["arm"]}
        for short, keys in maps.items():
            for k in keys:
                if k in f and res in f[k]:
                    v = f[k][res].get("jpg") or f[k][res].get("png"); get(v["url"], ROOT / "tex" / name / f"{short}.jpg"); break
    elif kind == "model":
        g = f["gltf"][res]["gltf"]; d = ROOT / "models" / name
        get(g["url"], d / f"{name}.gltf")
        for rel, inc in g.get("include", {}).items(): get(inc["url"], d / rel)
    print("ok", spec, flush=True)
