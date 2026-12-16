import json, pathlib, subprocess, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class CatalogTest(unittest.TestCase):
    def test_counts(self):
        d=json.loads((ROOT/"catalog/catalog.json").read_text())
        self.assertEqual(d["count"], len(d["entries"]))
        self.assertGreaterEqual(len(d["entries"]), 50)
    def test_validator(self):
        r=subprocess.run(["python3","scripts/validate_catalog.py"],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
    def test_playbooks(self):
        self.assertGreaterEqual(len(list((ROOT/"skills").glob("*/SKILL.md"))),10)
if __name__=="__main__": unittest.main()
