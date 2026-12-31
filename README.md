# axolomeh

Fantasy, medieval, magic, RPG modpack for Minecraft **26.3**, **Fabric Loader 0.20.1**, **Java 25**.
This is a new standalone pack for Axellgamer. It is separate from `axolotl-client` and from the older `axolochismp-pack`.

- **102 mod files**: 98 from Modrinth and 4 from CurseForge. Total download: about **236 MB**.
- **1 data mod** made for this pack: `axolomeh-data-1.0.0.jar` (LevelZ gating, skill cap raised to 100).
- **Configs**: `config/levelz.json5` and `config/waybound/quests/pack.json`.
- **Quest book**: **13 chapters and 197 quests**, lore written for axolomeh.
- **LevelZ gates**: **1,267 items** in 76 groups.

| Item | Value |
| --- | --- |
| Minecraft | 26.3 |
| Fabric Loader | 0.20.1 |
| Java | 25 |
| Pack version | 1.0.0 |
| Pack format | packwiz (`pack.toml`) and Modrinth `.mrpack` |
| Release file | `axolomeh-1.0.0.mrpack` |

## The story

Axolomeh was once held together by the **Ember Covenant**: a pact between the mortal kingdoms and the First Flame.
The **Order of the Open Hearth** kept that pact. When the Hearthwardens broke it, the seasons turned wild,
the weather turned harsh, the old dragons woke, and the **Hollow Kings** rose from the wound.
You are a **Wayfarer** who rebuilds the Order: relight the hearthstones, reopen the Great Forge, learn the
schools of magic, and break the Hollow Kings so the Covenant can be reforged.

## Base mods from the screenshots (all included)

| Mod | File | Source |
| --- | --- | --- |
| Create Fly | `create-fly-26.3-6.0.9-3.jar` | Modrinth |
| Create Fly: Steam 'n' Rails Continued | `SNR.FLY-STABLE-1.5.1.jar` | Modrinth |
| Create Fly: Power Grid (Unofficial Port) | `PowerGrid-0.6.2.9+fly-mc26.3.jar` | Modrinth |
| Create Fly: Diesel Generators (Unofficial Port) | `CreateDieselGenerators-1.3.16.1+fly-mc26.3.jar` | Modrinth |
| Create Fly: Bells & Whistles (Unofficial Port) | `BellsAndWhistles-0.4.7.2+fly-mc26.3.jar` | Modrinth |
| Create Fly: Blocks & Bogies (Unofficial Port) | `BlocksAndBogies-1.0.8.6+fly-mc26.3.jar` | Modrinth |
| Copycats+ CreateFly Port | `Copycats-CreateFly-26.3-v1.25.jar` | Modrinth |
| Serene Seasons | `SereneSeasons-fabric-26.3-26.1.2.0.12.jar` | Modrinth |
| GlitchCore (Serene Seasons library) | `GlitchCore-fabric-26.3-26.3.0.0.5.jar` | Modrinth |
| Tough As Nails | `ToughAsNails-fabric-26.3-21.11.0.17.jar` | Modrinth |
| Ice and Fire Fabric | `IceAndFire-Fabric-26.3-1.0.13-beta.jar` | CurseForge project 1757205, file 10324557 |
| Fabric API | `fabric-api-0.170.0+26.3.jar` | Modrinth |

Note on filenames: the Create Fly ports are on Modrinth with the same versions as the screenshot files.
Their filenames use `+fly-mc26.3` instead of `-fly-mc26.3`. The mods and versions are the same.

## Added beyond the base list

**Leveling and quests**
- LevelZ `levelz-fabric-2.1.0+26.3.jar` (plus LibZ, Cloth Config)
- Waybound [Quests & Story] 3.3 `waybound-3.3-mc26.3-neoforge-fabric.jar` (CurseForge project 1844249, file 10647603)
- Boss Checklist `boss_checklist-fabric-5.5.0+26.3.jar`

**Bosses (beyond Bosses of Mass Destruction)**
- Bosses of Mass Destruction Reforged 1.3.0 `bosses_of_mass_destruction-26.3-fabric-1.3.0.jar` (CurseForge 1809432, file 10266931)
- AdventureZ `adventurez-fabric-1.6.3+26.3.jar` (Blackstone Golem, Blaze Guardian, Soul Reaper, Necromancer, The Eye, Void Shadow, Void Shade)
- The Illusioner `the-illusioner-1.6.1-26.3.jar` (CurseForge 1805888, file 10602238)
- VoidZ `voidz-fabric-1.1.0+26.3.jar` (Void dimension)
- Ice and Fire dragons, hydra, sea serpent, dread lich (in the base mod)

