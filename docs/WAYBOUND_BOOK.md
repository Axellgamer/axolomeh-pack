# The Hearth Chronicles of Axolomeh

`config/waybound/quests/pack.json` is the ship-with-the-pack quest book for Waybound 3.3 (book schema 1).

## Story

Axolomeh was once held together by the **Ember Covenant**, a pact between the mortal kingdoms and the First Flame.
The **Order of the Open Hearth** kept that pact. When the Hearthwardens broke it, the seasons turned wild (Serene Seasons),
the weather turned harsh (Tough As Nails), the old dragons woke (Ice and Fire), and the **Hollow Kings** rose from the wound.
You are a **Wayfarer** who rebuilds the Order: relight the hearthstones, reopen the Great Forge, learn the schools of magic,
and break the Hollow Kings so the Covenant can be reforged.

## Format notes

- The format was read from the Waybound 3.3 Fabric jar inside the CurseForge bundle: `waybound/examples/first_frontier.json`, `waybound/defaults/empty.json`, and the constant pool of `dev/muted/waybound/content/PackValidator$Check` and `dev/muted/waybound/objective/ObjectiveTypes` (copied to `tools/state/`).
- Icons are `appearance.icon` -> `{"kind": "item", "resource": "<item id>"}` on chapters and quests. Chapters have no `icon` or `position` field.
- Every quest has a `position` -> `{"x": int, "y": int}` inside -8192..8192.
- Every objective has integer `data.count` from 1 to 2147483647. Checkmark objectives use `{"count": 1}`.
- `journals` is `{"story": true, "quests": true}`.
- The book uses only objective types `waybound:have`, `waybound:craft`, `waybound:kill`, `waybound:checkmark`, and rewards `waybound:item` and `waybound:xp`.
- `tools/pack_check.py` mirrors the validator field lists and fails on any unknown field, bad count, unknown item or entity id, or missing position.

## Chapters and quests

**13 chapters, 197 quests.**

| Chapter | Title | Quests |
| --- | --- | --- |
| `axolomeh:embers_rekindled` | I. Embers Rekindled | 16 |
| `axolomeh:hearth_and_harvest` | II. Hearth & Harvest | 14 |
| `axolomeh:seasons_of_axolomeh` | III. Seasons of Axolomeh | 12 |
| `axolomeh:order_of_the_open_hearth` | IV. The Order of the Open Hearth | 14 |
| `axolomeh:steel_and_oath` | V. Steel & Oath | 16 |
| `axolomeh:schools_of_magic` | VI. Schools of Magic | 19 |
| `axolomeh:rails_and_industry` | VII. Rails & Industry | 19 |
| `axolomeh:beasts_and_hauntings` | VIII. Beasts & Hauntings | 14 |
| `axolomeh:the_dragons_wake` | IX. The Dragons Wake | 14 |
| `axolomeh:hollow_kings` | X. The Hollow Kings | 16 |
| `axolomeh:sixteen_embers_ledger` | XI. The Sixteen Embers Ledger | 20 |
| `axolomeh:beyond_the_rift` | XII. Beyond the Rift | 15 |
| `axolomeh:covenant_reforged` | XIII. The Covenant Reforged | 8 |

## I. Embers Rekindled

*You wake as a Wayfarer in a broken land. Build a hearth, learn the covenant of skills, and light the first stone.*

