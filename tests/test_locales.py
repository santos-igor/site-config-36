import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class LocalesTest(unittest.TestCase):
    def test_every_supported_locale_has_its_messages(self):
        locales = json.loads((ROOT / "config" / "locales.json").read_text())
        keys = set(json.loads((ROOT / "config" / "messages" / "en.json").read_text()))
        for code in locales["supported"]:
            path = ROOT / "config" / "messages" / f"{code}.json"
            if not path.exists():
                self.fail(f"config/messages/{code}.json is missing")
            missing = sorted(keys - set(json.loads(path.read_text())))
            if missing:
                self.fail(f"config/messages/{code}.json lacks {missing}")


if __name__ == "__main__":
    unittest.main()
