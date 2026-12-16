import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATE = ROOT / "state"

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def records(folder):
    return [read_json(p) for p in sorted((STATE / folder).glob("*.json")) if p.name != "index.json"]

class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mods = records("mods")
        cls.features = records("features")
        cls.categories = {x["id"] for x in read_json(STATE / "categories.json")["categories"]}

    def test_unique_permanent_ids(self):
        ids = [m["id"] for m in self.mods]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(self.features), len({f["id"] for f in self.features}))

    def test_mod_decisions_are_valid(self):
        for mod in self.mods:
            self.assertIn(mod["decision"], {"confirmed", "possible", "denied"})
            self.assertEqual(mod["decision"], "possible")
            self.assertEqual(mod["research_status"], "refresh_required")
            self.assertEqual(mod["installation"]["status"], "not_installed")
            self.assertEqual(mod["testing"]["status"], "not_tested")

    def test_categories_resolve(self):
        for mod in self.mods:
            self.assertTrue(mod["categories"])
            self.assertTrue(set(mod["categories"]).issubset(self.categories))
        for feature in self.features:
            self.assertTrue(set(feature["categories"]).issubset(self.categories))

    def test_feature_mod_relationships_resolve(self):
        mod_ids = {m["id"] for m in self.mods}
        for feature in self.features:
            self.assertTrue(set(feature["candidate_mods"]).issubset(mod_ids))
        feature_ids = {f["id"] for f in self.features}
        for mod in self.mods:
            self.assertTrue(set(mod["desired_features"]).issubset(feature_ids))
            self.assertTrue(set(mod["dependencies"]).issubset(mod_ids))
            self.assertTrue(set(mod["overlaps"]).issubset(mod_ids))
            self.assertTrue(set(mod["alternatives"]).issubset(mod_ids))

    def test_decision_views_match_canonical_records(self):
        expected = {
            "CONFIRMED.md": {m["id"] for m in self.mods if m["decision"] == "confirmed"},
            "POSSIBLE.md": {m["id"] for m in self.mods if m["decision"] == "possible"},
            "DENIED.md": {m["id"] for m in self.mods if m["decision"] == "denied"},
        }
        for filename, ids in expected.items():
            text = (ROOT / filename).read_text(encoding="utf-8")
            actual = set(re.findall(r"MOD-[0-9]{6}", text))
            self.assertEqual(actual, ids, filename)
        self.assertEqual(sum(map(len, expected.values())), len(self.mods))

    def test_source_evidence_exists(self):
        for mod in self.mods:
            self.assertTrue(mod["evidence"])
            self.assertTrue(mod["project_url"].startswith("https://"))
            self.assertEqual(mod["evidence"][0]["url"], mod["project_url"])

    def test_feature_approval_is_not_inferred_from_mod_candidates(self):
        for feature in self.features:
            self.assertIn(feature["owner_status"], {"approved", "requested", "proposed", "deferred"})
        self.assertEqual(next(f for f in self.features if f["id"] == "FEAT-003")["owner_status"], "proposed")

    def test_catalog_has_no_false_install_or_test_claims(self):
        for mod in self.mods:
            self.assertFalse(mod["testing"]["combined_runtime"])
            self.assertFalse(mod["testing"]["public_multiplayer"])
            self.assertEqual(mod["compatibility"]["current_status"], "not_revalidated")

if __name__ == "__main__":
    unittest.main()
