#!/usr/bin/env python3
"""Writes catalog.json from items.json: address, size and SHA-256 of every file. Run it after changing anything.

Plugins live in plugins/<id>-<version>.ruplugin. Modules are big, so they are release files: put the file in
modules/<id>-<version>.rumodule (not committed), run this, then attach it to the release named in "release".
File names carry the version, so a new version never mixes with a cached copy of the old one.
"""
import hashlib, json, pathlib, re, sys
here = pathlib.Path(__file__).parent
RAW = "https://raw.githubusercontent.com/1995nvc/ru-store/main/"
REL = "https://github.com/1995nvc/ru-store/releases/download/"
# Android builds of an item ("android": url, size, sha256, minApp) are written by hand into catalog.json: keep them.
try: android = {i["id"]: i["android"] for i in json.loads((here / "catalog.json").read_text())["items"] if "android" in i}
except FileNotFoundError: android = {}
out = []
for i in json.loads((here / "items.json").read_text()):
    i = dict(i); release = i.pop("release", None)
    ext = "rumodule" if i["type"] == "module" else "ruplugin"
    name = f'{i["id"]}-{i["version"]}.{ext}'
    f = here / ("modules" if release else "plugins") / name
    data = f.read_bytes()
    if ext == "ruplugin":
        src = data.decode("utf-8")
        for key in ("id", "version"):
            if not re.search(rf'^\s*{key}: "{re.escape(i[key])}"', src, re.M): sys.exit(f'{name}: {key} inside the file is not {i[key]}')
    i["url"] = f"{REL}{release}/{name}" if release else f"{RAW}plugins/{name}"
    i["size"] = len(data); i["sha256"] = hashlib.sha256(data).hexdigest()
    if i["id"] in android: i["android"] = android[i["id"]]
    out.append(i)
(here / "catalog.json").write_text(json.dumps({"format": 1, "items": out}, ensure_ascii=False, indent=2) + "\n")
for i in out: print(i["id"], i["version"], i["size"], i["sha256"][:12], i["url"])
