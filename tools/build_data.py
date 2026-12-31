#!/usr/bin/env python3
"""Build the axolomeh-data companion mod source + jar.

Data-only Fabric mod. It carries:
  data/levelz/restriction/axolomeh.json   - LevelZ item requirements (26.3 format)
  data/levelz/skill/axolomeh_skills.json  - LevelZ skill max levels raised to 100

Usage: python3 tools/build_data.py   (needs tools/item_index.json and /tmp/levelz-default-skill.json)
"""
import json, os, re, zipfile, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = json.load(open(os.path.join(ROOT, "tools", "item_index.json")))
ITEMS = {ns: set(v) for ns, v in INDEX["items"].items()}
MOD_VERSION = "1.0.0"
SKILL_MAX_LEVEL = 100


def has(item):
    ns, _ = item.split(":", 1)
    return item in ITEMS.get(ns, set())


missing_used = []


def all_items(ns):
    return sorted(ITEMS.get(ns, []))


chosen = {}


def put(item, skill, level, group):
    if not has(item):
        missing_used.append(item)
        return
    if item not in chosen:
        chosen[item] = (skill, level, group)


ARMOR_END = ("helmet", "chestplate", "leggings", "boots")
TOOL_END = ("pickaxe", "shovel", "hoe")
WEAPON_END = ("sword", "axe", "macuahuitl", "trident", "dagger", "spear", "claymore", "mace", "hammer")
AXE_SHIELD = ("shield", "buckler", "pavese", "rondache", "tartsche", "phalanx")
WEAPON_SUFFIX = (
    "ahlspiess", "bastardsword", "claymore", "halberd", "concavehalberd", "estoc", "flamebladedsword",
    "guisarme", "mace", "heavymace", "warhammer", "heavywarhammer", "katzbalger", "lochaberaxe",
    "lucernhammer", "morgenstern", "chainmorgenstern", "pike", "ranseur", "shortsword", "stylet",
    "zweihander", "club", "barbedclub", "messer", "pitchfork", "pole", "longbow", "sword", "axe",
    "hammer", "halberd", "lance", "dagger", "bow", "crossbow", "staff", "flail",
)
ARMOR_WORDS = (
    "helmet", "chestplate", "leggings", "boots", "barding", "horseshoe", "armet", "barbute",
    "bascinet", "greathelm", "kettlehat", "sallet", "stechhelm", "shishak", "coif", "brigandine",
    "gambeson", "cuirassier", "crusader", "gothic", "kastenbrust", "lamellar", "maximilian", "norman",
    "platemail", "wingedhussar", "xivcenturyknight", "halfarmor", "jousting", "pantyhose", "woolen",
    "leather", "chainmail", "knight", "ceremonial", "noble", "grand", "medieval", "crown", "hood",
    "robe", "greaves", "pauldrons", "cuirass", "hauberk", "tunic", "cap", "cowl", "mask",
)

# ---------------------------------------------------------------- EARLY 1-20 (travel + first runes + eyes)
for it in ("explorerscompass:explorerscompass", "naturescompass:naturescompass"):
    put(it, "constitution", 5, "early_travel")
put("travelersbackpack:standard", "agility", 5, "early_travel")
put("waystones:warp_stone", "constitution", 5, "early_travel")
put("runes:crafting_altar", "magic", 10, "early_runes")
put("runes:arcane_stone", "magic", 10, "early_runes")
EYES = ["old_eye", "rogue_eye", "nether_eye", "cold_eye", "corrupted_eye", "magical_eye", "black_eye",
        "lost_eye", "cursed_eye", "guardian_eye", "wither_eye", "exotic_eye", "undead_eye", "witch_eye",
        "evil_eye", "cryptic_eye"]
for e in EYES:
    put(f"endrem:{e}", "magic", 20 if e == "lost_eye" else 10, "eye_ledger")

