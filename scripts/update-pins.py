#!/usr/bin/env python3
"""Check pinned third-party plugins for new upstream commits.

Without flags: report which pins are behind upstream, with a compare link to review.
--apply: move those pins to upstream, bump the second-brain version and add a CHANGELOG entry.
--only NAME[,NAME]: limit the check to these plugin entries.
--minor: bump the minor version instead of the patch version.

Needs only python3 and git.
"""
import argparse
import datetime
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
PLUGIN = ROOT / "plugins" / "second-brain" / ".claude-plugin" / "plugin.json"
CHANGELOG = ROOT / "CHANGELOG.md"


def upstream_sha(repo, ref):
    out = subprocess.run(
        ["git", "ls-remote", f"https://github.com/{repo}.git", ref or "HEAD"],
        capture_output=True, text=True, check=True,
    ).stdout.split()
    if not out:
        sys.exit(f"{repo}: ref {ref or 'HEAD'} not found upstream")
    return out[0]


def bump(version, minor):
    major, mid, patch = (int(x) for x in version.split("."))
    return f"{major}.{mid + 1}.0" if minor else f"{major}.{mid}.{patch + 1}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--minor", action="store_true")
    args = ap.parse_args()
    only = {n for n in args.only.split(",") if n}

    market = json.loads(MARKETPLACE.read_text())
    changes = []
    for entry in market["plugins"]:
        src = entry["source"]
        if not isinstance(src, dict) or src.get("source") not in ("github", "url", "git-subdir") or "sha" not in src:
            continue
        repo = src.get("repo") or src["url"].removeprefix("https://github.com/").removesuffix(".git")
        if only and entry["name"] not in only:
            continue
        new = upstream_sha(repo, src.get("ref"))
        if new == src["sha"]:
            print(f"{entry['name']}: up to date ({new[:7]})")
            continue
        compare = f"https://github.com/{repo}/compare/{src['sha'][:12]}...{new[:12]}"
        print(f"{entry['name']}: {src['sha'][:7]} -> {new[:7]}  review: {compare}")
        changes.append((entry, new, compare))

    if not changes or not args.apply:
        return

    for entry, new, _ in changes:
        entry["source"]["sha"] = new
    MARKETPLACE.write_text(json.dumps(market, indent=2, ensure_ascii=False) + "\n")

    plugin = json.loads(PLUGIN.read_text())
    plugin["version"] = bump(plugin["version"], args.minor)
    PLUGIN.write_text(json.dumps(plugin, indent=2, ensure_ascii=False) + "\n")

    today = datetime.date.today().isoformat()
    lines = [f"## {plugin['version']} · {today}", ""]
    lines += [f"- {e['name']}: pinned to `{new[:7]}` ([changes]({c}))" for e, new, c in changes]
    old = CHANGELOG.read_text() if CHANGELOG.exists() else "# Changelog\n"
    head, _, rest = old.partition("\n")
    CHANGELOG.write_text(head + "\n\n" + "\n".join(lines) + "\n" + rest)
    print(f"second-brain -> {plugin['version']}")


if __name__ == "__main__":
    main()
