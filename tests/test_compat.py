import json
import unittest
from datetime import datetime, timezone

from simops._compat import UTC, StrEnum


class Color(StrEnum):
    RED = "red"
    DARK_BLUE = "dark_blue"


class CompatTests(unittest.TestCase):
    def test_strenum_behaves_like_its_value(self):
        self.assertEqual(Color.RED, "red")
        self.assertEqual(str(Color.RED), "red")
        self.assertEqual(f"{Color.RED}", "red")
        self.assertEqual(json.dumps({"c": Color.DARK_BLUE}), '{"c": "dark_blue"}')
        self.assertIs(Color("red"), Color.RED)
        self.assertIsInstance(Color.RED, str)

    def test_utc_is_the_utc_timezone(self):
        self.assertEqual(UTC, timezone.utc)
        stamp = datetime(2026, 1, 2, tzinfo=UTC).isoformat()
        self.assertEqual(datetime.fromisoformat(stamp).utcoffset().total_seconds(), 0)


if __name__ == "__main__":
    unittest.main()