- **The Wayfarer's Journal** (`ch1_open_the_journal`) - Open the Waybound Journal (default key: J) and pin your first contract. The Order records every Wayfarer who rises.
- **Wood for the Hearth** (`ch1_gather_wood`) - The first hearth needs fuel. Gather 16 oak logs.
- **A Workbench** (`ch1_crafting_table`) - Turn logs into planks and place a crafting table.
- **Stone and Sinew** (`ch1_stone_age`) - Upgrade from wood to stone.
- **First Flame** (`ch1_campfire`) - Place a campfire and cook your first meal. Every story in Axolomeh starts at a fire.
- **A Place to Rest** (`ch1_bed`) - Craft a bed and a furnace. Sleep once to set your spawn.
- **Iron for the Order** (`ch1_iron_age`) - Smelt iron and forge your first iron tools.
- **Iron Guard** (`ch1_iron_armor`) - Forge a full iron armor set. The road is safer in iron.
- **Call the Covenant** (`ch1_skill_screen`) - Axolomeh levels your skills, not one single level. Open the LevelZ screen, read your skills, and spend your first points.
- **Wayfarer's Kit** (`ch1_first_contract`) - A shield and a bow are the marks of a Wayfarer.
- **A Door of Obsidian** (`ch1_nether_portal`) - The Nether is the wound where the Hollow Kings first grew. Build a portal, light it, and step through.
- **Words of Power** (`ch1_enchant`) - Craft an enchanting table and enchant one item.
- **First Diamond** (`ch1_diamond`) - Find and mine your first diamonds.
- **Diamond Edge** (`ch1_diamond_gear`) - Craft a diamond pickaxe and a diamond sword.
- **First Hearthstone** (`ch1_waystone_first`) - Light your first Waystone. These stones were the hearths of the Order, and they still remember the road.
- **Wayfarer's Instinct** (`ch1_wayfarer`) - Craft both compasses and a Standard Traveler's Backpack. This pack has no minimap, so the compasses are your map.

## II. Hearth & Harvest

*A hearth feeds a realm. Farm, cook, and build a tavern table that will gather the free folk of Axolomeh.*

- **A Sharp Edge** (`ch2_flint_knife`) - Every kitchen starts with a blade. Craft a Flint Knife.
- **Cutting Board** (`ch2_cutting_board`) - A Cutting Board turns raw crops into ingredients. Place one and chop an onion or a cabbage on it.
- **The Cooking Pot** (`ch2_cooking_pot`) - Craft a Cooking Pot. Meals cooked in it feed more than hunger; they feed the whole table.
- **Fire and Skillet** (`ch2_skillet`) - Cook a steak and potatoes in a skillet, the fastest pan in Axolomeh.
- **Fields of the Realm** (`ch2_farm_plots`) - Grow wheat, carrots, and potatoes. The seasons will test your timing.
- **New World Crops** (`ch2_cabbages_and_rice`) - Cabbage, rice, onion, and tomato came north with the settlers. Grow all four.
- **Hearty Stews** (`ch2_hearty_stew`) - Cook a beef stew and a chicken soup. A warm bowl keeps the cold of the seasons away.
- **The Soup Kitchen** (`ch2_soup_kitchen`) - Stock the Order's kitchen with pumpkin soup, vegetable soup, and fish stew.
- **Pies for the Road** (`ch2_pies`) - Bake an apple pie and a chocolate pie. Each one bakes as a whole block you can slice.
- **The Grand Feast** (`ch2_feast`) - Cook all three great feast blocks. This is the meal the Order serves when a new chapter opens.
- **The Stove** (`ch2_stove`) - Craft a Stove. It cooks several dishes at once.
- **Sweets and Cold Drinks** (`ch2_sweets`) - Make a melon popsicle, hot cocoa, a honey cookie, and glow berry custard.
- **The Tavern Sign** (`ch2_tavern_sign`) - Hang a canvas sign over your door. Every tavern in Axolomeh has one.
- **Rich Soil and Rope** (`ch2_rich_soil`) - Make rich soil for faster crops, plus rope and a safety net for the farm.

## III. Seasons of Axolomeh

*The Covenant once kept the seasons in order. Learn to live with cold, heat, thirst, and snow.*

- **Read the Turning Year** (`ch3_calendar`) - Serene Seasons turns the year through spring, summer, autumn, and winter. Craft a Calendar to plan your farms.
- **The Season Sensor** (`ch3_season_sensor`) - Craft a Season Sensor to switch lamps, farms, or doors with the seasons.
- **Know the Weather** (`ch3_thermometer`) - Tough As Nails adds body temperature and thirst. Craft a Thermometer and keep an eye on it.
- **A Canteen for the Road** (`ch3_water_canteen`) - You will get thirsty. Craft a Leather Water Canteen and fill it at any water source.
- **Clean Water** (`ch3_water_purifier`) - Dirty water makes you sick. Craft a Water Purifier and purify one bottle.
- **Catch the Rain** (`ch3_rain_collector`) - Craft a Rain Collector. It fills with clean water whenever the sky opens.
- **The Winter Coat** (`ch3_wool_coat`) - Winter will freeze you without wool. Craft a full Wool set for warmth.
- **The Summer Tunic** (`ch3_leaf_tunic`) - Summer heat is as dangerous as winter cold. Craft a full Leaf set to cool down.
- **Master of Temperatures** (`ch3_thermoregulator`) - Craft a Thermoregulator. It watches your temperature and warns you before you fall ill.
- **Cold Treats, Warm Days** (`ch3_ice_cream`) - Ice cream and melon juice cool you down on a hot afternoon.
- **Winter's Blanket** (`ch3_snow_real`) - Snow! Real Magic! makes snow sit on every surface and fall off leaves. Walk through one winter snowfall.
- **The Working Apiary** (`ch3_apiary`) - Realistic Bees make bees busier and more alive. Keep a hive and harvest honey.

