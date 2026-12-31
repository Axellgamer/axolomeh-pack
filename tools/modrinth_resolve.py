#!/usr/bin/env python3
"""Resolve approved Modrinth mods to the newest 26.3 Fabric file, plus required dependencies."""
import json, sys, time, urllib.parse, urllib.request

UA = "axolomeh-pack-builder/1.0 (github.com/Axellgamer)"
MC = "26.3"
LOADER = "fabric"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/mr_resolved.json"

# slug -> display name
PICKS = {
    # --- base mods from the screenshots (Modrinth side)
    "create-fly": "Create Fly",
    "create-fly-steam-n-rails-continued": "Create Fly: Steam 'n' Rails Continued",
    "create-fly-power-grid-unofficial-port": "Create Fly: Power Grid (Unofficial Port)",
    "create-fly-diesel-generators-unofficial-port": "Create Fly: Diesel Generators (Unofficial Port)",
    "create-fly-bells-whistles-unofficial-port": "Create Fly: Bells & Whistles (Unofficial Port)",
    "create-fly-blocks-bogies-unofficial-port": "Create Fly: Blocks & Bogies (Unofficial Port)",
    "copycats-plus-createfly-port": "Copycats+ CreateFly Port",
    "serene-seasons": "Serene Seasons",
    "tough-as-nails": "Tough As Nails",
    "fabric-api": "Fabric API",
    # --- leveling / quests
    "levelz": "LevelZ",
    "boss-checklist": "Boss Checklist",
    # --- combat / RPG / magic
    "better-combat": "Better Combat",
    "medievalweapons": "MedievalWeapons",
    "epic-knights-shields-armor-and-weapons": "Epic Knights: Shields Armor and Weapons",
    "axes-are-weapons": "Axes Are Weapons",
    "wizards": "Wizards (RPG Series)",
    "paladins-and-priests": "Paladins & Priests (RPG Series)",
    "archers": "Archers (RPG Series)",
    "rogues-and-warriors": "Rogues & Warriors (RPG Series)",
    "jewelry": "Jewelry (RPG Series)",
    "runes": "Runes",
    "endrem": "End Remastered",
    "the-graveyard-fabric": "The Graveyard",
    "friends-and-foes": "Friends&Foes",
    "naturalist": "Naturalist",
    "voidz": "VoidZ",
    "adventurez": "AdventureZ",
    "mythic-upgrades": "Mythic Upgrades",
    "advanced-netherite": "Advanced Netherite",
    "travelersbackpack": "Traveler's Backpack",
    "waystones": "Waystones",
    "jei": "Just Enough Items (JEI)",
    "appleskin": "AppleSkin",
    "mouse-tweaks": "Mouse Tweaks",
    "zoomify": "Zoomify (Zoom)",
    "sound-physics-remastered": "Sound Physics Remastered",
    "lambdynamiclights": "LambDynamicLights - Dynamic Lights",
    "fallingleaves": "Falling Leaves",
    # --- realism (light)
    "farmers-delight-refabricated": "Farmer's Delight Refabricated",
    "snow-real-magic": "Snow! Real Magic!",
    "realistic-bees": "Realistic Bees",
    # --- world / exploration
    "explorers-compass": "Explorer's Compass",
    "natures-compass": "Nature's Compass",
    "ati-structures-vanilla-edition": "ATi Structures - Vanilla Edition",
    "moogs-voyager-structures": "MVS - Moog's Voyager Structures",
    # --- performance
    "sodium": "Sodium",
    "sodium-extra": "Sodium Extra",
    "reeses-sodium-options": "Reese's Sodium Options",
    "lithium": "Lithium",
    "ferrite-core": "FerriteCore",
    "immediatelyfast": "ImmediatelyFast",
    "krypton": "Krypton",
    "entityculling": "Entity Culling",
    "dynamic-fps": "Dynamic FPS",
    "c2me-fabric": "Concurrent Chunk Management Engine (Fabric)",
    "moreculling": "More Culling",
    "modernfix-mvus": "ModernFix-mVUS",
    "badoptimizations": "BadOptimizations",
    "clumps": "Clumps",
    "ebe-reloaded": "Enhanced Block Entities Reloaded",
    "scalablelux": "ScalableLux",
    "ksyxis": "Ksyxis",
    "debugify": "Debugify",
    "language-reload": "Language Reload",
    # --- accessibility / UI
    "modmenu": "Mod Menu",
    "controlling": "Controlling",
    "searchables": "Searchables",
    "crafting-tweaks": "Crafting Tweaks",
    "chat-heads": "Chat Heads",
    "betterf3": "BetterF3",
    "inventory-sorting": "Inventory Sorting",
    "colorblindness-client": "ColorBlindness Client",
}

