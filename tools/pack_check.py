#!/usr/bin/env python3
"""Check the axolomeh pack: mods, hashes, deps, packwiz index, mrpack, Waybound book, LevelZ gating.

Mirrors the Waybound 3.3 PackValidator/ObjectiveTypes field lists (read from the jar).
Usage: python3 tools/pack_check.py [--cache /tmp/mods]
"""
import json, os, sys, hashlib, zipfile, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cache = "/tmp/mods"
if "--cache" in sys.argv:
    cache = sys.argv[sys.argv.index("--cache") + 1]
lock = json.load(open(os.path.join(ROOT, "tools", "mods.lock.json")))
fails, warns = [], []


def sha(path, algo):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# ---------------------------------------------------------------- mods
print("== mods ==")
present = 0
allids = set()
topids = collections.defaultdict(list)
for r in lock["mods"]:
    p = os.path.join(cache, r["name"])
    pw = os.path.join(ROOT, "mods", r["name"] + ".pw.toml")
    if not os.path.exists(pw):
        fails.append(f"missing pw.toml for {r['name']}")
    if os.path.exists(p):
        present += 1
        if os.path.getsize(p) != r["size"]:
            fails.append(f"size mismatch {r['name']}")
        if sha(p, "sha1") != r["sha1"] or sha(p, "sha512") != r["sha512"]:
            fails.append(f"hash mismatch {r['name']}")
    else:
        warns.append(f"jar not in cache (skipped byte check): {r['name']}")
    allids.update(r["modids"])
    for t in r.get("top_ids", []):
        topids[t].append(r["name"])
for t, files in topids.items():
    if len(files) > 1:
        fails.append(f"duplicate top-level mod id {t}: {files}")
IGNORE = {"minecraft", "fabricloader", "java", "quilt_loader"}
for r in lock["mods"]:
    for dep in r.get("depends", {}):
        if dep in allids or dep in IGNORE or dep.startswith("fabric-") or dep.startswith("fabric_"):
            continue
        fails.append(f"missing required dep {dep} for {r['name']}")
print(f"mods: {len(lock['mods'])} files, {present} checked from cache")
for r in lock["mods"]:
    if r["src"] == "modrinth":
        if "26.3" not in r.get("game_versions", []) or "fabric" not in r.get("loaders", []):
            fails.append(f"modrinth entry not 26.3 fabric: {r['name']}")
    else:
        if not r.get("date_published"):
            warns.append(f"curseforge entry has no upload date: {r['name']}")

# ---------------------------------------------------------------- packwiz + mrpack
print("== packwiz + mrpack ==")
pack_txt = open(os.path.join(ROOT, "pack.toml")).read()
idx_txt = open(os.path.join(ROOT, "index.toml")).read()
idx_hash = hashlib.sha256(idx_txt.encode()).hexdigest()
if f'hash = "{idx_hash}"' not in pack_txt:
    fails.append("pack.toml index hash does not match index.toml")
for block in idx_txt.split("[[files]]")[1:]:
    f = [l.split("=", 1)[1].strip().strip('"') for l in block.strip().splitlines() if l.startswith("file = ")][0]
    h = [l.split("=", 1)[1].strip().strip('"') for l in block.strip().splitlines() if l.startswith("hash = ")][0]
    full = os.path.join(ROOT, f)
    if not os.path.exists(full):
        fails.append(f"index file missing: {f}")
    elif sha(full, "sha256") != h:
        fails.append(f"index hash mismatch: {f}")
for need in ("config/levelz.json5", "config/waybound/quests/pack.json"):
    if need not in idx_txt:
        fails.append(f"index.toml missing {need}")

mrpack = os.path.join(ROOT, "dist", f"axolomeh-{lock['version']}.mrpack")
if not os.path.exists(mrpack):
    fails.append("mrpack missing")