## IV. The Order of the Open Hearth

*The Order was scattered when the Hollow Kings rose. Rebuild its hearthstones and map the old roads.*

- **Join the Order** (`ch4_guild_rank`) - The Order of the Open Hearth once kept the Covenant. Sign the roll and take the Wayfarer's oath.
- **The Backpack Tank** (`ch4_backpack_tank`) - A Traveler's Backpack is the badge of the Order. Craft a Backpack Tank, the heart of every pack.
- **Rise Through the Ranks** (`ch4_backpack_upgrade`) - Craft an Iron Tier Upgrade and apply it to your backpack.
- **The Netherite Pack** (`ch4_backpack_netherite`) - Forge the Diamond and Netherite tier upgrades for your backpack.
- **The Hearthstone Network** (`ch4_waystone_network`) - Place two more Waystones far apart and bind them to each other. The Order travels by hearthstone.
- **Maps Without a Minimap** (`ch4_compasses`) - The Order has no minimap. Use Explorer's Compass for structures and Nature's Compass for biomes.
- **The Roads of Old** (`ch4_structures_atl`) - ATi Structures rebuilt the ruins of the old kingdoms. Find and enter one of them.
- **Voyager's Ruins** (`ch4_mvs`) - Moog's Voyager Structures hides new towers, camps, and shrines across the world. Visit one.
- **The Threat Ledger** (`ch4_boss_checklist`) - Boss Checklist lists every great enemy in Axolomeh. Open it and read the threats ahead.
- **The Scroll Library** (`ch4_scroll_library`) - Craft a Bound Scroll and a Portal Scroll to open safe travel between hearths.
- **The Guild Tavern** (`ch4_guild_tavern`) - Open a tavern for the Order: a cooking pot and a canvas sign over the door.
- **The Order's Smithy** (`ch4_smithy`) - Build a smithy with a smithing table, a grindstone, and an anvil.
- **Fair Trade** (`ch4_trade`) - Trade with the villagers of Axolomeh and bring home eight emeralds.
- **Hearthwarden of the Order** (`ch4_guild_master`) - The Order names you Hearthwarden: one who keeps the hearths, the roads, and the tavern open.

## V. Steel & Oath

*The armory of Axolomeh opens only to those with skill. Rise through the levels and earn each blade.*

- **The First Medieval Blade** (`ch5_first_forge`) - MedievalWeapons adds lances, maces, daggers, and long swords. Forge an Iron Long Sword. It needs Melee 20.
- **Axes Are Weapons** (`ch5_axe_or_sword`) - Axes Are Weapons makes an axe a real weapon. Go and land a hit with an axe.
- **Better Combat** (`ch5_better_combat`) - Better Combat gives every weapon its own swing and combo. Try a combo with any sword.
- **Tools of the Free Companies** (`ch5_medieval_tools`) - Craft an Iron Dagger, an Iron Mace, and an Iron Lance.
- **Squire's Kit** (`ch5_epic_squire`) - Epic Knights adds real medieval armor and weapons. Craft brigandine and an armet. Defense 20.
- **The Bastard Sword** (`ch5_epic_sword`) - Forge an Iron Bastard Sword and an Iron Elliptical Shield.
- **Diamond Armory** (`ch5_scale_of_medieval`) - Diamond MedievalWeapons need Melee 30. Forge a Diamond Long Sword and a Diamond Big Axe.
- **Diamond Knight** (`ch5_epic_diamond`) - Forge a Diamond Bastard Sword from Epic Knights. It needs Melee 30.
- **Netherite Armory** (`ch5_netherite_medieval`) - Netherite MedievalWeapons need Melee 40. Forge a Netherite Long Sword and Dagger.
- **Netherite Knight** (`ch5_epic_netherite`) - Forge a Netherite Bastard Sword from Epic Knights. It needs Melee 40.
- **Swords of Legend** (`ch5_special_swords`) - The Deathsinger, the Thalleous Sword, and the Tidesinger Staff are the rarest relics of MedievalWeapons. All need level 40.
- **Melee 20: Sword Hand** (`ch5_melee_20`) - Reach Melee level 20 in LevelZ. This unlocks MedievalWeapons and Epic Knights iron gear.
- **Melee 30: Diamond Hand** (`ch5_melee_30`) - Reach Melee level 30. This unlocks diamond Epic Knights and MedievalWeapons gear.
- **Melee 40: Netherite Hand** (`ch5_melee_40`) - Reach Melee level 40. This unlocks netherite MedievalWeapons and Epic Knights gear.
- **Defense 20: Shield Wall** (`ch5_defense_20`) - Reach Defense level 20. This unlocks Epic Knights armor and shields.
- **Defense 40: Living Fortress** (`ch5_defense_40`) - Reach Defense level 40. This unlocks netherite armor, shields, and the RPG series netherite sets.

