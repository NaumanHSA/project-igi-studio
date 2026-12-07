"""Sentry guns, level 14's AIStationaryGunHolder: read out of the level, and placed in a
mission. Seen in the game on 2026-12-07, on level 2's empty map: one hung 3 m up fired at
the player and hit him; one of the player's side killed an enemy guard 14 m from it in 10 s;
one turned over to stand on the ground fired at nothing, so the studio only hangs them."""
import json, pathlib, re, shutil, subprocess, sys, tempfile, unittest

from studio.build import surface as SF
from studio.build import taskargs

ROOT = pathlib.Path(__file__).resolve().parent.parent
GAME = pathlib.Path("D:/IGI1")
LEVEL2 = GAME / "missions" / "location0" / "level2"
P = (30793.9, -9228.7)              # level 2's player start
HOLDER = re.compile(r'Task_New\((\d+), "AIStationaryGunHolder", "([^"]*)", (.*)\),\s*$', re.M)


def empty_plan(**kw):
    p = {"placements": [], "nodes": [], "nodeEdits": [], "edits": [], "removeRefs": [], "removals": [], "objectives": [],
         "ground": [], "brush": [], "sculpt": [], "events": [], "paint": [], "textures": [], "cutscenes": [], "failOnAlarm": False,
         "objBase": False, "ccwLying": True, "settings": {}, "levelScenes": {}, "levelVehicles": {}}
    p.update(kw)
    return p


def build(plan, where):
    pf = where / "plan.json"
    pf.write_text(json.dumps(plan), encoding="utf-8")
    run = subprocess.run([sys.executable, "-W", "ignore", "-m", "studio.build.plan", "--plan", str(pf), "--out", str(where / "out"),
                          "--game", str(GAME)], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT), timeout=300)
    src = (where / "out" / "objects.qsc").read_text(encoding="latin-1") if (where / "out" / "objects.qsc").exists() else ""
    heights = json.loads((where / "out" / "heights.json").read_text(encoding="utf-8")) if (where / "out" / "heights.json").exists() else {}
    return run, src, heights


def args_of(rest):
    """The values after a task's name, split at the top-level commas."""
    out, cur, quoted = [], "", False
    for i, c in enumerate(rest):
        if c == '"' and (i == 0 or rest[i - 1] != "\\"):
            quoted = not quoted
        if c == "," and not quoted:
            out.append(cur.strip())
            cur = ""
        else:
            cur += c
    out.append(cur.strip())
    return out


