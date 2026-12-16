#!/usr/bin/env python3
"""Complete the owner-authorized initial observation for an existing A.R.C.H bootstrap."""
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
    initial_head = PLAN["expected_arch_bootstrap_head"]
    if before_refs.get("A.R.C.H") != initial_head:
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
        if store.head() != initial_head:
            raise RuntimeError("A.R.C.H local canonical head differs from the approved bootstrap.")

        initial_files = store.tree(initial_head)
        storage.load_tree(initial_files)
        manifest = core.strict_json(initial_files["manifest.json"])
        if manifest.get("source_revision") != PLAN["source_commit"]:
            raise RuntimeError("Existing A.R.C.H bootstrap does not use the approved source revision.")
        if any(path.startswith("observations/runs/") for path in initial_files):
            raise RuntimeError("An observation already exists; refusing duplicate publication.")

        observed_at = now()
        provenance = core.observation_provenance(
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
        snapshot = {
            "refs": before_refs,
            "pages": 1,
            "coverage": "complete",
            "limitations": [],
            "source": "github:branches",
            "provenance": provenance
        }

        def verifier(request):
            required = {
                "operation": "manual_observation",
                "required_role": "Operator",
                "repository": repo,
                "provider_id": meta["id"],
                "repository_id": meta["id"],
                "actor": actor,
                "authorization": PLAN["observation_authorization"],
                "expected_head": initial_head,
                "expected_tip": initial_head,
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
            expected_head=initial_head,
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
            raise RuntimeError("Unexpected branch changes during initial observation.")
        final_inventory = storage.inventory_heads(store)
        if final_inventory["refs"] != after_refs:
            raise RuntimeError("Final Git and GitHub branch inventories differ.")
        if api("/branches/main")["commit"]["sha"] != PLAN["expected_main_head"]:
            raise RuntimeError("main changed during the observation.")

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

        receipt = {
            "schema_version": 1,
            "status": "verified",
            "operation": "complete_initial_observation",
            "target_repository": repo,
            "target_branch": "A.R.C.H",
            "source_repository": PLAN["source_repository"],
            "source_version": PLAN["source_version"],
            "source_commit": PLAN["source_commit"],
            "source_package_file_count": len(package),
            "source_package_digest": package_digest,
            "initial_install_workflow_run_id": PLAN["initial_install_workflow_run_id"],
            "bootstrap_head": initial_head,
            "observation_result": observation_result,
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
            "post_observation_rule": "No inventoried branch may change without a separately authorized A.R.C.H observation refresh."
        }
        out = Path("out")
        out.mkdir(exist_ok=True)
        (out / "ARCH-INITIAL-OBSERVATION-RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(receipt, indent=2))

if __name__ == "__main__":
    main()