else:
    z = zipfile.ZipFile(mrpack)
    names = z.namelist()
    if "modrinth.index.json" not in names:
        fails.append("mrpack has no modrinth.index.json")
    mi = json.loads(z.read("modrinth.index.json"))
    if mi["formatVersion"] != 1 or mi["game"] != "minecraft":
        fails.append("mrpack header bad")
    if mi["dependencies"] != {"minecraft": "26.3", "fabric-loader": "0.20.1"}:
        fails.append(f"mrpack dependencies bad: {mi['dependencies']}")
    if len(mi["files"]) != len(lock["mods"]):
        fails.append("mrpack file count != lock count")
    for f in mi["files"]:
        if not f["path"].startswith("mods/") or not f["downloads"] or "sha1" not in f["hashes"] or "sha512" not in f["hashes"]:
            fails.append(f"mrpack bad file entry {f.get('path')}")
        if f["env"] not in ({"client": "required", "server": "required"}, {"client": "required", "server": "unsupported"}, {"client": "unsupported", "server": "required"}):
            fails.append(f"mrpack bad env {f.get('path')}")
    ov = [n for n in names if n.startswith("overrides/")]
    for need in ("overrides/config/levelz.json5", "overrides/config/waybound/quests/pack.json",
                 f"overrides/mods/{lock['data_mod']['file']}"):
        if need not in ov:
            fails.append(f"mrpack missing {need}")
    # overrides match repo files
    for n in ov:
        rel = n[len("overrides/"):]
        full = os.path.join(ROOT, rel)
        if os.path.exists(full) and z.read(n) != open(full, "rb").read():
            fails.append(f"mrpack override differs from repo: {rel}")
    print(f"mrpack: {len(mi['files'])} remote files, {len(ov)} overrides")

# ---------------------------------------------------------------- Waybound book
print("== waybound book ==")
book = json.load(open(os.path.join(ROOT, "config", "waybound", "quests", "pack.json")))
TOP = {"schema", "id", "revision", "title", "chapters", "types", "quests", "journals", "reputation_groups", "chapter_text", "features", "settings"}
CH = {"id", "title", "subtitle", "ownership", "introduction", "completion", "tree", "quest_groups", "chapter_group", "journey", "appearance", "hidden_from_journal", "ftb_source_visibility", "ftb_source"}
QK = {"id", "title", "subtitle", "description", "hint", "chapter", "type", "guide_page", "ponder_item", "ownership", "optional", "archived", "visibility", "dependency_visibility", "reveal_after_tasks", "repeat_on_claim", "latch_tasks", "sequential_tasks", "max_completable_dependants", "progression", "prerequisites", "objectives", "rewards", "artwork", "appearance", "position", "text_styles", "quest_group", "chapter_links", "difficulty", "length", "recommended_level", "recommended_item", "announce_completion", "time_limit_seconds", "repeat_seconds", "max_repeats", "streak_period", "fail_on_death", "retry_delay_seconds", "minimum_objectives", "quest_points", "guild_points", "season_week", "map", "dialogue", "journey", "ignore_reward_blocking", "disable_toast", "hide_text_until_complete", "individual_rewards", "tags", "ftb_missing_item_tags", "ftb_missing_items", "ftb_missing_namespaces", "ftb_missing_scripts", "ftb_missing_targets", "ftb_item_repair", "ftb_preset_applied", "ftb_original", "ftb_locked", "ftb_simplified", "ftb_prior_gate", "ftb_placeholder"}
OBJ_FIELDS = {"id", "type", "version", "data", "stage", "bonus_rewards", "entity_display", "appearance", "optional", "label"}
REW_FIELDS = {"id", "type", "version", "data", "exclude_from_claim_all", "auto_claim", "team_reward", "claim_group", "label", "appearance"}
OBJ_DATA = {"waybound:have": ({"item", "count"}, {"item", "count"}), "waybound:craft": ({"item", "count"}, {"item", "count"}),
            "waybound:kill": ({"entity", "count"}, {"entity", "count"}), "waybound:checkmark": ({"count"}, {"count"})}
