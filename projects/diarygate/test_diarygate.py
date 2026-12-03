import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import diarygate

class DiaryGateTests(unittest.TestCase):
    def test_exact_file_list_passes(self):
        diarygate.gate(["app.py", "test_app.py"], ["test_app.py", "app.py"])

    def test_extra_file_fails(self):
        with self.assertRaises(RuntimeError) as ctx:
            diarygate.gate(["app.py"], ["app.py", "secret.env"])
        self.assertIn("secret.env", str(ctx.exception))

    def test_missing_file_fails(self):
        with self.assertRaises(RuntimeError):
            diarygate.gate(["app.py", "readme.md"], ["app.py"])

    def test_blank_name_rejected(self):
        with self.assertRaises(ValueError):
            diarygate.gate([" "], [" "])

if __name__ == "__main__":
    unittest.main()