## VI. Schools of Magic

*Carve runes, study the spell schools, and master the four paths of the RPG series.*

- **The Rune Altar** (`ch6_crafting_altar`) - Runes are carved on a Crafting Altar. Craft one. It needs Magic 10.
- **Carving the First Runes** (`ch6_rune_stone`) - Carve a Fire Stone, a Frost Stone, and a Healing Stone at the altar. They need Magic 25.
- **Storm and Soul Runes** (`ch6_advanced_runes`) - Carve a Lightning Stone and a Soul Stone, and keep an Arcane Stone.
- **The Rune Pouch** (`ch6_rune_pouch`) - Craft a Medium and a Large Rune Pouch to carry more runes.
- **The Wizard's Apprentice** (`ch6_wizard_apprentice`) - Craft a Wizard Robe, a Novice Wand, and a Spell Book. The school of Wizards begins here.
- **School of Fire** (`ch6_wizard_fire`) - Craft a Fire Robe and a Fire Staff. Fire magic burns hard and fast.
- **School of Frost** (`ch6_wizard_frost`) - Craft a Frost Robe and a Frost Staff. Frost slows your enemies.
- **School of the Arcane** (`ch6_wizard_arcane`) - Craft an Arcane Robe and an Arcane Staff. Arcane magic is the purest form of the old covenant.
- **The Netherite Wizard** (`ch6_wizard_netherite`) - Netherite robes and staves need level 40. Forge one of each.
- **Paladin's Oath** (`ch6_paladin_oath`) - Paladins & Priests brings holy warriors and healers. Craft an Iron Claymore and an Iron Kite Shield.
- **Priest's Devotion** (`ch6_priest_devotion`) - Craft a Priest Robe and a Holy Staff to heal your allies.
- **The Crusader** (`ch6_priest_crusader`) - Forge Crusader Armor and an Aether Kite Shield. The Crusader needs Defense 25, the Aether shield Defense 30.
- **The Archer's Path** (`ch6_archer_path`) - Craft Archer Armor, a Composite Longbow, and a Small Quiver.
- **The Ranger's Path** (`ch6_ranger_path`) - Forge Ranger Armor, a Heavy Crossbow, and an Aether Longbow.
- **The Rogue's Path** (`ch6_rogue_path`) - Craft Rogue Armor, an Iron Dagger, and an Iron Glaive.
- **The Warrior's Path** (`ch6_warrior_path`) - Forge Warrior Armor, an Iron Double Axe, and Berserker Armor.
- **The Jeweler's Bench** (`ch6_jeweler`) - Craft a Jeweler's Kit, a Gold Ring, and a Citrine Ring. Rings and necklaces need Magic 25.
- **Master of Relics** (`ch6_master_jeweler`) - Craft a Unique Spell Ring and a Netherite Ruby Necklace. Unique and netherite jewelry needs Magic 35.
- **Magic 40: Archmage** (`ch6_magic_40`) - Reach Magic level 40. This unlocks the highest wizard, paladin, and netherite jewelry gear.