REW_DATA = {"waybound:item": ({"item", "count"}, {"item", "count"}), "waybound:xp": ({"points"}, {"points"})}
idx = json.load(open(os.path.join(ROOT, "tools", "item_index.json")))
ITEMS = {ns: set(v) for ns, v in idx["items"].items()}
ENT = {ns: set(v) for ns, v in idx["entities"].items()}
unknown_top = set(book) - TOP
if unknown_top:
    fails.append(f"book unknown top-level fields: {unknown_top}")
if book.get("schema") != 1:
    fails.append("book schema != 1")
if not book.get("id", "").startswith("axolomeh:"):
    fails.append("book id namespace")
for j in book.get("journals", {}):
    if j not in ("story", "quests"):
        fails.append(f"book unknown journal {j}")
chs = {}
for c in book["chapters"]:
    unk = set(c) - CH
    if unk:
        fails.append(f"chapter {c.get('id')} unknown fields {unk}")
    if "icon" in c:
        fails.append(f"chapter {c.get('id')} must not have icon")
    for k in ("id", "title", "ownership", "introduction", "completion", "appearance"):
        if k not in c:
            fails.append(f"chapter {c.get('id')} missing {k}")
    icon = c.get("appearance", {}).get("icon", {})
    if icon.get("kind") != "item" or not icon.get("resource"):
        fails.append(f"chapter {c.get('id')} bad icon")
    chs[c["id"]] = c
qids = set()
counts = collections.Counter()
obj_total = 0
for i, q in enumerate(book["quests"]):
    loc = q.get("id", f"#{i}")
    unk = set(q) - QK
    if unk:
        fails.append(f"{loc} unknown fields {unk}")
    if "icon" in q:
        fails.append(f"{loc} must not have icon")
    for k in ("id", "title", "chapter", "ownership", "objectives", "appearance", "position"):
        if k not in q:
            fails.append(f"{loc} missing {k}")
    if q.get("chapter") not in chs:
        fails.append(f"{loc} unknown chapter")
    counts[q.get("chapter")] += 1
    if q["id"] in qids:
        fails.append(f"{loc} duplicate id")
    qids.add(q["id"])
    icon = q.get("appearance", {}).get("icon", {})
    if icon.get("kind") != "item" or not icon.get("resource"):
        fails.append(f"{loc} bad icon")
    else:
        ns, _, nm = icon["resource"].partition(":")
        if ns != "minecraft" and icon["resource"] not in ITEMS.get(ns, set()):
            fails.append(f"{loc} icon item unknown {icon['resource']}")
    pos = q.get("position", {})
    if not isinstance(pos.get("x"), int) or not isinstance(pos.get("y"), int) or not (-8192 <= pos["x"] <= 8192 and -8192 <= pos["y"] <= 8192):
        fails.append(f"{loc} bad position")
    for p in q.get("prerequisites", {}).get("quests", []):
        if p not in qids and p not in {x["id"] for x in book["quests"]}:
            fails.append(f"{loc} unknown prerequisite {p}")
    if not q["objectives"]:
        fails.append(f"{loc} no objectives")
    for o in q["objectives"]:
        obj_total += 1
        if set(o) - OBJ_FIELDS:
            fails.append(f"{loc} objective unknown fields {set(o) - OBJ_FIELDS}")
        t = o.get("type")
        if t not in OBJ_DATA:
            fails.append(f"{loc} objective type not checked: {t}")
            continue
        req, allowed = OBJ_DATA[t]
        d = o.get("data", {})
        if not isinstance(d, dict) or set(d) != allowed:
            fails.append(f"{loc} objective data keys {set(d)} != {allowed}")
        c = d.get("count")
        if type(c) is not int or not (1 <= c <= 2147483647):
            fails.append(f"{loc} objective count invalid: {c!r}")
        if t == "waybound:checkmark" and c != 1:
            fails.append(f"{loc} checkmark count must be 1")
        if "item" in d:
            ns, _, nm = d["item"].partition(":")
            if ns != "minecraft" and d["item"] not in ITEMS.get(ns, set()):
                fails.append(f"{loc} objective item unknown {d['item']}")
        if "entity" in d:
            ns, _, nm = d["entity"].partition(":")
            if ns != "minecraft" and nm not in ENT.get(ns, set()):
                fails.append(f"{loc} objective entity unknown {d['entity']}")
    for r in q.get("rewards", []):
        if set(r) - REW_FIELDS:
            fails.append(f"{loc} reward unknown fields {set(r) - REW_FIELDS}")
        t = r.get("type")
        if t not in REW_DATA:
            fails.append(f"{loc} reward type not checked: {t}")
            continue
        req, allowed = REW_DATA[t]
        d = r.get("data", {})
        if not isinstance(d, dict) or set(d) != allowed:
            fails.append(f"{loc} reward data keys {set(d)} != {allowed}")
        if t == "waybound:item":
            ns, _, nm = d["item"].partition(":")
            if ns != "minecraft" and d["item"] not in ITEMS.get(ns, set()):
                fails.append(f"{loc} reward item unknown {d['item']}")
            if type(d.get("count")) is not int or not (1 <= d["count"] <= 2147483647):
                fails.append(f"{loc} reward count invalid")
        if t == "waybound:xp" and (type(d.get("points")) is not int or d["points"] < 1):
            fails.append(f"{loc} xp points invalid")
