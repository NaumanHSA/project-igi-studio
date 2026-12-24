"""What issue #20 (Zeeshan-Khan17) found in a copy of level 1, each seen in the game on
2026-12-24: a copied level's buildings drawn without their baked light, because its
object lightmaps kept the base level's names; a driving APC crashing the game on a
level that has none, because nothing asked for its models; and a parked APC that
could fire before its start, and come back driving after it was blown up."""
import json, pathlib, re, struct, subprocess, sys, tempfile, shutil, unittest

from studio.build import object_lightmaps as OL

ROOT = pathlib.Path(__file__).resolve().parent.parent
GAME = pathlib.Path("D:/IGI1")
LEVEL1 = GAME / "missions" / "location0" / "level1"


def archive(entries):
    """An object lightmap archive: (name, body) pairs."""
    chunks = []
    for name, body in entries:
        for tag, data in ((b"NAME", name + b"\0"), (b"BODY", body)):
            span = 16 + len(data) + (-len(data) % 4)
            chunks.append(struct.pack("<4sIII", tag, len(data), 4, span) + data + bytes(-len(data) % 4))
    chunks[-1] = chunks[-1][:12] + bytes(4) + chunks[-1][16:]
    body = b"".join(chunks)
    return struct.pack("<4sIII4s", b"ILFF", 20 + len(body), 4, 0, b"IRES") + body


class Lightmaps(unittest.TestCase):
    NAME = b"LOCAL:missions/location0/level1/lightmaps/obj00014_00000.olm"

    def test_names_go_under_the_slot_and_bodies_stay(self):
        for n in range(1, 5):                  # every padding a longer number can need
            name = self.NAME.replace(b"obj", b"o" * n)
            src = archive([(name, b"\x01\x02\x03"), (name, b"x"), (b"other", b"keep")])
            for slot in (15, 18, 1024):
                with self.subTest(n=n, slot=slot):
                    out = OL.retarget(src, slot)
                    want = archive([(name.replace(b"level1/", b"level%d/" % slot), b"\x01\x02\x03"),
                                    (name.replace(b"level1/", b"level%d/" % slot), b"x"), (b"other", b"keep")])
                    self.assertEqual(out, want)
                    self.assertEqual(OL.retarget(out, slot), out)

    def test_an_archive_it_does_not_understand_is_refused(self):
        good = archive([(self.NAME, b"body")])
        for bad in (b"junk", good[:-3], good[:32] + struct.pack("<I", 0) + good[36:]):
            with self.assertRaises(ValueError):
                OL.retarget(bad, 15)

    @unittest.skipUnless((LEVEL1 / "lightmaps" / "lightmaps.res").exists(), "no game here")
    def test_level_1s_own(self):
        src = (LEVEL1 / "lightmaps" / "lightmaps.res").read_bytes()
        out = OL.retarget(src, 15)
        self.assertEqual(out.count(b"location0/level1/lightmaps/"), 0)
        self.assertEqual(out.count(b"location0/level15/lightmaps/"), src.count(b"location0/level1/lightmaps/"))
        self.assertEqual(OL.retarget(out, 1), src)


@unittest.skipUnless(LEVEL1.is_dir(), "no game here")
class APCOnLevel1(unittest.TestCase):
    """An armed APC on level 1, which has none: one driving from the start, one parked
    until an event."""

    @classmethod
    def setUpClass(cls):
        apc = {"type": "building", "kind": "building", "model": "601_01_1", "z": 42581.3, "gamma": 0}
        drive = {"stops": [[5840.0, -13480.0], [5800.0, -13520.0]], "loop": True, "speed": 20, "fire": True}
        plan = {"name": "APCs", "base": {"level": 1, "kind": "empty"}, "placements": [
            dict(apc, uid="now", name="Now", x=5820.0, y=-13500.0, drive=dict(drive, start="now")),
            dict(apc, uid="later", name="Later", x=5860.0, y=-13500.0, drive=dict(drive, start="event", event="e1"))],
            "events": [{"uid": "e1", "name": "E1", "when": {"kind": "time", "seconds": 30}, "do": [{"kind": "message", "text": "go"}]}]}
        cls.dir = pathlib.Path(tempfile.mkdtemp())
        (cls.dir / "plan.json").write_text(json.dumps(plan), encoding="utf-8")
        cls.run_ = subprocess.run([sys.executable, "-W", "ignore", "-m", "studio.build.plan", "--plan", str(cls.dir / "plan.json"),
                                   "--out", str(cls.dir / "out"), "--game", str(GAME)], capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", cwd=str(ROOT), timeout=300)
        out = cls.dir / "out"
        cls.src = (out / "objects.qsc").read_text(encoding="latin-1") if (out / "objects.qsc").exists() else ""
        cls.needed = json.loads((out / "models_needed.json").read_text()) if (out / "models_needed.json").exists() else []

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir, ignore_errors=True)

    def test_it_built(self):
        self.assertEqual(self.run_.returncode, 0, self.run_.stdout[-2000:])

    def test_its_models_and_what_its_physics_names_are_brought_in(self):
        for m in ("601_01_1", "601_04_1", "601_08_1"):
            self.assertIn(m, self.needed)

    def test_carai_is_declared_on_a_level_that_never_did(self):
        decl = 'Task_DeclareParameters("CarAI"'
        self.assertEqual(self.src.count(decl), 1)
        self.assertLess(self.src.index(decl), self.src.index('"CarAI", "", '))

    def test_the_parked_one_never_fires_and_a_wreck_stays_one(self):
        box, parked = re.search(r'Task_New\((\d+), "ConditionalContainer", "Later", "\(!Car_(\d+)\.isExploded && '
                                r'\(EditVariable_\d+\.nValue == 1\)\) \|\| this\.isRun"', self.src).groups()
        self.assertRegex(self.src, r'Task_New\(%s, "Car", "Later", [^\n]*"601_01_1", TRUE, FALSE, "", "", ' % parked)
        self.assertIn('"Later parked", "!ConditionalContainer_%s.isRun"' % box, self.src)
        self.assertRegex(self.src, r'"Car", "Later", [^\n]*"601_01_1", TRUE, FALSE, "", "1", ')
        self.assertRegex(self.src, r'"Car", "Now", [^\n]*"601_01_1", TRUE, FALSE, "", "1", ')


if __name__ == "__main__":
    unittest.main()
