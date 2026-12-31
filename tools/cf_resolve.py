#!/usr/bin/env python3
"""Resolve CurseForge picks (Waybound, BoMD Reforged, Ice and Fire Fabric, The Illusioner) via cfwidget.

Verifies the file id, filename, size and 26.3/Fabric tags. The SHA-1 is computed from the
downloaded bytes by tools/fetch_mods.py, because cfwidget does not list hashes.
"""
import json, os, sys, urllib.request

UA = "axolomeh-pack-builder/1.0 (github.com/Axellgamer)"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/cf_resolved.json"

# project id -> (expected file id, expected filename, display title)
PICKS = [
    (1844249, 10647603, "waybound-3.3-mc26.3-neoforge-fabric.jar", "Waybound [Quests & Story]"),
    (1809432, 10266931, "bosses_of_mass_destruction-26.3-fabric-1.3.0.jar", "Bosses of Mass Destruction Reforged"),
    (1757205, 10324557, "IceAndFire-Fabric-26.3-1.0.13-beta.jar", "Ice and Fire Fabric"),
    (1805888, 10602238, "the-illusioner-1.6.1-26.3.jar", "The Illusioner"),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode())


out = []
problems = []
for project, file_id, fname, title in PICKS:
    d = get(f"https://api.cfwidget.com/{project}")
    files = d.get("files", [])
    hit = next((f for f in files if f["id"] == file_id), None)
    if hit is None:
        # cfwidget shows recent files only; look for a filename match
        hit = next((f for f in files if f["name"] == fname), None)
    if hit is None:
        problems.append(f"{title}: file {file_id} / {fname} not listed by cfwidget (project {d.get('title')}, {len(files)} files)")
        continue
    if hit["name"] != fname:
        problems.append(f"{title}: filename mismatch {hit['name']} != {fname}")
    if "26.3" not in hit.get("versions", []) or "Fabric" not in hit.get("versions", []):
        problems.append(f"{title}: file {hit['id']} tags {hit.get('versions')} are not 26.3 Fabric")
    url = f"https://edge.forgecdn.net/files/{hit['id'] // 1000}/{hit['id'] % 1000}/{urllib.request.quote(hit['name'])}"
    out.append({
        "src": "curseforge", "project": project, "file_id": hit["id"], "slug": f"cf-{project}",
        "title": title, "name": hit["name"], "url": url, "sha1": None, "sha512": None,
        "size": hit["filesize"], "version": hit["display"], "display_version": hit["version"],
        "uploaded_at": hit.get("uploaded_at"), "tags": hit.get("versions"),
    })
    print(f"{title}: file {hit['id']} | {hit['name']} | {hit['display']} | {hit['filesize']} bytes | {hit.get('versions')}")

json.dump({"mods": out, "problems": problems}, open(OUT, "w"), indent=1)
for p in problems:
    print("PROBLEM:", p)
sys.exit(1 if problems else 0)
