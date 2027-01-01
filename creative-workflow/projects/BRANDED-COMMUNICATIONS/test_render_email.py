import copy, json, unittest
from pathlib import Path
from render_email import render, ROOT

class RenderTests(unittest.TestCase):
    def setUp(self):
        self.examples=json.loads(Path(__file__).with_name("examples.json").read_text())
    def test_both_brands(self):
        for key,cid in (("internal_email","baobab-logo"),("external_email","msl-pro-logo")):
            h,t=render(self.examples[key])
            self.assertIn('cid:'+cid,h)
            self.assertNotIn('{{',h)
            self.assertIn(self.examples[key]["blocks"][0]["text"],t)
            self.assertIn("max-width:660px",h)
    def test_escape(self):
        data=copy.deepcopy(self.examples["internal_email"])
        data["headline"]='<script>alert(1)</script>'
        data["blocks"][0]["text"]='<img src=x onerror=alert(1)>'
        h,_=render(data)
        self.assertNotIn('<script>',h)
        self.assertNotIn('<img src=x',h)
        self.assertIn('&lt;script&gt;',h)
    def test_unresolved(self):
        data=copy.deepcopy(self.examples["external_email"])
        for token in ("{{NAME}}", "{{name}}", "{{unclosed", "unopened}}"):
            data["headline"]=token
            with self.assertRaises(ValueError):render(data)
    def test_assets(self):
        for brand,file in (("BAOBAB","baobab-email-logo.png"),("MSL-PRO","msl-pro-email-logo.png")):
            self.assertTrue((ROOT/"brands"/brand/"assets"/file).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

if __name__=="__main__":unittest.main()
