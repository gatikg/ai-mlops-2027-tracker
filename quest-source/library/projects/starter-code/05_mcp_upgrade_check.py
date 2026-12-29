"""Find code in an MCP server that the 2026-07-28 spec removed or deprecated.

Usage: python 05_mcp_upgrade_check.py path/to/server   (no path = run a small demo)
Exit code 1 if something removed is found, so it can fail a CI build.

A text search, so it will miss things and raise false alarms. That's your starting point.
Rules come from https://modelcontextprotocol.io/specification/2026-07-28/changelog
"""
import re
import sys
import tempfile
from pathlib import Path

EXTENSIONS = {".py", ".ts", ".js", ".mjs", ".go", ".rs", ".java", ".cs"}
SKIP = {"node_modules", ".git", ".venv", "venv", "dist", "build", "__pycache__"}

# (id, level, pattern, advice). Method names must be quoted, to avoid matching ordinary words.
Q = "[\"'`]"
RULES = [
    ("session-header", "removed", r"mcp-session-id",
     "Sessions are gone. Return your own handle and accept it as a normal tool argument."),
    ("handshake", "removed", rf"{Q}(?:notifications/initialized|initialize){Q}",
     "No handshake. Version and capabilities arrive in _meta. Implement server/discover."),
    ("ping", "removed", rf"{Q}ping{Q}", "The ping method was removed."),
    ("log-level", "removed", rf"{Q}logging/setLevel{Q}",
     "Log level is now set on each request in _meta."),
    ("subscribe", "removed", rf"{Q}resources/(?:un)?subscribe{Q}", "Use subscriptions/listen."),
    ("resume", "removed", r"last-event-id", "Streams can't be resumed. The client sends a new request."),
    ("old-tasks", "removed", rf"{Q}tasks/(?:result|list){Q}",
     "Tasks are now an extension. Poll with tasks/get."),
    ("roots", "deprecated", rf"{Q}roots/list{Q}", "Pass folders as tool parameters or server settings."),
    ("sampling", "deprecated", rf"{Q}sampling/createMessage{Q}", "Call the model provider's API directly."),
]
COMPILED = [(i, lvl, re.compile(p, re.I), a) for i, lvl, p, a in RULES]


def scan_text(text):
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("#", "//")):
            continue  # whole-line comments only; comments after code are still scanned
        for rule, level, pattern, advice in COMPILED:
            if pattern.search(line):
                yield number, rule, level, advice


def scan(root):
    root = Path(root)
    files = [root] if root.is_file() else sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix in EXTENSIONS and not SKIP & set(p.relative_to(root).parts))
    for path in files:
        for hit in scan_text(path.read_text(encoding="utf-8", errors="replace")):
            yield (path, *hit)


def report(root):
    found = {"removed": 0, "deprecated": 0}
    for path, line, rule, level, advice in scan(root):
        found[level] += 1
        print(f"{level.upper():<11}{path.name}:{line}  [{rule}] {advice}")
    print(f"\n{found['removed']} removed, {found['deprecated']} deprecated")
    return 1 if found["removed"] else 0


DEMO = '''\
session = request.headers.get("Mcp-Session-Id")
if method == "initialize":
    start()
# "ping" in a comment is ignored
def initialize(): pass
roots = await client.request("roots/list")
'''

if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Give one path, or none for the demo.")
    if len(sys.argv) == 2:
        if not Path(sys.argv[1]).exists():
            sys.exit(f"No such path: {sys.argv[1]}")
        sys.exit(report(sys.argv[1]))
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "server.py").write_text(DEMO, encoding="utf-8")
        report(folder)
    rules = [r for _, r, _, _ in scan_text(DEMO)]
    assert rules == ["session-header", "handshake", "roots"], rules
    print("Demo passed: three findings, and the comment and function name were ignored.")

# Exercises
# 1. "ping" and "initialize" also appear in code that isn't MCP. Only scan files that use an MCP SDK.
# 2. SDKs often hide these method names. Add rules for the SDK functions people really call.
# 3. Label 50 findings from real servers by hand, then report your precision.
# 4. When the next spec is released, add its rules with a --target option.
