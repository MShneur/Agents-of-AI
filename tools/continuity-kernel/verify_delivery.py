"""Confirm a GitHub PR's merge commit is on current main."""
import argparse
import json
import re
import subprocess


def verify(repo, number, read):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo, re.ASCII) or number < 1:
        raise ValueError("Use OWNER/REPO and a positive PR number.")
    path = f"repos/{repo}"
    pr = read(f"{path}/pulls/{number}")
    if (pr["number"] != number or pr["base"]["ref"] != "main"
            or pr["base"]["repo"]["full_name"].casefold() != repo.casefold()):
        raise ValueError("PR does not target the requested repository's main.")
    proof = {"repository": repo, "pr": number}
    if pr["merged"] is not True:
        return dict(proof, status="UNMERGED")

    ref = read(f"{path}/git/ref/heads/main")
    landed, current = pr["merge_commit_sha"], ref["object"]["sha"]
    if (ref["ref"] != "refs/heads/main" or ref["object"]["type"] != "commit"
            or not all(isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{40}", sha)
                       for sha in (landed, current))):
        raise ValueError("GitHub did not return full commit identities.")
    proof.update(merge_sha=landed, main_sha=current)
    if landed != current:
        relation = read(f"{path}/compare/{landed}...{current}?per_page=1")
        if relation["status"] != "ahead" or relation["merge_base_commit"]["sha"] != landed:
            return dict(proof, status="OFF_MAIN")
    return dict(proof, status="ON_MAIN")


def read_github(endpoint):
    result = subprocess.run(["gh", "api", "--hostname", "github.com", endpoint],
                            capture_output=True, text=True, timeout=20)
    if result.returncode:
        raise ValueError("GitHub read failed. Check repository access and gh authentication.")
    return json.loads(result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("pr", type=int)
    args = parser.parse_args()
    try:
        result = verify(args.repository, args.pr, read_github)
    except (KeyError, TypeError, OSError, ValueError, subprocess.TimeoutExpired) as error:
        result = {"status": "UNVERIFIED", "reason": str(error)}
    print(json.dumps(result))
    return 0 if result["status"] == "ON_MAIN" else 1


if __name__ == "__main__":
    raise SystemExit(main())