**Combat and RPG**
- Better Combat, MedievalWeapons, Epic Knights, Axes Are Weapons
- Wizards, Paladins & Priests, Archers, Rogues & Warriors, Jewelry (RPG series, with Spell Engine, Spell Power, Armor Model API, Ranged Weapon API, Bundle API, Trinkets Updated, Player Animation Library)
- Runes, End Remastered, The Graveyard, Friends&Foes, Naturalist
- Mythic Upgrades, Advanced Netherite
- Traveler's Backpack, Waystones, Explorer's Compass, Nature's Compass, ATi Structures, MVS - Moog's Voyager Structures
- JEI, AppleSkin, Mouse Tweaks, Zoomify, Sound Physics Remastered, LambDynamicLights, Falling Leaves

**Realism (light)**
- Serene Seasons and Tough As Nails are the core (in the base list).
- Farmer's Delight Refabricated (food and farming)
- Snow! Real Magic! (snow sits on blocks and leaves)
- Realistic Bees (livelier bees)
- Thirst Was Taken 2 was checked and skipped: Tough As Nails already adds thirst, so two thirst systems would be grindy.

**Performance (you asked for these here)**
- Sodium, Sodium Extra, Reese's Sodium Options, Lithium, FerriteCore, ImmediatelyFast, Krypton, Entity Culling, Dynamic FPS, C2ME, More Culling, ModernFix-mVUS, BadOptimizations, Clumps, Enhanced Block Entities Reloaded, ScalableLux, Ksyxis, Debugify

**Accessibility and usability**
- Mod Menu, Controlling (searchable key binds), Searchables, Crafting Tweaks, Inventory Sorting, Chat Heads, BetterF3, Language Reload, ColorBlindness Client

## Waybound quest book

`config/waybound/quests/pack.json` is "The Hearth Chronicles of Axolomeh".
**13 chapters, 197 quests, 381 objectives, revision 1.**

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

Rules followed in the book:
- Every objective has an integer `data.count` from 1 to 2147483647. Checkmark objectives use `{"count": 1}`.
- Icons are in `appearance.icon` on chapters and quests.
- Every quest has a `position`.
- Chapters have no `icon` or `position` field.
- The field lists come from the Waybound 3.3 Fabric jar (`PackValidator$Check`, `ObjectiveTypes`). Copies are in `tools/state/`.
- Every item and entity id was checked against the downloaded jars.
- Full quest list: [docs/WAYBOUND_BOOK.md](docs/WAYBOUND_BOOK.md).

New worlds load this book automatically. For an existing world, import `config/waybound/quests/pack.json` in **Pack Creator > Import**.

## LevelZ gating

LevelZ 26.3 uses **skill levels**, not one overall level. The data mod raises all 12 skills to a cap of **100**
(the default cap is 20). The built-in vanilla restrictions stay on.

| Band | Skill level | Gear |
| --- | --- | --- |
| Early | 1 to 20 | Compasses (Constitution 5), Standard Traveler's Backpack (Agility 5), Warp Stone (Constitution 5), Rune Crafting Altar and Arcane Stone (Magic 10), 15 End Remastered eyes (Magic 10), Lost Eye (Magic 20), Ice and Fire silver gear (Melee/Mining 20) |
| Mid | 20 to 40 | MedievalWeapons (20 iron/gold/copper, 30 diamond, 40 netherite and the three legend weapons), Epic Knights (20 to 40), Wizards, Paladins & Priests, Archers, Rogues & Warriors, spell books, Jewelry, Rune stones, AdventureZ gilded netherite (35), Ice and Fire myrmex (30), amphithere (30), deathworm/troll/tide (35), dread (40) |
| High | 40 to 60 | Advanced Netherite (40, 45, 50, 55), Mythic Upgrades (45, 45, 45, 50, 50, 55, 55, 55) |
| Endgame | 60+ | Ice and Fire dragonbone (Melee/Archery/Mining 60), dragonscale armor (Defense 60), dragonsteel (Melee/Defense/Mining 65) |