## VII. Rails & Industry

*The old Great Forge lives in gears and tracks. Rebuild it with Create Fly, then power it with wire and diesel.*

- **The Andesite Age** (`ch7_andesite_age`) - The Great Forge of Axolomeh was built on andesite alloy. Craft eight of them to begin.
- **The Water Wheel** (`ch7_water_wheel`) - Build a Water Wheel and a Large Water Wheel. Water is the first power of the forge.
- **Press and Mixer** (`ch7_press_mixer`) - Craft a Mechanical Press, a Mechanical Mixer, and two Depots.
- **Belts and Cogs** (`ch7_belts`) - Craft four Belt Connectors, four Cogwheels, and four Shafts. These move every item in the forge.
- **Engineer's Goggles** (`ch7_goggles`) - Craft Engineer's Goggles and a Wrench. The goggles show stress and speed on machines.
- **The Brass Age** (`ch7_brass_age`) - Mix brass, make a Precision Mechanism, and blow two Electron Tubes. Brass unlocks the advanced machines.
- **The Steam Engine** (`ch7_steam_engine`) - Build a Steam Engine, two Fluid Tanks, and a Mechanical Pump. Steam powers the great machines.
- **Laying the First Rails** (`ch7_track_laying`) - Create Fly lays real tracks. Craft sixteen tracks, some wood rails from Steam 'n' Rails, a Conductor Cap, and a Whistle.
- **The Station** (`ch7_train_station`) - Build a Track Station, two Track Signals, and a Track Observer. Trains stop, wait, and go on signals.
- **Schedules and Semaphores** (`ch7_train_controls`) - Craft a Schedule, a Semaphore, and two Track Couplers. Now your line can run on its own.
- **All Aboard** (`ch7_first_train`) - Assemble a train and drive it between two stations.
- **The Metro** (`ch7_metro_station`) - Bells & Whistles adds station parts and pilots. Craft metro casings, panels, headlights, and a Brass Pilot.
- **Copycats and Decoration** (`ch7_copycats`) - Copycats+ lets one block imitate any material. Build with copycat blocks, beams, catwalks, and cogwheels.
- **The Power Grid** (`ch7_power_grid`) - Power Grid turns rotation into electricity. Craft wire, wire connectors, and a Generator Housing.
- **Batteries and Motors** (`ch7_battery`) - Store power in a Battery and drive machines with an Electric Motor.
- **Oil and Engines** (`ch7_diesel`) - Create Fly: Diesel Generators adds oil and engines. Craft a Diesel Engine, Engine Pistons, and an Oil Scanner.
- **The Pumpjack** (`ch7_pumpjack`) - Build a Pumpjack from its head, bearing, and crank, and bring up one bucket of diesel.
- **Biodiesel** (`ch7_bulk_fermenter`) - Make renewable fuel: build a Bulk Fermenter and a Distillation Controller, and fill one bucket of biodiesel.
- **The Huge Engine** (`ch7_huge_engine`) - Build a Large Diesel Engine, a Huge Diesel Engine, and an Engine Turbocharger. The Great Forge is awake.

## VIII. Beasts & Hauntings

*Wild beasts roam the new forests. Older, colder things have woken in the crypts.*

- **The Graveyard Altar** (`ch8_graveyard_altar`) - The Graveyard brings crypts, coffins, and the restless dead. Craft an Altar.
- **Bone and Dark Iron** (`ch8_bone_dagger`) - Smelt dark iron and carve a Bone Dagger.
- **Ghouls in the Dark** (`ch8_ghoul_hunt`) - Defeat three ghouls and two ghouling. They guard the Graveyard crypts.
- **The Soul Reaper** (`ch8_reaper`) - Defeat the Reaper that stalks the Graveyard crypts.
- **The Crypt Lich** (`ch8_lich`) - Defeat the Lich of the Graveyard. It is the first crowned dead of Axolomeh.
- **Wraiths and Revenants** (`ch8_nightmare`) - Defeat a Nightmare, two Wraiths, and two Revenants.
- **The Corrupted Choir** (`ch8_corrupted_choir`) - Defeat a corrupted Evoker, Pillager, and Vindicator.
- **Naturalist Hunt** (`ch8_naturalist_hunt`) - Naturalist fills the wild with real animals. Defeat a bear, a lion, and a mammoth.
- **Giants of the Plains** (`ch8_naturalist_giants`) - Defeat an elephant, a rhino, and a moose.
- **The Iceologer** (`ch8_friends_foes_frost`) - Friends&Foes brings the Iceologer, a foe that calls down ice. Defeat one.
- **The Wildfire** (`ch8_wildfire`) - Defeat a Wildfire, the burning guards of Nether fortresses.
- **Friends and Foes of the Sea** (`ch8_sea_farers`) - Defeat a barnacle, a crab, and a mauler from Friends&Foes.
- **Purge the Restless** (`ch8_undead_purge`) - Clear the night: ten zombies, ten skeletons, and one witch.
- **Hunters of the Nether** (`ch8_nether_hunt`) - Defeat two Blazes, a Piglin Brute, and two Wither Skeletons.

