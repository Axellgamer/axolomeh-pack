#!/usr/bin/env python3
"""Build packwiz files (pack.toml, mods/*.pw.toml, index.toml), config/levelz.json5 and dist/axolomeh-<ver>.mrpack.

Inputs: /tmp/all_mods.json, /tmp/analysis.json, /tmp/mods/*.jar
"""
import json, os, hashlib, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK_VERSION = "1.0.0"
MC = "26.3"
FABRIC = "0.20.1"
JAVA = "25"
PACK_NAME = "axolomeh"
AUTHOR = "Axellgamer"
REPO = "Axellgamer/axolomeh-pack"
DATA_MOD_VERSION = "1.0.0"
DATA_MOD_FILE = f"axolomeh-data-{DATA_MOD_VERSION}.jar"

EXCLUDED = [
    {"name": "Silent Gear", "source": "Modrinth (silent-gear)", "reason": "No 26.3 Fabric build."},
    {"name": "Dungeons and Taverns", "source": "Modrinth (dungeons-and-taverns)", "reason": "Real 26.3 build (41.6 MB) skipped to keep the phone download small; ATi Structures and MVS stay in."},
    {"name": "Thirst Was Taken 2", "source": "Modrinth (thirst-was-taken-2)", "reason": "Skipped: Tough As Nails already adds thirst, so two thirst systems would be grindy."},
]

mods = json.load(open("/tmp/all_mods.json"))["mods"]
analysis = json.load(open("/tmp/analysis.json"))
index = analysis["index"]
CACHE = "/tmp/mods"


def hashes(path):
    out = {}
    for algo in ("sha1", "sha512"):
        h = hashlib.new(algo)
        with open(path, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        out[algo] = h.hexdigest()
    return out


records = []
for j in mods:
    path = os.path.join(CACHE, j["name"])
    hs = hashes(path)
    if j.get("sha512") and hs["sha512"] != j["sha512"]:
        raise SystemExit(f"sha512 mismatch for {j['name']}")
    if j.get("sha1") and j.get("src") == "curseforge" and j["sha1"] and hs["sha1"] != j["sha1"]:
        raise SystemExit(f"sha1 mismatch for {j['name']}")
    rec = dict(j)
    rec["sha512"] = hs["sha512"]
    rec["sha1"] = hs["sha1"]
    rec["size"] = os.path.getsize(path)
    ai = index.get(j["name"], {})
    rec["env"] = ai.get("env") or "*"
    rec["side"] = "client" if rec["env"] == "client" else ("server" if rec["env"] == "server" else "both")
    prov = sorted({m for m, places in analysis.get("provided", {}).items() if any(f == j["name"] for f, _ in places)})
    nested = sorted(set(ai.get("nested_ids", [])))
    top_ids = sorted(set(ai.get("modids", [])) - set(nested))
    rec["modids"] = sorted(set(ai.get("modids", [])) | set(prov))
    rec["top_ids"] = top_ids
    rec["nested_ids"] = nested
    rec["depends"] = ai.get("depends", {})
    records.append(rec)

records.sort(key=lambda r: (r["title"].lower(), r["name"]))

lock = {
    "pack": PACK_NAME, "version": PACK_VERSION, "repo": REPO,
    "minecraft": MC, "fabric_loader": FABRIC, "java": JAVA,
    "data_mod": {"file": DATA_MOD_FILE, "version": DATA_MOD_VERSION, "path": f"data-mod/{DATA_MOD_FILE}", "side": "both"},
    "excluded": EXCLUDED,
    "mods": records,
}
json.dump(lock, open(os.path.join(ROOT, "tools", "mods.lock.json"), "w"), indent=1)


def toml_str(s):
    return json.dumps(s)


mods_dir = os.path.join(ROOT, "mods")
os.makedirs(mods_dir, exist_ok=True)
for f in os.listdir(mods_dir):
    if f.endswith(".pw.toml"):
        os.remove(os.path.join(mods_dir, f))

seen_names = set()
manifest_entries = []
for r in records:
    fname = r["name"]
    if fname in seen_names:
        raise SystemExit(f"duplicate filename {fname}")
    seen_names.add(fname)
    pw = os.path.join(mods_dir, fname + ".pw.toml")
    mode = "metadata:curseforge" if r["src"] == "curseforge" else "metadata:modrinth"
    lines = [
        f"name = {toml_str(r['title'])}",
        f"filename = {toml_str(fname)}",
        f"side = {toml_str(r['side'])}",
        "",
        "[download]",
    ]
    if r["src"] == "curseforge":
        lines.append('hash-format = "sha1"')
        lines.append(f"hash = {toml_str(r['sha1'])}")
    else:
        lines.append('hash-format = "sha512"')
        lines.append(f"hash = {toml_str(r['sha512'])}")
    lines.append(f"url = {toml_str(r['url'])}")
    lines.append(f"mode = {toml_str(mode)}")
    lines.append("")
    if r["src"] == "curseforge":
        lines += ["[update.curseforge]", f"file-id = {r['file_id']}", f"project-id = {r['project']}"]
    else:
        lines += ["[update.modrinth]", f"mod-id = {toml_str(r['project_id'])}", f"version = {toml_str(r['version_id'])}"]
    open(pw, "w").write("\n".join(lines) + "\n")
    env = {"client": "required", "server": "unsupported"} if r["side"] == "client" else (
        {"client": "unsupported", "server": "required"} if r["side"] == "server" else
        {"client": "required", "server": "required"})
    manifest_entries.append({
        "path": f"mods/{fname}",
        "hashes": {"sha1": r["sha1"], "sha512": r["sha512"]},
        "env": env,
        "downloads": [r["url"]],
        "fileSize": r["size"],
    })

# ---------------------------------------------------------------- data mod metafile
data_jar = os.path.join(ROOT, "data-mod", DATA_MOD_FILE)
dh = hashes(data_jar)
data_raw_url = f"https://raw.githubusercontent.com/{REPO}/main/data-mod/{DATA_MOD_FILE}"
open(os.path.join(mods_dir, DATA_MOD_FILE + ".pw.toml"), "w").write("\n".join([
    'name = "Axolomeh Data (LevelZ gating)"',
    f"filename = {toml_str(DATA_MOD_FILE)}",
    'side = "both"',
    "",
    "[download]",
    'hash-format = "sha512"',
    f"hash = {toml_str(dh['sha512'])}",
    f"url = {toml_str(data_raw_url)}",
]) + "\n")

# ---------------------------------------------------------------- config/levelz.json5
os.makedirs(os.path.join(ROOT, "config"), exist_ok=True)
open(os.path.join(ROOT, "config", "levelz.json5"), "w").write("""{
  // LevelZ config for axolomeh (Fabric 26.3).
  // Skill max levels are raised to 100 by the data pack in axolomeh-data-1.0.0.jar,
  // so the 60+ endgame requirements are reachable.

  // Keep the built-in vanilla restrictions and add the pack restrictions.
  "restrictions": true,
  "defaultRestrictions": true,

  // Level curve settings.
  "startPoints": 5,
  "pointsPerLevel": 3,
  "overallMaxLevel": 0,

  // Anti-farm settings stay on.
  "disableMobFarms": true,
  "mobKillCount": 6
}
""")


# ---------------------------------------------------------------- index.toml
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha256_text(data):
    return hashlib.sha256(data).hexdigest()


skip_dirs = {".git", "dist", "data-mod", "tools", "docs", ".github"}
index_files = []
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in skip_dirs]
    for f in files:
        full = os.path.join(base, f)
        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
        if rel in ("pack.toml", "index.toml", "README.md"):
            continue
        if rel.startswith("mods/") and not rel.endswith(".pw.toml"):
            continue
        if rel.endswith(".pw.toml"):
            index_files.append((rel, sha256_file(full), True))
        elif rel.startswith("config/"):
            index_files.append((rel, sha256_file(full), False))

