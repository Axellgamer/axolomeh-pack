#!/usr/bin/env python3
"""Analyze downloaded jars: hashes, mod metadata, dependency closure, item index.

Output: /tmp/analysis.json and a readable report on stdout.
"""
import json, os, zipfile, hashlib, io, re, collections

MODS = "/tmp/mods"
mods = json.load(open("/tmp/all_mods.json"))["mods"]
IGNORE_DEPS = {"minecraft", "fabricloader", "java", "quilt_loader", "quilt_base"}
problems, warnings = [], []


def sha(path, algo):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_json(zf, name):
    try:
        return json.loads(zf.read(name).decode("utf-8-sig"), strict=False)
    except Exception as e:
        return {"__error__": str(e)}


def collect(zf, depth=0):
    """Return list of (modjson, 'top'|'nested') for this jar and nested jars."""
    out = []
    for n in ("fabric.mod.json", "quilt.mod.json"):
        if n in zf.namelist():
            out.append((read_json(zf, n), "top" if depth == 0 else "nested"))
            break
    if depth < 3:
        for n in zf.namelist():
            if n.startswith("META-INF/jars/") and n.endswith(".jar"):
                try:
                    with zipfile.ZipFile(io.BytesIO(zf.read(n))) as nz:
                        out.extend(collect(nz, depth + 1))
                except Exception as e:
                    out.append(({"__nested_error__": f"{n}: {e}"}, "nested"))
    return out


provided = collections.defaultdict(list)   # modid -> [(file, 'top'|'nested')]
index, items, lang = {}, {}, {}
for j in mods:
    path = os.path.join(MODS, j["name"])
    if not os.path.exists(path):
        problems.append(f"MISSING FILE {j['name']}")
        continue
    if j.get("sha512") and sha(path, "sha512") != j["sha512"]:
        problems.append(f"SHA512 MISMATCH {j['name']}")
    if j.get("sha1") and sha(path, "sha1") != j["sha1"]:
        problems.append(f"SHA1 MISMATCH {j['name']}")
    rec = {"file": j["name"], "src": j["src"], "title": j["title"], "slug": j.get("slug"), "modids": [],
           "nested_ids": [], "depends": {}, "env": None, "asset_ns": [], "mc": None, "version": None,
           "url": j.get("url"), "lib": bool(j.get("lib"))}
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        mjs = collect(zf)
        if not mjs:
            problems.append(f"NO FABRIC MOD JSON {j['name']}")
        top_seen = False
        for mj, src in mjs:
            if "__error__" in mj or "__nested_error__" in mj:
                problems.append(f"BAD MOD JSON {j['name']}: {mj}")
                continue
            if "quilt_loader" in mj:
                ql = mj["quilt_loader"]
                mid = ql.get("id")
                if src == "top":
                    rec["depends"] = ql.get("depends", {})
                else:
                    rec["nested_ids"].append(mid)
                rec["modids"].append(mid)
                provided[mid].append((j["name"], src))
                continue
            mid = mj.get("id")
            if mid:
                rec["modids"].append(mid)
                provided[mid].append((j["name"], src))
                for p in mj.get("provides", []) or []:
                    if isinstance(p, str) and p != mid:
                        provided[p].append((j["name"], src))
                if src == "top":
                    rec["depends"] = {k: v for k, v in (mj.get("depends") or {}).items()}
                    rec["env"] = mj.get("environment")
                    rec["mc"] = (mj.get("depends") or {}).get("minecraft")
                    rec["version"] = mj.get("version")
                else:
                    rec["nested_ids"].append(mid)
        for n in names:
            m = re.match(r"assets/([^/]+)/items/(.+)\.json$", n)
            if m:
                items.setdefault(m.group(1), set()).add(m.group(1) + ":" + m.group(2).replace("/", "_"))
            m = re.match(r"assets/([^/]+)/lang/en_us\.json$", n)
            if m and m.group(1) not in lang:
                try:
                    lang[m.group(1)] = json.loads(zf.read(n).decode("utf-8-sig"), strict=False)
                except Exception:
                    pass
        ns = {m.group(1) for n in names if (m := re.match(r"assets/([^/]+)/", n))}
        rec["asset_ns"] = sorted(ns - {"minecraft"})[:6]
    index[j["name"]] = rec

allids = set(provided)
# duplicate mod ids: top-level conflicts are fatal; nested ones are resolved by Fabric Loader
for mid, places in sorted(provided.items()):
    tops = sorted({f for f, s in places if s == "top"})
    if len(tops) > 1:
        problems.append(f"DUPLICATE TOP-LEVEL MOD ID {mid}: {tops}")
nested_dups = {m: sorted({f for f, s in p if s == "nested"}) for m, p in provided.items()
               if len({f for f, s in p if s == "nested"}) > 1}
for m, fs in sorted(nested_dups.items()):
    if m not in {x.split(": ", 1)[1].split(":")[0] for x in problems if x.startswith("DUPLICATE TOP")}:
        warnings.append(f"nested duplicate lib id (Fabric keeps one): {m} in {len(fs)} jars")

# required dependency closure
missing_deps = collections.defaultdict(list)
for fn, rec in index.items():
    for dep, ver in rec["depends"].items():
        if dep in allids or dep in IGNORE_DEPS:
            continue
        if dep.startswith("fabric-") or dep.startswith("fabric_") or dep in ("fabric-api",):
            # Fabric API sub-modules are provided by fabric-api
            continue
        missing_deps[dep].append(fn)

print(f"files: {len(index)}  mod ids (incl. provides/nested): {len(allids)}")
print("\n== PROBLEMS ==")
for p in problems:
    print("  ", p)
print("\n== WARNINGS ==")
for w in warnings:
    print("  ", w)
print("\n== MISSING REQUIRED DEPS ==")
for dep, who in sorted(missing_deps.items()):
    print("  ", dep, "<-", who[:5], f"({len(who)} mods)")

json.dump({"index": index, "items": {k: sorted(v) for k, v in items.items()}, "lang": lang,
           "problems": problems, "warnings": warnings,
           "missing_deps": {k: v for k, v in missing_deps.items()}, "provided": {k: v for k, v in provided.items()}},
          open("/tmp/analysis.json", "w"), indent=1)
print("\nnamespaces with items:", len(items))
