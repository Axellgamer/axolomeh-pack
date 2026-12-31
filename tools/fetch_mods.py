#!/usr/bin/env python3
"""Download every resolved Modrinth + CurseForge pick into /tmp/mods, verify hashes, write /tmp/all_mods.json."""
import json, os, hashlib, urllib.request, concurrent.futures as cf

UA = "axolomeh-pack-builder/1.0 (github.com/Axellgamer)"
OUT = "/tmp/mods"
os.makedirs(OUT, exist_ok=True)

mr = json.load(open("/tmp/mr_resolved.json"))
cfs = json.load(open("/tmp/cf_resolved.json"))


def hashes(path):
    out = {}
    for algo in ("sha1", "sha512"):
        h = hashlib.new(algo)
        with open(path, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        out[algo] = h.hexdigest()
    return out


jobs = []
for r in mr["resolved"]:
    jobs.append({"src": "modrinth", "name": r["file"], "url": r["url"], "sha512": r["sha512"], "sha1": None,
                 "title": r["label"], "real_title": r["title"], "slug": r["slug"], "project_id": r["project_id"],
                 "version_id": r["version_id"], "version": r["version_number"], "size": r["size"],
                 "game_versions": r["game_versions"], "loaders": r["loaders"],
                 "required_by": r["required_by"], "direct": bool(r.get("direct")),
                 "date_published": r["date_published"], "version_type": r["version_type"]})
for r in cfs["mods"]:
    jobs.append({"src": "curseforge", "name": r["name"], "url": r["url"], "sha512": None, "sha1": r["sha1"],
                 "title": r["title"], "real_title": r["title"], "slug": r["slug"], "project": r["project"],
                 "file_id": r["file_id"], "version": r["version"], "size": r["size"],
                 "required_by": ["modlist"], "direct": True, "date_published": r.get("uploaded_at"), "uploaded_at": r.get("uploaded_at")})


def dl(j):
    path = os.path.join(OUT, j["name"])
    if not os.path.exists(path) or os.path.getsize(path) != j["size"]:
        req = urllib.request.Request(j["url"], headers={"User-Agent": UA})
        tmp = path + ".part"
        with urllib.request.urlopen(req, timeout=240) as r, open(tmp, "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
        os.replace(tmp, path)
    hs = hashes(path)
    if j.get("sha512") and hs["sha512"] != j["sha512"]:
        raise SystemExit(f"sha512 mismatch for {j['name']}")
    j["sha1"] = hs["sha1"]
    j["sha512"] = hs["sha512"]
    j["size_actual"] = os.path.getsize(path)
    return j


with cf.ThreadPoolExecutor(max_workers=8) as ex:
    jobs = list(ex.map(dl, jobs))

json.dump({"mods": jobs}, open("/tmp/all_mods.json", "w"), indent=1)
print("downloaded", len(jobs), "files,", round(sum(j["size_actual"] for j in jobs) / 1048576, 1), "MB")