## IX. The Dragons Wake

*When the Hearthwardens broke the Covenant, the dragons stirred. Read the old bestiaries and face them.*

- **The Old Bestiary** (`ch9_bestiary`) - The Wardens kept records of every dragon. Craft a Bestiary to track the ones you meet.
- **Pages of Dragon Lore** (`ch9_manuscript`) - Find a Manuscript about the dragons in chests and strongholds.
- **Silver and Steel** (`ch9_silver`) - Smelt silver and forge a Silver Sword. Silver weapons need Melee 20.
- **Wings Over Axolomeh** (`ch9_first_dragon`) - Defeat a Fire Dragon. Ice and Fire adds Fire, Ice, and Lightning dragons that grow in stages.
- **Storm and Frost** (`ch9_dragon_slayer`) - Defeat an Ice Dragon and a Lightning Dragon.
- **Call the Dragon** (`ch9_dragon_horn`) - Craft a Dragon Horn and a Dragon Flute. The horn commands a tamed dragon; the flute calms a wild one.
- **Hippogryphs and Amphitheres** (`ch9_hippogryph`) - Defeat a Hippogryph and an Amphithere.
- **The Swamp Hydra** (`ch9_hydra`) - Defeat a Hydra in the swamp.
- **The Sea Serpent** (`ch9_sea_serpent`) - Defeat a Sea Serpent in the ocean.
- **The Dread Lich** (`ch9_dread_lich`) - Defeat the Dread Lich, a Dread Knight, and a Dread Beast.
- **Dragonbone Forging** (`ch9_dragonbone`) - Forge a Dragonbone Sword and a Dragonbone Pickaxe. This gear needs level 60 in Melee and Mining.
- **Dragonscale Armor** (`ch9_dragonscale_armor`) - Forge Dragonscale Armor. Dragonscale sets need Defense 60.
- **Dragonsteel** (`ch9_dragonsteel`) - Forge Dragonsteel. It needs level 65 in Melee and Defense, the highest gate in Axolomeh.
- **The Myrmex Queen** (`ch9_myrmex`) - Defeat a Myrmex Queen in a desert or jungle hivel.

## X. The Hollow Kings

*Four Hollow Kings rose from the wounds of the world. Bring down every boss that holds a shard of the old fire.*

- **The Threat Ledger** (`ch10_boss_checklist`) - Open Boss Checklist and read the names of the Hollow Kings. Knowledge comes before the blade.
- **The Night Lich** (`ch10_night_lich`) - The Night Lich was the first Hearthwarden to break the Covenant. It holds the first shard of the old fire.
- **The Void Blossom** (`ch10_void_blossom`) - The Void Blossom grew where the Covenant first cracked. Defeat it in the dark forest.
- **The Nether Gauntlet** (`ch10_nether_gauntlet`) - The Nether Gauntlet is a walking fist of blackstone. Defeat it in the Nether.
- **The Obsidilith** (`ch10_obsidilith`) - The Obsidilith guards the End gate. Defeat it and claim its rune.
- **Shards of the Old Fire** (`ch10_obsidian_heart`) - Hold an Obsidian Heart and a Soul Star. These are shards of the Covenant that the Hollow Kings stole.
- **The Illusioner** (`ch10_illusioner`) - A hidden basement sleeps under every woodland mansion. The Illusioner waits there with its clones.
- **The Totem of Illusion** (`ch10_illusioner_totem`) - Take the Totem of Illusion from the Illusioner's hoard.
- **The Blackstone Golem** (`ch10_adventurez_golem`) - AdventureZ holds ancient bosses. Defeat the Blackstone Golem in the Nether.
- **The Blaze Guardian** (`ch10_adventurez_blaze`) - Defeat a Blaze Guardian in the Nether.
- **The Soul Reaper** (`ch10_adventurez_reaper`) - Defeat the Soul Reaper of AdventureZ.
- **The Necromancer's Cult** (`ch10_adventurez_cult`) - Defeat a Necromancer, a Summoner, and a Shaman of AdventureZ.
- **The Eye** (`ch10_adventurez_eye`) - Defeat The Eye, a watching horror of AdventureZ.
- **Void Shadows** (`ch10_adventurez_void`) - Defeat a Void Shadow and a Void Shade.
- **Gilded Netherite** (`ch10_gilded_netherite`) - Forge Gilded Netherite from the Blackstone Golem's heart. It needs level 35.
- **The Hollow Crown Broken** (`ch10_apex_gauntlet`) - Defeat all four Hollow Kings and the Illusioner. The crown of the Hollow Kings is broken.

