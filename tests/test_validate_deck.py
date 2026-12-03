import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / "build" / "scripts" / "validate_deck.py"
SPEC = importlib.util.spec_from_file_location("validate_deck", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


def deck_html(extra: str = "", runtime: str = "runtime.js") -> str:
    runtime_tag = f'<script src="{runtime}"></script>' if runtime else '<script data-runtime="inline">/* runtime */</script>'
    return f"""<!doctype html>
<html><head><title>Deck</title></head>
<body>
  <section class="slide" data-title="One">
    <div class="notes">notes</div>
    {extra}
  </section>
  {runtime_tag}
</body></html>
"""


class ValidateDeckTests(unittest.TestCase):
    def test_valid_deck_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "runtime.js").write_text("// runtime\n", encoding="utf-8")
            (root / "pic.png").write_bytes(b"png")
            (root / "deck.html").write_text(deck_html('<img src="pic.png">'), encoding="utf-8")
            report = validator.validate(root / "deck.html")
            self.assertEqual(report["status"], "passed", report)

    def test_local_asset_cannot_escape_deck_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            deck_dir = root / "deck"
            deck_dir.mkdir()
            (deck_dir / "runtime.js").write_text("// runtime\n", encoding="utf-8")
            (root / "secret.txt").write_text("outside\n", encoding="utf-8")
            (deck_dir / "deck.html").write_text(deck_html('<img src="../secret.txt">'), encoding="utf-8")
            report = validator.validate(deck_dir / "deck.html")
            self.assertEqual(report["status"], "failed", report)
            self.assertTrue(any("escapes" in error for error in report["errors"]), report)

    def test_inline_runtime_is_accepted(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "deck.html").write_text(deck_html(runtime=""), encoding="utf-8")
            report = validator.validate(root / "deck.html")
            self.assertEqual(report["status"], "passed", report)


if __name__ == "__main__":
    unittest.main()