print(f"book: {len(book['chapters'])} chapters, {len(book['quests'])} quests, {obj_total} objectives, revision {book.get('revision')}")
if len(book["chapters"]) < 10:
    fails.append("book has fewer than 10 chapters")
if len(book["quests"]) < 150:
    fails.append("book has fewer than 150 quests")
for cid in chs:
    print(f"  {cid}: {counts[cid]}")

# ---------------------------------------------------------------- LevelZ gating
print("== levelz gating ==")
res = json.load(open(os.path.join(ROOT, "data-mod", "src", "data", "levelz", "restriction", "axolomeh.json")))
defsd = json.load(open("/tmp/levelz-default-skill.json")) if os.path.exists("/tmp/levelz-default-skill.json") else {}
skills_ok = set(defsd)
seen_items = {}
total = 0
for key, grp in res.items():
    if grp.get("replace") is not False:
        fails.append(f"restriction {key} replace must be false")
    for sk, lvl in grp["skills"].items():
        if skills_ok and sk not in skills_ok:
            fails.append(f"restriction {key} unknown skill {sk}")
        if not (1 <= lvl <= 100):
            fails.append(f"restriction {key} level out of range")
    for it in grp["items"]:
        total += 1
        ns, _, nm = it.partition(":")
        if it not in ITEMS.get(ns, set()):
            fails.append(f"restriction {key} unknown item {it}")
        if it in seen_items:
            fails.append(f"item {it} in two groups {seen_items[it]} and {key}")
        seen_items[it] = key
skill_data = json.load(open(os.path.join(ROOT, "data-mod", "src", "data", "levelz", "skill", "axolomeh_skills.json")))
if len(skill_data) != 12 or any(v.get("level") != 100 for v in skill_data.values()):
    fails.append("skill override must set all 12 skills to 100")
jar = os.path.join(ROOT, "data-mod", lock["data_mod"]["file"])
z = zipfile.ZipFile(jar)
for need in ("fabric.mod.json", "data/levelz/restriction/axolomeh.json", "data/levelz/skill/axolomeh_skills.json"):
    if need not in z.namelist():
        fails.append(f"data mod jar missing {need}")
print(f"gated items: {total}, groups: {len(res)}")

# ---------------------------------------------------------------- result
print("\n== WARNINGS ==")
for w in warns:
    print("  ", w)
print("\n== FAILURES ==")
for f in fails:
    print("  ", f)
print(f"\nRESULT: {len(fails)} failures, {len(warns)} warnings")
sys.exit(1 if fails else 0)