@unittest.skipUnless((LEVEL2 / "terrain").exists(), "no game here")
class InAMission(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.g = g = SF.Terrain(str(LEVEL2), None).z

        def sentry(uid, x, y, **k):
            h = k.pop("height", 3.5)
            return {"uid": uid, "type": "sentry", "name": "Sentry " + uid, "x": x, "y": y, "z": g(x, y) + h, "gamma": 0.5,
                    "model": "456_11_1", "sentry": dict({"range": 50, "height": h, "on": "always", "side": "enemy"}, **k)}

        cls.plan = dict(empty_plan(), name="Sentries", base={"level": 2, "kind": "empty"})
        cls.plan["placements"] = [
            sentry("plain", P[0] + 8, P[1]),
            sentry("alarm", P[0] + 20, P[1], on="alarm", range=500, height=1),
            sentry("event", P[0] + 30, P[1], on="event", event="e1", offEvent="e2", side="turns", sideEvent="e2"),
            sentry("friend", P[0] + 40, P[1], side="friend"),
            {"uid": "sys", "type": "alarmctl", "kind": "alarmctl", "name": "Alarm", "x": P[0] + 25, "y": P[1], "z": g(P[0] + 25, P[1]) + 1,
             "gamma": 0, "hackTime": 4}]
        cls.plan["events"] = [
            {"uid": "e1", "name": "E1", "when": {"kind": "time", "seconds": 5}, "do": [{"kind": "message", "text": "E1"}]},
            {"uid": "e2", "name": "E2", "when": {"kind": "time", "seconds": 20}, "do": [{"kind": "message", "text": "E2"}]}]
        cls.dir = pathlib.Path(tempfile.mkdtemp())
        cls.run_, cls.src, cls.heights = build(cls.plan, cls.dir)
        cls.guns = {m.group(2): args_of(m.group(3)) for m in HOLDER.finditer(cls.src)}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)

    def test_it_built(self):
        self.assertEqual(self.run_.returncode, 0, self.run_.stdout[-2000:] + self.run_.stderr[-2000:])
        self.assertEqual(sorted(self.guns), ["Sentry alarm", "Sentry event", "Sentry friend", "Sentry plain"])

    def test_each_has_the_arguments_the_game_declares(self):
        for name, a in self.guns.items():
            self.assertEqual(len(a), taskargs.COUNTS["AIStationaryGunHolder"], name)

    def test_it_hangs_level_14s_way_turned_right_round(self):
        a = self.guns["Sentry plain"]
        self.assertEqual(a[3:5], ["0", "0"], "never turned over: standing, it fired at nothing")
        self.assertEqual(a[6], '"456_11_1"')
        self.assertEqual(a[7:9], ["360.0", "360.0"])
        self.assertEqual((a[10], a[11]), ('"1"', '"1"'), "on from the start, firing at the player")

    def test_in_the_open_it_hangs_at_its_height_over_the_ground(self):
        x, y = P[0] + 8, P[1]
        self.assertAlmostEqual(self.heights["placements"]["plain"], self.g(x, y) + 3.5, delta=0.1)
        self.assertAlmostEqual(float(self.guns["Sentry plain"][2]) / 4096.0, self.g(x, y) + 3.5, delta=0.1)

    def test_its_height_and_range_are_held_to_what_works(self):
        a = self.guns["Sentry alarm"]
        self.assertEqual(a[9], "100.0")
        self.assertAlmostEqual(self.heights["placements"]["alarm"], self.g(P[0] + 20, P[1]) + 2.2, delta=0.1)

    def test_on_the_alarm_it_comes_on_and_stays_on(self):
        on = self.guns["Sentry alarm"][10].strip('"')
        m = re.match(r"EditVariable_(\d+)\.nValue == 1$", on)
        self.assertTrue(m, on)
        latch = re.search(r'Task_New\(%s, "EditVariable", [^\n]*' % m.group(1), self.src).group(0)
        self.assertIn("AlarmControl_", latch)
        self.assertIn(".isAlarm", latch)

    def test_an_event_starts_it_another_stops_it_and_turns_it(self):
        on, team = self.guns["Sentry event"][10].strip('"'), self.guns["Sentry event"][11].strip('"')
        self.assertRegex(on, r"^\(EditVariable_\d+\.nValue == 1\) && !\(EditVariable_\d+\.nValue == 1\)$")
        self.assertRegex(team, r"^!\(EditVariable_\d+\.nValue == 1\)$")
        self.assertEqual(on.split("!")[1], team[1:], "the same event switches it off and turns it")

    def test_on_your_side_it_is_on_team_0(self):
        self.assertEqual(self.guns["Sentry friend"][11], '"0"')

    def test_its_model_comes_from_level_14(self):
        self.assertIn("456_11_1", self.run_.stdout)
        self.assertRegex(self.run_.stdout, r"models to import into the slot: [^\n]*456_11_1")


LEVEL14_QSC = ROOT / "corpus" / "qsc" / "level14" / "objects.qsc"


@unittest.skipUnless(LEVEL14_QSC.exists(), "no corpus here")
class InLevel14(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.dir = pathlib.Path(tempfile.mkdtemp())
        out = cls.dir / "data"
        run = subprocess.run([sys.executable, "-W", "ignore", "-m", "studio.extract.levels", "--levels", "14", "--src", str(LEVEL14_QSC),
                              "--as", "14", "--out", str(out)], capture_output=True, text=True, encoding="utf-8", errors="replace",
                             cwd=str(ROOT), timeout=300)
        cls.objects = json.loads((out / "level14.json").read_text())["objects"] if (out / "level14.json").exists() else []
        cls.log = run.stdout + run.stderr

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)

    def test_its_five_and_its_cutscenes_four(self):
        s = [o for o in self.objects if o["type"] == "sentry"]
        self.assertEqual(len(s), 9, self.log[-1500:])
        self.assertEqual(sorted(o["id"] for o in s if not o["cutscene"]), [2500, 2501, 2502, 2503, 2504])
        self.assertEqual(sum(1 for o in s if o["cutscene"]), 4)

    def test_what_switches_them_and_whose_side_they_are_on(self):
        o = [o for o in self.objects if o.get("id") == 2502][0]
        self.assertEqual(o["sentry"], {"range": 50.0, "fov": 360, "fovV": 360, "on": "EditVariable_1451.nValue == 2",
                                       "team": "!Terminal_301.isHacked"})
        self.assertEqual(o["model"], "456_11_1")
        self.assertTrue(o["ref"].startswith("AIStationaryGunHolder@"))
        self.assertAlmostEqual(o["z"], 42501.49, places=1)


if __name__ == "__main__":
    unittest.main()
