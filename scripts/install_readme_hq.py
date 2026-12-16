#!/usr/bin/env python3
"""One-time, owner-authorized README HQ branch installer for Vanilla-Plus-ModPack."""
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import urllib.request

PLAN_PATH = Path("install-readme-hq-plan.json")
RECEIPT_PATH = Path("INSTALL-README-HQ-RECEIPT.json")

def run(args, cwd=None, capture=True):
    try:
        result = subprocess.run(args, cwd=cwd, check=True, text=True,
                                stdout=subprocess.PIPE if capture else None,
                                stderr=subprocess.STDOUT if capture else None)
    except subprocess.CalledProcessError as error:
        print(error.stdout or "command failed without captured output", flush=True)
        raise
    return (result.stdout or "").strip()

def api(repo, path, token):
    req = urllib.request.Request(
        "https://api.github.com/repos/" + repo + path,
        headers={"Authorization": "Bearer " + token,
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28"})
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def write_text(root, rel, content):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")

def main():
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    token = os.environ["GITHUB_TOKEN"]
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    actor = os.environ.get("GITHUB_ACTOR", "")
    ref = os.environ.get("GITHUB_REF", "")
    if repo != plan["target_repository"] or actor != plan["actor"]:
        raise SystemExit("Owner/repository authorization mismatch; no writes performed.")
    if ref != "refs/heads/" + plan["adapter_branch"]:
        raise SystemExit("Unexpected adapter ref; no writes performed.")
    if RECEIPT_PATH.exists():
        raise SystemExit("A receipt already exists; this one-time installer refuses to run again.")

    meta = api(repo, "", token)
    if meta["id"] != plan["target_repository_id"] or meta["default_branch"] != "main":
        raise SystemExit("Target repository identity/default branch changed.")
    main_before = api(repo, "/branches/main", token)["commit"]["sha"]
    target_before = api(repo, "/branches/" + plan["target_branch"], token)["commit"]["sha"]
    mod_list_before = api(repo, "/branches/" + plan["mod_list_branch"], token)["commit"]["sha"]
    if main_before != plan["expected_main_head"]:
        raise SystemExit("main moved from the approved baseline; stop for reconciliation.")
    if target_before != plan["expected_target_branch_head"]:
        raise SystemExit("Target branch is not at the approved blank baseline.")
    if mod_list_before != plan["mod_list_commit"]:
        raise SystemExit("Mod List Discussion source moved; refresh the README evidence first.")

    remote_url = "https://x-access-token:" + token + "@github.com/" + repo + ".git"
    with tempfile.TemporaryDirectory(prefix="readme-hq-install-") as temp:
        temp = Path(temp)
        source = temp / "source"
        target = temp / "target"
        run(["git", "clone", "https://github.com/" + plan["source_repository"] + ".git", str(source)])
        run(["git", "checkout", "--detach", plan["source_commit"]], cwd=source)
        source_head = run(["git", "rev-parse", "HEAD"], cwd=source)
        if source_head != plan["source_commit"]:
            raise SystemExit("README HQ source pin mismatch.")
        source_readme = (source / "README.md").read_text(encoding="utf-8")
        if "Current version" not in source_readme or "v0.0.6" not in source_readme:
            raise SystemExit("Pinned source does not identify canonical README HQ v0.0.6.")
        checker = source / "tools" / "check_readme_hq.py"
        if not checker.is_file():
            raise SystemExit("Pinned README HQ source checker is missing.")
        source_check = run(["python3", "tools/check_readme_hq.py"], cwd=source)

        run(["git", "clone", "--no-checkout", remote_url, str(target)])
        run(["git", "fetch", "origin",
             "refs/heads/" + plan["target_branch"] + ":refs/remotes/origin/" + plan["target_branch"]],
            cwd=target)
        run(["git", "checkout", "-b", plan["target_branch"],
             "refs/remotes/origin/" + plan["target_branch"]], cwd=target)
        target_head_before = run(["git", "rev-parse", "HEAD"], cwd=target)
        if target_head_before != plan["expected_target_branch_head"]:
            raise SystemExit("Local target branch baseline mismatch.")
        existing = run(["git", "ls-tree", "-r", "--name-only", "HEAD"], cwd=target)
        if existing:
            raise SystemExit("Target branch is not blank; refusing to overwrite existing files.")

        source_files = run(["git", "ls-tree", "-r", "--name-only", "HEAD"], cwd=source).splitlines()
        excluded_source_files = [p for p in source_files if p.startswith(".github/")]
        installed_source_files = [p for p in source_files if not p.startswith(".github/")]
        for child in source.iterdir():
            if child.name in (".git", ".github"):
                continue
            destination = target / child.name
            if child.is_dir():
                shutil.copytree(child, destination, dirs_exist_ok=True, symlinks=True)
            else:
                shutil.copy2(child, destination)

        workspace = "workspace/Vanilla-Plus-ModPack"
        write_text(target, workspace + "/README.md", """# Vanilla Plus ModPack — README HQ Workspace

This is the private-to-the-project drafting workspace on the public repository. The file `v0.0.1/README-DRAFT.md` is a draft, not the published project homepage. The default branch `main` has not been changed.

- Draft: [README-DRAFT.md](v0.0.1/README-DRAFT.md)
- Draft guide and technique selection: [GUIDE.md](v0.0.1/GUIDE.md)
- Claim evidence: [EVIDENCE.md](v0.0.1/EVIDENCE.md)
- Draft/archive index: [archive-index.json](archive-index.json)

Canonical design and mod decisions are on the [Mod List Discussion branch](https://github.com/vixttha/Vanilla-Plus-ModPack/tree/mod-list-discussion).
""")
        write_text(target, workspace + "/v0.0.1/README-DRAFT.md", """# Vanilla Plus ModPack

**Status: In design — no playable release is available yet.**

A lightweight Vanilla+ Minecraft modpack focused on quality-of-life improvements and small gameplay expansions while preserving the familiar vanilla survival experience.

## Current target

- **Minecraft:** 26.4 is the current research target.
- **Mod loader:** Forge, NeoForge and Fabric are being compared; no loader has been selected.
- **Release:** No downloadable modpack release is available.
- **Mod selection:** No individual mod is confirmed for inclusion.

## Planned experience

- Convenient minimap and navigation.
- Immediate whole-tree harvesting.
- Immediate connected-ore vein mining.
- Optional X-ray utility, only where the specific server permits it.
- Individual player statistics and personal records.
- Individual player profiles.
- Individual player skills and progression.

These are project requirements and candidate capabilities, not claims that the features are already implemented. Specific mods, exact files and configurations remain under research.

## Multiplayer

The project intends to support public multiplayer where permitted. Some features require matching server-side mods, and public servers may prohibit particular utilities such as X-ray or map features. Compatibility is evaluated per server and per exact mod set; this draft makes no universal server-compatibility claim.

## Getting started

There is no finished pack to download or install yet. Do not treat the research candidate list as a tested modpack. The current decisions and candidate records are maintained on the [Mod List Discussion branch](https://github.com/vixttha/Vanilla-Plus-ModPack/tree/mod-list-discussion).

## Development and verification

The project is being designed before mod selection. The [Lydite Test Vault](https://github.com/vixttha/Vanilla-Plus-ModPack/tree/Lydite-Test-Vault) records planned validation cases. Those cases are not gameplay test results.

## Project terms

The project-level license and distribution terms have not yet been selected. Every third-party mod retains its own licensing, attribution and distribution requirements.

---
*README HQ draft v0.0.1. Not accepted, archived or published.*
""")
        write_text(target, workspace + "/v0.0.1/GUIDE.md", """# README Draft Guide

## Intended reader journey

1. Understand that this is a Vanilla+ project, not a large gameplay conversion.
2. See the current maturity and avoid mistaking design requirements for shipped features.
3. Understand the Minecraft target and unresolved loader decision.
4. Review the planned gameplay improvements.
5. Understand multiplayer/server limitations and X-ray restrictions.
6. Find the canonical mod catalog and test-case workspace.

## Selected README Technique Library material

Source: [README Technique Library](https://github.com/vixttha/README-HQ/tree/README-Technique-Library), pinned commit `792c4647fe7746206acf68627e82adaff1af7013`.

Selected combinations:
- `reader-honest-scope`: separate intended capabilities from observed behavior.
- `reader-claim-to-proof-map`: tie significant claims to bounded evidence.
- `reader-release-at-a-glance`: distinguish project maturity from a published release.
- `reader-version-and-archive-navigation`: keep drafts, accepted archives and published homepage state distinct.
- `reader-agent-entry-and-authority`: route agents to authoritative instructions without granting extra permissions.

Adaptation rules: omit irrelevant techniques; do not invent screenshots, downloads, supported loaders, confirmed mods or successful gameplay tests. The library records its combinations as unverified proposals; this is a selected design aid, not proof of reader outcomes.
""")
        write_text(target, workspace + "/v0.0.1/EVIDENCE.md", """# README Claim Evidence

Target repository: `vixttha/Vanilla-Plus-ModPack`

| README claim | Evidence source | Claim status |
|---|---|---|
| Vanilla+ scope and owner requirements | `mod-list-discussion/PROJECT-DESIGN.md` at `cfeae95cfea5d4b7b7a689decfe2e24d0bdba9a3` | Owner-approved design |
| Loader undecided | `mod-list-discussion/COMPATIBILITY.md` at the same commit | Current decision |
| No mod confirmed | `mod-list-discussion/CONFIRMED.md` and canonical mod records | Current catalog state |
| Candidate features | `mod-list-discussion/FEATURE-COVERAGE.md` | Design/candidate state only |
| No downloadable release | GitHub Releases API returned no releases at the audit checkpoint, 2026-12-16 | Time-bound observation |
| Public multiplayer only where permitted | Owner decision OD-006 and feature FEAT-010 | Scope constraint, not a compatibility test |
| No project-level license selected | Target repository baseline contained no LICENSE file; licensing decision remains open | Current observation |

No claim in this draft represents successful combined-mod testing, a selected loader, public-server compatibility, or a published modpack.
""")
        write_text(target, workspace + "/v0.0.1/CHANGELOG.md", """# Draft Changelog

## v0.0.1 — 2026-12-16

- Created the first README draft from the owner-approved Vanilla+ scope.
- Distinguished planned features from implemented or tested behavior.
- Recorded the unresolved loader, mod selection and licensing status.
- Kept the draft separate from the public main-branch README.
""")
        archive = {
            "schema_version": 1,
            "project": "Vanilla Plus ModPack",
            "status": "draft_only",
            "drafts": [{
                "version": "v0.0.1",
                "path": "v0.0.1/README-DRAFT.md",
                "guide": "v0.0.1/GUIDE.md",
                "evidence": "v0.0.1/EVIDENCE.md",
                "target_branch": "mod-list-discussion",
                "target_commit": plan["mod_list_commit"],
                "accepted": False,
                "published": False
            }],
            "accepted_archives": [],
            "published_homepage": None
        }
        write_text(target, workspace + "/archive-index.json", json.dumps(archive, indent=2) + "\n")
        write_text(target, "README-HQ-INSTALLATION.md", """# README HQ Installation Record

- Installed product branch: README HQ v0.0.6.
- Source repository: https://github.com/vixttha/README-HQ
- Source branch: `readme-hq`.
- Exact source commit: `""" + plan["source_commit"] + """`.
- Target repository: `""" + repo + """`.
- Target branch: `readme-hq`.
- Install mode: exact product-source snapshot on a blank dedicated branch; source history remains pinned by this record.
- Upstream .github/workflows source-repository automation was intentionally excluded; it is not adopter runtime content and its triggers are bound to the upstream repository. A target-specific read-only validation workflow is added separately.
- Source checker: passed before copy. Target checker is deferred until the upstream workflow files are restored through the repository writer; a branch-local validation workflow will run it after installation.
- Latest v0.0.7 development/distribution candidate: not installed. Its own distribution instructions prohibit treating it as a release and limit source checkout to read-only trials. v0.0.6 is the canonical branch version installed here.
- Project-specific README draft: `workspace/Vanilla-Plus-ModPack/v0.0.1/README-DRAFT.md`.
- Draft is not accepted, archived as a release, or published to `main`.
- No changes to `main` or other product branches are authorized by this installation.
""")

        target_check = "Deferred until upstream workflow files are restored through the repository writer; the branch-local validation workflow will run the checker."
        run(["git", "config", "user.name", "Vanilla Plus ModPack Installation Adapter"], cwd=target)
        run(["git", "config", "user.email", "actions@users.noreply.github.com"], cwd=target)
        run(["git", "add", "-A"], cwd=target)
        run(["git", "commit", "-m", "Install README HQ v0.0.6 and prepare Vanilla Plus README draft"], cwd=target)
        target_commit = run(["git", "rev-parse", "HEAD"], cwd=target)
        run(["git", "push", "origin", "HEAD:refs/heads/" + plan["target_branch"]], cwd=target)

        remote_line = run(["git", "ls-remote", "origin", "refs/heads/" + plan["target_branch"]], cwd=target)
        remote_sha = remote_line.split()[0] if remote_line else ""
        if remote_sha != target_commit:
            raise SystemExit("Remote Git readback does not match the published target commit.")
        api_sha = api(repo, "/branches/" + plan["target_branch"], token)["commit"]["sha"]
        main_after = api(repo, "/branches/main", token)["commit"]["sha"]
        if api_sha != target_commit or main_after != main_before:
            raise SystemExit("GitHub readback mismatch or main changed; stop and investigate.")

        receipt = {
            "schema_version": 1,
            "operation": "install_readme_hq_source_branch",
            "status": "success",
            "target_repository": repo,
            "target_branch": plan["target_branch"],
            "target_commit": target_commit,
            "source_repository": plan["source_repository"],
            "source_branch": plan["source_branch"],
            "source_commit": plan["source_commit"],
            "source_version": plan["source_version"],
            "source_file_count": len(installed_source_files),
            "excluded_source_files": excluded_source_files,
            "source_checker": {"status": "passed", "output": source_check},
            "target_checker": {"status": "deferred", "reason": target_check},
            "remote_readback": {"git_ls_remote": remote_sha, "github_api": api_sha},
            "main_before": main_before,
            "main_after": main_after,
            "mod_list_source_commit": plan["mod_list_commit"],
            "technique_library_commit": plan["technique_library_commit"],
            "authorization": plan["authorization"],
            "recorded_at": datetime.datetime.now(datetime.timezone.utc).isoformat()
        }
        RECEIPT_PATH.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        run(["git", "add", RECEIPT_PATH.name], cwd=Path.cwd())
        run(["git", "config", "user.name", "Vanilla Plus ModPack Installation Adapter"], cwd=Path.cwd())
        run(["git", "config", "user.email", "actions@users.noreply.github.com"], cwd=Path.cwd())
        run(["git", "commit", "-m", "Record README HQ v0.0.6 installation receipt"], cwd=Path.cwd())
        run(["git", "push", "origin", "HEAD:refs/heads/" + plan["adapter_branch"]], cwd=Path.cwd())
        print(json.dumps(receipt, indent=2))

if __name__ == "__main__":
    main()
