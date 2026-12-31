#!/usr/bin/env python3
"""Build tools/item_index.json (item ids + entity ids) from /tmp/analysis.json.

Inputs: /tmp/analysis.json (see tools/analyze_mods.py), written after the jars are analyzed.
Items come from assets/<ns>/items/*.json inside the jars.
Entities come from assets/<ns>/lang/en_us.json keys shaped like entity.<ns>.<id>.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
analysis = json.load(open("/tmp/analysis.json"))

items = {ns: sorted(v) for ns, v in analysis.get("items", {}).items()}
entities = {}
ENT = re.compile(r"^entity\.([a-z0-9_]+)\.([a-z0-9_./]+)$")
for ns, lang in analysis.get("lang", {}).items():
    for key in lang:
        m = ENT.match(key)
        if m and m.group(1) == ns:
            ent = m.group(2).split(".")[0].replace("/", "_")
            if ent:
                entities.setdefault(ns, set()).add(ent)
entities = {ns: sorted(v) for ns, v in sorted(entities.items())}

out = {"items": items, "entities": entities}
json.dump(out, open(os.path.join(ROOT, "tools", "item_index.json"), "w"), indent=1)
print("item_index: namespaces with items:", len(items), "entities namespaces:", len(entities))
print("illusioner entities:", entities.get("illusioner"))
