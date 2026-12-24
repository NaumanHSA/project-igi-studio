# Changelog

What changed in each release of Project IGI Studio, newest first. Each
section is also that release's notes on GitHub.

## 2.3.2

Fixes found by [@Zeeshan-Khan17](https://github.com/Zeeshan-Khan17) while making a
Trainyard remake ([#20](https://github.com/NaumanHSA/project-igi-studio/issues/20)),
each confirmed in the game.

### Fixed

- **A copy of a level drew its buildings without their light.** The light baked onto a
  level's buildings and props is stored under the level's own number, and a copy kept
  its base level's: the game found none, and every building was drawn flat, with none
  of its shade. Every mission made as a copy since the first release has looked this
  way; Apply it again and it gets its lighting back.
- **A driving APC, tank or truck crashed the game on a level that has none.** A vehicle
  given a route never brought its models along, unlike one standing still. It does
  now, with what its physics needs: the truck's and the limousine's wheels too.
- **A parked APC could fire before its alarm or event**, and blowing it up while it
  waited did not stop a fresh one driving out when the alarm or event came. A parked
  one holds its fire now, and a wreck stays a wreck.
- Every kind of task a mission uses is declared in its script, as the game's own levels
  do: ten levels never declared a driving vehicle's, for one.

## 2.3.1

### Fixed

- **Only the first mission in the community could be opened.** Every card after the
  first was drawn as a preview: no *Open* on hover, and clicking it did nothing. Since
  2.0.0.

### New

- **Help where you connect AI.** The MCP panel links to the manual's step-by-step guide
  to connecting an agent, and Settings, AI models to how to add a model, with an OpenAI
  key or one running on your own computer
  ([Connecting AI](https://naumanhsa.github.io/project-igi-studio-site/manual/connect-ai)).

## 2.3.0

Sentry guns, and the studio on a Mac.

### New

- **The studio runs on a Mac with Apple Silicon**
  ([#14](https://github.com/NaumanHSA/project-igi-studio/pull/14)). The editor, the
  builder and the server run natively; the game runs through Wine (CrossOver, Wine or
  Whisky), and **Play** starts it in the bottle it is installed in. The studio finds the
  game in `~/Documents`, `~/Games`, CrossOver and Whisky bottles and `~/.wine`, and keeps
  API keys in the Keychain. The Mac build is the `.dmg` (or `.zip`) for `arm64` among
  this release's files; it is not signed yet, so open it the first time with a
  right-click and **Open**. Testing a mission in the game and the live view still need
  Windows. Contributed by @Rohith295.
- **Sentry guns** ([#15](https://github.com/NaumanHSA/project-igi-studio/issues/15)).
  Finding the Bomb's five sentry guns show on the map and in 3D, with what switches them
  on and whose side they are on, and they can be moved or taken out. Place your own from
  the Security panel, on any level: it hangs from the ceiling over where you put it, as
  level 14's do, and turns right round. Set how high it hangs and how far it fires, whether
  it is on from the start, from the alarm or from an event, an event that switches it off
  for good, and whose side it is on, including one that turns to yours when an event
  happens, as level 14's do when their terminal is hacked. The AI designer and agents
  over MCP place them with `place_sentry_gun`.
- The level data is rebuilt once after updating, to read the sentry guns out of level 14.

## 2.2.0

### New

- **Picking on the map shows where things are.** When an event or an objective asks
  for a switch, a guard, a terminal or doors, the map dims and everything that can be
  picked lights up with its name. A list beside it names them, nearest first; click one
  to pick it. With none on the map, it says so and what to place.
- **Send in guards, all in the event.** *Place new guards* puts them where they appear
  when it happens, and each one gets *then walks to* (or runs to) a place you pick: he
  arrives and moves on.
- **An agent's test in the game says what happened.** `test_load` now reads back from
  the game which of the mission's events happened and when, which objectives were done,
  whether guards arrived and whether the player died.

### Fixed

Found by trying every kind of event and objective in the game:

- **A guard sent in on an event and told where to go crashed the game** the moment he
  arrived.
- **Areas were half the size they were drawn.** The game takes an area's size as its
  whole width; the studio gave it the radius. Areas now cover the square the map draws.
- **"Eliminate every guard" crashed some levels as they loaded** (Re-supply, for one):
  it named reinforcements the level only makes later, and its condition was too long
  for the game. Neither happens now; guards who come later can't be the target of an
  event or an objective.
- **Taking out one of a level's reinforcements crashed it as it loaded.**
- **Guards placed by an agent on an empty map** could be put under a walkway left in the
  air where a building used to be, and Apply refused them.
- **Taking every guard out of a copy of a level stopped Apply** on ten of the fourteen
  levels: "compile failed".
- **Keeping only some of a level's own objectives**, and none of your own, meant the
  mission never ended: finishing them, the level still waited for the ones you'd left
  out. It now completes when the ones in the list are done, and the level's outro, if
  kept, plays then.
- **Level 2's "Place one charge on each of the SAM launchers"** could never be ticked
  off in a copy of the level: its condition, written over three lines, came out broken.
- **An agent's test in the game reports the level's own objectives** as well as yours,
  and the mission complete when it ends the way the level does.
- **An RPG trooper stopped the game** with "Animation #1 not found" the moment he saw
  you. The game has its own kind of soldier for the RPG, which only level 10 uses; every
  guard with the RPG-18 is now that kind, the ones that arrive later too, and so is a
  level guard you hand the RPG.

## 2.1.0

### New

- **Work with an AI agent.** Press **MCP** at the top, then **Start**, and an
  agent such as Claude Desktop can make missions in the studio while you watch
  every change happen on the map. It uses your agent's own account, and undo
  works as usual. Connecting Claude Desktop is one button.
- **Agents can see.** Tools now give pictures of the map, with a grid in metres,
  and of the 3D view from any camera. The AI designer gets them too.
- **Testing in the real game.** An agent can try a mission in a test copy of the
  game, made beside yours: whether it loads, the game's exact words if it stops
  with a fatal error, and pictures through the game's own camera. Your own game
  is not touched.
- **Every action has a tool**, for agents and the AI designer alike: selecting
  and acting on groups, taking whole areas out of the game's levels, painting
  the ground, changing doors and cameras, doing what the check list offers to
  fix, and more.
- **How the game's own levels are built**, measured from your game, for agents
  to read: how many guards to a place, how far apart, what each level has.
- **Take a guard off the alarm.** A guard could be put on any alarm, but never on
  none: he always answered the nearest. His panel now has **Take him off the
  alarm** (and *None* in the list). When an alarm rings he carries on as he was.
  It works for the level's own guards too.
- **Whole groups of guards at once.** With several guards selected, **Remove patrols**
  and **Take off the alarm** do them all. Agents and the AI designer can do the same.

### Changed

- **The change log has a panel of its own**, the **Changes** tab on the right
  wall beside Selection and the AI designer, with a count on the tab. A long
  list no longer squeezes a selected guard's settings.
- **The ground tools have sliders.** Height, size, turn, edge and the rest all
  have one, and the map follows as you drag. The number stays beside it for an
  exact value. A wide range gives more of the slider to small values.
- **Remove patrol** says what it does. It was called *Clear*.

### Fixed

- **Things you move stay where you put them in the game.** What came with a
  building (its barrels, crates, furniture, doors) went back to where the building
  first had it, whatever the map and the 3D view showed. Now the game has them where
  you put them, and they still go with the building when it moves. If you moved
  any before this, they show in the change log: Apply once.
- **Apply says when it has nothing to do.** A mission with cutscenes never reached
  "up to date": it said "-2 changes to apply", and every Apply asked again. Taking
  out an objective, a cutscene or a walkway didn't count as a change at all. Every
  kind of change now counts, and Apply says when everything is in the game.
- **Selecting a building and its contents together** moved and turned the contents
  twice on the map.
- **Walkways follow a hill raised over them.** On an empty map, where all the walkways
  are the mission's own, raising the ground lifted the guards and left their walkways
  buried, and Apply refused the mission. A walk up a slope no longer counts as another
  floor either.
- **Taking a patrol off one of the level's guards** no longer takes him off his alarm
  as well.
- **A long mission description no longer crashes the game**, and your missions
  no longer show as "RM: Your Mission" in the game's list. The game looks a
  mission's name and description up in its language files, and the studio was
  giving it the words themselves: that showed "RM:" in front of them, garbled
  or blanked the description, and from 80 characters crashed the game when you
  opened the list, whatever the mission held. They now go where the game's own
  missions have theirs, and the whole description shows. Missions already in
  your game are put right when the studio starts.
- **The player start can't be removed by accident.** Selecting an area with the
  player in it and removing it took the player too, and the game crashes loading
  a mission with no player. The player now stays, and missions that lost the
  player have them back.
- **Taking a level's building out no longer stops the mission loading** when the
  soldiers of the level's cutscenes used the walkways inside it.
- **Testing in the game says where it failed:** on the menus, loading or running.
- **Objectives have their numbers on the map computer on an empty map.** They
  had none, because there was nothing of the level's for a number to stand on.
  Now each number stands exactly on its objective, on any map, rather than on the
  nearest building. Map labels on your own buildings were tied to something the
  map cannot find, and are now done the same way.
- **Weapons and ammo no longer hang in the air.** They were laid half a metre over
  open ground; they now lie on it, as the game's own do. The check list also offers
  to put a box under pickups left on the bare ground.
- **Everything you place levels the ground under it.** Buildings, fences, walls,
  gates and crates, placed by hand or by a tool: the ground under them is levelled
  and smoothed for 5 m round them, and what stands within 5 m of each other shares
  one height, so a fence runs straight and a gate meets level. It is how the game's
  own missions are laid out. A building's Ground section can turn it off for that one.
- **Gates fit the fence they go into.** A gate placed on a fence line takes out the
  panels in its way and fills the fence up to each post. The check list finds a
  panel left across a gateway and takes it out.
- **Reshaped ground no longer shows pale sheets of sky.** Parts of the ground the
  studio rebuilt could be drawn inside out, and looked like glass.
- **The check list offers an intro** to a mission that starts with none.
- The check list could say the dry run of Apply "could not be had" after a big
  change: taking the build's own heights counted as a change to the plan, so its
  answer was thrown away as soon as it came.

## 2.0.1

### New

- **Select with the right button.** Drag a box with the right mouse button to
  select everything in it, yours and the level's, with no menu getting in the
  way. Right-click the selection for what to do with all of it - rotate, drop
  onto the ground, duplicate, copy, add to your items, zoom, deselect, remove
  all; right-click anywhere else for the usual menu. Esc closes a menu without
  losing the selection.

### Changed

- **A start page.** The studio opens on a page of its own, not on the editor:
  New mission, Import a mission file, Browse the community, the mission you
  had open last to continue, and your missions, the game's list and the
  fourteen built-in missions below. New mission is a page of it too, not a
  dialog over the map. Opening a mission shows a loading screen - the
  mission, its level, its ground - until its map is ready. The logo in the
  top bar takes you back to the start page, with the mission still open.

- **One Delete.** Deleting a mission takes it out of your library and out of
  the game, for good: no trash, and no separate *Remove from the game*. A
  mission in the game that is not in your library has **Delete** on its row
  of *In the game* too. The built-in missions can't be deleted.

### Fixed

- **Things you add to a copied level could be missing in the game.** On levels
  4, 6, 7, 8, 9, 10, 13 and 14 they were written into a part of the level that
  comes to life only later (on level 8, once you reach the SAM site with the
  beacon) or into a guard spawner, so a watchtower or a road you placed was
  not there when you played. They now go beside the level's own guards, in the
  part that is there from the start. Apply again to fix a mission.

- **"QTaskList is full" can't happen any more.** A copy of mission 8 that kept
  its objectives stopped the game as it loaded: level 8's map computer is full
  (32 markers, the most it holds) and the mission's five objective markers
  needed two more. The studio counted, but its error came after the build's
  last check and was let through. Now the level's own location labels make room
  for the mission's markers, and every list the game keeps at a fixed size -
  read out of the game itself: people, vehicles and cameras, doors and
  switches, pickups, fences and mines, helicopters - is a budget the mission is
  held to before it is built, with what to take out if it goes over. Nothing
  found wrong at any step of the build is let through.

- A deleted mission could stay in the game: Delete took it out only when the
  box under it was ticked, and only from the slot its own record named, which
  was out of date once the game's missions had been moved. Every slot that
  holds the mission goes now.
- Skipping to another track while one played logged an error: the studio
  tried to answer a page that had stopped listening.

## 2.0.0

The biggest update since the first release: cutscenes of your own, vehicles
that drive, soldiers that move with the story, a 3D view that works like
Unreal Engine's editor, a menu bar, and the community, where players share
their missions with each other.

### New

- **Vehicles that move.** A Cutscenes tab lists the vehicles that drive in a
  level - by the game's AI along a route, on rails, or on a recorded drive -
  and when they are there; their routes and the railway are drawn on the map,
  and a selected vehicle says how it moves. In a copy of a mission, leave one
  out: its recorded drive goes with it, and no cutscene camera is left
  following something that is gone.
- **The level's outro plays** in a copy of a mission once it is won, and the
  mission ends when it does (it used to be cut short, or never to play, when
  the mission had objectives of its own).
- **Vehicles of your own that drive.** Give an APC, a T80 tank, a truck or the
  limousine a route by clicking its stops on the map: the game's AI drives it
  there, round and round or stopping at the last, at the speed you set,
  firing at the player if it is armed. It starts at once, when the alarm goes
  off, or when an event happens, parked until then.
- **Cutscenes of your own, made with you.** *Make an intro* builds one from
  the mission - a fly-over of the area, a shot of each objective with its text
  as the subtitle, the player's view as he takes over - and *Make an outro*
  one for its end. Each shot is a kind (fly-over, orbit, push in, pan, still,
  crane up, follow a vehicle, over the shoulder) and what it shows; the studio
  places the camera clear of the ground and of buildings, from the player's
  side, and you can turn, move, lengthen, reorder and caption every shot and
  play it all in 3D. An intro plays as the mission starts (skippable), an
  outro once it is won - the mission ends when it does - and any cutscene can
  play on an event.
- **A cutscene editor that takes the whole window.** The preview beside the
  shot you are working on and a timeline along the bottom, as in a video
  editor: pick a shot's kind from cards, what it shows from a list or the map,
  its side on a compass dial, its distance and height on sliders; drag clips
  on the timeline to reorder them, drag an edge to lengthen one, drag the
  ruler to scrub. Every change plays again where you are.
- **A livelier preview.** In a cutscene of yours the mission is as it starts:
  guards walk their patrols, your vehicles drive their routes (a Follow shot
  rides along), and a helicopter's rotors turn. The ground beyond the play
  area wears the level's own dirt, grass and rock instead of plain green, and
  there is no fog.
- **The AI designer makes cutscenes and drives vehicles** too: "make an intro
  and an outro", "add a shot of the radar tower", "an APC that comes out on
  the alarm and circles the yard". A level's vehicle that drives, kept in
  Your items, comes along driving its route.
- **One mission into the next.** An intro made for you opens on the
  mission's number and name, an outro ends on the mission the game goes on
  to, and the library shows which of your missions have an intro and an
  outro. Won, a mission plays its outro, and the game goes on to the next one
  in the order the library lists them, which plays its intro.
- **The 3D view works like Unreal Engine's editor.** One mode: the mouse is
  free until you hold a button. Left-drag looks around, right-drag circles the
  selected thing (or the middle of the view), middle-drag pans; holding a
  button, W A S D fly and Q E go down and up; the arrows fly any time; the
  wheel sets the camera's speed. A click selects; the ground or the sky
  selects nothing, on the map too. A selected thing always has its **gizmo**,
  and moves only by it: arrows, right angles for the planes and a ball to move
  (W), half rings to rotate (E) - with snapping to 0.5 m and 15°, End to drop
  onto the floor, and a size that shrinks with a far-off thing. A drag meant
  to look around never moves a building again. Buildings and props now tilt
  on all three axes, and the game gets the same angles. (The game has no scale
  for an object.)
- **The community.** Share missions with other players and play theirs: a
  Community page (the Community key in the top bar, the Share menu, or the
  library) to browse and search them, each with its objectives,
  pictures, author, votes, comments and versions. Look at one's map and 3D
  view without taking it, or pull it into the studio to change it - shared
  again, it is a remix that credits everyone before it. *Share with the
  community* walks through it: the studio checks the mission and fills in
  its name, objectives and facts; you add a summary, a cover from the 3D view
  or the map, screenshots, and credits, and see it as others will before it
  goes. Browsing needs no account; sharing, pulling, voting and commenting
  need one (Google, or email and password). Signed in, the studio stays
  signed in until you sign out, as long as you use it (*Keep me signed in*:
  30 days from your last visit; untick it on a shared computer).
- **A menu bar.** The one long Mission menu is now five beside the studio's
  name: **Mission** (new, the library, save, duplicate, rename, delete),
  **Edit** (undo, redo, tidy up, shortcuts), **Design** (time and weather,
  music and picture, a draft, versions, campaigns), **Game** (check, apply,
  remove from the game, settings) and **Share** (export, import). With one
  open, point at another to open it, or go along with the arrow keys.
- **Tidier corners.** The Community has a key of its own in the top bar,
  beside Apply to game. At the foot of the side panel: your community account
  (your picture and name; a menu with your profile, staying signed in,
  signing out) and the settings' gear. The mission's name shows as it is,
  with a pencil to rename it. Picking something on the map - an objective's
  target, an event's, a place for the AI designer - turns the pointer into a
  reticle. Boxes, lists and sliders look the same everywhere, and none sticks
  out of its panel any more.
- **Soldiers that move with the story.** Every soldier - yours, or the
  level's in a copy - has Orders: from the start his patrol, standing, or
  following you; then steps, each started by an event - he goes to a point
  (walking or running) and waits there, patrols a route, stands, or follows
  you. Priboi can stay put until you reach the gate, then run to the truck.
  The game has no follow of its own: one who follows you keeps up part by part
  along his walkways. An event card lists who moves on when it happens, and
  *A soldier moves on* picks one from there. The AI designer gives orders too.
- **The levels' flights in your missions.** Any of the game's recorded
  flights - a helicopter landing, a plane taking off, an attack helicopter's
  round - placed where you click, turned as you like, starting when you say.

### Fixed

- Vehicles stood facing north on the map and in 3D: their heading was read
  from their speed.
- Guards walked through walls and fences. Three causes, all fixed: a link
  that clipped a fence's end or a building's corner was let through (only one
  that hit along its whole width was cut - now the line alone counts for
  anything big); there were too few walkways round buildings you placed, so the
  walkway point nearest the player was often behind a wall (Apply now lays
  walkways on the open ground round them); and see below.
- Soldiers walked through walls and fences to their walkways when the mission
  started: the game walks a soldier to his walkways in a straight line, and one
  put down away from them (Priboi outside an electric fence, 35 m off) went
  straight through. Apply now lays walkways from where he stands round what is
  in the way.
- A building you placed on the level's walkways kept the links through it
  when the level's points happened to lie in its footprint (a fuel tank on
  level 4's walkways): guards walked through it. Those links are cut now.
- The helicopter had no rotor blades in 3D, and glass (its windscreen, the
  windows of buildings) was missing: see-through textures were cut away
  instead of drawn see-through.

- Saving a mission, or a sign-in, could now and then fail with "Access is
  denied" when something else was reading the file at that moment (Windows).
  The studio waits a moment and tries again.

### Changed

- The built-in missions are named with their number, as the game's list has
  them: *Mission 4 – GOD*, *Empty map of Mission 3 – Military Airbase*.
- **Settings** is the gear at the foot of the side panel (and still in the
  Game menu), beside your community account.

The level data is read again once when this version first starts (version 9).

## 1.1.0

Your items: keep a building, a guard or a whole area - from your missions or
the original fourteen - and place it in any mission, working as it did. Music
and a picture of your own for a mission, fences laid by dragging, doors that
close or stay open, and big buildings standing in the ground as the game has
them. Fixes for missions that stopped the game ("Too few parameters",
"Error in graph routenet") and for missions on level 10.

The level data is read again once when this version first starts (version 8).

### New

- **Music for a mission.** Give a mission the main menu's music, another
  mission's, or the outro's - when you make it, or from *Mission, Music and
  picture*. Listen to each first: its bars fill as it plays, with the music's
  spectrum dancing over them. Apply puts the track into the game with the
  mission.
- **A picture of your own in the game's mission list.** Choose any picture: it
  is cut to the game's 168 x 124 (the middle of it at first), what is left out
  is dimmed, and you drag and size the frame to choose the part. You see it as
  the game will show it, and the library's card shows it too. A custom mission
  had no picture in the game's list.
- **Your items.** Keep what you like in a mission - a building, a guard, a
  whole area, yours or the level's - in the inventory: select it, *Add to your
  items*, give it a name and a category (areas, buildings, characters, objects,
  weapons and items, cameras and alarms). It places in any mission, on any
  level. A building keeps its doors, lift and furniture, and one of the level's
  comes back with what the game gives it. The AI designer's kept designs and
  characters, and saved groups, are there too.
- **The inventory as tabs.** The button beside its search box shows Your
  items, Characters, Weapons and Structures as tabs, one at a time filling the
  panel - or as sections again.
- **Fix with the AI designer** at the foot of the check list: its Edit agent
  gets every problem on the list and fixes them, keeping your guards, cameras
  and buildings.
- **Built-in missions can be taken from.** Select one thing or a whole area of
  an original mission (Shift+drag), look at it in 3D, copy it, and keep it in
  Your items for a mission of yours - a group's panel has *Add to your items*
  first, to keep the whole selection as one item.
- **The level's machine guns are on their stands** on the map and in 3D: the
  gun itself was never read, only its stand (the level data is read again
  once, version 6).
- **Fences by dragging.** With a fence or wall in hand, press and drag: a panel
  is laid each time the pointer gets a panel's length on, end to end, as far as
  the drag goes - one undo step for the whole run. A click still lays one.
- **A gate on its own** in the inventory, beside the gateway: both leaves and
  the switch that opens them, with no fence panels either side.
- **A ⋮ menu on each of Your items:** edit its name and description, or
  delete it from the inventory.
- **Doors and gates: closes by itself, or stays open.** A door or gate of
  yours has a section in its panel saying how it opens, and *Closes by
  itself* (after so many seconds) or not - then once open it stays open. The
  leaves of one gateway change together.
- **An item's preview is all of it:** hovered, a compound shows as the whole
  compound - its fence, gate, towers, buildings and guards, as one model -
  and what it covers. It showed the first thing in it, often a guard.

### Changed

- **Fences, walls, gates and small things are placed on their own.** Only a
  real building brings the doors, lift and furniture the game gives it: a fence
  panel came with an electricity pole and doors, a wall with doors.
- **An area kept from a level keeps its gates and doors working as they did
  there:** each its own lock, what opens it and whether it closes - level 8's
  outer radar gate opens from its keypad once its lock is picked, and stays
  open; its inner gate opens from its switch. A switch a kept door opens on
  works; its cameras and alarm buttons join the nearest alarm system. The
  player start and the machine guns stay behind. (The level data is read
  again once, version 7, for every door's and switch's wiring.)
- **What stood above the ground stays at its height:** a switch on a gate
  post, a keypad on a wall, a camera on a pole, placed from Your items, stand
  where they stood above the ground. They were set down on it.
- **The level's switches are named for what they do:** an alarm button only
  when an alarm system listens to it; a gate's, a lift's or a door's switch by
  its own name, or *Switch*. Every one of them was called an alarm button.
- **The AI designer sees the check list you see:** its check includes the
  server's rows (hovering, placed twice, models no level ships), each with the
  id its tools take and the list's own fix, and so does *Fix with the AI
  designer*.
- **Trying to change a built-in mission says so where it can't be missed:**
  the banner at the top turns amber with a warning and a *New mission from
  this* button, instead of a toast. Looking at one no longer shows the
  message at all - it came up just from selecting something - and its
  panels are no longer greyed out: what only looks stays on.
- **The AI designer repairs instead of deleting.** Its agents are told that a
  fix makes the thing work - walkways laid where a guard has none, a guard
  stood on a building's floor or a tower's platform - and that a guard, camera
  or building is never removed just to make a check pass. It had removed the
  snipers a check complained about.
- **A camera joins the nearest alarm system as it is placed**, by hand, by the
  AI designer or from a draft, as buttons and sirens do. On a level with no
  alarm of its own, a camera or guard with none set raises or answers the
  mission's own nearest system.

### Fixed

- **An area from Your items came with problems.** Its guards had no walkways
  where they were pasted ("stands 4.1 m below or above his walkways"), things
  that stood together in the level were warned about as overlapping (the
  crates in a warehouse), and Apply refused walkway points the editor had
  joined up. An area now brings its walkways and its guards' patrols on them,
  joined to the map's walkways by a way on foot round its walls, through its
  gates, and to every doorway of its buildings; a guard with no walkway on his
  floor is put on the nearest; a building with a cellar lands on the game's
  ground grid; cameras brought where the mission has no alarm system bring
  one, which the guards answer; and what was pasted together is not an
  overlap. Areas round the guards of all fourteen missions were kept and
  pasted to check it.
- **Barracks, power buildings and other big buildings stood metres in the
  air.** Apply set every model down on its lowest point, and these reach far
  below the ground (a barracks' cellar is 11 m deep): it now sets each down as
  the game's levels do, with the level data read again once (version 8). The
  big warehouse stands in the ground as it does in the game, its floor level
  with the yard, and its doorways are no longer 3 m up its walls.
- **A door or gate of yours closed off the walkways through it** when Apply
  laid new ones, where the game's own doors never do.
- **A pickup on a floor rose half a metre every time the mission changed**:
  the build took its own height for the floor under it, and the editor took
  the build's heights over. And a pickup put on a building's floor lies as
  the build lays it, asked of the build's own surfaces.
- **A mission's own picture did not show in the game's mission list**: the
  mission's entry named its base mission's picture, so a mission made from
  level 2 showed mission 2's. It names the mission's own now (apply it again).
- **The music you listened to was not the music you got**: ▶ only played a
  track; now it chooses it too, as a click on the track does.
- **"Error in graph 3 routenet" stopped the game** when a guard went after the
  player: the links Apply cuts where a new building's walls stand across them
  had left the level's own walkways in pieces the game could not route between
  (level 10's graph 3 was in four once a village was pasted onto it). Apply
  now joins every piece that came apart to the rest - by a link, or by a line
  of new points round what is in the way - and takes out a cut-off piece no
  guard uses. A guard whose walkways had to be joined gets a warning in his
  panel and in the check list, and *Lay the joining points* puts Apply's points
  into the mission, to see and move.
- **Your walkway points were always on show**, big and yellow, even once in the
  game. They show with the level's nodes now, green once in the game as they
  are, in your colour until then, and named only while you work on them.
- **A mission on level 10 could take no model from another level**: Apply
  stopped with "cannot take imported models: .dat does not parse" (an area
  from level 4 pasted onto level 10's empty map needed one). Level 10 ships a
  model list that is not the one its compiled palette was made from; the
  palette the game reads is used instead.
- **Rooms under the ground got no walkways**, and their guards were refused:
  level 13's tunnels and rooms, pasted, stood 31-51 m below the walkways on
  the ground. They join the nearest walkways now, as a tower's platform does.
- **A mission with cameras and no alarm stopped the game** ("Too few
  parameters in line 0 of file ...objects.qsc"): the alarm made for its
  cameras was written one parameter short. It is written whole now, and every
  Apply checks each task it writes against the count the game's own levels
  give that kind of task, so a slip like it stops Apply, with the task's name,
  instead of the game.
- **A time limit could not be applied** ("unexpected ','"): its clock went
  beside the level's LevelFlow, where the script allows nothing else.
- **Snipers on a tower of yours** were refused, standing 11 m above their
  walkways: a tower's platform got walkway points only with a graph within 40 m
  of its base. It joins the nearest graph however far now, as the game gives
  its own tower snipers walkways of their own up there, and the check list
  reads a guard in a building on that building's walkways, as Apply does.
- **Buildings beside walkways the mission laid got no floor nodes** ("no
  navmesh within 40 m"): the mission's own new walkway points count now, and
  doorways link to them.
- **Warnings nothing could fix:** things on the floor of a building of yours
  were said to hover as high as the floor (the check measured them against the
  bare level), and a ground area levelling the ground at the height it already
  has was said to keep it from changing under everything on it.
- **"No level ships model 1":** a switch kept from a level took the level's
  switch expression for its model, and Apply refused the mission. The check
  list gives it its look back (*Give it its look*); anything else of a model no
  level ships has a *Remove* button. The dry run and the check no longer list
  the same problem twice.
- **A copied building left its doors behind:** the doors, lift and furniture
  that came with a building follow its copy when it is pasted or placed from
  Your items, and an alarm or event the copy names that the mission lacks falls
  back to the automatic.

## 1.0.5

Soldiers on your side, buildings whose cellars, lifts and doors work the way
the game's own do, and a 3D view that shows the levels as the game draws them.

### New

- **A soldier can fight on your side.** Every soldier - yours or one the level
  ships - has a *Side*: the enemy, fights on your side, or a side of its own,
  the three the game itself uses; *Another side* takes any other team number.
  A friendly is drawn in the player's green on the map and counted on its own
  line in the legend. Contributed by @heaven-hm (#10, closing #8).
- **The 3D view is ready when you open it.** Opening a mission or a built-in
  level fetches every model the 3D view draws and the textures they wear, with
  a bar on the map as it goes (level 9: 82 models and 341 textures in about
  three seconds).
- **Cellars, lift shafts and tunnels are open in 3D** where the game opens
  them. The levels' own `DiscardTerrain` squares are read, so the generator
  room's floor and Eagle's Nest's tunnels are no longer hidden under a sheet of
  ground (#4).
- **The game's own lifts** stand in the 3D view where each level starts them,
  Eagle's Nest's cable car among them.
- **Railways and roads are the game's own models in 3D** - ballast, sleepers
  and rails along the curve, the embankment on its slopes, the track across the
  bridge - and they come along as you move, like everything else (#4).
- **A building's cellar comes with it:** the underground security building
  brings its cell doors, its metal door and its beds with the rest.

### Changed

- **A building with a cellar or a lift shaft stands on the game's ground
  grid.** The game opens the ground only in whole squares, 16 or 32 m, on a
  grid of their own, and its buildings stand where those squares fall under
  their walls; yours now do too - placed there, settling onto it when you let go of
  a drag, kept there as they turn. A mission made before moves such a building
  once as it opens (a banner says which and how far; undo takes it back). No
  building moves more than 8 m each way.
- **A soldier is offered the weapons the game arms its soldiers with**, the
  thirteen of them. The knife, the flashbang, the proximity mine and the dual
  Uzi are gone from that list: a guard given one held it like a rifle and
  never used it. The AI designer is refused them too, and a guard who already
  carries one keeps it, marked as something he can't use.
- **A thing is called by its model when its level's name for it belongs to
  another model:** a water tower swapped for a radar tower in an editor keeps
  the task name "WaterTower", and is now "Radar Tower" (#2). The inventory
  names models by the same rule.
- **Tests run on every push and pull request**, from @heaven-hm's #10.
- The level data is rebuilt once after updating (version 5).

### Fixed

- **A lift's doors open where the cabin is.** They could open onto the empty
  shaft while the cabin stood below, and stay shut when it arrived: a
  building's doors and its lift could come from two copies of it whose lift
  paths run opposite ways. A door now opens at the floor at its own height,
  also for missions made before, on their next Apply.
- **Door leaves slide as their own doorway's do.** The lift doorway never
  shut - its inner leaves slid apart as the outer ones closed - because every
  door a building brought slid as its model most often does; 67 of the 202
  doors buildings bring slide otherwise.
- **No pit round a building of yours that opens the ground.** Its lift shaft
  was opened in 16 m squares laid off the building, up to 32 m across round
  it, where you could fall through beside the wall.
- **An imported model wears its own textures** (#7). In the game, a model
  brought into a level that had a texture of the same name with another
  picture wore the level's - the sniper `001_01_1` in Eagle's Nest wore the
  level's pale camouflage; 86 of the ways a guard can be imported were hit. It
  now gets its own copy, and models imported before are put right on the next
  Apply. In the studio, an imported model's textures were looked up in the
  wrong archive, and a texture's picture was cached by its name alone, so the
  first level to show it showed it in every level after.
- **Parts of the 3D view went missing** as you moved: the railway was gathered
  once and never again, past the edge of a level's ground nothing new came at
  all, and a cut set for one room took every watchtower's head off.
- **Trainyard's track sank into the ground** in 3D before its embankment.
- **The level's guards no longer float in 3D:** they are drawn where the game
  stands them, on their walkway (level 6's buyers and scientist).
- **The map's red names** no longer pile up on an empty map, and go with the
  building they name when a mission takes it out.
- **Opening another mission closes the 3D view** of the last one.
- **Collision boxes** are no longer drawn as brown blocks in 3D.
- **A building's doors are its own:** some were given to a desk or a plank
  standing beside them, and a lift building's lift doors went missing.
- **The Textures section's header** read "undefined".
- **A first data build guessed every guard's patrol** and missed the alarm he
  answers; it reads their AI scripts now (88 guards answer one).

## 1.0.4

A team of agents in the AI designer, buildings that come with everything
inside them, and a mission that can carry its own textures.

### New

- **The AI designer is a team.** *Ideas* suggests missions; the **Mission
  builder** surveys the map, proposes the whole mission as a plan (the areas,
  the objectives, the events) and then builds it one area at a time, each
  undoable on its own; *Edit* changes the mission as it is; the **Workshop**
  designs buildings, characters and objects for your inventory; **Review**
  plays the mission on paper and lists what to fix, each finding with a *Fix*
  button that hands it to Edit. A build left halfway goes on later.
- **Buildings come with their doors, their lift and everything inside.** A
  building placed from the inventory brings what the game gives it, copied
  from a real copy of that building in the levels: 175 doorways over 164
  buildings, 7 lifts, and for 149 of them the things that stand inside -
  desks, filing cabinets, lamps, beds, crates, barrels (the Guard HQ brings 33
  things, a warehouse 26). Each is an ordinary placement: move it, take it
  out, or keep it, and it stays in place when the building moves.
- **Doors that open and lifts that run.** A door of yours is written the way
  the game writes its own, so it opens in the game, and can go on an upper
  floor. A lift runs between its floors with a call button at each and one
  inside the cabin; a lift's own doors belong to the lift, locked to the
  player and opening when the cabin arrives; and a shaft that goes below the
  ground opens the ground over it.
- **A gate is a whole gateway.** Placing one lays both leaves, the switch on
  the post that opens them, and a fence panel in line on each side, so a run
  of fence carries straight on.
- **A mission can carry its own textures.** Anything with a model has a
  *Textures* section: the pictures it is drawn with, as the game has them, and
  *Replace* takes a PNG of yours. It is kept with the mission like any other
  change, and written into the mission's slot on Apply; taking it off again
  gives the level its own picture back, byte for byte.
- **Save as many models as you like** (Settings, *AI models*): each with its
  provider, address, model, thinking, context window and its own encrypted
  key. The designer and the light model each pick one, and the model name at
  the top of the AI panel switches either of them without opening Settings.
- **The map draws the level's roads and railways** - the track on its
  embankment, the train bridge, fence runs and power lines, each as wide as
  the model laid along it - and the 3D close-up lays them on the ground too.
- **In the 3D close-up:** an *Edit* button holds the mouse free instead of
  holding Alt, **Delete** takes the selected thing away, **Ctrl+C** and
  **Ctrl+V** copy it to where the view is aimed, and the view stays open when
  what it was on is taken away.
- **Trash:** take one mission out of it, or empty it.

### Changed

- **The check list says what Apply would refuse.** The server's dry run of the
  build keeps the build's own verdict, and the list shows its errors word for
  word, so a mission the check calls clean is one Apply takes. New walkway
  points are tested against the walls and fences the mission has, as Apply
  tests them.
- **On a narrow window** the map's tools stay on one row and fold into menus.
- **The studio reads your game once more** when it first starts after this
  update: the level data now holds the doors and lifts of the game's own
  buildings, and the roads and railways the map draws.

### Fixed

- **Guards no longer stand in the sky.** The game walks every guard to his
  walkway graph when the mission starts; with no walkway at his own height he
  walked off to the nearest one there was - on an empty map, up to where a
  building's floor used to be. A guard is never given walkways on another
  floor now, and both the check list and Apply refuse one that is.
- **Guards no longer end up in a tunnel.** Walkway points count only near the
  height of the spot, and a walkway that has to climb starts from one on the
  ground.
- **The check list counted no problems at all**, because it looked for them
  under a name its rows never carried.
- **Eight models were invisible in 3D** once their textures arrived, among
  them Eagle's Nest's fortress walls: the textured reader took a 2 in a
  model's header to mean a character and read the rest wrong.
- **A walkway graph may hold 999 points, not 100** - the build makes its file
  bigger as it needs to, and the check list knew nothing of it.
- **A guard moved onto other walkways** (into a building, say) takes that
  graph, and a patrol that can no longer be walked is dropped with a note.

## 1.0.3

Ground of any height, and the game's mission list in your hands.

### New

- **Mountains, hills and valleys of any size.** The game's height maps move
  the ground about 4 m at most. Where you shape it further than that, the
  studio now builds the level's terrain itself again there, so there is no
  height limit. Raise, Lower, Level and Ramp take any height, and a big change
  gets a wider slope of its own.
- **A brush for the ground:** Raise, Lower, Smooth, Flatten, Roughen and
  Erase, up to 600 m wide, with a soft, even or hard edge.
- **Big shapes to stamp:** Mountains (a click places one, a drag places a
  range), Hills, Plateau, Crater and Valley, each with small, mid and high
  presets. No two stamps come out the same.
- **Remove.** Drag round a hill and it is replaced by the ground around it.
- **Light and shade follow the new ground.** The level's baked light is redone
  over what you changed, so a new mountain has a lit side and a shaded side,
  and one you took away leaves no shadow behind.
- **A terrain budget.** The game holds a fixed amount of terrain, and a bar in
  the Ground panel shows how much of it your mission uses. A mission that
  would need more is stopped before Apply, with what to make smaller.
- **The AI designer shapes ground too:** it can stamp mountains, ranges and
  valleys, and remove hills.
- **Copy details.** Apply's log can be selected, and a button under it copies
  the whole log, with the studio's version on top, ready for a bug report.

### Changed

- **The missions in your game, as the game lists them.** The studio shows
  every mission in slot 15 and up, in the game's order. A new mission goes
  after the last one, missions can be reordered, and one can be taken out of
  the game (its folder is kept in `backups/slots/removed`). The game's chain
  from one mission to the next is kept whole through all of it.

### Fixed

- **A mission from a blank map applies.** Its objectives went into the level
  script in the wrong place, and the script failed to compile (*unexpected
  ','*). An objective that belongs to the level's own story, which a blank map
  does not have, is now pointed out with what to do instead of failing.

## 1.0.2

Fixes for 1.0.1's new top bar and 3D view.

### Fixed

- **The mouse looks around in the 3D view.** The desktop app refused the
  browser's request to hold the mouse, so the view only moved while Alt was
  held. It is allowed now: click in the view, then move the mouse.
- **Menus and dialogs are on top.** The Mission and Help menus went under the
  map's toolbar and under the 3D view, and Settings opened behind the 3D view.
  Everything that drops down, pops up or opens over the studio is above the map
  and the 3D view now.

### Changed

- **Settings, About** lists its links one a line, each with what it is,
  instead of a row of buttons.

## 1.0.1

Fixes found by testing on a copy of the game as it shipped, a free camera for
the 3D view, and new Settings.

### Fixed

- **Your missions show in the game's list on a fresh install.** The game only
  offers the missions a player has reached, which on a new install is mission 1
  alone, so a mission in slot 15 was installed and never offered. Apply now
  lets the game's list reach your mission, through the one line of the game's
  settings (`config.qvm`) that says how far it goes, backed up first. Nothing
  you reached playing is taken away.
- **Switching to another copy of the game.** Changing the game folder now
  connects the new copy properly, with a reference copy of its levels and its
  level data, and each mission shows as in the game only in the copy it was
  applied to. Before, a mission kept the slot number it had in the old game:
  Apply failed with *slot belongs to another mission*, and *Remove from the
  game* could have taken out another mission's slot.
- **No jump when Alt is pressed.** The desktop app's hidden menu bar came up
  with every Alt, shifting the whole studio during an Alt+drag. It is gone; what
  it held is in the new **Help** menu.

### New

- **3D from the top bar.** **Map | 3D** in the middle of the top bar; 3D starts
  just behind the player start, looking the way the player faces.
- **A free camera in 3D.** The mouse looks around, W A S D fly, easing in and
  gliding to a stop. Hold **Alt** to edit: click to select, **Alt+drag** moves
  anything, **Shift+Alt+drag** lifts or lowers it. The range is a slider, and
  starts at 60 m.
- **New Settings.** A page each for the game (with **Browse**, and the folder
  checked as you pick it), the AI designer, the light model, updates, and about.
- **Local models.** Each model is **OpenAI** or **OpenAI-compatible** (LM
  Studio, vLLM, Ollama, OpenRouter), with its server's address and **context
  window**: requests are fitted into it, so a long chat no longer overflows a
  local model.
- **A new look** for the top bar, the buttons and the menus, with the logo.
- Text is no longer selected by accident; the AI designer's chat still can be.

## 1.0.0

The first public release: a mission studio for *Project I.G.I.: I'm Going In*,
as one Windows installer. It needs nothing else, no Python and no other tool
for the game, and it ships no game files: everything it shows is read from your
own copy of the game.

### What's in it

- **The map computer.** Design on the green map from the game: contours,
  buildings from above, every guard and pickup as a symbol. Zoom, drag, place.
- **Guards that patrol.** Soldiers, snipers and officers, their routes drawn on
  the walkways, how far they see and how hard they fight, with sight lines
  that show what they cover.
- **Objectives and events.** Destroy, steal, reach, rescue, survive, chained
  with triggers so doors open and reinforcements arrive when you say.
- **Cameras and alarms.** Security cameras with their sweep on the map, alarm
  panels, sirens, and who comes running.
- **Ground and buildings.** Raise, flatten and paint the terrain, place
  buildings, fences, towers and trees, and check it all in a 3D close-up.
- **The AI designer.** Ask for a change in plain words. It reads the map, makes
  the changes in the studio, and lists every one for you to keep or undo. It
  uses your own OpenAI key, encrypted for your Windows account.
- **Its own compiler.** The game's mission scripts are read and written by the
  studio itself: all 884 of them round-trip byte for byte. The IGI ToolKit is
  no longer needed.
- **The 14 originals stay untouched.** The studio keeps a checked reference
  copy of the levels, builds every mission from it, and writes only into its
  own mission slots, 15 and up.
- **A first run that sets itself up.** It finds the game (registry, GOG, Steam,
  the usual folders), checks the build, makes its reference copy and reads the
  level data, in a few minutes.
- **Updates.** From this release on, the studio looks for new versions itself.
  An installed studio updates when you close it; Settings, Updates turns the
  check off.

### Good to know

- Windows 10 and 11, 64-bit.
- Tested on two copies of the game: retail 1.1 as it shipped, and retail 1.1
  with a texture pack. Both are known builds. GOG and Steam copies should work
  too, because missions are built from whichever copy you connect, but if yours
  does something odd, please
  [open an issue](https://github.com/NaumanHSA/project-igi-studio/issues).
- This release is not signed yet. Signing through SignPath Foundation follows
  in a later release.