- 1,267 items in 76 groups. Full table: [docs/LEVELZ_GATING.md](docs/LEVELZ_GATING.md).
- Skills: `melee`, `archery`, `defense`, `mining`, `magic`, `constitution`, `agility`.
- Item ids come from the downloaded jars, not from memory.

## RAM and phone notes

This pack has performance mods, but Create Fly, Ice and Fire, Naturalist, and the boss mods still need memory.

- **Phone (Axolotl Client): 3 GB minimum, 4 GB is the safe choice.**
- **PC: 4 GB minimum, 6 GB if you keep the default view distance.**
- On a phone, set render distance to 6 to 8 chunks and simulation distance to 4 to 6 chunks.
- The download is about 236 MB. Dungeons and Taverns (41.6 MB) was left out to keep the phone download small.
- The two heaviest mods are Ice and Fire (28 MB) and Create Fly with Steam 'n' Rails (46 MB together).

## Install

### Option A: Modrinth App or Prism (`.mrpack`)

1. Download `axolomeh-1.0.0.mrpack` from the [Releases page](../../releases).
2. In the Modrinth App: **Create profile > Import from file**. In Prism Launcher: **Add Instance > Import**.
3. Set Java to **25** and give the instance 4 GB of RAM (3 GB on a low-memory phone).
4. Start the game.

Four mods download from the CurseForge CDN (`edge.forgecdn.net`): Waybound, Bosses of Mass Destruction Reforged, Ice and Fire Fabric, and The Illusioner.
Modrinth's `.mrpack` rule only lists Modrinth, GitHub, and GitLab as download hosts, so this file cannot be uploaded to Modrinth.
If your launcher refuses CurseForge links, use Option B.

### Option B: packwiz installer (all launchers, also for the server)

```
java -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Axellgamer/axolomeh-pack/main/pack.toml
```

