"""Look for keys, emails, personal paths, phone numbers and large files in a
folder and its Git history before you publish it.

Changes nothing, never goes online, standard library only.

    python tools/check_before_publish.py FOLDER

A clean result is not a guarantee: check names, company information and
pictures yourself. Phone numbers are matched for mainland China and for
international numbers written with a leading +.
"""
import os
import pathlib
import re
import subprocess
import sys

RULES = {
    "key": re.compile(
        r"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}"
        r"|AIza[\w-]{35}|xox[abprs]-[\w-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "possible password": re.compile(
        r"(?i)(?:password|passwd|secret|token|api_?key|密码|密钥)[\"']?\s*[:=：]\s*[\"']?[^\s\"'<>（）()]{8,}(?=[\s\"'<>）)]|$)"),
    "email": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}"),
    "personal path": re.compile(r"[A-Za-z]:\\{1,2}Users\\{1,2}[^\\\s]+|/(?:Users|home)/[\w.-]+"),
    "phone number": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)|(?<![\w+])\+[1-9]\d{0,2}[ -]?(?:\(?\d{1,4}\)?[ -]?){2,4}\d{2,4}(?!\w)"),
}
SAFE_EMAIL = re.compile(r"(?i)noreply|@(?:[\w-]+\.)*example\.(?:com|org|net)$|^git@github\.com$")
RISKY_NAME = re.compile(r"(?i)^\.env(?!\.example$)(\..+)?$|\.(?:pem|key|pfx|p12|kdbx)$|^id_(?:rsa|ed25519)$")
SKIP = {".git", "node_modules", ".venv", "__pycache__"}
BIG = 50 * 1024 * 1024


def scan(text):
    for kind, rule in RULES.items():
        for m in rule.finditer(text):
            if kind != "email" or not SAFE_EMAIL.search(m.group()):
                yield kind, m.group(), m.start()


def mask(s):
    """Show only the start, so the report itself leaks nothing."""
    return s[:6] + "…"


def check_files(root):
    found, unread = [], []
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            p = pathlib.Path(folder, name)
            rel = p.relative_to(root)
            if RISKY_NAME.search(name):
                found.append(f"[sensitive file] {rel}")
            try:
                if p.stat().st_size > BIG:
                    found.append(f"[large file] {rel} is over 50 MB")
                    unread.append(str(rel))
                    continue
                data = p.read_bytes()
            except OSError:
                unread.append(str(rel))
                continue
            if b"\0" in data:
                unread.append(str(rel))
                continue
            text = data.decode("utf-8", "replace")
            for kind, value, pos in scan(text):
                line = text.count("\n", 0, pos) + 1
                found.append(f"[{kind}] {rel} line {line}: {mask(value)}")
    return found, unread


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def check_history(root):
    """Return (findings, note). Old versions become public with the repo, so check them too."""
    if not (root / ".git").exists():
        return [], "This folder has no Git history of its own, so only the current files were checked."
    try:
        if not git(root, "rev-list", "--all", "-n", "1").strip():
            return [], "Nothing has been committed yet, so only the current files were checked."
        found = set()
        for mail in set(git(root, "log", "--all", "--format=%ae%n%ce").split()):
            if not SAFE_EMAIL.search(mail):
                found.add(f"[commit email] commits carry this email: {mask(mail)}")
        for name in set(git(root, "-c", "core.quotepath=off", "log", "--all", "--name-only", "--format=").splitlines()):
            if RISKY_NAME.search(name.rsplit("/", 1)[-1]):
                found.add(f"[sensitive file in history] {name}")
        log = git(root, "log", "--all", "-p", "--no-color", "--no-ext-diff", "--format=%B")
        log = re.sub(r"(?m)^[+-]", "", log)  # drop diff markers so they do not join the content
        for kind, value, _ in scan(log):
            found.add(f"[{kind} in history] {mask(value)}")
        return sorted(found), "The Git history was checked too."
    except (OSError, subprocess.CalledProcessError):
        return ["[not checked] could not read the Git history; fix this before publishing"], "The Git history was NOT checked."


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: python tools/check_before_publish.py FOLDER")
    root = pathlib.Path(sys.argv[1]).resolve()
    if not root.is_dir():
        raise SystemExit(f"folder not found: {root}")
    found, unread = check_files(root)
    old, note = check_history(root)
    found += old
    for line in found:
        print(line)
    if unread:
        print("\nCould not read these files. Open them yourself:")
        for name in unread:
            print("  " + name)
    print(f"\n{note}")
    print(f"{len(found)} thing(s) to review." if found else "No obvious problems found.")
    print("This script cannot spot real names, company information, personal news or what is in pictures. Read everything once more.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
