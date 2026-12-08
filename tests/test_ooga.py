import copy, json, pathlib, sys, tempfile, unittest

SKILL = pathlib.Path(__file__).resolve().parent.parent / "snoozey-ooga-booga"
sys.path.insert(0, str(SKILL / "scripts"))
import ooga

EXAMPLE = json.loads((SKILL / "examples" / "wifi.json").read_text(encoding="utf-8"))


class OogaTest(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(ooga.check(EXAMPLE)[0], [])

    def test_long_sentence_fails(self):
        spec = copy.deepcopy(EXAMPLE)
        spec["levels"]["ooga"]["why"] = "one two three four five six seven eight nine ten eleven."
        self.assertTrue(any("limit 10" in f for f in ooga.check(spec)[0]))

    def test_missing_parts_fail(self):
        spec = copy.deepcopy(EXAMPLE)
        del spec["levels"]["chief"]["decide"]
        spec["levels"]["booga"]["steps"] = spec["levels"]["booga"]["steps"][:2]
        fixes = " ".join(ooga.check(spec)[0])
        self.assertIn("decide", fixes)
        self.assertIn("3 to 5 steps", fixes)

    def test_text_is_escaped(self):
        spec = copy.deepcopy(EXAMPLE)
        spec["topic"] = "<script>alert(1)</script>"
        self.assertNotIn("<script>", ooga.render(spec))

    def test_bad_spec_builds_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            source, out = pathlib.Path(folder, "a.json"), pathlib.Path(folder, "a.html")
            source.write_text('{"topic": "x", "levels": {}}')
            self.assertEqual(ooga.main(["make", str(source), "-o", str(out)]), 1)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
