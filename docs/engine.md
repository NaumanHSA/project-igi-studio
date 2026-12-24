# What the engine demands

The rules the mission builder enforces, and the one binary format decoded here
rather than in a plan. None of this is documented publicly; each rule was found
by debugging a crash or a broken mission.

## Engine rules the generator enforces

| Rule | What happens if it's broken |
|---|---|
| Task ids must be **≤ 4095** | The engine stores `-1`, and the ids collide: `Symbol "HumanSoldier_-1.isDead" already registered` |
| Coordinates are **game units × 4096** | Objects appear far from where you placed them |
| Every `HumanAI` needs `ai/<id>.qvm` | `No AI script in HumanAI #…`. This includes shipped ids 3001–3333, so they are never deleted by id range |
| Patrol stops must be **routable** in the graph's routing table | `Error in graph 4019 routenet, Node #9 to #34` |
| A mission's own tasks go in a container that is **there for the whole of play**: a plain one, one that holds the player, or one that only waits for the cutscenes to end (`studio/build/splice.py`) | In the intro's they never appear. In a `ConditionalContainer` that waits for something (level 8's `SAM guard 442` waits for the player at the SAM site with the beacon) they appear only then, and in a `GuardGenerator` they are spawned with its soldier |
| Text a script shows is a **resource key** (language/*/objectives.res, messages.res) | The objective or label shows nothing |
| The soldier's model must be **packed in the level's `models/levelN.res`** | Invisible guard with a floating rifle |
| Win conditions go **object → StatusMessage → LevelFlow** | Untested path; no shipped level does it differently |
| A static object's yaw is the **last number before the model id** | Buildings face the wrong way |
| The mission list **follows each `DefineMission`'s next mission from mission 1**, up to `GOActiveMission` | A mission the chain does not reach never appears; a link to a mission that is not there crashes the main menu (`Config_FillMissionPictureBox` walks the whole chain unchecked). The game ships level 14 leading to none |
| A mission's name and description in `DefineMission` are **keys into `language/<lang>/missions.res`** (`LOCAL:<lang>/Mission 1 Name`), not words | Words are looked up as a key and shown as `RM: <words>`; 80 characters or more overrun the lookup's buffer, and the game crashes on opening the mission list, on any level, before any mission loads. The keys must be in `missions.res`: `messages.res` is not searched |
| The mission list's description box holds **5 lines, about 120 characters**, and its list about 30 | Nothing breaks: a longer description spills out of the box and a longer name past the list's edge |
| An `AreaActivate`'s **dimensions are whole widths** about its position | Written as a radius, an area is half as wide as meant: a box 1 m wide holds the player 0.3 m off its middle, one 1.5 m wide not 1 m off. The build writes twice the radius (`AREA_WIDE`), and the map draws the square |
| `CRITERIA_HUMAN0` is the **player and the soldiers on his side**; `CRITERIA_HUMAN1` the enemy | An ally walking into one of the player's areas sets it off too. There is no criterion for the player alone |
| A **StatusMessage takes a short condition**: the game's own longest is 199 characters, an EditVariable's 544 | A 600-character condition in an objective's StatusMessage crashed level 8 as it loaded. The build counts a long one in EditVariables of a dozen terms (`_all_of`, `_short`) |
| An **EditVariable's condition stops working past about 1000 characters** | No crash: it is simply never true |
| **Nothing may name a task that is not there yet**: the soldiers in a `GuardGenerator` or a `ConditionalContainer` exist only once it makes them | "Eliminate every guard" naming level 8's reinforcements crashed it as it loaded (0xC0000005). They are left out (`SPAWNED_LATER`), and one of them can't be a target |
| A `GuardGenerator` is **a template the game copies**: the soldier, his gun, his AI, and nothing else | A walk path inside it crashed the game the moment he arrived. His paths go in a container beside it, as level 14's do. Taken out alone, he leaves it empty, which crashes as the level loads: the generator goes with him |
| A soldier with the **RPG-18 is a `HumanSoldierRPG`**: bone set 2, stand animation 2, declared like a `HumanSoldier` | Level 10's "RPG Guard" (431) is the game's only one, and only level 10 declares the kind. An RPG trooper written as a `HumanSoldier` stopped the game with "Warning: Animation #1 not found" the moment he saw the player (level 13, 2026-11-10). As a `HumanSoldierRPG` he fires; so does a rifle guard handed the RPG, an RPG trooper given an AK shoots it, and one in a `GuardGenerator` arrives and fires. What names him says `HumanSoldierRPG_<id>` |
| A **Switch** is pressed with one press of the use key; a **Terminal** is hacked by holding it, close to it, for its hacking time | Seen with level 8's gate switch (252) and camera terminal (53): the terminal's task ends in 4.0, and it was hacked 4.2 s into the hold. Standing 1 m from its desk was not close enough; crouched there, it was |
| A **sentry gun** (`AIStationaryGunHolder`, model 456_11_1 with its gun 456_12_1 hanging 1.3 m under it) **hangs**: level 14 hangs its five from ceilings 4 to 5 m up | Turned over to stand on the ground (alpha half a turn) it fired at nothing (level 2's empty map, 2026-12-07). Hung in the open on level 2 it fired at the player and hit him, with its family brought in from level 14 |
| A sentry gun's **Team expression is the side it fires for**: 1 the enemy's (at the player), 0 the player's (at the enemy), and the game reads it as it changes | Level 14 turns its guns with `!Terminal_301.isHacked` ("Sentry guns retargetting"). One turned by an event killed an enemy guard 6 s after the event, and not before it; one on the player's side from the start killed him in 10 s |
| A level must keep its **HumanPlayer** | With none the game crashes as the mission loads (0xC0000005) |
| A level's **object lightmaps are named by its own path**, `LOCAL:missions/location0/levelN/lightmaps/*.olm`, in `lightmaps/lightmaps.res` | A slot copied from level 1 kept `level1` in every name, and its buildings and props were drawn flat, with no baked light (issue #20, seen in the game 2026-12-24). Each name is put under the slot's number on every Apply (`studio/build/object_lightmaps.py`) |
| A **Car** needs its model, and every model its physics names (`physicsobj/cars/<name>/car.qvm`), in the level | A driving APC on level 1, which has none, crashed the game the moment play began. A truck's and the limousine's wheels are another family's (600_02_1) |
| A level **declares every kind of task it uses** (`Task_DeclareParameters`), but the three containers the game knows itself (Container, Dynamic, Static) | Each level declares only what it has: ten have no CarAI. The build adds the declaration of any kind the mission brings from a level that has it |
| Every **graph a HumanAI names needs a node**, the soldiers of the level's own cutscenes included | `HumanAI #n couldn't find closest node in graph #m`, and the mission stops loading |
| Soldiers stand on **navmesh nodes**, not on collision meshes | A guard in a building with no nodes stands in its foundation |
| Guards walk graph links **straight, through anything** | A building or fence placed across links is walked through |
| Which patrol path a guard walks is set by **his AI script** | Alarm paths shown as his patrol |
| A guard indoors needs an **ALARMON path out** | He reacts to gunfire by walking through the wall |
| Pickups lie with **beta 1.57**, heading in alpha | A rifle stands on end, half through the desk |
| A height map moves the ground **(value − 64)/16 m, 0..127**: about ±4 m, and only on cubes of level 14 and finer | A bigger change needs the terrain mesh itself (below) |
| The terrain holds **at most 32,767 nodes** (its child indices are i16); the levels use 11,000–15,000 | New unique ground has a budget: a 150 m mountain 800 m across is about what a level has room for |
| A terrain grid point **sits on the height step of the coarsest level it appears on** | Levels of detail stop meeting: cracks at a distance |
| A terrain grid point is **never exactly on a cube's floor, ceiling or middle height** (inside its cube only 4, 8, 10, 14, 16, 20, 28, 32, 34, 38, 40 or 44 of 48 steps up) | It is in two stacked cubes at once, and the cubes beside disagree on their shared side |
| A cube's mesh stays small: **at most 35 vertices** in the game's own, nearly all within a 1600-byte render buffer | The renderer keeps drawn cubes in fixed pools (700 × 1600 B, 50 × 3200 B, 16 × 8000 B); past them a cube is drawn as a hole or a spike |
| Where the ground **hangs over itself**, a grid point has two or three heights in cubes above each other | A cube built again from one height loses the overhang; the unchanged cube beside keeps its half, a side ending in the air |

## Fixed-size task lists ("QTaskList is full")

The game keeps tasks of some kinds in lists it makes once, each at a size of
its own: `QTaskList_New` (0x4c1800) allocates a count, a capacity and that many
slots, and `QTaskList_Add` (0x4c1790) stops the game with the fatal
**"QTaskList is full"** when one more is added. Which kinds take a place in
which list was read from the game's own type table: every task type is
registered by name, with its parent type (0x401900), and a list takes the type
whose handler adds to it and every type made from it. The list sizes, what
fills them, and the most any of the fourteen levels uses:

| List | Size | What takes a place | Levels at most |
|---|---|---|---|
| Map computer | **32** | ComputerHilight (objective markers and location labels) | 32 (level 8) |
| People | **128** | Human: every HumanSoldier kind and HumanPlayer | 100 (level 14) |
| Moving, exploding, watching | **256** | AlarmLight, Car, Heli, Human, ExplodeObject and its kinds (Terminal, Siren, Radio, Generator, GenericTBA, AlarmControl, Mine), SCamera, Glass | 160 (level 14) |
| Interactive objects | **512** | Door, Switch, Terminal, Ladder, Cabinet, Fence, Wire, StationaryGun, GenericTBA | 101 (level 6) |
| Pickups | **256** | GunPickup, AmmoPickup, GenericPickup | 47 (level 14) |
| Fences and mines | **64** | Fence, Mine, MineField | 41 (level 6) |
| Blasts | **128** | Mine, MineField, and Grenade and M203 as they fly | |
| Helicopters | **16** | Heli | 4 (level 7) |
| Security cameras | **64** | SCamera (its lens) | 9 (level 8) |

A respawning guard (GuardGenerator) is the same soldier again, not a new one:
level 14 would need 292 places otherwise, and it runs. The studio holds a
mission to all of them before it builds (`studio/build/limits.py`), keeping 16
places of the 256 and 32 of the 128 free for what the game adds as it plays.

## Terrain mesh (terrain.ctr, terrain.cmd)

Decoded here (`studio/build/terrain_mesh.py`). Both files round-trip
byte-for-byte on levels 1–13; level 14's terrain is not a terrain (two nodes).

- `terrain.ctr`: 32-byte nodes: 8 × i16 child index, 8 × i8 child transform
  (−1 where there is no child), u8 child mask, 3 pad bytes (the same in every
  node of a level), u32 offset of the node's mesh in `.cmd`. Node 0 is unused,
  node 1 the root (±2^30 raw). Leaves are at level 16: 8 m cubes. Nodes and
  meshes are shared, turned or mirrored by the transform (0–7), so the tree is
  a graph - which is why the same pyramid repeats across a level.
- `terrain.cmd`: meshes back to back: u16 triangles, u16 4 × triangles, u16
  fixed vertices, u16 sliding vertices, then u32 per triangle (indices at bits
  16, 0 and 8 in drawing order, counter-clockwise from above; top byte `0xF0`
  where a strip ends, `0xE0` where it goes on) and u32 per vertex (x, y, z in
  6 bits at bits 26, 20, 14, 0..48 across the cube; texture projection for
  steep faces at bits 8–9 and 6–7; bits 0–5 the fixed vertex a sliding one
  merges into as the cube is seen from further away).
- **Every cube is the same shape:** a 3 × 3 grid over its square, corners
  fixed, edge middles and centre sliding onto a corner, 8 triangles on the
  anti-diagonal; cut where the ground crosses the cube's floor, middle or
  ceiling (floor and ceiling cuts fixed, middle cuts sliding - that is where
  its children meet). Merged, a cube is its parent's two triangles.
- **The terrain is one height grid, a sample every 4 m**: a grid point has the
  same height at every level of detail it appears on. A point first seen at
  level L sits on that level's step, 2^(27−L)/3 raw: 0.17 m at the leaves,
  2.7 m for a point every 64 m, 21 m for one every 512 m.
- The game's own cut points are not always on the straight line between grid
  points (they come from finer source data), so a rebuilt cube takes the
  level's own cut points on every piece of its edge whose ends did not change:
  the cube beside it has them too. A level's mesh lists a point once for each
  texture projection its faces use; taken over, each is used once.
- **Not a height field everywhere.** Here and there the ground hangs over
  itself (a cliff edge; about 11 grid points in a square kilometre of level
  7, 20–30 m between the surfaces). Rebuilt cubes that reach such a point take
  every cube round it with them, at the upper height (the one the game's
  height query and everything standing there use), so no cube is left with
  half an overhang; the height maps there are left as they were.
- **Rebuilt heights stay off the floors**: a new grid height that would land
  on a multiple of 8 m (a leaf's floor; every level's floors and middles are
  among them) goes one step up or down. The game's full rule is not followed,
  as it would move a point every 256 m by up to 40 m.
- The build's own check, `terrain_mesh.seams()`: every pair of cubes side by
  side and stacked meet, and a side with ground on it has a cube beside it.
  The levels' own terrain passes it everywhere; so must a rebuilt one.
- `terrain.lmp`: light maps back to back (u32 size, size × size grey bytes,
  bottom row first, 0 = none), each laid over a cube by a `TerrainLightMap`
  task (Level, Size, TextureIndex); 8 to 256 m a pixel.

## Graph file format (graph*.dat)

Decoded here. Every parseable graph in all 14 levels (293 files) round-trips
byte-for-byte.

- Header: 30 bytes. Magic `0xFFEEDDCC`; `MaxNodes` is the int32 at offset 12.
- Routing table: `MaxNodes²` entries of `{int32 pred, float32 cost}`.
  `pred[a][b]` is the node before `b` on the path from `a` to `b`. `-1` means no
  route. Cost is distance × 4096.
- Nodes: chunks for id, position (3×f64, relative to the `AIGraph` task position),
  gamma, radius, material, and criteria (`STAIR`, `DOOR`, …).
- Edges: 36 bytes each (node, node, type).

Level 8's graphs use a different magic number. The tools won't edit them.
