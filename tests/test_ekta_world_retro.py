from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "apps" / "ekta-world-retro" / "index.html"

class RetroGameContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = GAME.read_text(encoding="utf-8")
        scripts = re.findall(r"<script>(.*?)</script>", cls.html, re.S)
        if len(scripts) != 1:
            raise AssertionError("Expected exactly one inline game script")
        cls.script = scripts[0]

    def test_single_file_offline_contract(self):
        self.assertIn('width="320" height="224"', self.html)
        self.assertIn("image-rendering:pixelated", self.html)
        self.assertNotRegex(self.html, r"<(?:script|link)[^>]+(?:src|href)=['\"]https?://")
        self.assertNotRegex(self.html, r"fetch\s*\(")
        self.assertNotRegex(self.html, r"XMLHttpRequest")

    def test_gameplay_content(self):
        for token in ("VERDANT RUINS", "NEON FOUNDRY", "ABYSS CORE", "NULL ARCHITECT"):
            self.assertIn(token, self.script)
        for token in ("coyote", "buffer", "boss", "score", "localStorage", "AudioContext", "const step=player.ground"):
            self.assertIn(token, self.script)

    def test_controls_and_game_states(self):
        for token in ("ArrowLeft", "ArrowRight", "KeyX", "KeyZ", "KeyP", "PRESS START", "PAUSED", "GAME OVER", "CONTINUE SAVED RUN", "HOW TO PLAY", "getGamepads", 'data-key="KeyP"'):
            self.assertIn(token, self.html)

    def test_stage_specific_combat_and_boss_projectiles(self):
        for token in ("const layouts=[", "const enemySets=[", "baseY:e.y", "boss.shotClock", "projectiles.push", "boss.hp<=0"):
            self.assertIn(token, self.script)

    def test_collision_and_checkpoint_contracts(self):
        for token in ("function overlaps(", "function movePlayer(", "function readSave(", "window.__EKTA_TEST_HOOKS__", "player.coyote=6", "player.vx=0"):
            self.assertIn(token, self.script)
        self.assertIn("Corrupt or unsupported checkpoint records", (ROOT / "tests" / "retro_game_smoke.cjs").read_text(encoding="utf-8"))

    def test_javascript_syntax(self):
        result = subprocess.run(["node", "--check", "-"], input=self.script, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_headless_runtime_smoke(self):
        result = subprocess.run(["node", "tests/retro_game_smoke.cjs"], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main()