idx_lines = ['hash-format = "sha256"', ""]
for rel, h, meta in sorted(index_files):
    idx_lines.append("[[files]]")
    idx_lines.append(f"file = {toml_str(rel)}")
    idx_lines.append(f"hash = {toml_str(h)}")
    if meta:
        idx_lines.append("metafile = true")
    idx_lines.append("")
index_content = "\n".join(idx_lines)
open(os.path.join(ROOT, "index.toml"), "w").write(index_content)

# ---------------------------------------------------------------- pack.toml
pack_toml = f"""name = {toml_str(PACK_NAME)}
author = {toml_str(AUTHOR)}
version = {toml_str(PACK_VERSION)}
pack-format = "packwiz:1.1.0"

[index]
file = "index.toml"
hash-format = "sha256"
hash = {toml_str(sha256_text(index_content.encode()))}

[versions]
minecraft = {toml_str(MC)}
fabric = {toml_str(FABRIC)}
java = {toml_str(JAVA)}
"""
open(os.path.join(ROOT, "pack.toml"), "w").write(pack_toml)

# ---------------------------------------------------------------- .mrpack
dist = os.path.join(ROOT, "dist")
os.makedirs(dist, exist_ok=True)
mrpack_path = os.path.join(dist, f"axolomeh-{PACK_VERSION}.mrpack")
mr_index = {
    "formatVersion": 1,
    "game": "minecraft",
    "versionId": PACK_VERSION,
    "name": PACK_NAME,
    "summary": f"axolomeh modpack for Minecraft 26.3 (Fabric). {len(records) + 1} mod files, fantasy medieval RPG with LevelZ gating, 13 chapters and 197 quests.",
    "files": manifest_entries,
    "dependencies": {"minecraft": MC, "fabric-loader": FABRIC},
}
overrides = []
for base, _, files in os.walk(os.path.join(ROOT, "config")):
    for f in sorted(files):
        full = os.path.join(base, f)
        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
        overrides.append((rel, full))
overrides.sort()
overrides.append((f"mods/{DATA_MOD_FILE}", data_jar))
with zipfile.ZipFile(mrpack_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("modrinth.index.json", json.dumps(mr_index, indent=2))
    for arc, full in overrides:
        z.write(full, "overrides/" + arc)
    if os.path.exists(os.path.join(ROOT, "README.md")):
        z.write(os.path.join(ROOT, "README.md"), "overrides/README-axolomeh.txt")

print("packwiz mods:", len(records), "+ data mod 1")
print("index files:", len(index_files))
print("mrpack:", mrpack_path, os.path.getsize(mrpack_path), "bytes;", len(manifest_entries), "remote files")
