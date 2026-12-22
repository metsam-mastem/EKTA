import json, pathlib, sys, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from contextual_style_resolver import resolve

class ContextualStyleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.persona=json.loads((ROOT/"resources/design/examples/persona-core.example.json").read_text())
        cls.context=json.loads((ROOT/"resources/design/examples/context-executive.example.json").read_text())
        cls.presets=json.loads((ROOT/"resources/design/style-presets.json").read_text())
    def test_identity_invariants_survive_style_change(self):
        for style in ("executive-minimal","data-command","creative-portfolio","ai-native"):
            c=dict(self.context);c["style_preference"]=style
            result=resolve(self.persona,c,self.presets)
            self.assertEqual(result["identity_signature"],self.persona["identity_signature"])
            self.assertEqual(result["tokens"]["color.brand.core"],self.persona["brand_core"]["accent"])
    def test_persian_locale_sets_rtl(self):
        c=dict(self.context);c["locale"]="fa-IR"
        self.assertEqual(resolve(self.persona,c,self.presets)["adapter"]["direction"],"rtl")
    def test_only_bounded_overrides_are_applied(self):
        c=dict(self.context);c["presentation_overrides"]={"density":"compact","color.brand.core":"#000000"}
        result=resolve(self.persona,c,self.presets)
        self.assertEqual(result["tokens"]["density"],"compact")
        self.assertEqual(result["tokens"]["color.brand.core"],self.persona["brand_core"]["accent"])
    def test_contrast_gate_passes(self):
        self.assertTrue(resolve(self.persona,self.context,self.presets)["qa"]["pass"])
    def test_missing_purpose_rejected(self):
        c=dict(self.context);c.pop("purpose")
        with self.assertRaises(ValueError): resolve(self.persona,c,self.presets)

if __name__=="__main__": unittest.main()