## XI. The Sixteen Embers Ledger

*Sixteen lost embers open the road to the final forge. Each entry is one ember of the Covenant.*

- **Gather 4/16 Embers** (`ch11_first_glimmers`) - End Remastered hides sixteen eyes. Hold any four of them, then press Mark Done.
- **Gather 8/16 Embers** (`ch11_halfway`) - Hold any eight of the sixteen eyes.
- **Gather 12/16 Embers** (`ch11_portal_calls`) - Hold any twelve of the sixteen eyes. Twelve open an End portal.
- **Gather 16/16 Embers** (`ch11_ledger_complete`) - Hold all sixteen eyes. The ledger is whole, and the road to the End is open.
- **Old Eye** (`eye_old_eye`) - Old Eye from End Remastered. Hold it to mark this ledger entry. The first ember, sand-worn and patient. It rests in desert pyramid chests.
- **Rogue Eye** (`eye_rogue_eye`) - Rogue Eye from End Remastered. Hold it to mark this ledger entry. It taught the first engineers redstone. It waits in jungle temple chests.
- **Nether Eye** (`eye_nether_eye`) - Nether Eye from End Remastered. Hold it to mark this ledger entry. A demon lost it when the Nether opened. It lies in Nether fortress chests.
- **Cold Eye** (`eye_cold_eye`) - Cold Eye from End Remastered. Hold it to mark this ledger entry. The Iceologers left it behind when they vanished. Look in igloo basements.
- **Corrupted Eye** (`eye_corrupted_eye`) - Corrupted Eye from End Remastered. Hold it to mark this ledger entry. The eye of a greedy king. Pillager outposts keep it.
- **Magical Eye** (`eye_magical_eye`) - Magical Eye from End Remastered. Hold it to mark this ledger entry. Without it the Evoker is blind. Find it in woodland mansions or take it from an Evoker.
- **Black Eye** (`eye_black_eye`) - Black Eye from End Remastered. Hold it to mark this ledger entry. Pirates say it once watched the black fleet. Buried treasure holds it.
- **Lost Eye** (`eye_lost_eye`) - Lost Eye from End Remastered. Hold it to mark this ledger entry. The first smiths forged it. The Illusioner keeps it in the mansion basement.
- **Cursed Eye** (`eye_cursed_eye`) - Cursed Eye from End Remastered. Hold it to mark this ledger entry. Piglins guard it with their lives. It sits in bastion treasure rooms.
- **Guardian Eye** (`eye_guardian_eye`) - Guardian Eye from End Remastered. Hold it to mark this ledger entry. It has watched a thousand ships sink. An Elder Guardian drops it.
- **Wither Eye** (`eye_wither_eye`) - Wither Eye from End Remastered. Hold it to mark this ledger entry. It has seen the world break. The Wither drops it.
- **Exotic Eye** (`eye_exotic_eye`) - Exotic Eye from End Remastered. Hold it to mark this ledger entry. Rumors call it the key to a drowned city. Craft it from a conduit, four corals, two glow ink sacs, and an Eye of Ender.
- **Undead Eye** (`eye_undead_eye`) - Undead Eye from End Remastered. Hold it to mark this ledger entry. A memory of old lives. Craft it from an Undead Soul, a bone, rotten flesh, a ghast tear, and a phantom membrane.
- **Witch Eye** (`eye_witch_eye`) - Witch Eye from End Remastered. Hold it to mark this ledger entry. It knows old brewing recipes. Craft it from an Eye of Ender and a Witch Pupil from a witch.
- **Evil Eye** (`eye_evil_eye`) - Evil Eye from End Remastered. Hold it to mark this ledger entry. A lucky charm against bad fate. Buy it from a master Cleric villager with a rabbit's foot.
- **Cryptic Eye** (`eye_cryptic_eye`) - Cryptic Eye from End Remastered. Hold it to mark this ledger entry. Patience is wisdom. It can appear when you enchant an item at an enchanting table.

