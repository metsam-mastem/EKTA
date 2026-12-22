import json, pathlib, sys, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from contextual_style_resolver import resolve
from build_web_adapter import build, css_value

class WebAdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        persona=json.loads((ROOT/"resources/design/examples/persona-core.example.json").read_text())
        context=json.loads((ROOT/"resources/design/examples/context-executive.example.json").read_text())
        presets=json.loads((ROOT/"resources/design/style-presets.json").read_text())
        cls.profile=resolve(persona,context,presets)
    def test_builds_html_and_css(self):
        css,doc=build(self.profile)
        self.assertIn("--ekta-brand:",css)
        self.assertIn('dir="ltr"',doc)
        self.assertIn("Workspace overview",doc)
    def test_rtl_is_emitted(self):
        p=dict(self.profile);p["adapter"]=dict(self.profile["adapter"],direction="rtl",locale="fa-IR")
        self.assertIn('dir="rtl"',build(p)[1])
    def test_quoted_font_family_is_accepted(self):
        value = '"Inter", system-ui, sans-serif'
        self.assertEqual(css_value(value), value)
    def test_unsafe_css_is_rejected(self):
        p=json.loads(json.dumps(self.profile))
        p["tokens"]["color.canvas"]="url(https://example.invalid)"
        with self.assertRaises(ValueError): build(p)

if __name__=="__main__": unittest.main()
