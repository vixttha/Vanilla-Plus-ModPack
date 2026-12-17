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
            self.assertIn(mod["research_status"], {"refresh_required", "current", "blocked"})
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
        self.assertEqual(next(f for f in self.features if f["id"] == "FEAT-003")["owner_status"], "approved")

    def test_catalog_has_no_false_install_or_test_claims(self):
        for mod in self.mods:
            self.assertFalse(mod["testing"]["combined_runtime"])
            self.assertFalse(mod["testing"]["public_multiplayer"])
            if mod["research_status"] == "current":
                self.assertIn(mod["compatibility"]["current_status"], {
                    "verified_release_file", "verified_beta_file", "release_listing_file_id_pending"
                })
                self.assertEqual(mod["compatibility"]["verified_file"]["minecraft_version"], "26.4")


    def test_owner_selected_proposal_is_separate_from_confirmation(self):
        selection = read_json(STATE / "pack-selection.json")
        self.assertEqual(selection["selection_status"], "owner_selected_proposal")
        core = {x["mod_id"] for x in selection["proposed_core_mods"]}
        self.assertEqual(core, {
            "MOD-000001", "MOD-000002", "MOD-000006", "MOD-000010",
            "MOD-000013", "MOD-000014", "MOD-000015"
        })
        for mod in self.mods:
            if mod["id"] in core:
                self.assertEqual(mod["decision"], "possible")
                self.assertEqual(mod["owner_selection"], "proposed_core")
        self.assertEqual({x["mod_id"] for x in selection["optional_candidates"]},
                         {"MOD-000005", "MOD-000008", "MOD-000011"})
        self.assertEqual({x["mod_id"] for x in selection["investigation_candidates"]},
                         {"MOD-000007"})
        proposed_text = (ROOT / "PROPOSED.md").read_text(encoding="utf-8")
        for mod_id in core:
            self.assertIn(mod_id, proposed_text)
        self.assertFalse(any(m["decision"] == "confirmed" for m in self.mods))
        self.assertNotIn("MOD-000011", core)


    def test_research_expansion_stays_outside_the_proposed_core(self):
        selection = read_json(STATE / "pack-selection.json")
        self.assertEqual(selection["owner_direction"]["pet_system"]["choice"], "full_companion_progression")
        self.assertEqual(selection["owner_direction"]["additional_mobs"]["choice"], "balanced_mixture_of_realistic_wildlife_and_minecraft_style_fantasy_creatures")
        research_ids = {f"MOD-{i:06d}" for i in range(16, 74)}
        self.assertEqual(set(selection["research_scope"]["candidate_ids"]), research_ids)
        core = {x["mod_id"] for x in selection["proposed_core_mods"]}
        self.assertTrue(research_ids.isdisjoint(core))
        for mod in self.mods:
            if mod["id"] in research_ids:
                self.assertEqual(mod["decision"], "possible")
                self.assertIn(mod["research_status"], {"current", "blocked"})
                self.assertEqual(mod["installation"]["status"], "not_installed")
        self.assertEqual(len(self.mods), 73)
        self.assertEqual(len(self.features), 24)
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000026")["dependencies"], ["MOD-000042"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000019")["dependencies"], ["MOD-000044"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000023")["dependencies"], ["MOD-000044"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000006")["dependencies"], ["MOD-000059"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000017")["dependencies"], ["MOD-000056", "MOD-000057"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000018")["dependencies"], ["MOD-000058"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000046")["dependencies"], ["MOD-000055"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000047")["dependencies"], ["MOD-000052"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000048")["dependencies"], ["MOD-000053"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000049")["dependencies"], ["MOD-000053"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000050")["dependencies"], ["MOD-000054"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000013")["compatibility"]["verified_file"]["file_id"], "10147818")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000059")["compatibility"]["verified_file"]["file_id"], "10160658")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000060")["compatibility"]["verified_file"]["file_id"], "10321930")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000061")["compatibility"]["verified_file"]["file_id"], "10323075")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000062")["compatibility"]["verified_file"]["file_id"], "10341614")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000062")["dependencies"], ["MOD-000067"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000064")["compatibility"]["verified_file"]["file_id"], "10157706")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000065")["compatibility"]["verified_file"]["file_id"], "10148691")
        pet = next(m for m in self.mods if m["id"] == "MOD-000065")
        self.assertIn("Java 25", pet["multiplayer"])
        self.assertIn("unlimited", " ".join(pet["risks"]).lower())
        self.assertIn("every companion can be summoned anywhere", " ".join(pet["risks"]).lower())
        self.assertIn("guild mode must remain on", pet["configuration"]["notes"].lower())
        self.assertIn("stale", pet["compatibility"]["notes"].lower())
        jei = next(m for m in self.mods if m["id"] == "MOD-000011")
        self.assertEqual(jei["compatibility"]["verified_file"]["file_id"], "10326706")
        self.assertEqual(jei["compatibility"]["current_status"], "verified_beta_file")
        self.assertEqual(jei["desired_features"], ["FEAT-024"])
        self.assertIn("not been measured", " ".join(jei["risks"]))
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000028")["proposed_role"], "conditional_pet_safety_conflict_test_only")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000062")["priority"], "high")
        ambient = next(m for m in self.mods if m["id"] == "MOD-000063")
        self.assertEqual(ambient["compatibility"]["current_status"], "verified_beta_file")
        self.assertIn("owl", " ".join(ambient["benefits"]).lower())
        feature_index = read_json(STATE / "features" / "index.json")
        self.assertEqual(set(feature_index["features"]), {f["id"] for f in self.features})
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000067")["compatibility"]["verified_file"]["file_id"], "10305251")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000068")["dependencies"], ["MOD-000069"])
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000068")["compatibility"]["verified_file"]["version_id"], "6dqcgr9r")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000068")["research_status"], "blocked")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000069")["compatibility"]["verified_file"]["file_id"], "10186760")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000069")["compatibility"]["verified_file"]["release_maturity"], "alpha")
        self.assertEqual(next(m for m in self.mods if m["id"] == "MOD-000041")["research_status"], "blocked")

    def test_phased_test_plan_preserves_authorization_boundary(self):
        plan = (ROOT / "NEXT-RESEARCH-TEST-PLAN.md").read_text(encoding="utf-8")
        for stage in ("Stage A", "Stage B", "Stage C", "Stage D", "Stage E"):
            self.assertIn(stage, plan)
        self.assertIn("No mods installed", plan)
        self.assertIn("no main merge", plan)
        self.assertIn("recipe count has not been measured", plan)
        self.assertIn("Grandmaster", plan)
        self.assertIn("guild mode ON", plan)
        self.assertIn("guild mode OFF", plan)

    def test_complete_inventory_covers_every_canonical_record_once(self):
        inventory = (ROOT / "MOD-INVENTORY.md").read_text(encoding="utf-8")
        inventory_ids = re.findall(r"MOD-\d{6}", inventory)
        catalog_ids = {mod["id"] for mod in self.mods}
        self.assertEqual(len(inventory_ids), len(self.mods))
        self.assertEqual(set(inventory_ids), catalog_ids)

    def test_new_research_records_preserve_owner_selection_boundary(self):
        by_id = {mod["id"]: mod for mod in self.mods}
        self.assertEqual(by_id["MOD-000070"]["owner_selection"], "research_candidate")
        self.assertEqual(by_id["MOD-000071"]["owner_selection"], "research_candidate")
        self.assertEqual(by_id["MOD-000072"]["owner_selection"], "research_candidate")
        self.assertEqual(by_id["MOD-000073"]["inclusion_type"], "dependency")
        self.assertEqual(by_id["MOD-000072"]["dependencies"], ["MOD-000067", "MOD-000073"])
        selection = read_json(STATE / "pack-selection.json")
        optional_ids = {item["mod_id"] for item in selection["optional_candidates"]}
        self.assertNotIn("MOD-000070", optional_ids)
        self.assertIn("MOD-000011", optional_ids)

    def test_peer_product_reconciliation_does_not_claim_unauthorized_upgrade(self):
        reconciliation = (ROOT / "ECOSYSTEM-RECONCILIATION.md").read_text(encoding="utf-8")
        self.assertIn("installed manifest records source revision", reconciliation)
        self.assertIn("v0.0.1.7", reconciliation)
        self.assertIn("v0.0.1.8", reconciliation)
        self.assertIn("No upgrade or observation refresh was performed.", reconciliation)


if __name__ == "__main__":
    unittest.main()
