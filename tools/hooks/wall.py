"""PreToolUse hook: the Goodhart wall, enforced (soft) for subagents.

Only the instrument-side agents (.claude/agents/: critic, pitch-setter, playtest-analyst, exploiter) may read
instruments/, outputs/instrument-candidates/ and held-out/, or a game's instrument-side/ folders (scoring sheets,
seat keys and exploiter reports kept beside a playtest). Every other subagent is refused. The main thread (the
maintainer's own session) has no agent_type and is allowed, so author seats must run as subagents for the wall to
hold. A soft wall: it reads tool inputs and command text (Bash and PowerShell alike); a script that opens files
itself is not seen.

Wired in the Designer's .claude/settings.json and in each game repo's (author.py writes it). Every refusal is
appended to tools/hooks/wall-log.jsonl (git-ignored), so the wall can be tested.
"""
import glob, json, os, re, sys, time

DESIGNER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WALLED = ["instruments", "outputs/instrument-candidates", "held-out"]
ALLOWED = {"critic", "pitch-setter", "playtest-analyst", "exploiter"}
TOKEN = re.compile(r"(^|[\s/\\'\"=:(])(instruments|held-out)([/\\'\"\s)]|$)|instrument-candidates|instrument-side", re.I)
SHELLS = ("Bash", "PowerShell")


def norm(p):
    return os.path.normcase(os.path.abspath(p)).replace("\\", "/") if p else ""


def game_walls():
    """Each registered game's playtests/*/instrument-side/ folders (games.json)."""
    try:
        with open(os.path.join(DESIGNER, "games.json"), encoding="utf-8") as f:
            games = json.load(f)
    except (OSError, ValueError):
        return []
    return [norm(d) for g in games.values() if g.get("path")
            for d in glob.glob(os.path.join(g["path"], "playtests", "*", "instrument-side"))]


WALLED_ABS = [norm(os.path.join(DESIGNER, w)) for w in WALLED] + game_walls()


def touches(path, cwd):
    """True if path is inside a walled folder, or is an ancestor of one (a search rooted above it)."""
    if not path:
        path = cwd
    p = norm(path if os.path.isabs(path) else os.path.join(cwd, path))
    if "/instrument-side/" in p + "/":
        return True
    for w in WALLED_ABS:
        if p == w or p.startswith(w + "/") or w.startswith(p.rstrip("/") + "/"):
            return True
    return False


def verdict(ev):
    agent = ev.get("agent_type")
    if not agent or agent in ALLOWED:
        return None
    tool, ti, cwd = ev.get("tool_name", ""), ev.get("tool_input", {}) or {}, ev.get("cwd") or os.getcwd()
    if tool == "Read" and touches(ti.get("file_path"), cwd) and ti.get("file_path"):
        return "the file is behind the instrument wall"
    if tool in ("Grep", "Glob"):
        if touches(ti.get("path"), cwd):
            return "the search would reach behind the instrument wall; search a specific folder (concepts/, handbook/, ...)"
        if TOKEN.search(ti.get("pattern", "") + " " + ti.get("glob", "")):
            return "the pattern names a walled folder"
    if tool in SHELLS and TOKEN.search(ti.get("command", "")):
        return "the command names a walled folder"
    return None


def main():
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return 0
    why = verdict(ev)
    if not why:
        return 0
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wall-log.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "agent": ev.get("agent_type"),
                                "tool": ev.get("tool_name"), "input": ev.get("tool_input"), "why": why}) + "\n")
    except OSError:
        pass
    print(f"Blocked by the instrument wall: {why}. Author-side agents never read instruments/, "
          f"outputs/instrument-candidates/, held-out/ or a game's instrument-side/ folders.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
