"""公开前检查：在文件夹和它的存档历史里，找密钥、邮箱、电脑路径、手机号和大文件。

只读不改，不联网，只用 Python 标准库。
用法：python 工具/公开前检查.py 要公开的文件夹
没有发现问题不等于绝对安全：真实姓名、公司信息、图片里的内容，要自己看。
"""
import os
import pathlib
import re
import subprocess
import sys

RULES = {
    "密钥": re.compile(
        r"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}"
        r"|AIza[\w-]{35}|xox[abprs]-[\w-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "疑似密码": re.compile(
        r"(?i)(?:password|passwd|secret|token|api_?key|密码|密钥)[\"']?\s*[:=：]\s*[\"']?[^\s\"'<>（）()]{8,}(?=[\s\"'<>）)]|$)"),
    "邮箱": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}"),
    "电脑路径": re.compile(r"[A-Za-z]:\\{1,2}Users\\{1,2}[^\\\s]+|/(?:Users|home)/[\w.-]+"),
    "手机号": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
}
SAFE_EMAIL = re.compile(r"(?i)noreply|@(?:[\w-]+\.)*example\.(?:com|org|net)$|^git@github\.com$")
RISKY_NAME = re.compile(r"(?i)^\.env(?!\.example$)(\..+)?$|\.(?:pem|key|pfx|p12|kdbx)$|^id_(?:rsa|ed25519)$")
SKIP = {".git", "node_modules", ".venv", "__pycache__"}
BIG = 50 * 1024 * 1024


def scan(text):
    for kind, rule in RULES.items():
        for m in rule.finditer(text):
            if kind != "邮箱" or not SAFE_EMAIL.search(m.group()):
                yield kind, m.group(), m.start()


def mask(s):
    """只显示开头几个字，避免检查结果本身泄露内容。"""
    return s[:6] + "…"


def check_files(root):
    found, unread = [], []
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            p = pathlib.Path(folder, name)
            rel = p.relative_to(root)
            if RISKY_NAME.search(name):
                found.append(f"[敏感文件] {rel}")
            try:
                if p.stat().st_size > BIG:
                    found.append(f"[大文件] {rel}，超过 50 MB")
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
                found.append(f"[{kind}] {rel} 第 {line} 行：{mask(value)}")
    return found, unread


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout.decode("utf-8", "replace")


def check_history(root):
    """返回（发现的问题，说明）。旧存档会跟着仓库一起公开，所以也要查。"""
    if not (root / ".git").exists():
        return [], "这个文件夹没有自己的存档历史，只查了当前文件。"
    try:
        if not git(root, "rev-list", "--all", "-n", "1").strip():
            return [], "还没有存过档，只查了当前文件。"
        found = set()
        for mail in set(git(root, "log", "--all", "--format=%ae%n%ce").split()):
            if not SAFE_EMAIL.search(mail):
                found.add(f"[存档邮箱] 存档记录里带着邮箱：{mask(mail)}")
        for name in set(git(root, "-c", "core.quotepath=off", "log", "--all", "--name-only", "--format=").splitlines()):
            if RISKY_NAME.search(name.rsplit("/", 1)[-1]):
                found.add(f"[历史敏感文件] 存档里有过：{name}")
        log = git(root, "log", "--all", "-p", "--no-color", "--no-ext-diff", "--format=%B")
        log = re.sub(r"(?m)^[+-]", "", log)  # 去掉差异标记，免得和内容连在一起被误认
        for kind, value, _ in scan(log):
            found.add(f"[历史里的{kind}] {mask(value)}")
        return sorted(found), "存档历史也查过了。"
    except (OSError, subprocess.CalledProcessError):
        return ["[没查成] 读不了存档历史，请先解决再公开"], "存档历史没有查成。"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("用法：python 工具/公开前检查.py 要公开的文件夹")
    root = pathlib.Path(sys.argv[1]).resolve()
    if not root.is_dir():
        raise SystemExit(f"找不到文件夹：{root}")
    found, unread = check_files(root)
    old, note = check_history(root)
    found += old
    for line in found:
        print(line)
    if unread:
        print("\n这些文件脚本读不了，请自己打开看：")
        for name in unread:
            print("  " + name)
    print(f"\n{note}")
    print(f"发现 {len(found)} 处要确认。" if found else "没有发现明显问题。")
    print("真实姓名、公司信息、个人近况和图片内容，脚本查不出来，请再看一遍。")
    return 1 if found else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