Get the installer from [packwiz-installer-bootstrap releases](https://github.com/packwiz/packwiz-installer-bootstrap/releases).
Put it in an empty 26.3 Fabric instance folder and run it with Java 25.

### Manual install

Copy everything the pack lists into a **Fabric 26.3** instance with **Loader 0.20.1** and **Java 25**:

- every jar from `mods/*.pw.toml` (URL and hash in each file),
- `data-mod/axolomeh-data-1.0.0.jar` into `mods/`,
- `config/` into the instance folder (client and server).

## Default keys to check

| Mod | Default key | Notes |
| --- | --- | --- |
| Waybound Quests | `J` | Journal. Keep this. |
| LevelZ | `K` | Skill screen. Keep this. |
| Zoomify | `C` | Zoom. Move it if another mod uses `C`. |
| Better Combat | attack | Hold attack for the combo. |
| Runes / Wizards | spell keys | Check them in Controls. |
| Controlling / Searchables | key bind search | Open Controls and search for a key. |

## CurseForge picks (exact files)

| Mod | File | File ID | Project ID |
| --- | --- | --- | --- |
| Waybound [Quests & Story] | `waybound-3.3-mc26.3-neoforge-fabric.jar` | 10647603 | 1844249 |
| Bosses of Mass Destruction Reforged | `bosses_of_mass_destruction-26.3-fabric-1.3.0.jar` | 10266931 | 1809432 |
| Ice and Fire Fabric | `IceAndFire-Fabric-26.3-1.0.13-beta.jar` | 10324557 | 1757205 |
| The Illusioner | `the-illusioner-1.6.1-26.3.jar` | 10602238 | 1805888 |

## What is missing or skipped

| Mod | Why |
| --- | --- |
| Silent Gear | No 26.3 Fabric build on Modrinth. Left out as you asked. |
| Dungeons and Taverns | Real 26.3 Fabric build exists (41.6 MB). Skipped to keep the phone download small. ATi Structures and MVS are in. |
| Thirst Was Taken 2 | Real 26.3 Fabric build exists. Skipped because Tough As Nails already adds thirst. |
| Every base mod from your screenshots | None dropped. All 12 are in the pack. |

Some Modrinth filenames do not contain "26.3" (for example `BadOptimizations-3.0.3-26.1-4.jar`, `ferritecore-9.0.0-fabric.jar`, `krypton-0.3.2.jar`, `Ksyxis-1.4.6.jar`, `MoogsVoyagerStructures-universal-1.21-5.2.1.jar`, `fabric-language-kotlin-1.14.4+kotlin.2.5.0.jar`, `PlayerAnimationLibMerged-1.3.1+mc.26.x.jar`).
The Modrinth API lists each of these as a **26.3 Fabric** file. The version number is just missing from the filename.

## What needs testing in game

I cannot run Minecraft here. Nothing in the pack has been launched. Please test these first:

1. **First boot**: check `logs/latest.log` for missing dependencies, mixin errors, and mixin conflicts between performance mods (Sodium, Lithium, C2ME, ModernFix, Enhanced Block Entities).
2. **Waybound book**: open the journal (`J`). Check that the book "The Hearth Chronicles of Axolomeh" shows all 13 chapters and 197 quests. Claim one quest. Confirm the icons show.
3. **LevelZ**: open the skill screen (`K`). Confirm the skills start at 5 points and the cap is 100. Try to use a gated item early (for example `medievalweapons:iron_long_sword`) and confirm it is blocked. Raise a skill with a command (for example `/levelz set melee 20` or the mod's own command) and confirm the gate opens.
4. **Create Fly**: place a water wheel, belts, a train station, a wire connector, and a diesel engine. Confirm the six Create Fly addons load together.
5. **Serene Seasons + Tough As Nails**: check the calendar, thermometer, canteen, and wool/leaf armor.
6. **Bosses**: spawn one BoMD boss (`/summon bosses_of_mass_destruction:lich`), one Illusioner, and one AdventureZ boss. Confirm Boss Checklist lists them.
7. **Ice and Fire**: spawn one dragon and check `dragonbone` gear is locked until Melee/Mining 60.
8. **Phone**: check FPS, RAM use, and chunk load time in a world with structures nearby. Lower render and simulation distance if it stutters.

## Pack check

```
python3 tools/pack_check.py --cache /tmp/mods
```

Last run on 2026-12-30: **0 failures, 0 warnings**.

- 102/102 mod files present. SHA-1, SHA-512, and size match. Every jar is a Fabric mod.
- No missing required dependency. No duplicate top-level mod id.
- Every Modrinth file is tagged 26.3 and fabric in the Modrinth API. All four CurseForge files are tagged 26.3 and Fabric.
- `pack.toml`, `index.toml`, and the `.mrpack` hashes match.
- `.mrpack`: formatVersion 1, game minecraft, dependencies 26.3 + fabric-loader 0.20.1, 102 remote files, overrides for `config/levelz.json5`, `config/waybound/quests/pack.json`, and `mods/axolomeh-data-1.0.0.jar`.
- Waybound book: 13 chapters, 197 quests, 381 objectives. Icons in `appearance.icon`, positions on all quests, zero unknown fields per the Waybound 3.3 validator, objective `data.count` present and valid, checkmark count 1.
- LevelZ: 1,267 items, 76 groups, known skills only, real item ids, no item in two groups, skill cap 100 in all 12 skills.

## Rebuild

```
python3 tools/modrinth_resolve.py /tmp/mr_resolved.json   # resolve Modrinth files + deps
python3 tools/cf_resolve.py /tmp/cf_resolved.json         # resolve the 4 CurseForge files
python3 tools/fetch_mods.py                               # download + hash check into /tmp/mods
python3 tools/analyze_mods.py                             # mod metadata + dependency closure
python3 tools/build_index.py                              # tools/item_index.json
python3 tools/build_data.py                               # LevelZ data + data-mod/axolomeh-data-1.0.0.jar
python3 tools/build_book.py                               # config/waybound/quests/pack.json
python3 tools/build_pack.py                               # pack.toml, mods/*.pw.toml, index.toml, dist/*.mrpack
python3 tools/build_docs.py                               # docs/LEVELZ_GATING.md, docs/WAYBOUND_BOOK.md
python3 tools/pack_check.py --cache /tmp/mods
```

`tools/build_data.py` needs `/tmp/levelz-default-skill.json` (extracted from the LevelZ jar).

## Files

```
pack.toml                          packwiz pack (MC 26.3, Fabric 0.20.1, Java 25)
index.toml                         packwiz file index
mods/*.pw.toml                     102 mod files + the data mod
config/levelz.json5                LevelZ config
config/waybound/quests/pack.json   The Hearth Chronicles of Axolomeh (13 chapters, 197 quests)
data-mod/                          source and jar of axolomeh-data 1.0.0
dist/axolomeh-1.0.0.mrpack         Modrinth pack file (release asset)
docs/                              LevelZ gating table and full quest list
tools/                             build scripts, mod lock, item index, Waybound validator notes
```
