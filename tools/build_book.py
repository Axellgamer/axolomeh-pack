#!/usr/bin/env python3
"""Build config/waybound/quests/pack.json for Waybound 3.3 (book schema 1).

Schema source: Waybound 3.3 Fabric jar (dev/muted/waybound/content/PackValidator$Check
and dev/muted/waybound/objective/ObjectiveTypes). Fields were read from the class files
in the jar (see tools/state/waybound_check_utf8.txt).
Icons live in appearance.icon -> {kind:"item", resource:"<item id>"}.
Positions live on quests as position -> {x:int, y:int}.
Every objective has integer data.count in 1..2147483647 (checkmark count is 1).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = "axolomeh"
BOOK_ID = f"{NS}:hearth_chronicles"
INDEX = json.load(open(os.path.join(ROOT, "tools", "item_index.json")))
ITEMS = {ns: set(v) for ns, v in INDEX["items"].items()}
ENTITIES = {ns: set(v) for ns, v in INDEX["entities"].items()}

# Vanilla ids used by this book (checked against the vanilla 26.3 item set by hand).
VANILLA_OK = set("""
crafting_table oak_planks oak_log spruce_log stick torch campfire cooked_beef bread baked_potato wheat
wheat_seeds carrot potato beetroot pumpkin melon_slice sugar egg leather iron_ingot gold_ingot copper_ingot
diamond emerald coal charcoal lapis_lazuli redstone string feather bone rotten_flesh gunpowder flint
flint_and_steel obsidian ender_pearl blaze_rod blaze_powder ghast_tear magma_cream nether_wart
netherite_ingot netherite_scrap ancient_debris netherite_upgrade_smithing_template anvil enchanting_table
bookshelf book paper red_bed furnace blast_furnace smoker chest barrel compass clock spyglass filled_map
lead name_tag saddle diamond_pickaxe iron_pickaxe stone_pickaxe wooden_pickaxe wooden_axe wooden_sword
stone_sword stone_axe iron_sword iron_axe iron_shovel iron_hoe iron_helmet iron_chestplate iron_leggings
iron_boots diamond_sword diamond_axe diamond_helmet diamond_chestplate diamond_leggings diamond_boots
leather_helmet leather_chestplate leather_leggings leather_boots shield bow arrow crossbow fishing_rod
shears bucket honey_bottle hay_block bone_meal bell lantern soul_lantern beehive honeycomb glass_bottle
honey_block amethyst_shard quartz ender_eye end_stone dragon_egg dragon_head elytra firework_rocket
shulker_shell end_crystal phantom_membrane rabbit_foot glow_ink_sac ink_sac heart_of_the_sea
prismarine_shard pufferfish cod salmon cooked_beef spider_eye fermented_spider_eye gold_block iron_block
diamond_block emerald_block redstone_block coal_block copper_block stone cobblestone andesite sand glass
white_wool snow_block packed_ice powder_snow_bucket blue_ice ice snowball sweet_berries glow_berries
cocoa_beans melon_seeds pumpkin_seeds composter cauldron smithing_table grindstone stonecutter
cartography_table fletching_table brewing_stand sweet_berries netherite_chestplate netherite_sword
enchanted_golden_apple golden_apple nether_star beacon experience_bottle totem_of_undying
wither_skeleton_skull fire_charge silk_touch nothing wither_rose
""".split())

problems = []


def need_item(item, where):
    ns, _ = item.split(":", 1)
    if ns == "minecraft":
        if item.split(":", 1)[1] not in VANILLA_OK:
            problems.append(f"{where}: minecraft item not in VANILLA_OK: {item}")
        return
    if item not in ITEMS.get(ns, set()):
        problems.append(f"{where}: unknown item {item}")


def need_entity(entity, where):
    ns, _ = entity.split(":", 1)
    if ns == "minecraft":
        return
    if entity.split(":", 1)[1] not in ENTITIES.get(ns, set()):
        problems.append(f"{where}: unknown entity {entity}")


def qid(q):
    return f"{NS}:{q}"


def icon_obj(item):
    need_item(item, "icon")
    return {"kind": "item", "resource": item}


def have(item, count=1):
    return {"type": "waybound:have", "version": 1, "data": {"item": item, "count": count}}


def craft(item, count=1):
    return {"type": "waybound:craft", "version": 1, "data": {"item": item, "count": count}}


def kill(entity, count=1):
    return {"type": "waybound:kill", "version": 1, "data": {"entity": entity, "count": count}}


def check():
    return {"type": "waybound:checkmark", "version": 1, "data": {"count": 1}}


def item_reward(item, count=1):
    return {"type": "waybound:item", "version": 1, "data": {"item": item, "count": count}}


def xp(points):
    return {"type": "waybound:xp", "version": 1, "data": {"points": points}}


chapters = [
    ("embers_rekindled", "I. Embers Rekindled", "minecraft:campfire",
     "You wake as a Wayfarer in a broken land. Build a hearth, learn the covenant of skills, and light the first stone.",
     "The first ember is lit, and the Order knows your name."),
    ("hearth_and_harvest", "II. Hearth & Harvest", "farmersdelight:cooking_pot",
     "A hearth feeds a realm. Farm, cook, and build a tavern table that will gather the free folk of Axolomeh.",
     "Your table is full, and the road ahead is warm."),
    ("seasons_of_axolomeh", "III. Seasons of Axolomeh", "sereneseasons:calendar",
     "The Covenant once kept the seasons in order. Learn to live with cold, heat, thirst, and snow.",
     "You have read the turning year and survived its harshest weather."),
    ("order_of_the_open_hearth", "IV. The Order of the Open Hearth", "waystones:andesite_waystone",
     "The Order was scattered when the Hollow Kings rose. Rebuild its hearthstones and map the old roads.",
     "The Order stands again: its hearths burn across the realm."),
    ("steel_and_oath", "V. Steel & Oath", "medievalweapons:iron_long_sword",
     "The armory of Axolomeh opens only to those with skill. Rise through the levels and earn each blade.",
     "Your oath is sworn in steel."),
    ("schools_of_magic", "VI. Schools of Magic", "runes:crafting_altar",
     "Carve runes, study the spell schools, and master the four paths of the RPG series.",
     "The libraries bow to you, and the runes burn bright."),
    ("rails_and_industry", "VII. Rails & Industry", "create:track_station",
     "The old Great Forge lives in gears and tracks. Rebuild it with Create Fly, then power it with wire and diesel.",
     "Your rails reach the horizon and your engines never rest."),
    ("beasts_and_hauntings", "VIII. Beasts & Hauntings", "graveyard:altar",
     "Wild beasts roam the new forests. Older, colder things have woken in the crypts.",
     "The wild lands are quiet again."),
    ("the_dragons_wake", "IX. The Dragons Wake", "iceandfire_fabric:bestiary",
     "When the Hearthwardens broke the Covenant, the dragons stirred. Read the old bestiaries and face them.",
     "Dragons answer to you now, or they are gone."),
    ("hollow_kings", "X. The Hollow Kings", "bosses_of_mass_destruction:obsidian_heart",
     "Four Hollow Kings rose from the wounds of the world. Bring down every boss that holds a shard of the old fire.",
     "The Hollow Kingsthrones sit empty."),
    ("sixteen_embers_ledger", "XI. The Sixteen Embers Ledger", "endrem:ancient_portal_frame",
     "Sixteen lost embers open the road to the final forge. Each entry is one ember of the Covenant.",
     "The ledger is whole. The End portal waits."),
    ("beyond_the_rift", "XII. Beyond the Rift", "voidz:void_stone",
     "Beyond the last gate lie the Void, the End, and the stars of the first flame. Finish what the Order began.",
     "You have walked beyond the rift and returned."),
    ("covenant_reforged", "XIII. The Covenant Reforged", "minecraft:nether_star",
     "Every ember, every oath, every rail. Gather the proof of a life well lived and reforge the Covenant of Axolomeh.",
     "The Ember Covenant burns again. Axolomeh is whole."),
]

CHAPTER_IDS = [c[0] for c in chapters]
chapter_order = []
chapter_count = {}

Q = []


def add(local, title, icon, chapter, objectives, rewards, description="", hint="", prereqs=None, ownership="party"):
    if chapter not in chapter_order:
        chapter_order.append(chapter)
        chapter_count[chapter] = 0
    i = chapter_count[chapter]
    chapter_count[chapter] += 1
    q = {
        "id": qid(local),
        "title": title,
        "description": description,
        "hint": hint,
        "chapter": qid(chapter),
        "ownership": ownership,
        "position": {"x": (i % 5) * 240 - 480, "y": (i // 5) * 160 - 480},
        "appearance": {"icon": icon_obj(icon)},
    }
    if prereqs:
        q["prerequisites"] = {"mode": "all", "quests": [qid(p) for p in prereqs]}
    q["objectives"] = []
    for n, (kind, args) in enumerate(objectives, 1):
        oid = f"{local}_{n}"
        if kind == "have":
            o = have(*args)
            need_item(args[0], local)
        elif kind == "craft":
            o = craft(*args)
            need_item(args[0], local)
        elif kind == "kill":
            o = kill(*args)
            need_entity(args[0], local)
        elif kind == "check":
            o = check()
        else:
            raise ValueError(kind)
        q["objectives"].append({"id": qid(oid), **o})
    q["rewards"] = []
    for n, (kind, args) in enumerate(rewards, 1):
        rid = f"{local}_reward_{n}"
        if kind == "item":
            r = item_reward(*args)
            need_item(args[0], local + " reward")
        elif kind == "xp":
            r = xp(*args)
        else:
            raise ValueError(kind)
        q["rewards"].append({"id": qid(rid), **r})
    Q.append(q)


# ---------------------------------------------------------------- Chapter I: Embers Rekindled (16)
add("ch1_open_the_journal", "The Wayfarer's Journal", "minecraft:book", "embers_rekindled",
    [("check", ())], [("item", ("minecraft:bread", 8)), ("xp", (50,))],
    "Open the Waybound Journal (default key: J) and pin your first contract. The Order records every Wayfarer who rises.",
    "Press J, open this chapter, and pin a quest. Then press Mark Done here.")
add("ch1_gather_wood", "Wood for the Hearth", "minecraft:oak_log", "embers_rekindled",
    [("have", ("minecraft:oak_log", 16))], [("item", ("minecraft:stick", 8)), ("xp", (50,))],
    "The first hearth needs fuel. Gather 16 oak logs.",
    "Punch a tree until you hold 16 oak logs. Any log works for planks; this entry counts oak.", ["ch1_open_the_journal"])
add("ch1_crafting_table", "A Workbench", "minecraft:crafting_table", "embers_rekindled",
    [("have", ("minecraft:crafting_table", 1)), ("have", ("minecraft:oak_planks", 16))],
    [("item", ("minecraft:torch", 8)), ("xp", (75,))],
    "Turn logs into planks and place a crafting table.",
    "Craft planks from logs, then craft and place a crafting table.", ["ch1_gather_wood"])
add("ch1_stone_age", "Stone and Sinew", "minecraft:stone_pickaxe", "embers_rekindled",
    [("have", ("minecraft:stone_pickaxe", 1)), ("have", ("minecraft:stone_axe", 1)), ("have", ("minecraft:stone_sword", 1))],
    [("item", ("minecraft:iron_ingot", 2)), ("xp", (75,))],
    "Upgrade from wood to stone.",
    "Mine cobblestone with a wooden pickaxe, then craft the stone pickaxe, axe, and sword.", ["ch1_crafting_table"])
add("ch1_campfire", "First Flame", "minecraft:campfire", "embers_rekindled",
    [("have", ("minecraft:campfire", 1)), ("have", ("minecraft:cooked_beef", 4))],
    [("item", ("minecraft:torch", 8)), ("xp", (75,))],
    "Place a campfire and cook your first meal. Every story in Axolomeh starts at a fire.",
    "Craft a campfire from logs, sticks, and coal. Cook beef on it or in a furnace.", ["ch1_crafting_table"])
add("ch1_bed", "A Place to Rest", "minecraft:red_bed", "embers_rekindled",
    [("have", ("minecraft:red_bed", 1)), ("have", ("minecraft:furnace", 1))],
    [("item", ("minecraft:bread", 6)), ("xp", (75,))],
    "Craft a bed and a furnace. Sleep once to set your spawn.",
    "Three wool and three planks make a red bed. Eight cobblestone make a furnace.", ["ch1_campfire"])
add("ch1_iron_age", "Iron for the Order", "minecraft:iron_pickaxe", "embers_rekindled",
    [("have", ("minecraft:iron_ingot", 8)), ("have", ("minecraft:iron_pickaxe", 1)), ("have", ("minecraft:iron_sword", 1))],
    [("item", ("minecraft:iron_ingot", 4)), ("xp", (100,))],
    "Smelt iron and forge your first iron tools.",
    "Smelt raw iron in a furnace, then craft an iron pickaxe and an iron sword.", ["ch1_stone_age"])
add("ch1_iron_armor", "Iron Guard", "minecraft:iron_chestplate", "embers_rekindled",
    [("have", ("minecraft:iron_helmet", 1)), ("have", ("minecraft:iron_chestplate", 1)),
     ("have", ("minecraft:iron_leggings", 1)), ("have", ("minecraft:iron_boots", 1))],
    [("item", ("minecraft:iron_ingot", 4)), ("xp", (100,))],
    "Forge a full iron armor set. The road is safer in iron.",
    "A full iron set takes 24 iron ingots.", ["ch1_iron_age"])
add("ch1_skill_screen", "Call the Covenant", "levelz:rare_candy", "embers_rekindled",
    [("check", ())], [("item", ("minecraft:experience_bottle", 2)), ("xp", (75,))],
    "Axolomeh levels your skills, not one single level. Open the LevelZ screen, read your skills, and spend your first points.",
    "Press K (default) to open the LevelZ skill screen. Spend your first points, then press Mark Done.", ["ch1_open_the_journal"])
add("ch1_first_contract", "Wayfarer's Kit", "minecraft:shield", "embers_rekindled",
    [("have", ("minecraft:shield", 1)), ("have", ("minecraft:bow", 1)), ("have", ("minecraft:arrow", 32))],
    [("item", ("minecraft:iron_ingot", 2)), ("xp", (75,))],
    "A shield and a bow are the marks of a Wayfarer.",
    "Craft a shield from planks and iron, a bow from sticks and string, and 32 arrows.", ["ch1_stone_age"])
add("ch1_nether_portal", "A Door of Obsidian", "minecraft:flint_and_steel", "embers_rekindled",
    [("have", ("minecraft:obsidian", 10)), ("have", ("minecraft:flint_and_steel", 1)), ("check", ())],
    [("item", ("minecraft:gold_ingot", 4)), ("xp", (150,))],
    "The Nether is the wound where the Hollow Kings first grew. Build a portal, light it, and step through.",
    "Mine obsidian with a diamond pickaxe. Build the frame, light it with flint and steel, enter, then press Mark Done.", ["ch1_iron_age"])
add("ch1_enchant", "Words of Power", "minecraft:enchanting_table", "embers_rekindled",
    [("have", ("minecraft:enchanting_table", 1)), ("have", ("minecraft:lapis_lazuli", 8)), ("check", ())],
    [("item", ("minecraft:experience_bottle", 4)), ("xp", (150,))],
    "Craft an enchanting table and enchant one item.",
    "Obsidian, diamonds, and a book make the table. Enchant one item, then press Mark Done.", ["ch1_iron_age"])
add("ch1_diamond", "First Diamond", "minecraft:diamond", "embers_rekindled",
    [("have", ("minecraft:diamond", 3))], [("item", ("minecraft:iron_pickaxe", 1)), ("xp", (150,))],
    "Find and mine your first diamonds.",
    "Diamonds sit deep underground, near lava. Bring water and torches.", ["ch1_iron_age"])
add("ch1_diamond_gear", "Diamond Edge", "minecraft:diamond_sword", "embers_rekindled",
    [("have", ("minecraft:diamond_pickaxe", 1)), ("have", ("minecraft:diamond_sword", 1))],
    [("item", ("minecraft:diamond", 2)), ("xp", (200,))],
    "Craft a diamond pickaxe and a diamond sword.",
    "You need five diamonds in all: three for the pickaxe and two for the sword.", ["ch1_diamond"])
add("ch1_waystone_first", "First Hearthstone", "waystones:andesite_waystone", "embers_rekindled",
    [("have", ("waystones:andesite_waystone", 1)), ("check", ())],
    [("item", ("waystones:warp_scroll", 2)), ("xp", (100,))],
    "Light your first Waystone. These stones were the hearths of the Order, and they still remember the road.",
    "Craft an Andesite Waystone, place it, and right-click it to activate it. Then press Mark Done.", ["ch1_crafting_table"])
add("ch1_wayfarer", "Wayfarer's Instinct", "explorerscompass:explorerscompass", "embers_rekindled",
    [("have", ("explorerscompass:explorerscompass", 1)), ("have", ("naturescompass:naturescompass", 1)),
     ("have", ("travelersbackpack:standard", 1))],
    [("item", ("minecraft:leather", 4)), ("xp", (100,))],
    "Craft both compasses and a Standard Traveler's Backpack. This pack has no minimap, so the compasses are your map.",
    "Explorer's Compass and Nature's Compass guide you. The Standard backpack needs Agility 5, which equals your start points.", ["ch1_open_the_journal"])

# ---------------------------------------------------------------- Chapter II: Hearth & Harvest (14)
add("ch2_flint_knife", "A Sharp Edge", "farmersdelight:flint_knife", "hearth_and_harvest",
    [("have", ("farmersdelight:flint_knife", 1))], [("item", ("minecraft:bread", 4)), ("xp", (50,))],
    "Every kitchen starts with a blade. Craft a Flint Knife.",
    "Two flint and a stick make a flint knife.", ["ch1_crafting_table"])
add("ch2_cutting_board", "Cutting Board", "farmersdelight:cutting_board", "hearth_and_harvest",
    [("have", ("farmersdelight:cutting_board", 1))], [("item", ("farmersdelight:onion", 4)), ("xp", (75,))],
    "A Cutting Board turns raw crops into ingredients. Place one and chop an onion or a cabbage on it.",
    "Craft the cutting board, place it, and right-click it with a knife and an ingredient.", ["ch2_flint_knife"])
add("ch2_cooking_pot", "The Cooking Pot", "farmersdelight:cooking_pot", "hearth_and_harvest",
    [("have", ("farmersdelight:cooking_pot", 1))], [("item", ("farmersdelight:tomato", 2)), ("item", ("farmersdelight:onion", 2)), ("xp", (75,))],
    "Craft a Cooking Pot. Meals cooked in it feed more than hunger; they feed the whole table.",
    "A cooking pot needs iron and wood. Place it over heat to cook stews and soups.", ["ch2_flint_knife"])
add("ch2_skillet", "Fire and Skillet", "farmersdelight:skillet", "hearth_and_harvest",
    [("have", ("farmersdelight:skillet", 1)), ("have", ("farmersdelight:steak_and_potatoes", 1))],
    [("item", ("farmersdelight:bacon", 2)), ("xp", (100,))],
    "Cook a steak and potatoes in a skillet, the fastest pan in Axolomeh.",
    "Craft a skillet from iron and a handle. Place it on a campfire or stove and cook.", ["ch2_cutting_board"])
add("ch2_farm_plots", "Fields of the Realm", "minecraft:wheat", "hearth_and_harvest",
    [("have", ("minecraft:wheat", 16)), ("have", ("minecraft:carrot", 8)), ("have", ("minecraft:potato", 8))],
    [("item", ("minecraft:bone_meal", 8)), ("xp", (75,))],
    "Grow wheat, carrots, and potatoes. The seasons will test your timing.",
    "Hoe soil, plant seeds and crops, and harvest them when grown.", ["ch1_crafting_table"])
add("ch2_cabbages_and_rice", "New World Crops", "farmersdelight:cabbage", "hearth_and_harvest",
    [("have", ("farmersdelight:cabbage", 4)), ("have", ("farmersdelight:rice", 4)),
     ("have", ("farmersdelight:onion", 4)), ("have", ("farmersdelight:tomato", 4))],
    [("item", ("minecraft:bone_meal", 8)), ("xp", (100,))],
    "Cabbage, rice, onion, and tomato came north with the settlers. Grow all four.",
    "Seeds come from grass and village chests. Rice grows beside water.", ["ch2_farm_plots"])
add("ch2_hearty_stew", "Hearty Stews", "farmersdelight:beef_stew", "hearth_and_harvest",
    [("have", ("farmersdelight:beef_stew", 1)), ("have", ("farmersdelight:chicken_soup", 1))],
    [("item", ("farmersdelight:shepherds_pie_block", 1)), ("xp", (125,))],
    "Cook a beef stew and a chicken soup. A warm bowl keeps the cold of the seasons away.",
    "Put the ingredients in the cooking pot with a bowl and wait for it to bubble.", ["ch2_cooking_pot"])
add("ch2_soup_kitchen", "The Soup Kitchen", "farmersdelight:pumpkin_soup", "hearth_and_harvest",
    [("have", ("farmersdelight:pumpkin_soup", 1)), ("have", ("farmersdelight:vegetable_soup", 1)),
     ("have", ("farmersdelight:fish_stew", 1))],
    [("item", ("minecraft:bread", 8)), ("xp", (125,))],
    "Stock the Order's kitchen with pumpkin soup, vegetable soup, and fish stew.",
    "Pumpkins, vegetables, and fish are all easy to find. Cook each recipe in the pot.", ["ch2_hearty_stew"])
add("ch2_pies", "Pies for the Road", "farmersdelight:apple_pie", "hearth_and_harvest",
    [("have", ("farmersdelight:apple_pie", 1)), ("have", ("farmersdelight:chocolate_pie", 1)),
     ("have", ("farmersdelight:pie_crust", 2))],
    [("item", ("minecraft:sweet_berries", 8)), ("xp", (100,))],
    "Bake an apple pie and a chocolate pie. Each one bakes as a whole block you can slice.",
    "Pie crust needs wheat. Place the pie in a furnace or on a stove.", ["ch2_cooking_pot"])
add("ch2_feast", "The Grand Feast", "farmersdelight:roast_chicken_block", "hearth_and_harvest",
    [("have", ("farmersdelight:roast_chicken_block", 1)), ("have", ("farmersdelight:stuffed_pumpkin_block", 1)),
     ("have", ("farmersdelight:honey_glazed_ham_block", 1))],
    [("item", ("farmersdelight:shepherds_pie_block", 1)), ("xp", (200,))],
    "Cook all three great feast blocks. This is the meal the Order serves when a new chapter opens.",
    "Feast blocks are placed and sliced with a knife. Serve them on a table.", ["ch2_hearty_stew", "ch2_pies"])
add("ch2_stove", "The Stove", "farmersdelight:stove", "hearth_and_harvest",
    [("have", ("farmersdelight:stove", 1))], [("item", ("farmersdelight:iron_knife", 1)), ("xp", (100,))],
    "Craft a Stove. It cooks several dishes at once.",
    "A stove needs iron, bricks, and a heating element under it.", ["ch2_cooking_pot"])
add("ch2_sweets", "Sweets and Cold Drinks", "farmersdelight:melon_popsicle", "hearth_and_harvest",
    [("have", ("farmersdelight:melon_popsicle", 1)), ("have", ("farmersdelight:hot_cocoa", 1)),
     ("have", ("farmersdelight:honey_cookie", 1)), ("have", ("farmersdelight:glow_berry_custard", 1))],
    [("item", ("minecraft:sugar", 8)), ("xp", (125,))],
    "Make a melon popsicle, hot cocoa, a honey cookie, and glow berry custard.",
    "All four come from the cooking pot or the stove.", ["ch2_stove"])
add("ch2_tavern_sign", "The Tavern Sign", "farmersdelight:canvas_sign", "hearth_and_harvest",
    [("have", ("farmersdelight:canvas_sign", 1)), ("have", ("farmersdelight:canvas", 2))],
    [("item", ("minecraft:stick", 4)), ("xp", (100,))],
    "Hang a canvas sign over your door. Every tavern in Axolomeh has one.",
    "Weave canvas from straw, then craft a canvas sign.", ["ch2_flint_knife"])
add("ch2_rich_soil", "Rich Soil and Rope", "farmersdelight:rich_soil", "hearth_and_harvest",
    [("have", ("farmersdelight:rich_soil", 4)), ("have", ("farmersdelight:rope", 2)),
     ("have", ("farmersdelight:safety_net", 2))],
    [("item", ("minecraft:bone_meal", 8)), ("xp", (100,))],
    "Make rich soil for faster crops, plus rope and a safety net for the farm.",
    "Rich soil needs organic matter, and rope is woven from straw.", ["ch2_farm_plots"])

# ---------------------------------------------------------------- Chapter III: Seasons of Axolomeh (12)
add("ch3_calendar", "Read the Turning Year", "sereneseasons:calendar", "seasons_of_axolomeh",
    [("have", ("sereneseasons:calendar", 1))], [("item", ("minecraft:bread", 4)), ("xp", (75,))],
    "Serene Seasons turns the year through spring, summer, autumn, and winter. Craft a Calendar to plan your farms.",
    "Craft a calendar and right-click it to read the current season and its remaining days.", ["ch1_crafting_table"])
add("ch3_season_sensor", "The Season Sensor", "sereneseasons:season_sensor", "seasons_of_axolomeh",
    [("have", ("sereneseasons:season_sensor", 1))], [("item", ("minecraft:redstone", 4)), ("xp", (75,))],
    "Craft a Season Sensor to switch lamps, farms, or doors with the seasons.",
    "Place a season sensor and set it to detect the season you want.", ["ch3_calendar"])
add("ch3_thermometer", "Know the Weather", "toughasnails:thermometer", "seasons_of_axolomeh",
    [("have", ("toughasnails:thermometer", 1))], [("item", ("minecraft:leather", 2)), ("xp", (75,))],
    "Tough As Nails adds body temperature and thirst. Craft a Thermometer and keep an eye on it.",
    "A thermometer shows how warm or cold your body is.", ["ch1_crafting_table"])
add("ch3_water_canteen", "A Canteen for the Road", "toughasnails:leather_water_canteen", "seasons_of_axolomeh",
    [("have", ("toughasnails:leather_water_canteen", 1))], [("item", ("toughasnails:apple_juice", 2)), ("xp", (75,))],
    "You will get thirsty. Craft a Leather Water Canteen and fill it at any water source.",
    "Craft the canteen from leather. Right-click water, or stand in rain, to fill it.", ["ch3_thermometer"])
add("ch3_water_purifier", "Clean Water", "toughasnails:water_purifier", "seasons_of_axolomeh",
    [("have", ("toughasnails:water_purifier", 1)), ("have", ("toughasnails:purified_water_bottle", 1))],
    [("item", ("toughasnails:iron_water_canteen", 1)), ("xp", (100,))],
    "Dirty water makes you sick. Craft a Water Purifier and purify one bottle.",
    "A purifier turns dirty water or a dirty canteen into clean water. It needs fuel to burn.", ["ch3_water_canteen"])
add("ch3_rain_collector", "Catch the Rain", "toughasnails:rain_collector", "seasons_of_axolomeh",
    [("have", ("toughasnails:rain_collector", 1))], [("item", ("minecraft:bucket", 1)), ("xp", (100,))],
    "Craft a Rain Collector. It fills with clean water whenever the sky opens.",
    "Place the collector under open sky. It fills during rain and snow.", ["ch3_water_canteen"])
add("ch3_wool_coat", "The Winter Coat", "toughasnails:wool_chestplate", "seasons_of_axolomeh",
    [("have", ("toughasnails:wool_helmet", 1)), ("have", ("toughasnails:wool_chestplate", 1)),
     ("have", ("toughasnails:wool_leggings", 1)), ("have", ("toughasnails:wool_boots", 1))],
    [("item", ("minecraft:white_wool", 4)), ("xp", (100,))],
    "Winter will freeze you without wool. Craft a full Wool set for warmth.",
    "Wool armor keeps body temperature up in cold biomes and at night.", ["ch3_thermometer"])
add("ch3_leaf_tunic", "The Summer Tunic", "toughasnails:leaf_chestplate", "seasons_of_axolomeh",
    [("have", ("toughasnails:leaf_helmet", 1)), ("have", ("toughasnails:leaf_chestplate", 1)),
     ("have", ("toughasnails:leaf_leggings", 1)), ("have", ("toughasnails:leaf_boots", 1))],
    [("item", ("minecraft:oak_planks", 8)), ("xp", (100,))],
    "Summer heat is as dangerous as winter cold. Craft a full Leaf set to cool down.",
    "Leaf armor lowers body temperature in hot biomes and the Nether.", ["ch3_thermometer"])
add("ch3_thermoregulator", "Master of Temperatures", "toughasnails:thermoregulator", "seasons_of_axolomeh",
    [("have", ("toughasnails:thermoregulator", 1))], [("item", ("minecraft:diamond", 1)), ("xp", (200,))],
    "Craft a Thermoregulator. It watches your temperature and warns you before you fall ill.",
    "The thermoregulator is an upgraded gauge. Wear it in your off-hand or inventory.", ["ch3_wool_coat", "ch3_leaf_tunic"])
add("ch3_ice_cream", "Cold Treats, Warm Days", "toughasnails:ice_cream", "seasons_of_axolomeh",
    [("have", ("toughasnails:ice_cream", 1)), ("have", ("toughasnails:melon_juice", 1))],
    [("item", ("minecraft:sweet_berries", 4)), ("xp", (100,))],
    "Ice cream and melon juice cool you down on a hot afternoon.",
    "Ice cream needs snow and milk. Melon juice is made from melon slices.", ["ch3_thermometer"])
add("ch3_snow_real", "Winter's Blanket", "minecraft:snow_block", "seasons_of_axolomeh",
    [("have", ("minecraft:snow_block", 4)), ("have", ("minecraft:packed_ice", 2)), ("check", ())],
    [("item", ("minecraft:leather_boots", 1)), ("xp", (125,))],
    "Snow! Real Magic! makes snow sit on every surface and fall off leaves. Walk through one winter snowfall.",
    "Gather snow blocks and packed ice in winter, step outside during snowfall, then press Mark Done.", ["ch3_calendar"])
add("ch3_apiary", "The Working Apiary", "minecraft:beehive", "seasons_of_axolomeh",
    [("have", ("minecraft:beehive", 1)), ("have", ("minecraft:honey_bottle", 4)), ("have", ("minecraft:shears", 1))],
    [("item", ("minecraft:honeycomb", 4)), ("xp", (100,))],
    "Realistic Bees make bees busier and more alive. Keep a hive and harvest honey.",
    "Place a beehive near flowers. Wait for the bees to fill it with honey, then bottle it.", ["ch1_crafting_table"])

# ---------------------------------------------------------------- Chapter IV: The Order of the Open Hearth (14)
add("ch4_guild_rank", "Join the Order", "minecraft:paper", "order_of_the_open_hearth",
    [("check", ())], [("item", ("minecraft:paper", 4)), ("xp", (100,))],
    "The Order of the Open Hearth once kept the Covenant. Sign the roll and take the Wayfarer's oath.",
    "Read this chapter and accept the oath. Then press Mark Done.", ["ch1_first_contract"])
add("ch4_backpack_tank", "The Backpack Tank", "travelersbackpack:backpack_tank", "order_of_the_open_hearth",
    [("have", ("travelersbackpack:backpack_tank", 1))], [("item", ("minecraft:iron_ingot", 4)), ("xp", (75,))],
    "A Traveler's Backpack is the badge of the Order. Craft a Backpack Tank, the heart of every pack.",
    "The tank is used in the Standard backpack and in fluid upgrades.", ["ch1_wayfarer"])
add("ch4_backpack_upgrade", "Rise Through the Ranks", "travelersbackpack:iron_tier_upgrade", "order_of_the_open_hearth",
    [("have", ("travelersbackpack:iron_tier_upgrade", 1))], [("item", ("minecraft:leather", 4)), ("xp", (100,))],
    "Craft an Iron Tier Upgrade and apply it to your backpack.",
    "Use the upgrade on the backpack in your inventory to raise its tier.", ["ch4_backpack_tank"])
add("ch4_backpack_netherite", "The Netherite Pack", "travelersbackpack:netherite_tier_upgrade", "order_of_the_open_hearth",
    [("have", ("travelersbackpack:netherite_tier_upgrade", 1)), ("have", ("travelersbackpack:diamond_tier_upgrade", 1))],
    [("item", ("minecraft:netherite_scrap", 1)), ("xp", (250,))],
    "Forge the Diamond and Netherite tier upgrades for your backpack.",
    "Diamond and netherite upgrades need gems and netherite ingots.", ["ch4_backpack_upgrade"])
add("ch4_waystone_network", "The Hearthstone Network", "waystones:andesite_waystone", "order_of_the_open_hearth",
    [("have", ("waystones:andesite_waystone", 2)), ("check", ())],
    [("item", ("waystones:return_scroll", 1)), ("xp", (125,))],
    "Place two more Waystones far apart and bind them to each other. The Order travels by hearthstone.",
    "Place two Waystones in different places, activate both, then press Mark Done.", ["ch4_guild_rank"])
add("ch4_compasses", "Maps Without a Minimap", "naturescompass:naturescompass", "order_of_the_open_hearth",
    [("have", ("explorerscompass:explorerscompass", 1)), ("have", ("naturescompass:naturescompass", 1))],
    [("item", ("minecraft:paper", 8)), ("xp", (100,))],
    "The Order has no minimap. Use Explorer's Compass for structures and Nature's Compass for biomes.",
    "Craft both compasses and keep them in your backpack.", ["ch4_guild_rank"])
add("ch4_structures_atl", "The Roads of Old", "minecraft:compass", "order_of_the_open_hearth",
    [("check", ())], [("xp", (150,))],
    "ATi Structures rebuilt the ruins of the old kingdoms. Find and enter one of them.",
    "Use an Explorer's Compass to locate a structure, travel there, step inside, then press Mark Done.", ["ch4_compasses"])
add("ch4_mvs", "Voyager's Ruins", "minecraft:filled_map", "order_of_the_open_hearth",
    [("check", ())], [("xp", (150,))],
    "Moog's Voyager Structures hides new towers, camps, and shrines across the world. Visit one.",
    "Use an Explorer's Compass, enter a Moog's Voyager structure, then press Mark Done.", ["ch4_compasses"])
add("ch4_boss_checklist", "The Threat Ledger", "bosses_of_mass_destruction:soul_star", "order_of_the_open_hearth",
    [("check", ())], [("item", ("minecraft:experience_bottle", 4)), ("xp", (100,))],
    "Boss Checklist lists every great enemy in Axolomeh. Open it and read the threats ahead.",
    "Open Boss Checklist from the keybind or the item and look at the boss list. Then press Mark Done.", ["ch4_guild_rank"])
add("ch4_scroll_library", "The Scroll Library", "waystones:portal_scroll", "order_of_the_open_hearth",
    [("have", ("waystones:bound_scroll", 1)), ("have", ("waystones:portal_scroll", 1))],
    [("item", ("minecraft:paper", 8)), ("xp", (150,))],
    "Craft a Bound Scroll and a Portal Scroll to open safe travel between hearths.",
    "Bound scrolls bind to a Waystone; portal scrolls open a short-lived portal.", ["ch4_waystone_network"])
add("ch4_guild_tavern", "The Guild Tavern", "farmersdelight:canvas_sign", "order_of_the_open_hearth",
    [("have", ("farmersdelight:cooking_pot", 1)), ("have", ("farmersdelight:canvas_sign", 1))],
    [("item", ("minecraft:emerald", 4)), ("xp", (100,))],
    "Open a tavern for the Order: a cooking pot and a canvas sign over the door.",
    "Place a cooking pot and hang a canvas sign at your base.", ["ch2_tavern_sign"])
add("ch4_smithy", "The Order's Smithy", "minecraft:anvil", "order_of_the_open_hearth",
    [("have", ("minecraft:smithing_table", 1)), ("have", ("minecraft:grindstone", 1)), ("have", ("minecraft:anvil", 1))],
    [("item", ("minecraft:iron_ingot", 4)), ("xp", (125,))],
    "Build a smithy with a smithing table, a grindstone, and an anvil.",
    "Smithing tables upgrade gear. Grindstones remove enchantments. Anvils repair and combine.", ["ch4_guild_rank"])
add("ch4_trade", "Fair Trade", "minecraft:emerald", "order_of_the_open_hearth",
    [("have", ("minecraft:emerald", 8)), ("check", ())],
    [("xp", (100,))],
    "Trade with the villagers of Axolomeh and bring home eight emeralds.",
    "Farm crops, hunt, or mine to trade. Hold 8 emeralds, trade once, then press Mark Done.", ["ch4_guild_rank"])
add("ch4_guild_master", "Hearthwarden of the Order", "waystones:warp_stone", "order_of_the_open_hearth",
    [("check", ())], [("item", ("minecraft:golden_apple", 2)), ("xp", (300,))],
    "The Order names you Hearthwarden: one who keeps the hearths, the roads, and the tavern open.",
    "Complete the hearthstone network, the tavern, and the smithy. Then press Mark Done.", ["ch4_waystone_network", "ch4_guild_tavern", "ch4_smithy"])

# ---------------------------------------------------------------- Chapter V: Steel & Oath (16)
add("ch5_first_forge", "The First Medieval Blade", "medievalweapons:iron_long_sword", "steel_and_oath",
    [("have", ("medievalweapons:iron_long_sword", 1))], [("item", ("minecraft:iron_ingot", 2)), ("xp", (100,))],
    "MedievalWeapons adds lances, maces, daggers, and long swords. Forge an Iron Long Sword. It needs Melee 20.",
    "Craft the iron long sword at a crafting table. LevelZ blocks it until Melee reaches 20.", ["ch1_iron_age"])
add("ch5_axe_or_sword", "Axes Are Weapons", "minecraft:iron_axe", "steel_and_oath",
    [("have", ("minecraft:iron_axe", 1)), ("check", ())], [("item", ("minecraft:iron_ingot", 2)), ("xp", (100,))],
    "Axes Are Weapons makes an axe a real weapon. Go and land a hit with an axe.",
    "Craft an iron axe, strike a mob with it, then press Mark Done.", ["ch1_stone_age"])
add("ch5_better_combat", "Better Combat", "minecraft:iron_sword", "steel_and_oath",
    [("check", ())], [("xp", (100,))],
    "Better Combat gives every weapon its own swing and combo. Try a combo with any sword.",
    "Hold attack to swing a sword twice in the Better Combat rhythm. Then press Mark Done.", ["ch5_first_forge"])
add("ch5_medieval_tools", "Tools of the Free Companies", "medievalweapons:iron_dagger", "steel_and_oath",
    [("have", ("medievalweapons:iron_dagger", 1)), ("have", ("medievalweapons:iron_mace", 1)),
     ("have", ("medievalweapons:iron_lance", 1))],
    [("xp", (125,))],
    "Craft an Iron Dagger, an Iron Mace, and an Iron Lance.",
    "All three need Melee 20. The dagger is fast, the mace hits hard, the lance reaches far.", ["ch5_first_forge"])
add("ch5_epic_squire", "Squire's Kit", "magistuarmory:brigandine_chestplate", "steel_and_oath",
    [("have", ("magistuarmory:brigandine_chestplate", 1)), ("have", ("magistuarmory:brigandine_boots", 1)),
     ("have", ("magistuarmory:armet", 1))],
    [("xp", (150,))],
    "Epic Knights adds real medieval armor and weapons. Craft brigandine and an armet. Defense 20.",
    "Craft brigandine armor and an armet at a crafting table.", ["ch5_first_forge"])
add("ch5_epic_sword", "The Bastard Sword", "magistuarmory:iron_bastardsword", "steel_and_oath",
    [("have", ("magistuarmory:iron_bastardsword", 1)), ("have", ("magistuarmory:iron_ellipticalshield", 1))],
    [("xp", (150,))],
    "Forge an Iron Bastard Sword and an Iron Elliptical Shield.",
    "Both need Melee or Defense 20.", ["ch5_epic_squire"])
add("ch5_scale_of_medieval", "Diamond Armory", "medievalweapons:diamond_long_sword", "steel_and_oath",
    [("have", ("medievalweapons:diamond_long_sword", 1)), ("have", ("medievalweapons:diamond_big_axe", 1))],
    [("xp", (175,))],
    "Diamond MedievalWeapons need Melee 30. Forge a Diamond Long Sword and a Diamond Big Axe.",
    "Raise Melee to 30 with the LevelZ skill screen, then craft both.", ["ch5_medieval_tools"])
add("ch5_epic_diamond", "Diamond Knight", "magistuarmory:diamond_bastardsword", "steel_and_oath",
    [("have", ("magistuarmory:diamond_bastardsword", 1))], [("xp", (200,))],
    "Forge a Diamond Bastard Sword from Epic Knights. It needs Melee 30.",
    "Raise Melee to 30, then craft the diamond bastard sword.", ["ch5_epic_sword"])
add("ch5_netherite_medieval", "Netherite Armory", "medievalweapons:netherite_long_sword", "steel_and_oath",
    [("have", ("medievalweapons:netherite_long_sword", 1)), ("have", ("medievalweapons:netherite_dagger", 1))],
    [("xp", (250,))],
    "Netherite MedievalWeapons need Melee 40. Forge a Netherite Long Sword and Dagger.",
    "Raise Melee to 40, then craft both with netherite ingots.", ["ch5_scale_of_medieval"])
add("ch5_epic_netherite", "Netherite Knight", "magistuarmory:netherite_bastardsword", "steel_and_oath",
    [("have", ("magistuarmory:netherite_bastardsword", 1))], [("xp", (250,))],
    "Forge a Netherite Bastard Sword from Epic Knights. It needs Melee 40.",
    "Raise Melee to 40, then craft the netherite bastard sword.", ["ch5_epic_diamond"])
add("ch5_special_swords", "Swords of Legend", "medievalweapons:deathsinger_sword", "steel_and_oath",
    [("have", ("medievalweapons:deathsinger_sword", 1)), ("have", ("medievalweapons:thalleous_sword", 1)),
     ("have", ("medievalweapons:tidesinger_staff", 1))],
    [("xp", (400,))],
    "The Deathsinger, the Thalleous Sword, and the Tidesinger Staff are the rarest relics of MedievalWeapons. All need level 40.",
    "Craft the Deathsinger Sword and Thalleous Sword with Melee 40, and the Tidesinger Staff with Magic 40.", ["ch5_netherite_medieval", "ch6_advanced_runes"])
add("ch5_melee_20", "Melee 20: Sword Hand", "levelz:rare_candy", "steel_and_oath",
    [("check", ())], [("xp", (150,))],
    "Reach Melee level 20 in LevelZ. This unlocks MedievalWeapons and Epic Knights iron gear.",
    "Fight with swords, axes, and maces to raise Melee. Open the LevelZ screen (K) to check. Then press Mark Done.", ["ch5_first_forge"])
add("ch5_melee_30", "Melee 30: Diamond Hand", "levelz:rare_candy", "steel_and_oath",
    [("check", ())], [("xp", (250,))],
    "Reach Melee level 30. This unlocks diamond Epic Knights and MedievalWeapons gear.",
    "Keep fighting with melee weapons. Check Melee on the LevelZ screen. Then press Mark Done.", ["ch5_melee_20"])
add("ch5_melee_40", "Melee 40: Netherite Hand", "levelz:rare_candy", "steel_and_oath",
    [("check", ())], [("xp", (350,))],
    "Reach Melee level 40. This unlocks netherite MedievalWeapons and Epic Knights gear.",
    "Keep fighting. Check Melee on the LevelZ screen. Then press Mark Done.", ["ch5_melee_30"])
add("ch5_defense_20", "Defense 20: Shield Wall", "magistuarmory:iron_ellipticalshield", "steel_and_oath",
    [("check", ())], [("xp", (150,))],
    "Reach Defense level 20. This unlocks Epic Knights armor and shields.",
    "Take hits with armor on, or block attacks, to raise Defense. Then press Mark Done.", ["ch5_epic_squire"])
add("ch5_defense_40", "Defense 40: Living Fortress", "magistuarmory:netherite_ellipticalshield", "steel_and_oath",
    [("check", ())], [("xp", (350,))],
    "Reach Defense level 40. This unlocks netherite armor, shields, and the RPG series netherite sets.",
    "Wear armor and block hits to raise Defense to 40. Then press Mark Done.", ["ch5_defense_20"])

# ---------------------------------------------------------------- Chapter VI: Schools of Magic (19)
add("ch6_crafting_altar", "The Rune Altar", "runes:crafting_altar", "schools_of_magic",
    [("have", ("runes:crafting_altar", 1))], [("item", ("minecraft:amethyst_shard", 4)), ("xp", (100,))],
    "Runes are carved on a Crafting Altar. Craft one. It needs Magic 10.",
    "Craft the rune crafting altar and place it. Magic 10 unlocks it.", ["ch1_open_the_journal"])
add("ch6_rune_stone", "Carving the First Runes", "runes:fire_stone", "schools_of_magic",
    [("have", ("runes:fire_stone", 1)), ("have", ("runes:frost_stone", 1)), ("have", ("runes:healing_stone", 1))],
    [("xp", (200,))],
    "Carve a Fire Stone, a Frost Stone, and a Healing Stone at the altar. They need Magic 25.",
    "Raise Magic to 25, then combine arcane stone and gems at the crafting altar.", ["ch6_crafting_altar"])
add("ch6_advanced_runes", "Storm and Soul Runes", "runes:lightning_stone", "schools_of_magic",
    [("have", ("runes:lightning_stone", 1)), ("have", ("runes:soul_stone", 1)),
     ("have", ("runes:arcane_stone", 1))],
    [("xp", (250,))],
    "Carve a Lightning Stone and a Soul Stone, and keep an Arcane Stone.",
    "These runes need Magic 25. Arcane Stone needs Magic 10.", ["ch6_rune_stone"])
add("ch6_rune_pouch", "The Rune Pouch", "runes:medium_rune_pouch", "schools_of_magic",
    [("have", ("runes:medium_rune_pouch", 1)), ("have", ("runes:large_rune_pouch", 1))],
    [("xp", (150,))],
    "Craft a Medium and a Large Rune Pouch to carry more runes.",
    "Pouches hold rune stones in one slot.", ["ch6_rune_stone"])
add("ch6_wizard_apprentice", "The Wizard's Apprentice", "wizards:wizard_robe_chest", "schools_of_magic",
    [("have", ("wizards:wizard_robe_chest", 1)), ("have", ("wizards:wand_novice", 1)),
     ("have", ("spell_engine:spell_book", 1))],
    [("xp", (200,))],
    "Craft a Wizard Robe, a Novice Wand, and a Spell Book. The school of Wizards begins here.",
    "The wizard robe needs Defense 20. The novice wand needs Magic 25. The spell book is your spell menu.", ["ch6_crafting_altar"])
add("ch6_wizard_fire", "School of Fire", "wizards:staff_fire", "schools_of_magic",
    [("have", ("wizards:fire_robe_chest", 1)), ("have", ("wizards:staff_fire", 1))],
    [("xp", (250,))],
    "Craft a Fire Robe and a Fire Staff. Fire magic burns hard and fast.",
    "Both need Magic 25, and the robe needs Defense 20.", ["ch6_wizard_apprentice"])
add("ch6_wizard_frost", "School of Frost", "wizards:staff_frost", "schools_of_magic",
    [("have", ("wizards:frost_robe_chest", 1)), ("have", ("wizards:staff_frost", 1))],
    [("xp", (250,))],
    "Craft a Frost Robe and a Frost Staff. Frost slows your enemies.",
    "Both need Magic 25, and the robe needs Defense 20.", ["ch6_wizard_apprentice"])
add("ch6_wizard_arcane", "School of the Arcane", "wizards:staff_arcane", "schools_of_magic",
    [("have", ("wizards:arcane_robe_chest", 1)), ("have", ("wizards:staff_arcane", 1))],
    [("xp", (250,))],
    "Craft an Arcane Robe and an Arcane Staff. Arcane magic is the purest form of the old covenant.",
    "Both need Magic 25, and the robe needs Defense 20.", ["ch6_wizard_apprentice"])
add("ch6_wizard_netherite", "The Netherite Wizard", "wizards:staff_netherite_arcane", "schools_of_magic",
    [("have", ("wizards:netherite_fire_robe_chest", 1)), ("have", ("wizards:staff_netherite_arcane", 1))],
    [("xp", (400,))],
    "Netherite robes and staves need level 40. Forge one of each.",
    "Raise Magic to 40 for the staff and Defense to 40 for the robe, then craft them.", ["ch6_wizard_fire", "ch6_wizard_arcane"])
add("ch6_paladin_oath", "Paladin's Oath", "paladins:iron_claymore", "schools_of_magic",
    [("have", ("paladins:iron_claymore", 1)), ("have", ("paladins:iron_kite_shield", 1))],
    [("xp", (200,))],
    "Paladins & Priests brings holy warriors and healers. Craft an Iron Claymore and an Iron Kite Shield.",
    "The claymore needs Melee 25. The kite shield needs Defense 25.", ["ch5_first_forge"])
add("ch6_priest_devotion", "Priest's Devotion", "paladins:priest_robe_chest", "schools_of_magic",
    [("have", ("paladins:priest_robe_chest", 1)), ("have", ("paladins:holy_staff", 1))],
    [("xp", (200,))],
    "Craft a Priest Robe and a Holy Staff to heal your allies.",
    "The robe needs Defense 20. The holy staff needs Magic 25.", ["ch6_paladin_oath"])
add("ch6_priest_crusader", "The Crusader", "paladins:crusader_armor_chest", "schools_of_magic",
    [("have", ("paladins:crusader_armor_chest", 1)), ("have", ("paladins:aether_kite_shield", 1))],
    [("xp", (350,))],
    "Forge Crusader Armor and an Aether Kite Shield. The Crusader needs Defense 25, the Aether shield Defense 30.",
    "Raise Defense to 30 if the aether shield is still locked.", ["ch6_priest_devotion"])
add("ch6_archer_path", "The Archer's Path", "archers:composite_longbow", "schools_of_magic",
    [("have", ("archers:archer_armor_chest", 1)), ("have", ("archers:composite_longbow", 1)),
     ("have", ("archers:small_quiver", 1))],
    [("xp", (200,))],
    "Craft Archer Armor, a Composite Longbow, and a Small Quiver.",
    "The armor needs Defense 20, the bow Archery 25, and the quiver Archery 20.", ["ch1_first_contract"])
add("ch6_ranger_path", "The Ranger's Path", "archers:aether_longbow", "schools_of_magic",
    [("have", ("archers:ranger_armor_chest", 1)), ("have", ("archers:heavy_crossbow", 1)),
     ("have", ("archers:aether_longbow", 1))],
    [("xp", (350,))],
    "Forge Ranger Armor, a Heavy Crossbow, and an Aether Longbow.",
    "Ranger armor needs Defense 25. The crossbow needs Archery 25 and the aether bow Archery 30.", ["ch6_archer_path"])
add("ch6_rogue_path", "The Rogue's Path", "rogues:iron_dagger", "schools_of_magic",
    [("have", ("rogues:rogue_armor_chest", 1)), ("have", ("rogues:iron_dagger", 1)),
     ("have", ("rogues:iron_glaive", 1))],
    [("xp", (200,))],
    "Craft Rogue Armor, an Iron Dagger, and an Iron Glaive.",
    "The armor needs Defense 20. The dagger and glaive need Melee 25.", ["ch1_first_contract"])
add("ch6_warrior_path", "The Warrior's Path", "rogues:warrior_armor_chest", "schools_of_magic",
    [("have", ("rogues:warrior_armor_chest", 1)), ("have", ("rogues:iron_double_axe", 1)),
     ("have", ("rogues:berserker_armor_chest", 1))],
    [("xp", (250,))],
    "Forge Warrior Armor, an Iron Double Axe, and Berserker Armor.",
    "Armor needs Defense 20 to 25. The double axe needs Melee 25.", ["ch6_rogue_path"])
add("ch6_jeweler", "The Jeweler's Bench", "jewelry:jewelers_kit", "schools_of_magic",
    [("have", ("jewelry:jewelers_kit", 1)), ("have", ("jewelry:gold_ring", 1)),
     ("have", ("jewelry:citrine_ring", 1))],
    [("xp", (200,))],
    "Craft a Jeweler's Kit, a Gold Ring, and a Citrine Ring. Rings and necklaces need Magic 25.",
    "Cut gems with the kit. The citrine gem comes from gem veins.", ["ch6_crafting_altar"])
add("ch6_master_jeweler", "Master of Relics", "jewelry:unique_spell_ring", "schools_of_magic",
    [("have", ("jewelry:unique_spell_ring", 1)), ("have", ("jewelry:netherite_ruby_necklace", 1))],
    [("xp", (400,))],
    "Craft a Unique Spell Ring and a Netherite Ruby Necklace. Unique and netherite jewelry needs Magic 35.",
    "Unique rings come from rare gem cuts. Netherite jewelry needs netherite ingots.", ["ch6_jeweler"])
add("ch6_magic_40", "Magic 40: Archmage", "levelz:strange_potion", "schools_of_magic",
    [("check", ())], [("xp", (500,))],
    "Reach Magic level 40. This unlocks the highest wizard, paladin, and netherite jewelry gear.",
    "Cast spells with wands and staves to raise Magic. Check the LevelZ screen, then press Mark Done.", ["ch6_wizard_netherite", "ch6_rune_stone"])

# ---------------------------------------------------------------- Chapter VII: Rails & Industry (19)
add("ch7_andesite_age", "The Andesite Age", "create:andesite_alloy", "rails_and_industry",
    [("have", ("create:andesite_alloy", 8))], [("item", ("minecraft:andesite", 8)), ("xp", (150,))],
    "The Great Forge of Axolomeh was built on andesite alloy. Craft eight of them to begin.",
    "Mix andesite and iron nuggets in a basin, or craft alloy by hand.", ["ch1_iron_age"])
add("ch7_water_wheel", "The Water Wheel", "create:water_wheel", "rails_and_industry",
    [("have", ("create:water_wheel", 1)), ("have", ("create:large_water_wheel", 1))],
    [("xp", (150,))],
    "Build a Water Wheel and a Large Water Wheel. Water is the first power of the forge.",
    "Place a wheel beside flowing water. A large wheel needs more space but turns more slowly with more stress.", ["ch7_andesite_age"])
add("ch7_press_mixer", "Press and Mixer", "create:mechanical_press", "rails_and_industry",
    [("have", ("create:mechanical_press", 1)), ("have", ("create:mechanical_mixer", 1)),
     ("have", ("create:depot", 2))],
    [("xp", (150,))],
    "Craft a Mechanical Press, a Mechanical Mixer, and two Depots.",
    "The press flattens ingots into sheets. The mixer combines ingredients in a basin.", ["ch7_andesite_age"])
add("ch7_belts", "Belts and Cogs", "create:belt_connector", "rails_and_industry",
    [("have", ("create:belt_connector", 4)), ("have", ("create:cogwheel", 4)), ("have", ("create:shaft", 4))],
    [("xp", (150,))],
    "Craft four Belt Connectors, four Cogwheels, and four Shafts. These move every item in the forge.",
    "Shafts carry rotation. Cogwheels change direction or speed. Belts move items.", ["ch7_andesite_age"])
add("ch7_goggles", "Engineer's Goggles", "create:goggles", "rails_and_industry",
    [("have", ("create:goggles", 1)), ("have", ("create:wrench", 1))],
    [("xp", (125,))],
    "Craft Engineer's Goggles and a Wrench. The goggles show stress and speed on machines.",
    "Wear the goggles while looking at a machine to read its stress.", ["ch7_andesite_age"])
add("ch7_brass_age", "The Brass Age", "create:brass_ingot", "rails_and_industry",
    [("have", ("create:brass_ingot", 4)), ("have", ("create:precision_mechanism", 1)),
     ("have", ("create:electron_tube", 2))],
    [("xp", (250,))],
    "Mix brass, make a Precision Mechanism, and blow two Electron Tubes. Brass unlocks the advanced machines.",
    "Brass comes from mixing copper and zinc. Precision mechanisms need a sequenced assembly.", ["ch7_press_mixer"])
add("ch7_steam_engine", "The Steam Engine", "create:steam_engine", "rails_and_industry",
    [("have", ("create:steam_engine", 1)), ("have", ("create:fluid_tank", 2)),
     ("have", ("create:mechanical_pump", 1))],
    [("xp", (250,))],
    "Build a Steam Engine, two Fluid Tanks, and a Mechanical Pump. Steam powers the great machines.",
    "A steam engine sits on a boiler heated by a blaze burner and fed with water.", ["ch7_brass_age"])
add("ch7_track_laying", "Laying the First Rails", "create:track", "rails_and_industry",
    [("have", ("create:track", 16)), ("have", ("railways:track_acacia", 8)),
     ("have", ("railways:conductor_cap", 1)), ("have", ("railways:conductor_whistle", 1))],
    [("xp", (250,))],
    "Create Fly lays real tracks. Craft sixteen tracks, some wood rails from Steam 'n' Rails, a Conductor Cap, and a Whistle.",
    "Use the track item to lay a line. The conductor cap lets you drive a train.", ["ch7_brass_age"])
add("ch7_train_station", "The Station", "create:track_station", "rails_and_industry",
    [("have", ("create:track_station", 1)), ("have", ("create:track_signal", 2)),
     ("have", ("create:track_observer", 1))],
    [("xp", (300,))],
    "Build a Track Station, two Track Signals, and a Track Observer. Trains stop, wait, and go on signals.",
    "Place the station beside a straight track. Signals keep two trains apart.", ["ch7_track_laying"])
add("ch7_train_controls", "Schedules and Semaphores", "create:schedule", "rails_and_industry",
    [("have", ("create:schedule", 1)), ("have", ("railways:semaphore", 1)),
     ("have", ("railways:track_coupler", 2))],
    [("xp", (250,))],
    "Craft a Schedule, a Semaphore, and two Track Couplers. Now your line can run on its own.",
    "Hold the schedule and right-click a station to set a route. Couplers join two trains.", ["ch7_train_station"])
add("ch7_first_train", "All Aboard", "create:track_station", "rails_and_industry",
    [("check", ())], [("xp", (400,))],
    "Assemble a train and drive it between two stations.",
    "Place a train casing or carriage on the track, seat yourself with the conductor cap, and ride the line. Then press Mark Done.", ["ch7_train_controls"])
add("ch7_metro_station", "The Metro", "bellsandwhistles:metro_casing", "rails_and_industry",
    [("have", ("bellsandwhistles:metro_casing", 4)), ("have", ("bellsandwhistles:metro_panel", 4)),
     ("have", ("bellsandwhistles:headlight", 2)), ("have", ("bellsandwhistles:brass_pilot", 1))],
    [("xp", (250,))],
    "Bells & Whistles adds station parts and pilots. Craft metro casings, panels, headlights, and a Brass Pilot.",
    "Pilots sit on the front of a train. Headlights light the night line.", ["ch7_train_station"])
add("ch7_copycats", "Copycats and Decoration", "copycats:copycat_block", "rails_and_industry",
    [("have", ("copycats:copycat_block", 4)), ("have", ("copycats:copycat_beam", 4)),
     ("have", ("copycats:copycat_catwalk", 4)), ("have", ("copycats:copycat_cogwheel", 2))],
    [("xp", (200,))],
    "Copycats+ lets one block imitate any material. Build with copycat blocks, beams, catwalks, and cogwheels.",
    "Right-click a copycat block with another block to copy its look.", ["ch7_andesite_age"])
add("ch7_power_grid", "The Power Grid", "powergrid:wire_connector", "rails_and_industry",
    [("have", ("powergrid:wire", 8)), ("have", ("powergrid:wire_connector", 2)),
     ("have", ("powergrid:generator_housing", 1))],
    [("xp", (250,))],
    "Power Grid turns rotation into electricity. Craft wire, wire connectors, and a Generator Housing.",
    "Put the generator parts together, spin the rotor, and run wire to your machines.", ["ch7_brass_age"])
add("ch7_battery", "Batteries and Motors", "powergrid:electric_motor", "rails_and_industry",
    [("have", ("powergrid:battery", 1)), ("have", ("powergrid:electric_motor", 1)),
     ("have", ("powergrid:wire_cutter", 1))],
    [("xp", (300,))],
    "Store power in a Battery and drive machines with an Electric Motor.",
    "Batteries hold charge for nights and long lines. Motors turn electricity back into rotation.", ["ch7_power_grid"])
add("ch7_diesel", "Oil and Engines", "createdieselgenerators:diesel_engine", "rails_and_industry",
    [("have", ("createdieselgenerators:diesel_engine", 1)), ("have", ("createdieselgenerators:engine_piston", 2)),
     ("have", ("createdieselgenerators:oil_scanner", 1))],
    [("xp", (300,))],
    "Create Fly: Diesel Generators adds oil and engines. Craft a Diesel Engine, Engine Pistons, and an Oil Scanner.",
    "Use the oil scanner to find oil underground. Pump it up and refine it.", ["ch7_power_grid"])
add("ch7_pumpjack", "The Pumpjack", "createdieselgenerators:pumpjack_head", "rails_and_industry",
    [("have", ("createdieselgenerators:pumpjack_head", 1)), ("have", ("createdieselgenerators:pumpjack_bearing", 1)),
     ("have", ("createdieselgenerators:pumpjack_crank", 1)), ("have", ("createdieselgenerators:diesel_bucket", 1))],
    [("xp", (350,))],
    "Build a Pumpjack from its head, bearing, and crank, and bring up one bucket of diesel.",
    "Pumpjack parts sit above an oil chunk. Connect rotation to the crank and pipe the oil into barrels.", ["ch7_diesel"])
add("ch7_bulk_fermenter", "Biodiesel", "createdieselgenerators:biodiesel_bucket", "rails_and_industry",
    [("have", ("createdieselgenerators:bulk_fermenter", 1)), ("have", ("createdieselgenerators:biodiesel_bucket", 1)),
     ("have", ("createdieselgenerators:distillation_controller", 1))],
    [("xp", (350,))],
    "Make renewable fuel: build a Bulk Fermenter and a Distillation Controller, and fill one bucket of biodiesel.",
    "Ferment plant oil into biodiesel in the bulk fermenter. Distill crude oil with the controller.", ["ch7_diesel"])
add("ch7_huge_engine", "The Huge Engine", "createdieselgenerators:huge_diesel_engine", "rails_and_industry",
    [("have", ("createdieselgenerators:huge_diesel_engine", 1)), ("have", ("createdieselgenerators:large_diesel_engine", 1)),
     ("have", ("createdieselgenerators:engine_turbocharger", 1))],
    [("xp", (500,))],
    "Build a Large Diesel Engine, a Huge Diesel Engine, and an Engine Turbocharger. The Great Forge is awake.",
    "Big engines need lots of fuel and cooling. The turbocharger adds stress capacity.", ["ch7_pumpjack", "ch7_bulk_fermenter"])

# ---------------------------------------------------------------- Chapter VIII: Beasts & Hauntings (14)
add("ch8_graveyard_altar", "The Graveyard Altar", "graveyard:altar", "beasts_and_hauntings",
    [("have", ("graveyard:altar", 1))], [("xp", (150,))],
    "The Graveyard brings crypts, coffins, and the restless dead. Craft an Altar.",
    "The altar is crafted from dark iron and bones. Place it near your crypt.", ["ch1_iron_age"])
add("ch8_bone_dagger", "Bone and Dark Iron", "graveyard:bone_dagger", "beasts_and_hauntings",
    [("have", ("graveyard:bone_dagger", 1)), ("have", ("graveyard:dark_iron_ingot", 1))],
    [("xp", (200,))],
    "Smelt dark iron and carve a Bone Dagger.",
    "Dark iron comes from Graveyard ores and crypt chests. Bones come from the dead.", ["ch8_graveyard_altar"])
add("ch8_ghoul_hunt", "Ghouls in the Dark", "graveyard:gravestone", "beasts_and_hauntings",
    [("kill", ("graveyard:ghoul", 3)), ("kill", ("graveyard:ghouling", 2))],
    [("xp", (200,))],
    "Defeat three ghouls and two ghouling. They guard the Graveyard crypts.",
    "Ghouls spawn around Graveyard structures. Bring a strong blade.", ["ch8_graveyard_altar"])
add("ch8_reaper", "The Soul Reaper", "graveyard:bone_remains", "beasts_and_hauntings",
    [("kill", ("graveyard:reaper", 1))], [("xp", (350,))],
    "Defeat the Reaper that stalks the Graveyard crypts.",
    "Reapers appear in crypts. They hit hard; keep a shield up.", ["ch8_ghoul_hunt"])
add("ch8_lich", "The Crypt Lich", "graveyard:altar_center", "beasts_and_hauntings",
    [("kill", ("graveyard:lich", 1))], [("xp", (500,))],
    "Defeat the Lich of the Graveyard. It is the first crowned dead of Axolomeh.",
    "The Lich rules a large crypt. Bring potions and a good weapon.", ["ch8_reaper"])
add("ch8_nightmare", "Wraiths and Revenants", "graveyard:bone_remains", "beasts_and_hauntings",
    [("kill", ("graveyard:nightmare", 1)), ("kill", ("graveyard:wraith", 2)), ("kill", ("graveyard:revenant", 2))],
    [("xp", (300,))],
    "Defeat a Nightmare, two Wraiths, and two Revenants.",
    "Wraiths and revenants walk the crypts at night. The Nightmare is the fastest of them.", ["ch8_ghoul_hunt"])
add("ch8_corrupted_choir", "The Corrupted Choir", "graveyard:altar_side", "beasts_and_hauntings",
    [("kill", ("graveyard:corrupted_evoker", 1)), ("kill", ("graveyard:corrupted_pillager", 1)),
     ("kill", ("graveyard:corrupted_vindicator", 1))],
    [("xp", (300,))],
    "Defeat a corrupted Evoker, Pillager, and Vindicator.",
    "The corrupted villagers serve the Hollow Kings. They guard Graveyard ruins.", ["ch8_ghoul_hunt"])
add("ch8_naturalist_hunt", "Naturalist Hunt", "naturalist:fur", "beasts_and_hauntings",
    [("kill", ("naturalist:bear", 1)), ("kill", ("naturalist:lion", 1)), ("kill", ("naturalist:mammoth", 1))],
    [("item", ("minecraft:cooked_beef", 8)), ("xp", (250,))],
    "Naturalist fills the wild with real animals. Defeat a bear, a lion, and a mammoth.",
    "Bears live in forests and taiga, lions in savanna, mammoths in cold snows. Bring a shield.", ["ch1_iron_age"])
add("ch8_naturalist_giants", "Giants of the Plains", "naturalist:hide", "beasts_and_hauntings",
    [("kill", ("naturalist:elephant", 1)), ("kill", ("naturalist:rhino", 1)), ("kill", ("naturalist:moose", 1))],
    [("xp", (250,))],
    "Defeat an elephant, a rhino, and a moose.",
    "Elephants and rhinos live in warm plains and savanna. Moose live in cold forests.", ["ch8_naturalist_hunt"])
add("ch8_friends_foes_frost", "The Iceologer", "friendsandfoes:totem_of_freezing", "beasts_and_hauntings",
    [("kill", ("friendsandfoes:iceologer", 1))], [("item", ("friendsandfoes:totem_of_freezing", 1)), ("xp", (300,))],
    "Friends&Foes brings the Iceologer, a foe that calls down ice. Defeat one.",
    "Iceologers appear on cold peaks. Dodge the falling ice and close in.", ["ch1_iron_age"])
add("ch8_wildfire", "The Wildfire", "friendsandfoes:wildfire_crown_fragment", "beasts_and_hauntings",
    [("kill", ("friendsandfoes:wildfire", 1))], [("xp", (350,))],
    "Defeat a Wildfire, the burning guards of Nether fortresses.",
    "Wildfires guard Nether fortresses. Bring fire protection and a bow.", ["ch8_friends_foes_frost"])
add("ch8_sea_farers", "Friends and Foes of the Sea", "friendsandfoes:crab_claw", "beasts_and_hauntings",
    [("kill", ("friendsandfoes:barnacle", 1)), ("kill", ("friendsandfoes:crab", 1)),
     ("kill", ("friendsandfoes:mauler", 1))],
    [("xp", (200,))],
    "Defeat a barnacle, a crab, and a mauler from Friends&Foes.",
    "Barnacles and crabs live on beaches. Maulers live in warm oceans.", ["ch1_first_contract"])
add("ch8_undead_purge", "Purge the Restless", "minecraft:rotten_flesh", "beasts_and_hauntings",
    [("kill", ("minecraft:zombie", 10)), ("kill", ("minecraft:skeleton", 10)), ("kill", ("minecraft:witch", 1))],
    [("xp", (200,))],
    "Clear the night: ten zombies, ten skeletons, and one witch.",
    "When the sun sets, the undead rise. Witches live in swamp huts.", ["ch1_iron_age"])
add("ch8_nether_hunt", "Hunters of the Nether", "minecraft:blaze_rod", "beasts_and_hauntings",
    [("kill", ("minecraft:blaze", 2)), ("kill", ("minecraft:piglin_brute", 1)),
     ("kill", ("minecraft:wither_skeleton", 2))],
    [("item", ("minecraft:blaze_rod", 2)), ("xp", (300,))],
    "Defeat two Blazes, a Piglin Brute, and two Wither Skeletons.",
    "Blazes and wither skeletons live in fortresses. Piglin brutes guard bastions.", ["ch1_nether_portal"])

# ---------------------------------------------------------------- Chapter IX: The Dragons Wake (14)
add("ch9_bestiary", "The Old Bestiary", "iceandfire_fabric:bestiary", "the_dragons_wake",
    [("have", ("iceandfire_fabric:bestiary", 1))], [("xp", (150,))],
    "The Wardens kept records of every dragon. Craft a Bestiary to track the ones you meet.",
    "Craft the bestiary from a book and scales. It fills in as you discover Ice and Fire creatures.", ["ch4_guild_rank"])
add("ch9_manuscript", "Pages of Dragon Lore", "iceandfire_fabric:manuscript", "the_dragons_wake",
    [("have", ("iceandfire_fabric:manuscript", 1))], [("xp", (200,))],
    "Find a Manuscript about the dragons in chests and strongholds.",
    "Manuscripts hide in dungeon and treasury chests across the world.", ["ch9_bestiary"])
add("ch9_silver", "Silver and Steel", "iceandfire_fabric:silver_sword", "the_dragons_wake",
    [("have", ("iceandfire_fabric:silver_ingot", 4)), ("have", ("iceandfire_fabric:silver_sword", 1))],
    [("xp", (200,))],
    "Smelt silver and forge a Silver Sword. Silver weapons need Melee 20.",
    "Silver ore looks like iron with a pale sheen. The silver sword cuts undead and lycanthropes well.", ["ch9_bestiary"])
add("ch9_first_dragon", "Wings Over Axolomeh", "iceandfire_fabric:dragon_horn", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:fire_dragon", 1))], [("xp", (500,))],
    "Defeat a Fire Dragon. Ice and Fire adds Fire, Ice, and Lightning dragons that grow in stages.",
    "Dragons live in roosts high in mountains and in dens underground. Use a bow and cover.", ["ch9_silver"])
add("ch9_dragon_slayer", "Storm and Frost", "minecraft:dragon_head", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:ice_dragon", 1)), ("kill", ("iceandfire_fabric:lightning_dragon", 1))],
    [("xp", (600,))],
    "Defeat an Ice Dragon and a Lightning Dragon.",
    "Ice dragons live in snowy mountains. Lightning dragons live in jungles and savanna.", ["ch9_first_dragon"])
add("ch9_dragon_horn", "Call the Dragon", "iceandfire_fabric:dragon_horn", "the_dragons_wake",
    [("have", ("iceandfire_fabric:dragon_horn", 1)), ("have", ("iceandfire_fabric:dragon_flute", 1))],
    [("xp", (300,))],
    "Craft a Dragon Horn and a Dragon Flute. The horn commands a tamed dragon; the flute calms a wild one.",
    "Both need dragon bone and a dragon egg. Tame a dragon by feeding a hatchling from an egg.", ["ch9_first_dragon"])
add("ch9_hippogryph", "Hippogryphs and Amphitheres", "iceandfire_fabric:amphithere_feather", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:hippogryph", 1)), ("kill", ("iceandfire_fabric:amphithere", 1))],
    [("xp", (250,))],
    "Defeat a Hippogryph and an Amphithere.",
    "Hippogryphs live in mountains. Amphitheres fly over jungles and savanna.", ["ch9_bestiary"])
add("ch9_hydra", "The Swamp Hydra", "iceandfire_fabric:hydra_heart", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:hydra", 1))], [("xp", (500,))],
    "Defeat a Hydra in the swamp.",
    "Hydras live in dark swamps. Cut all its heads before it heals.", ["ch9_dragon_slayer"])
add("ch9_sea_serpent", "The Sea Serpent", "minecraft:prismarine_shard", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:sea_serpent", 1))], [("xp", (350,))],
    "Defeat a Sea Serpent in the ocean.",
    "Sea serpents swim in deep ocean. Bring a bow and a boat.", ["ch9_dragon_slayer"])
add("ch9_dread_lich", "The Dread Lich", "minecraft:wither_skeleton_skull", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:dread_lich", 1)), ("kill", ("iceandfire_fabric:dread_knight", 1)),
     ("kill", ("iceandfire_fabric:dread_beast", 1))],
    [("xp", (500,))],
    "Defeat the Dread Lich, a Dread Knight, and a Dread Beast.",
    "The Dread Legion roams dead forests at night. Burn the lich down first.", ["ch9_dragon_slayer"])
add("ch9_dragonbone", "Dragonbone Forging", "iceandfire_fabric:dragonbone_sword", "the_dragons_wake",
    [("have", ("iceandfire_fabric:dragonbone_sword", 1)), ("have", ("iceandfire_fabric:dragonbone_pickaxe", 1))],
    [("xp", (600,))],
    "Forge a Dragonbone Sword and a Dragonbone Pickaxe. This gear needs level 60 in Melee and Mining.",
    "Dragonbone comes from dragon skeletons and dragon kills. Raise Melee and Mining to 60 in LevelZ first.", ["ch9_dragon_slayer"])
add("ch9_dragonscale_armor", "Dragonscale Armor", "iceandfire_fabric:armor_black_chestplate", "the_dragons_wake",
    [("have", ("iceandfire_fabric:armor_black_chestplate", 1)), ("have", ("iceandfire_fabric:armor_black_helmet", 1))],
    [("xp", (700,))],
    "Forge Dragonscale Armor. Dragonscale sets need Defense 60.",
    "Dragonscales come from dragons. Raise Defense to 60 in LevelZ, then craft the armor.", ["ch9_dragonbone"])
add("ch9_dragonsteel", "Dragonsteel", "iceandfire_fabric:dragonsteel_fire_sword", "the_dragons_wake",
    [("have", ("iceandfire_fabric:dragonsteel_fire_sword", 1)), ("have", ("iceandfire_fabric:dragonsteel_fire_chestplate", 1))],
    [("xp", (800,))],
    "Forge Dragonsteel. It needs level 65 in Melee and Defense, the highest gate in Axolomeh.",
    "Forge dragonsteel ingots in a dragon forge with a fire dragon heart. Reach level 65 in LevelZ first.", ["ch9_dragonscale_armor"])
add("ch9_myrmex", "The Myrmex Queen", "iceandfire_fabric:myrmex_desert_chitin", "the_dragons_wake",
    [("kill", ("iceandfire_fabric:myrmex_queen", 1))], [("xp", (350,))],
    "Defeat a Myrmex Queen in a desert or jungle hivel.",
    "Myrmex hives sit under sand and jungle grass. Their chitin gear needs level 30.", ["ch9_bestiary"])

# ---------------------------------------------------------------- Chapter X: The Hollow Kings (16)
add("ch10_boss_checklist", "The Threat Ledger", "bosses_of_mass_destruction:soul_star", "hollow_kings",
    [("check", ())], [("xp", (150,))],
    "Open Boss Checklist and read the names of the Hollow Kings. Knowledge comes before the blade.",
    "Open Boss Checklist and read the boss list. Then press Mark Done.", ["ch4_boss_checklist"])
add("ch10_night_lich", "The Night Lich", "bosses_of_mass_destruction:soul_star", "hollow_kings",
    [("kill", ("bosses_of_mass_destruction:lich", 1))], [("item", ("bosses_of_mass_destruction:soul_star", 1)), ("xp", (600,))],
    "The Night Lich was the first Hearthwarden to break the Covenant. It holds the first shard of the old fire.",
    "Find its tower in cold lands. Dodge its wither skulls and bring healing.", ["ch10_boss_checklist"])
add("ch10_void_blossom", "The Void Blossom", "bosses_of_mass_destruction:void_lily", "hollow_kings",
    [("kill", ("bosses_of_mass_destruction:void_blossom", 1))], [("item", ("bosses_of_mass_destruction:void_lily", 1)), ("xp", (600,))],
    "The Void Blossom grew where the Covenant first cracked. Defeat it in the dark forest.",
    "Look for the giant flower in the deep forests. Cut its petals and its roots.", ["ch10_boss_checklist"])
add("ch10_nether_gauntlet", "The Nether Gauntlet", "bosses_of_mass_destruction:gauntlet_blackstone", "hollow_kings",
    [("kill", ("bosses_of_mass_destruction:gauntlet", 1))], [("item", ("bosses_of_mass_destruction:monolith_block", 1)), ("xp", (600,))],
    "The Nether Gauntlet is a walking fist of blackstone. Defeat it in the Nether.",
    "Find the Gauntlet in a Nether arena. Break its charge and strike between attacks.", ["ch10_boss_checklist"])
add("ch10_obsidilith", "The Obsidilith", "bosses_of_mass_destruction:obsidilith_rune", "hollow_kings",
    [("kill", ("bosses_of_mass_destruction:obsidilith", 1))], [("item", ("bosses_of_mass_destruction:obsidilith_rune", 1)), ("xp", (700,))],
    "The Obsidilith guards the End gate. Defeat it and claim its rune.",
    "Find the Obsidilith in the End. Use a bow on its crystals before it lands.", ["ch10_boss_checklist"])
add("ch10_obsidian_heart", "Shards of the Old Fire", "bosses_of_mass_destruction:obsidian_heart", "hollow_kings",
    [("have", ("bosses_of_mass_destruction:obsidian_heart", 1)), ("have", ("bosses_of_mass_destruction:soul_star", 1))],
    [("xp", (400,))],
    "Hold an Obsidian Heart and a Soul Star. These are shards of the Covenant that the Hollow Kings stole.",
    "The Obsidian Heart drops from the Nether Gauntlet. The Soul Star drops from the Night Lich.", ["ch10_night_lich", "ch10_obsidilith"])
add("ch10_illusioner", "The Illusioner", "friendsandfoes:illusioner_spawn_egg", "hollow_kings",
    [("kill", ("illusioner:illusioner", 1))], [("xp", (600,))],
    "A hidden basement sleeps under every woodland mansion. The Illusioner waits there with its clones.",
    "Find the sculk-covered basement under a woodland mansion, right-click the note block, and win the fight.", ["ch4_guild_rank"])
add("ch10_illusioner_totem", "The Totem of Illusion", "friendsandfoes:totem_of_illusion", "hollow_kings",
    [("have", ("friendsandfoes:totem_of_illusion", 1))], [("xp", (200,))],
    "Take the Totem of Illusion from the Illusioner's hoard.",
    "The Illusioner drops its totem when defeated.", ["ch10_illusioner"])
add("ch10_adventurez_golem", "The Blackstone Golem", "adventurez:blackstone_golem_heart", "hollow_kings",
    [("kill", ("adventurez:blackstone_golem", 1))], [("item", ("adventurez:blackstone_golem_heart", 1)), ("xp", (450,))],
    "AdventureZ holds ancient bosses. Defeat the Blackstone Golem in the Nether.",
    "Build the blackstone golem altar in the Nether. Its heart makes gilded netherite gear.", ["ch1_nether_portal"])
add("ch10_adventurez_blaze", "The Blaze Guardian", "minecraft:blaze_rod", "hollow_kings",
    [("kill", ("adventurez:blaze_guardian", 1))], [("xp", (450,))],
    "Defeat a Blaze Guardian in the Nether.",
    "Blaze Guardians protect fortresses. Bring fire protection and a bow.", ["ch1_nether_portal"])
add("ch10_adventurez_reaper", "The Soul Reaper", "adventurez:handbook", "hollow_kings",
    [("kill", ("adventurez:soul_reaper", 1))], [("xp", (450,))],
    "Defeat the Soul Reaper of AdventureZ.",
    "Soul Reapers appear in dark places at night. Bring a strong weapon.", ["ch4_guild_rank"])
add("ch10_adventurez_cult", "The Necromancer's Cult", "adventurez:source_stone", "hollow_kings",
    [("kill", ("adventurez:necromancer", 1)), ("kill", ("adventurez:summoner", 1)), ("kill", ("adventurez:shaman", 1))],
    [("xp", (350,))],
    "Defeat a Necromancer, a Summoner, and a Shaman of AdventureZ.",
    "The cult gathers in the Nether and at night in the Overworld. Break the summoners first.", ["ch4_guild_rank"])
add("ch10_adventurez_eye", "The Eye", "adventurez:prime_eye", "hollow_kings",
    [("kill", ("adventurez:the_eye", 1))], [("xp", (500,))],
    "Defeat The Eye, a watching horror of AdventureZ.",
    "The Eye appears in the End and in dark places. Break line of sight behind cover.", ["ch10_adventurez_reaper"])
add("ch10_adventurez_void", "Void Shadows", "voidz:void_stone", "hollow_kings",
    [("kill", ("adventurez:void_shadow", 1)), ("kill", ("adventurez:void_shade", 1))],
    [("xp", (600,))],
    "Defeat a Void Shadow and a Void Shade.",
    "The void creatures guard the way to the VoidZ dimension. Bring endgame gear.", ["ch10_adventurez_eye"])
add("ch10_gilded_netherite", "Gilded Netherite", "adventurez:gilded_netherite_sword", "hollow_kings",
    [("have", ("adventurez:gilded_netherite_fragment", 1)), ("have", ("adventurez:gilded_netherite_sword", 1))],
    [("xp", (400,))],
    "Forge Gilded Netherite from the Blackstone Golem's heart. It needs level 35.",
    "Smelt gilded netherite fragments from the golem's heart. Melee 35 unlocks the sword.", ["ch10_adventurez_golem"])
add("ch10_apex_gauntlet", "The Hollow Crown Broken", "minecraft:golden_apple", "hollow_kings",
    [("check", ())], [("item", ("minecraft:golden_apple", 4)), ("xp", (1000,))],
    "Defeat all four Hollow Kings and the Illusioner. The crown of the Hollow Kings is broken.",
    "Defeat the Night Lich, Void Blossom, Nether Gauntlet, Obsidilith, and The Illusioner, then press Mark Done.", ["ch10_night_lich", "ch10_void_blossom", "ch10_nether_gauntlet", "ch10_obsidilith", "ch10_illusioner"])

# ---------------------------------------------------------------- Chapter XI: The Sixteen Embers Ledger (20)
add("ch11_first_glimmers", "Gather 4/16 Embers", "endrem:old_eye", "sixteen_embers_ledger",
    [("check", ())], [("item", ("waystones:warp_scroll", 2)), ("xp", (200,))],
    "End Remastered hides sixteen eyes. Hold any four of them, then press Mark Done.",
    "Read the sixteen entries in this chapter. Any four different eyes count.")
add("ch11_halfway", "Gather 8/16 Embers", "endrem:guardian_eye", "sixteen_embers_ledger",
    [("check", ())], [("item", ("minecraft:diamond", 6)), ("xp", (300,))],
    "Hold any eight of the sixteen eyes.",
    "Half the ledger. Keep spare eyes for the stronghold search.", ["ch11_first_glimmers"])
add("ch11_portal_calls", "Gather 12/16 Embers", "endrem:wither_eye", "sixteen_embers_ledger",
    [("check", ())], [("item", ("minecraft:netherite_upgrade_smithing_template", 1)), ("xp", (400,))],
    "Hold any twelve of the sixteen eyes. Twelve open an End portal.",
    "Twelve different eyes are enough for the portal. The last four are for the full ledger.", ["ch11_halfway"])
add("ch11_ledger_complete", "Gather 16/16 Embers", "endrem:ancient_portal_frame", "sixteen_embers_ledger",
    [("check", ())], [("item", ("minecraft:diamond", 8)), ("xp", (1000,))],
    "Hold all sixteen eyes. The ledger is whole, and the road to the End is open.",
    "Collect every eye in the ledger, then press Mark Done.", ["ch11_portal_calls"])

EYES = [
    ("old_eye", "Old Eye", "The first ember, sand-worn and patient. It rests in desert pyramid chests."),
    ("rogue_eye", "Rogue Eye", "It taught the first engineers redstone. It waits in jungle temple chests."),
    ("nether_eye", "Nether Eye", "A demon lost it when the Nether opened. It lies in Nether fortress chests."),
    ("cold_eye", "Cold Eye", "The Iceologers left it behind when they vanished. Look in igloo basements."),
    ("corrupted_eye", "Corrupted Eye", "The eye of a greedy king. Pillager outposts keep it."),
    ("magical_eye", "Magical Eye", "Without it the Evoker is blind. Find it in woodland mansions or take it from an Evoker."),
    ("black_eye", "Black Eye", "Pirates say it once watched the black fleet. Buried treasure holds it."),
    ("lost_eye", "Lost Eye", "The first smiths forged it. The Illusioner keeps it in the mansion basement."),
    ("cursed_eye", "Cursed Eye", "Piglins guard it with their lives. It sits in bastion treasure rooms."),
    ("guardian_eye", "Guardian Eye", "It has watched a thousand ships sink. An Elder Guardian drops it."),
    ("wither_eye", "Wither Eye", "It has seen the world break. The Wither drops it."),
    ("exotic_eye", "Exotic Eye", "Rumors call it the key to a drowned city. Craft it from a conduit, four corals, two glow ink sacs, and an Eye of Ender."),
    ("undead_eye", "Undead Eye", "A memory of old lives. Craft it from an Undead Soul, a bone, rotten flesh, a ghast tear, and a phantom membrane."),
    ("witch_eye", "Witch Eye", "It knows old brewing recipes. Craft it from an Eye of Ender and a Witch Pupil from a witch."),
    ("evil_eye", "Evil Eye", "A lucky charm against bad fate. Buy it from a master Cleric villager with a rabbit's foot."),
    ("cryptic_eye", "Cryptic Eye", "Patience is wisdom. It can appear when you enchant an item at an enchanting table."),
]
for key, name, hint in EYES:
    add(f"eye_{key}", name, f"endrem:{key}", "sixteen_embers_ledger",
        [("have", (f"endrem:{key}", 1))], [("xp", (150,))],
        f"{name} from End Remastered. Hold it to mark this ledger entry. {hint}", hint)

# ---------------------------------------------------------------- Chapter XII: Beyond the Rift (15)
add("ch12_void_portal", "The Void Stone", "voidz:void_portal", "beyond_the_rift",
    [("have", ("voidz:void_stone", 2)), ("have", ("voidz:void_portal", 1))],
    [("xp", (400,))],
    "VoidZ opens a new dimension. Craft Void Stone and a Void Portal, the gate to the rift.",
    "Void Stone comes from void crystal in the endgame. Build the portal frame and light it.", ["ch10_apex_gauntlet"])
add("ch12_rift_walker", "Rift Walker", "voidz:infested_void_stone", "beyond_the_rift",
    [("have", ("voidz:infested_void_stone", 1)), ("kill", ("adventurez:void_shadow", 1))],
    [("xp", (600,))],
    "Craft Infested Void Stone and walk the VoidZ dimension.",
    "Infested void stone grows with void stone. Enter the portal and survive the rift.", ["ch12_void_portal"])
add("ch12_netherite", "Netherite Forge", "minecraft:netherite_chestplate", "beyond_the_rift",
    [("have", ("minecraft:netherite_ingot", 1)), ("have", ("minecraft:netherite_chestplate", 1)),
     ("have", ("minecraft:netherite_scrap", 4))],
    [("item", ("minecraft:diamond", 4)), ("xp", (350,))],
    "Mine ancient debris and forge a Netherite Chestplate.",
    "Ancient debris turns to netherite scrap. Combine four scrap and four gold ingots for one netherite ingot.", ["ch1_nether_portal"])
add("ch12_mythic_ascension", "Mythic Ascension", "mythicupgrades:ametrine_ingot", "beyond_the_rift",
    [("have", ("mythicupgrades:ametrine_ingot", 1)), ("have", ("mythicupgrades:ametrine_pickaxe", 1))],
    [("xp", (400,))],
    "Mythic Upgrades adds powerful gems and gear. Smelt an Ametrine Ingot and forge an Ametrine Pickaxe.",
    "Mythic tools need Mining 45. Raise Mining in LevelZ first.", ["ch12_netherite"])
add("ch12_mythic_master", "Mythic Master", "mythicupgrades:ruby_sword", "beyond_the_rift",
    [("have", ("mythicupgrades:ruby_sword", 1)), ("have", ("mythicupgrades:sapphire_chestplate", 1))],
    [("xp", (600,))],
    "Forge Ruby and Sapphire gear. These sets need level 55.",
    "Raise Melee to 55 for the sword and Defense to 55 for the armor.", ["ch12_mythic_ascension"])
add("ch12_beyond_netherite", "Beyond Netherite", "advancednetherite:netherite_diamond_chestplate", "beyond_the_rift",
    [("have", ("advancednetherite:netherite_iron_ingot", 1)), ("have", ("advancednetherite:netherite_diamond_chestplate", 1))],
    [("xp", (500,))],
    "Advanced Netherite adds four new tiers above netherite. Forge one ingot and a Diamond-tier chestplate.",
    "The four tiers need Defense 40 to 55.", ["ch12_netherite"])
add("ch12_netherite_ingots", "Four Netherite Ingots", "advancednetherite:netherite_gold_ingot", "beyond_the_rift",
    [("have", ("advancednetherite:netherite_gold_ingot", 1)), ("have", ("advancednetherite:netherite_emerald_ingot", 1))],
    [("xp", (500,))],
    "Craft the Gold and Emerald Advanced Netherite ingots too.",
    "Each tier combines a netherite ingot with iron, gold, emerald, or diamond.", ["ch12_beyond_netherite"])
add("ch12_stronghold", "Eyes for the Search", "minecraft:ender_eye", "beyond_the_rift",
    [("have", ("minecraft:ender_eye", 12)), ("have", ("minecraft:ender_pearl", 12)), ("have", ("minecraft:blaze_rod", 8))],
    [("item", ("minecraft:experience_bottle", 8)), ("xp", (400,))],
    "Craft twelve Eyes of Ender for the stronghold search.",
    "Ender pearls come from endermen, blaze rods from Nether fortresses.", ["ch11_ledger_complete"])
add("ch12_find_stronghold", "The Stronghold", "minecraft:filled_map", "beyond_the_rift",
    [("check", ())], [("item", ("minecraft:ender_eye", 4)), ("xp", (400,))],
    "Throw Eyes of Ender and find the stronghold portal room.",
    "Follow the eyes until they sink into the ground, then dig down. Press Mark Done when you find the portal room.", ["ch12_stronghold"])
add("ch12_enter_the_end", "Into the End", "minecraft:end_stone", "beyond_the_rift",
    [("have", ("minecraft:end_stone", 1)), ("check", ())], [("xp", (500,))],
    "Fill the portal frames and step through.",
    "Place an Eye of Ender in every frame, jump in, then press Mark Done.", ["ch12_find_stronghold"])
add("ch12_dragon_slayer", "The Ender Dragon", "minecraft:dragon_egg", "beyond_the_rift",
    [("kill", ("minecraft:ender_dragon", 1))], [("item", ("minecraft:elytra", 1)), ("xp", (1000,))],
    "Defeat the Ender Dragon.",
    "Destroy the End Crystals on the towers, then bring the dragon down.", ["ch12_enter_the_end"])
add("ch12_elytra", "Wings of the End", "minecraft:elytra", "beyond_the_rift",
    [("have", ("minecraft:elytra", 1)), ("check", ())], [("item", ("minecraft:firework_rocket", 32)), ("xp", (700,))],
    "Find an End City, take an Elytra, and glide.",
    "Use an End Gateway to reach the outer islands, then glide with firework rockets. Press Mark Done after your first glide.", ["ch12_dragon_slayer"])
add("ch12_end_city", "The End City Vault", "minecraft:shulker_shell", "beyond_the_rift",
    [("have", ("minecraft:shulker_shell", 2)), ("have", ("minecraft:dragon_head", 1))],
    [("xp", (600,))],
    "Loot an End City for Shulker Shells and a Dragon Head.",
    "End Cities stand on the outer islands. Shulkers drop shells.", ["ch12_dragon_slayer"])
add("ch12_deep_dark", "The Deep Dark", "minecraft:soul_lantern", "beyond_the_rift",
    [("kill", ("minecraft:warden", 1))], [("xp", (600,))],
    "Slay a Warden under the ancient cities.",
    "Bring silk touch and wool. Sneak the whole time and strike fast.", ["ch12_netherite"])
add("ch12_void_conqueror", "Conquer the Rift", "voidz:void_stone", "beyond_the_rift",
    [("kill", ("adventurez:void_shadow", 3)), ("kill", ("adventurez:void_shade", 3))],
    [("item", ("voidz:void_stone", 2)), ("xp", (800,))],
    "Defeat three Void Shadows and three Void Shades in the rift.",
    "Void monsters come in waves. Bring dragonbone or stronger gear.", ["ch12_rift_walker"])

# ---------------------------------------------------------------- Chapter XIII: The Covenant Reforged (8)
add("ch13_covenant_shard", "Shards of the Covenant", "bosses_of_mass_destruction:obsidian_heart", "covenant_reforged",
    [("have", ("bosses_of_mass_destruction:obsidian_heart", 1)), ("have", ("bosses_of_mass_destruction:soul_star", 1)),
     ("have", ("bosses_of_mass_destruction:ancient_anima", 1))],
    [("xp", (500,))],
    "Gather the three shards: Obsidian Heart, Soul Star, and Ancient Anima.",
    "The Hollow Kings and the Nether hold these shards. Bring them to your hearth.", ["ch10_apex_gauntlet"])
add("ch13_dragonsteel_oath", "Dragonsteel Oath", "iceandfire_fabric:dragonsteel_fire_sword", "covenant_reforged",
    [("have", ("iceandfire_fabric:dragonsteel_fire_sword", 1)), ("have", ("iceandfire_fabric:dragonsteel_ice_sword", 1)),
     ("have", ("iceandfire_fabric:dragonsteel_lightning_sword", 1))],
    [("xp", (1000,))],
    "Forge all three Dragonsteel Swords: Fire, Ice, and Lightning. Each needs Melee 65.",
    "Raise Melee to 65 in LevelZ, then forge each sword in a dragon forge.", ["ch9_dragonsteel"])
add("ch13_all_skills", "The Complete Wayfarer", "levelz:strange_potion", "covenant_reforged",
    [("check", ())], [("xp", (1000,))],
    "Raise Melee, Defense, Archery, Magic, and Mining to at least level 40.",
    "Train every combat skill and open the LevelZ screen (K) to check. Then press Mark Done.", ["ch5_melee_40"])
add("ch13_guild_hearth", "The Open Hearth", "farmersdelight:stove", "covenant_reforged",
    [("have", ("waystones:andesite_waystone", 4)), ("have", ("farmersdelight:roast_chicken_block", 1)),
     ("have", ("farmersdelight:stove", 1))],
    [("xp", (500,))],
    "Keep four Waystones burning, cook a grand roast, and tend a Stove. The Order's hearth stays open to all.",
    "Place four activated Waystones, cook the roast chicken block, and keep a stove in your kitchen.", ["ch4_guild_master", "ch2_feast"])
add("ch13_rail_empire", "Rails to the Horizon", "createdieselgenerators:huge_diesel_engine", "covenant_reforged",
    [("have", ("create:track_station", 2)), ("have", ("createdieselgenerators:huge_diesel_engine", 1)),
     ("have", ("powergrid:battery", 2))],
    [("xp", (700,))],
    "Two stations, a huge diesel engine, and two batteries. Your industry now feeds the realm.",
    "Build on what chapter VII taught you.", ["ch7_huge_engine", "ch7_train_station"])
add("ch13_master_builder", "Master Builder", "create:mechanical_crafter", "covenant_reforged",
    [("have", ("create:brass_casing", 8)), ("have", ("copycats:copycat_block", 8)),
     ("have", ("create:mechanical_crafter", 1))],
    [("xp", (400,))],
    "Build with brass casings, copycat blocks, and a Mechanical Crafter. The cities of Axolomeh rise again.",
    "Brass casings dress your machines. Copycat blocks let any material fit any shape.", ["ch7_brass_age"])
add("ch13_legend_of_axolomeh", "The Ember Covenant", "minecraft:nether_star", "covenant_reforged",
    [("check", ())], [("item", ("minecraft:golden_apple", 8)), ("item", ("minecraft:nether_star", 1)), ("xp", (3000,))],
    "Reforge the Covenant of Axolomeh: the Hollow Kings are broken, the dragons are answered, the skills are mastered, and the hearths burn. You are the legend of Axolomeh.",
    "Complete the seven chapters of the Covenant, then press Mark Done.", ["ch13_covenant_shard", "ch13_dragonsteel_oath", "ch13_all_skills", "ch13_guild_hearth", "ch13_rail_empire", "ch12_dragon_slayer"])
add("ch13_open_hearth", "The Open Hearth", "minecraft:campfire", "covenant_reforged",
    [("check", ())], [("xp", (2000,))],
    "A new age begins. Keep the fire lit and welcome the next Wayfarer.",
    "Press Mark Done to close the chronicle. Your world stays open for more adventures.", ["ch13_legend_of_axolomeh"])

# ---------------------------------------------------------------- assemble
REVISION = 1
book = {
    "schema": 1,
    "id": BOOK_ID,
    "revision": REVISION,
    "title": "The Hearth Chronicles of Axolomeh",
    "journals": {"story": True, "quests": True},
    "chapters": [
        {
            "id": qid(cid),
            "title": title,
            "ownership": "party",
            "introduction": intro,
            "completion": done,
            "appearance": {"icon": icon_obj(icon)},
        }
        for cid, title, icon, intro, done in chapters
    ],
    "types": [],
    "quests": Q,
}

if problems:
    print("BOOK PROBLEMS:")
    for p in sorted(set(problems)):
        print("  ", p)
    raise SystemExit(1)

ids = [q["id"] for q in Q]
assert len(ids) == len(set(ids)), "duplicate quest id"
chs = {c["id"] for c in book["chapters"]}
all_qids = set(ids)
for q in Q:
    assert q["chapter"] in chs, q["id"]
    for p in q.get("prerequisites", {}).get("quests", []):
        assert p in all_qids, (q["id"], p)
    for o in q["objectives"]:
        for k in o["data"]:
            assert k in ("item", "count", "entity"), (q["id"], k)
        c = o["data"].get("count")
        assert type(c) is int and 1 <= c <= 2147483647, (q["id"], c)
        if o["type"] == "waybound:checkmark":
            assert set(o["data"]) == {"count"} and c == 1, (q["id"], o["data"])
    assert q.get("position") and -8192 <= q["position"]["x"] <= 8192 and -8192 <= q["position"]["y"] <= 8192, q["id"]

out = os.path.join(ROOT, "config", "waybound", "quests", "pack.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(book, open(out, "w"), indent=2)
print("book:", out, "chapters:", len(book["chapters"]), "quests:", len(Q))
for cid in CHAPTER_IDS:
    print(f"  {cid}: {chapter_count.get(cid, 0)}")

