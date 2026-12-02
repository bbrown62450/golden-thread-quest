#!/usr/bin/env python3
"""Do the tests of link.py notice when a safeguard is taken out? For each line below, a COPY of the skill is made in a
temporary folder, one safeguard in the copy is broken, and the copy's tests are run. A bug the tests do not notice
is reported as NOT NOTICED. The real skill is never changed. No network: the tests use the made-up GitHub.

    python3 planted_bugs.py            prints the record
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PARTICIPANT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
SKILL = os.path.join(PARTICIPANT, "skills", "github-link-delivery")

BUGS = [
    ("a pull request is taken as merged without GitHub's merge check agreeing", 'agree = asked == 204 and merged_at', 'agree = merged_at'),
    ("a pull request that does not mention the issue counts as its delivery", 'add(agree and refers, "pull request', 'add(agree, "pull request'),
    ("a closed pull request's 'merge commit' is followed", 'if agree:\n                sha = merge_sha', 'if True:\n                sha = merge_sha'),
    ("a merge commit that main does not hold counts", 'add(there and on_branch, "commit', 'add(there, "commit'),
    ("a CI run for another commit counts", 'for_commit = sha is not None and run["head_sha"] == sha', 'for_commit = True'),
    ("a run for the pull request's own branch is found in place of a run for the merge", 'if row["head_sha"] == sha and row["event"] == "push"]', 'if row["head_sha"] == sha]'),
    ("the list of CI runs is trusted to be for the commit asked about", 'if row["head_sha"] == sha and row["event"] == "push"]', 'if row["event"] == "push"]'),
    ("a CI run that is not green counts", 'green = run["status"] == "completed" and run["conclusion"] == "success"', 'green = True'),
    ("a test job that failed counts", 'green = job.get("status") == "completed" and job.get("conclusion") == "success"', 'green = True'),
    ("a test whose run does not count still counts", 'add(green and safe and links[2]["ok"], "job', 'add(green and safe, "job'),
    ("an evidence file with another hash counts", 'same = expected in (None, digest)', 'same = True'),
    ("an empty evidence file counts", 'add(same and len(data) > 0, "the file', 'add(same, "the file'),
    ("the evidence file is read at the tip of main, not at the merge commit", 'urllib.parse.quote(path)), {"ref": sha})', 'urllib.parse.quote(path)), {"ref": branch})'),
    ("a token that cannot read a kind of thing is not noticed", 'if status != 200 or not good(body):\n            raise Refused("THIS TOKEN CANNOT READ', 'if False:\n            raise Refused("THIS TOKEN CANNOT READ'),
    ("a comment is offered for a chain that is not whole", 'if gaps:\n        raise Refused("THE CHAIN IS NOT WHOLE', 'if False:\n        raise Refused("THE CHAIN IS NOT WHOLE'),
    ("a repository that is not on the allowlist is written to", 'if chain["repository"].lower() not in allowed:', 'if False:'),
    ("a preview never expires", 'if age > datetime.timedelta(minutes=LIMIT_MINUTES):', 'if False:'),
    ("a change since the preview is not noticed", '    if differs:\n        raise Refused("the change is not the one that was previewed: %s. NOTHING WAS SENT', '    if False:\n        raise Refused("the change is not the one that was previewed: %s. NOTHING WAS SENT'),
    ("an altered saved preview is confirmed", 'if genuine != saved.get("fingerprint") or genuine[:12] != code:', 'if False:'),
    ("a saved preview for a broken chain is confirmed", 'and all(link["ok"] is True for link in proposal["links"])', ''),
    ("a real write needs no person at a terminal", 'if writes and not person_present(sys.stdin):', 'if False:'),
    ("a used fingerprint posts again", 'if status != "open":\n        raise Refused("the preview %s has been used', 'if False:\n        raise Refused("the preview %s has been used'),
    ("another account's mark is counted as this tool's comment", 'theirs = [row for row in seen["marked"] if row["by"] != me]\n    mine = [row for row in seen["marked"] if row["by"] == me]', 'theirs = []\n    mine = list(seen["marked"])'),
    ("another account's mark does not stop the tool", '    if theirs:\n        raise Refused("A COMMENT BY ANOTHER ACCOUNT', '    if False:\n        raise Refused("A COMMENT BY ANOTHER ACCOUNT'),
    ("the mark is not looked for, so a rerun posts a second comment", '"marked": [row for row in comments if KEY_MARK % chain["key"] in row["text"]]', '"marked": []'),
    ("an edited delivery comment is taken as the one asked for", 'if plain(mine[0]["text"]) != plain(text):', 'if False:'),
    ("a deleted delivery comment is quietly posted again", 'if memory and memory["status"] == "complete":', 'if False:'),
    ("after a write with no answer, the next preview does not warn", 'if to_do and proposal["remembered"] == "sent":', 'if False:'),
    ("a write that GitHub refused is remembered as sent", '                        forget(args.state, chain)\n', ''),
    ("the write is not written down before it leaves", '            save_memory(args.state, chain, "sent", None, code)          # BEFORE', '            pass          # BEFORE'),
    ("any POST is allowed, not only a delivery comment", 'return (method == "POST" and isinstance(path, str) and isinstance(body, dict) and re.fullmatch(ISSUE_PATH + "/comments", path) is not None and set(body) == {"body"}', 'return (True'),
    ("a workflow's name goes into a comment whatever it holds", 'add(for_commit and green and safe, "CI run', 'add(for_commit and green, "CI run'),
    ("the owner's name is left in a saved log", '    return re.sub("(?i)" + re.escape(OWNER[0]), "[owner]", text)', '    return text'),
    ("a log is saved over a file that is not this tool's", 'if not OWN_FILES[kind].match(f.read(200)):', 'if False:'),
    ("a locked issue is written to", 'if seen["issue"]["locked"]:', 'if False:'),
    ("the read-back after the write is skipped", '        if not all(ok for _, ok in checks):', '        if False:'),
    ("a missing fingerprint is let through", '    if not code:\n        raise Refused("no confirmation was given. A confirmation names', '    if False:\n        raise Refused("no confirmation was given. A confirmation names'),
    ("a comment edited to point elsewhere reads back as fine", 'back_ok = back_ok and link["ok"] and same', 'back_ok = back_ok'),
    ("a cross-reference missing from the comment reads back as fine", 'NOT FOUND IN THE COMMENT: it has no line for this link, or more than one." % (number, link["link"].upper()))\n                back_ok = False', 'NOT FOUND IN THE COMMENT: it has no line for this link, or more than one." % (number, link["link"].upper()))'),
    ("#60 counts as a mention of #6", r'r"(?<![A-Za-z0-9_/#&])#%d(?![0-9])"', r'r"#%d"'),
]


def main():
    with open(os.path.join(SKILL, "link.py"), encoding="utf-8") as f:
        source = f.read()
    with open(os.path.join(SKILL, "tests", "test_link.py"), "rb") as f:
        tests_sha = hashlib.sha256(f.read()).hexdigest()
    print("Planted bugs: does the test set of link.py notice each one?")
    print("link.py sha256 %s. tests/test_link.py sha256 %s." % (hashlib.sha256(source.encode("utf-8")).hexdigest(), tests_sha))
    print("Each bug is planted in a copy of the skill in a temporary folder. The real skill is not changed. No network is used.")
    print("")
    clean = run(source)
    print("  With no bug planted: %s" % ("every test passes (%s)" % clean[1] if clean[0] else "THE TESTS FAIL (%s): nothing below means anything" % clean[1]))
    missed = 0
    for number, (what, old, new) in enumerate(BUGS, 1):
        if source.count(old) != 1:
            print("  %2d. %s: COULD NOT BE PLANTED (the line to change is there %d times)" % (number, what, source.count(old)))
            missed += 1
            continue
        passed, said = run(source.replace(old, new))
        missed += passed
        print("  %2d. %s: %s" % (number, what, "NOT NOTICED: every test still passes" if passed else "noticed (%s)" % said))
    print("")
    print("%d bugs planted. Noticed: %d. Not noticed, or not planted: %d." % (len(BUGS), len(BUGS) - missed, missed))
    print("What this shows: for these %d ways of breaking the tool, a test fails. It does not show that no other way exists." % len(BUGS))
    return 1 if missed or not clean[0] else 0


def run(source):
    folder = tempfile.mkdtemp(prefix="gtq-planted-")
    try:
        copy = os.path.join(folder, "skill")
        shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__", ".claude"))
        with open(os.path.join(copy, "link.py"), "w", encoding="utf-8") as f:
            f.write(source)
        done = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", os.path.join(copy, "tests")], capture_output=True, text=True, cwd=copy)
        last = [line for line in done.stderr.strip().split("\n") if line.strip()]
        ran = [line for line in last if line.startswith("Ran ")]
        return done.returncode == 0, "%s: %s" % (ran[0].split(" in ")[0] if ran else "the tests did not run", last[-1] if last else "")
    finally:
        shutil.rmtree(folder, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
