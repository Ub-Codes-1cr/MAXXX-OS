import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "monetization"))
import entitlements as ent


class EntitlementTests(unittest.TestCase):
    def test_free_limits(self):
        self.assertFalse(ent.can_use("sync", {"plan": "free"}))

    def test_license_activation(self):
        prefix = ent.CONFIG["license"]["prefix"]
        bad = ent.activate_license("INVALID")
        self.assertFalse(bad["ok"])
        # Do not mutate the user's real state file in tests
        st = {"plan": "pro", "license_key": prefix + "12345678", "trial_started": None}
        self.assertTrue(ent.can_use("sync", st))


if __name__ == "__main__":
    unittest.main()