_cache = {}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode())
        except Exception:
            if attempt == 2:
                raise
            time.sleep(1.5)


def project(slug):
    if ("p", slug) not in _cache:
        _cache[("p", slug)] = get(f"https://api.modrinth.com/v2/project/{slug}")
    return _cache[("p", slug)]


def versions(slug):
    if ("v", slug) not in _cache:
        q = urllib.parse.quote(json.dumps([MC]))
        l = urllib.parse.quote(json.dumps([LOADER]))
        _cache[("v", slug)] = get(f"https://api.modrinth.com/v2/project/{slug}/version?loaders={l}&game_versions={q}")
        time.sleep(0.1)
    return _cache[("v", slug)]


def pick_version(slug, want_id=None):
    vs = versions(slug)
    if want_id:
        for v in vs:
            if v["id"] == want_id:
                return v
    if not vs:
        return None
    vs = sorted(vs, key=lambda v: v["date_published"], reverse=True)
    return vs[0]


resolved = {}
missing = []
deps_missing = {}


def add(slug, required_by, want_id=None, label=None):
    p = project(slug)
    v = pick_version(slug, want_id)
    if v is None:
        missing.append({"slug": slug, "label": label, "required_by": required_by, "note": "no 26.3 Fabric version"})
        return False
    f = next((x for x in v["files"] if x.get("primary")), v["files"][0])
    rec = resolved.get(p["id"])
    if rec is None:
        rec = {
            "slug": p["slug"], "title": p["title"], "project_id": p["id"],
            "version_id": v["id"], "version_number": v["version_number"], "name": v["name"],
            "date_published": v["date_published"], "game_versions": v["game_versions"],
            "loaders": v["loaders"], "version_type": v["version_type"],
            "file": f["filename"], "url": f["url"], "sha512": f["hashes"]["sha512"],
            "size": f["size"], "required_by": [required_by] if required_by else ["modlist"],
            "deps": [], "label": label or p["title"],
        }
        resolved[p["id"]] = rec
        for d in v.get("dependencies", []):
            if d.get("dependency_type") != "required":
                continue
            rec["deps"].append(d)
    else:
        if required_by and required_by not in rec["required_by"]:
            rec["required_by"].append(required_by)
    return True


queue = [(slug, None, None, name) for slug, name in PICKS.items()]
seen = set()
while queue:
    slug, want_id, parent, label = queue.pop(0)
    key = (slug, want_id)
    if key in seen:
        continue
    seen.add(key)
    try:
        ok = add(slug, parent, want_id, label)
    except Exception as e:
        missing.append({"slug": slug, "label": label, "required_by": parent, "note": f"error: {e}"})
        continue
    if not ok:
        continue
    p = _cache[("p", slug)]
    rec = resolved[p["id"]]
    if parent is None and label:
        rec["label"] = label
        rec["direct"] = True
    for d in rec["deps"]:
        pid = d.get("project_id")
        vid = d.get("version_id")
        if not pid:
            continue
        try:
            dp = get(f"https://api.modrinth.com/v2/project/{pid}")
        except Exception as e:
            deps_missing.setdefault(parent or p["slug"], []).append(f"{pid}: {e}")
            continue
        if dp["id"] in resolved:
            if p["slug"] not in resolved[dp["id"]]["required_by"]:
                resolved[dp["id"]]["required_by"].append(p["slug"])
            continue
        queue.append((dp["slug"], vid, p["slug"], dp["title"]))

out = {
    "mc": MC,
    "resolved": list(resolved.values()),
    "missing": missing,
    "deps_missing": deps_missing,
}
json.dump(out, open(OUT, "w"), indent=1)
print(f"resolved {len(resolved)} files; missing picks {len(missing)}; dep errors {len(deps_missing)}")
for m in missing:
    print("MISSING", json.dumps(m))
for k, v in deps_missing.items():
    print("DEPERR", k, v)
print("\n-- all resolved --")
for r in sorted(resolved.values(), key=lambda r: r["title"].lower()):
    d = "DIRECT" if r.get("direct") else "dep:" + ",".join(r["required_by"][:3])
    print(f"  {r['title']} | {r['file']} | {r['version_number']} | {r['date_published'][:10]} | {r['version_type']} | {r['size']//1024} KB | {d}")
print("\n-- non-26.3 or non-fabric --")
for r in resolved.values():
    if MC not in r["game_versions"] or "fabric" not in r["loaders"]:
        print("  BAD VERSION:", r["title"], r["game_versions"], r["loaders"])
