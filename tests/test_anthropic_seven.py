import json,pathlib,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class AnthropicSevenTest(unittest.TestCase):
    def test_catalog_entries(self):
        d=json.loads((ROOT/"catalog/catalog.json").read_text())
        repos={e["repo"] for e in d["entries"]}
        for r in ["anthropics/skills","anthropics/knowledge-work-plugins","anthropics/launch-your-agent","anthropics/claude-plugins-official","anthropics/claude-quickstarts","anthropics/claude-code-playground","anthropics/prompt-eng-interactive-tutorial"]:
            self.assertIn(r,repos)
    def test_new_playbooks(self):
        for s in ["campaign-measurement-loop","agent-launch-grading","skill-authoring-eval"]:
            t=(ROOT/"skills"/s/"SKILL.md").read_text()
            self.assertGreater(len(t),1500)
            self.assertNotIn("\u2014",t); self.assertNotIn("\u2013",t)
    def test_restricted_warning(self):
        d=json.loads((ROOT/"catalog/catalog.json").read_text())
        e=[x for x in d["entries"] if x["repo"]=="anthropics/prompt-eng-interactive-tutorial"][0]
        self.assertIn("warning",e["safety"])
        self.assertNotEqual(e["integration_status"],"adopted")
if __name__=="__main__": unittest.main()
