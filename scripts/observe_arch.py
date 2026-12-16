#!/usr/bin/env python3
"""Perform one owner-authorized final inventory refresh of an existing A.R.C.H consumer."""
import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.request

PLAN = json.loads(Path("install-arch-observation-plan.json").read_text(encoding="utf-8"))
TOKEN = os.environ["GITHUB_TOKEN"]

def run(args, cwd=None):
    try:
        p = subprocess.run(args, cwd=cwd, check=True, text=True,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return (p.stdout or "").strip()
    except subprocess.CalledProcessError as error:
        output = error.stdout or "command failed without captured output"
        print(output.replace(TOKEN, "[REDACTED]"), flush=True)
        raise

def run_bytes(args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE).stdout

def api(path):
    req = urllib.request.Request(
        "https://api.github.com/repos/" + PLAN["target_repository"] + path,
        headers={"Authorization": "Bearer " + TOKEN,
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(
        microsecond=0).isoformat().replace("+00:00", "Z")

def branch_map():
    rows = api("/branches?per_page=100")
    if len(rows) >= 100:
        raise RuntimeError("Branch inventory reached page limit; pagination is required.")
    return {row["name"]: row["commit"]["sha"] for row in rows}

def main():
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    actor = os.environ.get("GITHUB_ACTOR", "")
    ref = os.environ.get("GITHUB_REF", "")
    workflow_sha = os.environ.get("GITHUB_SHA", "")
    if repo != PLAN["target_repository"] or actor != PLAN["actor"]:
        raise RuntimeError("Owner or repository authorization mismatch.")
    if ref != "refs/heads/" + PLAN["adapter_branch"] or not workflow_sha:
        raise RuntimeError("Unexpected adapter branch or missing workflow SHA.")

    meta = api("")
    if meta["id"] != PLAN["target_repository_id"] or meta["default_branch"] != "main":
        raise RuntimeError("Target repository identity or default branch changed.")
    before_refs = branch_map()
    expected_refs = dict(PLAN["expected_branch_heads"])
    expected_refs[PLAN["adapter_branch"]] = workflow_sha
    if before_refs != expected_refs:
        raise RuntimeError("Repository inventory differs from the observation-approved exact baseline.")
    expected_head = PLAN["expected_arch_head"]
    if before_refs.get("A.R.C.H") != expected_head:
        raise RuntimeError("A.R.C.H bootstrap head differs; do not overwrite or retry.")
    if before_refs["main"] != PLAN["expected_main_head"]:
        raise RuntimeError("main moved from the approved baseline.")

    source_url = "https://github.com/" + PLAN["source_repository"] + ".git"
    remote_url = "https://x-access-token:" + TOKEN + "@github.com/" + repo + ".git"
    with tempfile.TemporaryDirectory(prefix="arch-observation-") as temp_name:
        temp = Path(temp_name)
        source = temp / "source"
        bare_path = temp / "target.git"
        run(["git", "clone", "--no-checkout", source_url, str(source)])
        run(["git", "checkout", "--detach", PLAN["source_commit"]], cwd=source)
        if run(["git", "rev-parse", "HEAD"], cwd=source) != PLAN["source_commit"]:
            raise RuntimeError("A.R.C.H source pin mismatch.")
        if (source / "VERSION").read_text(encoding="utf-8").strip() != PLAN["source_version"]:
            raise RuntimeError("A.R.C.H source version mismatch.")

        sys.path.insert(0, str(source / "distribution" / "tools"))
        import arch_core as core
        import arch_storage as storage
        package = {}
        blobs = {}
        for destination in sorted(core.PACKAGE_PATHS):
            source_path = "LICENSE" if destination == "LICENSE" else "distribution/" + destination
            raw = run_bytes(["git", "show", PLAN["source_commit"] + ":" + source_path], cwd=source)
            package[destination] = raw.decode("utf-8")
            blobs[destination] = run(["git", "rev-parse", PLAN["source_commit"] + ":" + source_path], cwd=source)
        package_digest = storage.verify_distribution(package, blobs, PLAN["source_commit"])

        run(["git", "clone", "--bare", remote_url, str(bare_path)])
        store = storage.BareGitStore(bare_path)
        inventory = storage.inventory_heads(store)
        if inventory["default_branch"] != "main" or inventory["refs"] != before_refs:
            raise RuntimeError("Bare Git and GitHub REST inventories differ.")
        if store.head() != expected_head:
            raise RuntimeError("A.R.C.H local canonical head differs from the approved bootstrap.")

        current_files = store.tree(expected_head)
        current_state = storage.load_tree(current_files)
        manifest = core.strict_json(current_files["manifest.json"])
        if manifest.get("source_revision") != PLAN["source_commit"]:
            raise RuntimeError("Existing A.R.C.H consumer does not use the approved source revision.")
        existing_observations = {p: v for p, v in current_files.items() if p.startswith("observations/runs/")}
        existing_observation_ids = sorted(core.strict_json(v)["id"] for v in existing_observations.values())
        if existing_observation_ids != PLAN["expected_existing_observation_ids"]:
            raise RuntimeError("Existing observation history differs from the exact approved baseline.")
        existing_records = {p: v for p, v in current_files.items() if p.startswith("branches/records/")}
        if len(existing_records) != PLAN["expected_existing_branch_record_count"]:
            raise RuntimeError("Existing branch-record count differs from the approved baseline.")
        present_names = {core.strict_json(v)["name"] for v in existing_records.values()
                         if core.strict_json(v)["presence"] == "present"}
        if present_names != set(PLAN["expected_branch_names"]):
            raise RuntimeError("Existing branch identities differ from the approved seven-branch inventory.")
        if sum(p.startswith("workspace/memberships/") for p in current_state) != PLAN["expected_existing_membership_count"]:
            raise RuntimeError("Workspace membership inventory differs from the approved baseline.")
        if sum(p.startswith("workspace/scopes/") for p in current_state) != PLAN["expected_existing_scope_count"]:
            raise RuntimeError("Workspace scope inventory differs from the approved baseline.")
        if sum(p.startswith("operations/requests/") for p in current_state) != PLAN["expected_existing_operation_request_count"]:
            raise RuntimeError("Operation request inventory differs from the approved baseline.")
        if sum(p.startswith("operations/receipts/") for p in current_state) != PLAN["expected_existing_operation_receipt_count"]:
            raise RuntimeError("Operation receipt inventory differs from the approved baseline.")
        existing_events = {p: v for p, v in current_files.items() if p.startswith("history/events/")}
        existing_memberships = {p: v for p, v in current_files.items() if p.startswith("workspace/memberships/")}
        existing_scopes = {p: v for p, v in current_files.items() if p.startswith("workspace/scopes/")}
        existing_operations = {p: v for p, v in current_files.items() if p.startswith(("operations/requests/", "operations/receipts/"))}
        existing_classifications = {}
        for path, content in existing_records.items():
            record = core.strict_json(content)
            existing_classifications[path] = {k: v for k, v in record.items() if k not in ("tip", "last_seen", "last_observation")}

        observed_at = now()
        snapshot = core.observation_provenance(
            source="github:branches",
            refs=before_refs,
            pages=1,
            coverage="complete",
            limitations=[],
            started_at=observed_at,
            completed_at=observed_at,
            permission_scope="authorized_visible",
            reference="GitHub REST branches API cross-checked against the target repository bare Git refs"
        )

        def verifier(request):
            required = {
                "operation": "manual_observation",
                "required_role": "Operator",
                "repository": repo,
                "provider_id": meta["id"],
                "repository_id": manifest["id"],
                "actor": actor,
                "authorization": PLAN["observation_authorization"],
                "expected_head": expected_head,
                "expected_tip": expected_head,
                "recorded_at": observed_at
            }
            for key, value in required.items():
                if request.get(key) != value:
                    raise RuntimeError("A.R.C.H observation authority request mismatch: " + key)
            if not core.ident(request.get("branch_id"), "br"):
                raise RuntimeError("Observation branch identity is invalid.")
            payload_digest = request.get("payload_digest")
            if not isinstance(payload_digest, str) or len(payload_digest) != 64 or any(ch not in "0123456789abcdef" for ch in payload_digest):
                raise RuntimeError("Observation payload digest is invalid.")
            return {"request": request, "allowed": True,
                    "reference": PLAN["observation_authority_reference"]}

        observation_result = storage.refresh_observation(
            store,
            provider_id=meta["id"],
            repository=repo,
            expected_head=expected_head,
            snapshot=snapshot,
            recorded_at=observed_at,
            authorization=PLAN["observation_authorization"],
            actor=actor,
            verifier=verifier
        )
        final_head = store.head()
        store.git("push", "origin", "refs/heads/A.R.C.H:refs/heads/A.R.C.H")
        remote_head = api("/branches/A.R.C.H")["commit"]["sha"]
        if remote_head != final_head:
            raise RuntimeError("A.R.C.H observation commit failed GitHub readback.")

        after_refs = branch_map()
        expected_after = dict(before_refs)
        expected_after["A.R.C.H"] = final_head
        if after_refs != expected_after:
            raise RuntimeError("Unexpected branch changes during final observation refresh.")
        final_inventory = storage.inventory_heads(store)
        if final_inventory["refs"] != after_refs:
            raise RuntimeError("Final Git and GitHub branch inventories differ.")
        if api("/branches/main")["commit"]["sha"] != PLAN["expected_main_head"]:
            raise RuntimeError("main changed during the observation.")

        final_files = store.tree(final_head)
        final_state = storage.load_tree(final_files)
        if any(final_files.get(path) != content for path, content in existing_observations.items()):
            raise RuntimeError("A prior observation was changed or removed.")
        new_observation_paths = {p for p in final_files if p.startswith("observations/runs/")} - set(existing_observations)
        if new_observation_paths != {observation_result["observation_path"]}:
            raise RuntimeError("Final refresh did not append exactly one new observation.")
        new_observation = core.strict_json(final_files[observation_result["observation_path"]])
        if new_observation.get("coverage") != "complete" or new_observation.get("refs") != before_refs:
            raise RuntimeError("New observation does not contain the exact complete pre-publication inventory.")
        if any(final_files.get(path) != content for path, content in existing_events.items()):
            raise RuntimeError("A prior history event was changed or removed.")
        new_event_paths = {p for p in final_files if p.startswith("history/events/")} - set(existing_events)
        for path in new_event_paths:
            event = core.strict_json(final_files[path])
            if event.get("kind") != "tip_changed" or event.get("observation_id") != new_observation["id"]:
                raise RuntimeError("Final refresh created evidence outside the authorized tip-change scope.")
        if {p: v for p, v in final_files.items() if p.startswith("workspace/memberships/")} != existing_memberships:
            raise RuntimeError("Workspace memberships changed during the observation.")
        if {p: v for p, v in final_files.items() if p.startswith("workspace/scopes/")} != existing_scopes:
            raise RuntimeError("Workspace scopes changed during the observation.")
        if {p: v for p, v in final_files.items() if p.startswith(("operations/requests/", "operations/receipts/"))} != existing_operations:
            raise RuntimeError("Lifecycle or metadata operation records changed during the observation.")
        final_records = {p: v for p, v in final_files.items() if p.startswith("branches/records/")}
        if set(final_records) != set(existing_records):
            raise RuntimeError("Branch identities were added or removed.")
        for path, content in final_records.items():
            record = core.strict_json(content)
            unchanged = {k: v for k, v in record.items() if k not in ("tip", "last_seen", "last_observation")}
            if unchanged != existing_classifications[path]:
                raise RuntimeError("Classification, continuity or other non-observation branch data changed.")
        final_present_names = {core.strict_json(v)["name"] for v in final_records.values()
                               if core.strict_json(v)["presence"] == "present"}
        if final_present_names != set(PLAN["expected_branch_names"]):
            raise RuntimeError("Final refresh changed the seven-branch identity set.")
        view_paths = {"views/branch-index.json", "views/workspace-index.json", "views/REPOSITORY-OVERVIEW.md", "views/WORKSPACE.md"}
        new_nonview_paths = set(final_files) - set(current_files) - view_paths
        if new_nonview_paths != new_observation_paths | new_event_paths:
            raise RuntimeError("Final refresh added files outside its observation and tip-change evidence.")
        for path, content in current_files.items():
            if path.startswith(("branches/records/", "observations/runs/", "history/events/", "views/")):
                continue
            if final_files.get(path) != content:
                raise RuntimeError("A non-observation canonical or package file changed: " + path)
        verification = storage.verify_consumer(
            store,
            provider_id=meta["id"],
            repository=repo,
            expected_head=final_head,
            expected_inventory=final_inventory,
            source_revision=PLAN["source_commit"],
            package=package,
            blobs=blobs,
            as_of=observed_at
        )
        if verification.get("status") != "verified":
            raise RuntimeError("A.R.C.H consumer verification did not return verified status.")
        if verification.get("library", {}).get("integrity") != "valid" or verification.get("workspace", {}).get("integrity") != "valid":
            raise RuntimeError("Both regenerated A.R.C.H derived views must verify as valid.")
        if verification.get("observation_required") is not False:
            raise RuntimeError("The complete final observation did not clear the recorded inventory-drift requirement.")

        receipt = {
            "schema_version": 1,
            "status": "verified",
            "operation": "final_inventory_observation_refresh",
            "target_repository": repo,
            "target_branch": "A.R.C.H",
            "source_repository": PLAN["source_repository"],
            "source_version": PLAN["source_version"],
            "source_commit": PLAN["source_commit"],
            "source_package_file_count": len(package),
            "source_package_digest": package_digest,
            "initial_install_workflow_run_id": PLAN["initial_install_workflow_run_id"],
            "previous_observation_head": PLAN["previous_observation_head"],
            "refresh_input_head": expected_head,
            "observation_result": observation_result,
            "preservation_checks": {
                "prior_observations_preserved": True,
                "prior_events_preserved": True,
                "branch_identities_unchanged": True,
                "classifications_and_continuity_unchanged": True,
                "workspace_memberships_and_scopes_unchanged": True,
                "lifecycle_and_metadata_operations_unchanged": True,
                "only_tip_change_events_appended": True
            },
            "final_branch_head": final_head,
            "remote_readback": remote_head,
            "branch_inventory_before": before_refs,
            "branch_inventory_after": after_refs,
            "main_unchanged": True,
            "all_other_branches_unchanged": True,
            "verification": verification,
            "authority": {
                "actor": actor,
                "owner_observation_authorization": PLAN["observation_authorization"],
                "reference": PLAN["observation_authority_reference"],
                "verifier_note": "The product verifier binds the exact owner-authorized request; it is an explicit host callback, not cryptographic identity proof."
            },
            "recorded_at": observed_at,
            "post_observation_rule": PLAN["post_observation_policy"]
        }
        out = Path("out")
        out.mkdir(exist_ok=True)
        (out / "ARCH-FINAL-OBSERVATION-REFRESH-RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(receipt, indent=2))

if __name__ == "__main__":
    main()