## XII. Beyond the Rift

*Beyond the last gate lie the Void, the End, and the stars of the first flame. Finish what the Order began.*

- **The Void Stone** (`ch12_void_portal`) - VoidZ opens a new dimension. Craft Void Stone and a Void Portal, the gate to the rift.
- **Rift Walker** (`ch12_rift_walker`) - Craft Infested Void Stone and walk the VoidZ dimension.
- **Netherite Forge** (`ch12_netherite`) - Mine ancient debris and forge a Netherite Chestplate.
- **Mythic Ascension** (`ch12_mythic_ascension`) - Mythic Upgrades adds powerful gems and gear. Smelt an Ametrine Ingot and forge an Ametrine Pickaxe.
- **Mythic Master** (`ch12_mythic_master`) - Forge Ruby and Sapphire gear. These sets need level 55.
- **Beyond Netherite** (`ch12_beyond_netherite`) - Advanced Netherite adds four new tiers above netherite. Forge one ingot and a Diamond-tier chestplate.
- **Four Netherite Ingots** (`ch12_netherite_ingots`) - Craft the Gold and Emerald Advanced Netherite ingots too.
- **Eyes for the Search** (`ch12_stronghold`) - Craft twelve Eyes of Ender for the stronghold search.
- **The Stronghold** (`ch12_find_stronghold`) - Throw Eyes of Ender and find the stronghold portal room.
- **Into the End** (`ch12_enter_the_end`) - Fill the portal frames and step through.
- **The Ender Dragon** (`ch12_dragon_slayer`) - Defeat the Ender Dragon.
- **Wings of the End** (`ch12_elytra`) - Find an End City, take an Elytra, and glide.
- **The End City Vault** (`ch12_end_city`) - Loot an End City for Shulker Shells and a Dragon Head.
- **The Deep Dark** (`ch12_deep_dark`) - Slay a Warden under the ancient cities.
- **Conquer the Rift** (`ch12_void_conqueror`) - Defeat three Void Shadows and three Void Shades in the rift.

## XIII. The Covenant Reforged

*Every ember, every oath, every rail. Gather the proof of a life well lived and reforge the Covenant of Axolomeh.*

- **Shards of the Covenant** (`ch13_covenant_shard`) - Gather the three shards: Obsidian Heart, Soul Star, and Ancient Anima.
- **Dragonsteel Oath** (`ch13_dragonsteel_oath`) - Forge all three Dragonsteel Swords: Fire, Ice, and Lightning. Each needs Melee 65.
- **The Complete Wayfarer** (`ch13_all_skills`) - Raise Melee, Defense, Archery, Magic, and Mining to at least level 40.
- **The Open Hearth** (`ch13_guild_hearth`) - Keep four Waystones burning, cook a grand roast, and tend a Stove. The Order's hearth stays open to all.
- **Rails to the Horizon** (`ch13_rail_empire`) - Two stations, a huge diesel engine, and two batteries. Your industry now feeds the realm.
- **Master Builder** (`ch13_master_builder`) - Build with brass casings, copycat blocks, and a Mechanical Crafter. The cities of Axolomeh rise again.
- **The Ember Covenant** (`ch13_legend_of_axolomeh`) - Reforge the Covenant of Axolomeh: the Hollow Kings are broken, the dragons are answered, the skills are mastered, and the hearths burn. You are the legend of Axolomeh.
- **The Open Hearth** (`ch13_open_hearth`) - A new age begins. Keep the fire lit and welcome the next Wayfarer.

