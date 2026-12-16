#!/usr/bin/env python3
"""Owner-authorized A.R.C.H v0.0.1.7 consumer installation and verification."""
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import urllib.request

PLAN = json.loads(Path("install-arch-plan.json").read_text(encoding="utf-8"))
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

def make_snapshot(core, refs, timestamp):
    provenance = core.observation_provenance(
        source="github:branches",
        refs=refs,
        pages=1,
        coverage="complete",
        limitations=[],
        started_at=timestamp,
        completed_at=timestamp,
        permission_scope="authorized_visible",
        reference="GitHub REST branches API cross-checked against the target repository bare Git refs"
    )
    return {"refs": refs, "coverage": "complete", "pages": 1,
            "limitations": [], "provenance": provenance}

def main():
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    actor = os.environ.get("GITHUB_ACTOR", "")
    ref = os.environ.get("GITHUB_REF", "")
    workflow_sha = os.environ.get("GITHUB_SHA", "")
    if repo != PLAN["target_repository"] or actor != PLAN["actor"]:
        raise RuntimeError("Owner or repository authorization mismatch.")
    if ref != "refs/heads/" + PLAN["adapter_branch"]:
        raise RuntimeError("Unexpected adapter branch.")
    if not workflow_sha:
        raise RuntimeError("Missing triggering commit SHA.")

    meta = api("")
    if meta["id"] != PLAN["target_repository_id"] or meta["default_branch"] != "main":
        raise RuntimeError("Target repository identity or default branch changed.")
    before_refs = branch_map()
    expected_refs = dict(PLAN["expected_branch_heads"])
    expected_refs[PLAN["adapter_branch"]] = workflow_sha
    if before_refs != expected_refs:
        raise RuntimeError("Repository branch inventory differs from the owner-approved exact baseline.")
    if PLAN["target_branch"] in before_refs:
        raise RuntimeError("A.R.C.H already exists; installation refuses overwrite.")
    if before_refs["main"] != PLAN["expected_main_head"]:
        raise RuntimeError("main moved from the approved baseline.")

    source_url = "https://github.com/" + PLAN["source_repository"] + ".git"
    remote_url = "https://x-access-token:" + TOKEN + "@github.com/" + repo + ".git"
    with tempfile.TemporaryDirectory(prefix="arch-consumer-install-") as temp_name:
        temp = Path(temp_name)
        source = temp / "source"
        bare_path = temp / "target.git"

        run(["git", "clone", "--no-checkout", source_url, str(source)])
        run(["git", "checkout", "--detach", PLAN["source_commit"]], cwd=source)
        if run(["git", "rev-parse", "HEAD"], cwd=source) != PLAN["source_commit"]:
            raise RuntimeError("A.R.C.H source pin mismatch.")
        version = (source / "VERSION").read_text(encoding="utf-8").strip()
        if version != PLAN["expected_source_version_file"]:
            raise RuntimeError("Pinned A.R.C.H source version does not match the approved version.")

        sys.path.insert(0, str(source / "distribution" / "tools"))
        import arch_core as core
        import arch_storage as storage

        package_paths = sorted(core.PACKAGE_PATHS)
        if len(package_paths) != PLAN["expected_package_file_count"]:
            raise RuntimeError("A.R.C.H consumer package path count changed.")
        package = {}
        blobs = {}
        for destination in package_paths:
            source_path = "LICENSE" if destination == "LICENSE" else "distribution/" + destination
            raw = run_bytes(["git", "show", PLAN["source_commit"] + ":" + source_path], cwd=source)
            package[destination] = raw.decode("utf-8")
            blobs[destination] = run(["git", "rev-parse", PLAN["source_commit"] + ":" + source_path], cwd=source)
        package_digest = storage.verify_distribution(package, blobs, PLAN["source_commit"])

        run(["git", "clone", "--bare", remote_url, str(bare_path)])
        store = storage.BareGitStore(bare_path)
        inventory = storage.inventory_heads(store)
        if inventory["default_branch"] != "main" or inventory["refs"] != before_refs:
            raise RuntimeError("Bare Git inventory does not match GitHub REST branch inventory.")
        main_before = inventory["refs"]["main"]
        if main_before != PLAN["expected_main_head"]:
            raise RuntimeError("Bare Git main head differs from the approved baseline.")

        install_time = now()
        def install_verifier(request):
            required = {
                "operation": "install",
                "repository": repo,
                "provider_id": meta["id"],
                "actor": actor,
                "authorization": PLAN["authorization"],
                "rights_reference": PLAN["rights_reference"],
                "source_repository": PLAN["source_repository"],
                "source_revision": PLAN["source_commit"],
                "package_digest": package_digest,
                "expected_head": main_before,
                "inventory_digest": core.library_digest(inventory),
                "recorded_at": install_time
            }
            for key, value in required.items():
                if request.get(key) != value:
                    raise RuntimeError("A.R.C.H installation authority request mismatch: " + key)
            if request.get("previous_source") is not None:
                raise RuntimeError("New installation unexpectedly declares a predecessor.")
            return {"request": request, "allowed": True,
                    "reference": PLAN["install_authority_reference"]}

        install_result = storage.install_consumer(
            store,
            provider_id=meta["id"],
            repository=repo,
            expected_default_head=main_before,
            expected_inventory=inventory,
            source_revision=PLAN["source_commit"],
            package=package,
            blobs=blobs,
            actor=actor,
            authorization=PLAN["authorization"],
            rights_reference=PLAN["rights_reference"],
            recorded_at=install_time,
            verifier=install_verifier
        )
        if install_result.get("status") != "bootstrap_verified" or install_result.get("observation_required") is not True:
            raise RuntimeError("Official A.R.C.H consumer installation did not return its expected bootstrap state.")
        initial_head = install_result["candidate"]
        store.git("push", "origin", "refs/heads/A.R.C.H:refs/heads/A.R.C.H")
        remote_initial = api("/branches/A.R.C.H")["commit"]["sha"]
        if remote_initial != initial_head:
            raise RuntimeError("Initial A.R.C.H branch push did not pass GitHub readback.")

        refs_after_install = branch_map()
        local_after_install = storage.inventory_heads(store)
        if refs_after_install != local_after_install["refs"]:
            raise RuntimeError("Post-install GitHub and bare Git inventories differ.")
        if {k: v for k, v in refs_after_install.items() if k != "A.R.C.H"} != before_refs:
            raise RuntimeError("An unrelated branch changed during A.R.C.H installation.")

        observation_time = now()
        snapshot = make_snapshot(core, refs_after_install, observation_time)
        def observation_verifier(request):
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
                "recorded_at": observation_time
            }
            for key, value in required.items():
                if request.get(key) != value:
                    raise RuntimeError("A.R.C.H observation authority request mismatch: " + key)
            if not isinstance(request.get("branch_id"), str) or not request["branch_id"]:
                raise RuntimeError("Observation branch identity is missing.")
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
            recorded_at=observation_time,
            authorization=PLAN["observation_authorization"],
            actor=actor,
            verifier=observation_verifier
        )
        final_head = store.head()
        store.git("push", "origin", "refs/heads/A.R.C.H:refs/heads/A.R.C.H")
        remote_final = api("/branches/A.R.C.H")["commit"]["sha"]
        if remote_final != final_head:
            raise RuntimeError("Observed A.R.C.H branch failed final GitHub readback.")

        final_refs = branch_map()
        expected_final = dict(before_refs)
        expected_final["A.R.C.H"] = final_head
        if final_refs != expected_final:
            raise RuntimeError("Final repository inventory differs from the exact expected result.")
        if api("/branches/main")["commit"]["sha"] != main_before:
            raise RuntimeError("main changed during A.R.C.H installation.")
        inventory_final = storage.inventory_heads(store)
        if inventory_final["refs"] != final_refs:
            raise RuntimeError("Final local and remote branch inventories differ.")

        verification = storage.verify_consumer(
            store,
            provider_id=meta["id"],
            repository=repo,
            expected_head=final_head,
            expected_inventory=inventory_final,
            source_revision=PLAN["source_commit"],
            package=package,
            blobs=blobs,
            as_of=observation_time
        )
        if verification.get("status") != "verified":
            raise RuntimeError("A.R.C.H consumer verification did not return verified status.")

        receipt = {
            "schema_version": 1,
            "status": "verified",
            "operation": "install_and_initial_observation",
            "target_repository": repo,
            "target_branch": "A.R.C.H",
            "source_repository": PLAN["source_repository"],
            "source_version": PLAN["source_version"],
            "source_commit": PLAN["source_commit"],
            "source_package_file_count": len(package),
            "source_package_digest": package_digest,
            "install_result": install_result,
            "initial_observation_result": observation_result,
            "initial_install_head": initial_head,
            "final_branch_head": final_head,
            "remote_readback": {"initial": remote_initial, "final": remote_final},
            "branch_inventory_before": before_refs,
            "branch_inventory_after": final_refs,
            "main_before": main_before,
            "main_after": final_refs["main"],
            "unrelated_branches_unchanged": True,
            "verification": verification,
            "authority": {
                "actor": actor,
                "owner_authorization": PLAN["authorization"],
                "rights_reference": PLAN["rights_reference"],
                "observation_authorization": PLAN["observation_authorization"],
                "verifier_note": "The product verifier binds the exact owner-authorized request; it is an explicit host callback, not a cryptographic identity or rights validator."
            },
            "recorded_at": observation_time,
            "post_install_rule": PLAN["post_install_policy"]
        }
        out = Path("out")
        out.mkdir(exist_ok=True)
        (out / "INSTALL-ARCH-RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(receipt, indent=2))

if __name__ == "__main__":
    main()