# ---------------------------------------------------------------- MedievalWeapons (20 / 30 / 40)
for it in all_items("medievalweapons"):
    name = it.split(":")[1]
    lvl = 20
    if name.startswith("netherite_"):
        lvl = 40
    elif name.startswith("diamond_"):
        lvl = 30
    elif name in ("deathsinger_sword", "thalleous_sword", "tidesinger_staff"):
        lvl = 40
    if name.endswith("_bow"):
        put(it, "archery", lvl, "medievalweapons")
    elif name.endswith("_staff"):
        put(it, "magic", lvl, "medievalweapons")
    else:
        put(it, "melee", lvl, "medievalweapons")

# ---------------------------------------------------------------- Epic Knights (magistuarmory)
def strip_suffix(name):
    n = name
    for s in ("_blocking", "_raised", "_with_plume"):
        if n.endswith(s):
            n = n[: -len(s)]
    return n


def epic_knight_kind(name):
    if re.search(r"(template|ingot|nugget|_block$|decoration|pattern|plume|hilt|blacksmith|barding|horseshoe)", name):
        return None
    base = strip_suffix(name)
    parts = base.split("_")
    last = parts[-1]
    if last in ARMOR_END:
        return "armor"
    if any(w in base for w in AXE_SHIELD):
        return "shield"
    if last in WEAPON_SUFFIX:
        return "weapon"
    if any(w in base for w in ARMOR_WORDS):
        return "armor"
    return None


EPIC_TIER = {
    "wood": 20, "stone": 20, "copper": 20, "tin": 20, "bronze": 20, "iron": 20, "steel": 20,
    "silver": 25, "gold": 25, "chainmail": 20, "leather": 20, "woolen": 20,
    "diamond": 30, "netherite": 40,
}


def epic_knight_level(name):
    first = name.split("_")[0]
    if first in EPIC_TIER:
        return EPIC_TIER[first]
    if "netherite" in name:
        return 40
    if "diamond" in name:
        return 30
    return 25


for it in all_items("magistuarmory"):
    name = it.split(":")[1]
    kind = epic_knight_kind(name)
    if kind is None:
        continue
    lvl = epic_knight_level(name)
    if kind == "weapon":
        put(it, "melee", lvl, "epic_knights")
    elif kind == "shield":
        put(it, "defense", max(20, lvl - (5 if lvl == 40 else 0)), "epic_knights")
    else:
        put(it, "defense", lvl, "epic_knights")

# ---------------------------------------------------------------- RPG series + Runes + Jewelry
def spell_level(name):
    if name.startswith(("aeternium_", "aether_", "netherite_", "ruby_", "smaragdant_")) or "aether_" in name:
        return 40
    if name.startswith("diamond_"):
        return 30
    return 20


for ns in ("wizards", "paladins", "archers", "rogues"):
    for it in all_items(ns):
        name = it.split(":")[1]
        lvl = spell_level(name)
        if name.endswith(("_workbench", "workbench")):
            continue
        if ns == "wizards":
            if "robe" in name:
                put(it, "defense", lvl, "rpg_series")
            elif name.startswith(("staff_", "wand_")) or name == "aether_wizard_staff":
                put(it, "magic", 30 if lvl == 40 else 25, "rpg_series")
            elif name.startswith(("spell_book_", "spell_scroll_")):
                put(it, "magic", 20, "rpg_series")
            continue
        if ns == "paladins":
            if "robe" in name or "armor" in name:
                put(it, "defense", lvl, "rpg_series")
            elif "staff" in name or "wand" in name:
                put(it, "magic", 30 if lvl == 40 else 25, "rpg_series")
            elif "shield" in name:
                put(it, "defense", 30 if lvl == 40 else 25, "rpg_series")
            elif name.startswith(("spell_book_", "spell_scroll_")):
                put(it, "magic", 20, "rpg_series")
            else:
                put(it, "melee", 30 if lvl == 40 else 25, "rpg_series")
            continue
        if ns == "archers":
            if "armor" in name:
                put(it, "defense", lvl, "rpg_series")
            elif name.startswith(("spell_book_", "spell_scroll_")):
                put(it, "magic", 20, "rpg_series")
            elif "bow" in name or "crossbow" in name or "hook" in name or "quiver" in name:
                put(it, "archery", 30 if lvl == 40 else 25 if "quiver" not in name else 20, "rpg_series")
            elif "spear" in name:
                put(it, "melee", 30 if lvl == 40 else 25, "rpg_series")
            else:
                put(it, "archery", 25, "rpg_series")
            continue
        if ns == "rogues":
            if "armor" in name:
                put(it, "defense", lvl, "rpg_series")
            elif name.startswith(("spell_book_", "spell_scroll_")):
                put(it, "magic", 20, "rpg_series")
            else:
                put(it, "melee", 30 if lvl == 40 else 25, "rpg_series")

for it in all_items("jewelry"):
    name = it.split(":")[1]
    if name.endswith(("_ring", "_necklace")):
        lvl = 35 if name.startswith("unique_") or name.startswith("netherite_") else 25
        put(it, "magic", lvl, "jewelry")

for it in all_items("runes"):
    name = it.split(":")[1]
    if name.endswith(("_stone", "_pouch")):
        put(it, "magic", 25, "runes")

# ---------------------------------------------------------------- AdventureZ gilded netherite (35)
for it in all_items("adventurez"):
    name = it.split(":")[1]
    if not name.startswith("gilded_netherite_"):
        continue
    if name.endswith(ARMOR_END):
        put(it, "defense", 35, "gilded_netherite")
    elif name.endswith(TOOL_END):
        put(it, "mining", 35, "gilded_netherite")
    elif name.endswith(("sword", "axe")):
        put(it, "melee", 35, "gilded_netherite")

# ---------------------------------------------------------------- High 40-60: Advanced Netherite, Mythic Upgrades
for it in all_items("advancednetherite"):
    name = it.split(":")[1]
    tier = None
    for mat, lvl in (("netherite_iron_", 40), ("netherite_gold_", 45), ("netherite_emerald_", 50), ("netherite_diamond_", 55)):
        if name.startswith(mat):
            tier = lvl
    if tier is None:
        continue
    if name.endswith(ARMOR_END):
        put(it, "defense", tier, "advanced_netherite")
    elif name.endswith(TOOL_END):
        put(it, "mining", tier, "advanced_netherite")
    elif name.endswith(("sword", "axe", "spear")):
        put(it, "melee", tier, "advanced_netherite")

MYTHIC = {"ametrine": 45, "citrine": 45, "topaz": 45, "peridot": 50, "aquamarine": 50, "jade": 55, "ruby": 55, "sapphire": 55}
for it in all_items("mythicupgrades"):
    name = it.split(":")[1]
    mat = name.split("_")[0]
    if mat not in MYTHIC:
        continue
    lvl = MYTHIC[mat]
    if name.endswith(ARMOR_END):
        put(it, "defense", lvl, "mythic_upgrades")
    elif name.endswith(TOOL_END):
        put(it, "mining", lvl, "mythic_upgrades")
    elif name.endswith(("sword", "axe", "spear")):
        put(it, "melee", lvl, "mythic_upgrades")

# ---------------------------------------------------------------- Endgame 60+: Ice and Fire gear
FIRST_TIER = {
    "silver": 20, "myrmex": 30, "amphithere": 30, "deathworm": 35, "troll": 35, "tide": 35,
    "dread": 40, "dragonbone": 60, "dragonsteel": 65, "armor": 60,
}
for it in all_items("iceandfire_fabric"):
    name = it.split(":")[1]
    first = name.split("_")[0]
    if first not in FIRST_TIER:
        continue
    if name.startswith("dragonarmor_") or name.startswith("dragonbone_arrow"):
        continue
    lvl = FIRST_TIER[first]
    if name.endswith(ARMOR_END):
        put(it, "defense", lvl, "iceandfire")
    elif name.endswith(TOOL_END):
        put(it, "mining", lvl, "iceandfire")
    elif name.endswith("bow"):
        put(it, "archery", lvl, "iceandfire")
    elif name.endswith("staff"):
        put(it, "magic", lvl, "iceandfire")
    elif name.endswith(("sword", "axe", "macuahuitl", "trident", "dagger", "spear")):
        put(it, "melee", lvl, "iceandfire")

if missing_used:
    print("WARNING: ids not found in item index:", missing_used)

# ---------------------------------------------------------------- emit restriction json
groups = collections.defaultdict(list)
for item, (skill, level, group) in chosen.items():
    groups[(skill, level, group)].append(item)

restriction = {}
for (skill, level, group), items in sorted(groups.items(), key=lambda kv: (kv[0][1], kv[0][0], kv[0][2])):
    key = f"{skill}_{level}_{group}"
    assert key not in restriction
    restriction[key] = {
        "replace": False,
        "skills": {skill: level},
        "items": sorted(items),
    }

# ---------------------------------------------------------------- skill override (max level 100)
default_skills = json.load(open("/tmp/levelz-default-skill.json"))
skills = collections.OrderedDict()
for key, data in default_skills.items():
    d = dict(data)
    d["replace"] = True
    d["level"] = SKILL_MAX_LEVEL
    skills[key] = d

src = os.path.join(ROOT, "data-mod", "src")
for d in ("data/levelz/restriction", "data/levelz/skill"):
    os.makedirs(os.path.join(src, *d.split("/")), exist_ok=True)
json.dump(restriction, open(os.path.join(src, "data", "levelz", "restriction", "axolomeh.json"), "w"), indent=1)
json.dump(skills, open(os.path.join(src, "data", "levelz", "skill", "axolomeh_skills.json"), "w"), indent=1)

fabric_mod = {
    "schemaVersion": 1,
    "id": "axolomeh_data",
    "version": MOD_VERSION,
    "name": "Axolomeh Data (LevelZ gating)",
    "description": "Data-only companion for the axolomeh pack. Adds LevelZ item requirements for modded weapons, armor and tools, and raises the LevelZ skill cap to 100.",
    "authors": ["Axellgamer"],
    "license": "MIT",
    "environment": "*",
    "depends": {"fabricloader": ">=0.20.0", "minecraft": "26.3", "java": ">=25", "fabric-api": "*"},
}
json.dump(fabric_mod, open(os.path.join(src, "fabric.mod.json"), "w"), indent=1)

jar_path = os.path.join(ROOT, "data-mod", f"axolomeh-data-{MOD_VERSION}.jar")
if os.path.exists(jar_path):
    os.remove(jar_path)
with zipfile.ZipFile(jar_path, "w", zipfile.ZIP_DEFLATED) as z:
    for base, _, files in os.walk(src):
        for f in sorted(files):
            full = os.path.join(base, f)
            z.write(full, os.path.relpath(full, src))

summary = collections.Counter()
for item, (skill, level, group) in chosen.items():
    if level <= 20:
        band = "early (1-20)"
    elif level <= 40:
        band = "mid (20-40)"
    elif level <= 60:
        band = "high (40-60)"
    else:
        band = "endgame (60+)"
    summary[band] += 1
print("gated items:", len(chosen))
for k in ("early (1-20)", "mid (20-40)", "high (40-60)", "endgame (60+)"):
    print(f"  {k}: {summary[k]}")
print("restriction groups:", len(restriction))
print("jar:", jar_path, os.path.getsize(jar_path), "bytes")

out = {
    "gated_items": len(chosen),
    "bands": dict(summary),
    "restriction_groups": len(restriction),
    "groups": [
        {"key": k, "skill": v["skills"], "level": list(v["skills"].values())[0], "count": len(v["items"]), "items": v["items"]}
        for k, v in restriction.items()
    ],
}
json.dump(out, open(os.path.join(ROOT, "tools", "gating_summary.json"), "w"), indent=1)
