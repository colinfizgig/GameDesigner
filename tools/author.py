"""The in-session Author Studio driver (no API). Claude runs it; Claude does the writing.

Usage (from the vault root):
  python tools/author.py new <slug> --title "Title" --engine out-of-bounds
  python tools/author.py status [<slug>]
  python tools/author.py stage <slug> <S0|W|N|S1|S2|S3|S4|riff> [--run R] [--stance S]   # writes a packet; prints its path
  python tools/author.py check <file> [--stage S1]                # validates a stage document
  python tools/author.py riff <slug> "<note, verbatim>" [--sort vision|means|unsure] [--stage S1]
  python tools/author.py verdict <slug> <stage> <vN> <accept|revise|reject> [--rating 1-5] [--note "..."]
  python tools/author.py report                                   # verdicts per skin version, across projects

A packet bundles, for one stage run: the stage spec, the skins (with versions), the pages to
load, the inputs, the output path, the walls and the checks. See authoring/README.md.
"""
import argparse, datetime, json, os, re, shutil, sys
from collections import defaultdict

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTH = os.path.join(VAULT, "authoring")
PROJECTS = os.path.join(VAULT, "projects")  # legacy: games now live in their own repos (games.json)
GAMES_JSON = os.path.join(VAULT, "games.json")
GAMES_HOME = os.path.join(os.path.dirname(VAULT), "Games")
TEMPLATE = os.path.join(AUTH, "game-template")
STAGE_FILES = {"S0": "S0-pitch.md", "W": "W-workshop.md", "N": "N-nugget.md", "S1": "S1-rough-design.md", "S2": "S2-worked-design.md",
               "S3": "S3-build-handoff.md", "S4": "S4-playtest.md", "riff": "RIFF.md"}
TODAY = datetime.date.today().isoformat()


# ---------- small helpers ----------------------------------------------------

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def append(path, text):
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(text)


def split_fm(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end], text[end + 4:]
    return "", text


def parse_fm(fm):
    """Tiny frontmatter reader: scalars, and JSON-style lists or objects."""
    out = {}
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val.startswith(("[", "{")):
            try:
                out[key] = json.loads(val)
                continue
            except json.JSONDecodeError:
                pass
        out[key] = val.strip('"')
    return out


def load_doc(path):
    fm, body = split_fm(read(path))
    return parse_fm(fm), body


def stage_spec(stage):
    if stage not in STAGE_FILES:
        sys.exit(f"unknown stage {stage!r}; one of {', '.join(STAGE_FILES)}")
    return load_doc(os.path.join(AUTH, "stages", STAGE_FILES[stage]))


def skin(slug):
    path = os.path.join(AUTH, "skins", slug + ".md")
    if not os.path.exists(path):
        return None, None, path
    meta, body = load_doc(path)
    return meta, body, path


def games():
    return json.loads(read(GAMES_JSON)) if os.path.exists(GAMES_JSON) else {}


def all_projects():
    """Every game the Designer knows: the registry (games.json), then any legacy projects/<slug>/."""
    out = {s: g["path"] for s, g in games().items()}
    if os.path.isdir(PROJECTS):
        for s in os.listdir(PROJECTS):
            if s != "_template" and os.path.isdir(os.path.join(PROJECTS, s)):
                out.setdefault(s, os.path.join(PROJECTS, s))
    return out


def project_dir(slug):
    d = all_projects().get(slug)
    if not d or not os.path.isdir(d):
        sys.exit(f"no game {slug!r}: not in games.json, and no projects/{slug}/")
    return d


def dref(x):
    """A Designer path as a packet should print it: vault-relative, made absolute for packets read from a game repo."""
    return VAULT.replace("\\", "/") + "/" + x


def wire(slug, d):
    """Write the game repo's Claude Code wiring: the Designer readable (never editable), the instrument wall hook,
    the instrument-side agents, and vault.json for the vault tools."""
    dv = VAULT.replace("\\", "/")
    rule = "//" + dv[0].lower() + dv[2:] if dv[1:2] == ":" else "/" + dv  # D:/x -> //d/x (permission-rule form)
    settings = {
        "permissions": {"additionalDirectories": [dv], "deny": [f"Edit({rule}/**)"]},
        "hooks": {"PreToolUse": [{"matcher": "Read|Grep|Glob|Bash|PowerShell", "hooks": [
            {"type": "command", "command": f"python {dv}/tools/hooks/wall.py"}]}]},
    }
    write(os.path.join(d, ".claude", "settings.json"), json.dumps(settings, indent=2) + "\n")
    src, dst = os.path.join(VAULT, ".claude", "agents"), os.path.join(d, ".claude", "agents")
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        for f in os.listdir(src):
            shutil.copyfile(os.path.join(src, f), os.path.join(dst, f))
    vj = os.path.join(d, "vault.json")
    if not os.path.exists(vj):
        tv = os.path.join(TEMPLATE, "vault.json")
        if os.path.exists(tv):
            shutil.copyfile(tv, vj)


def state_path(slug):
    return os.path.join(project_dir(slug), "authoring.json")


def load_state(slug):
    p = state_path(slug)
    return json.loads(read(p)) if os.path.exists(p) else {"stage": "S0", "rounds": {}, "history": []}


def save_state(slug, st):
    write(state_path(slug), json.dumps(st, indent=2) + "\n")


def rel(path):
    # inside the Designer: vault-relative; a game repo's path: absolute, so a packet reads the same from either side
    ap = os.path.abspath(path)
    if os.path.normcase(ap).startswith(os.path.normcase(VAULT) + os.sep):
        return os.path.relpath(ap, VAULT).replace("\\", "/")
    return ap.replace("\\", "/")


# ---------- new / status ----------------------------------------------------

def cmd_new(a):
    """A new game gets its own repo (default: ../Games/<slug>), registered in games.json and wired to the Designer."""
    d = os.path.abspath(a.path or os.path.join(GAMES_HOME, a.slug))
    if a.slug in games() or os.path.exists(d):
        sys.exit(f"{a.slug!r} is already registered, or {d} exists")
    shutil.copytree(TEMPLATE, d)
    os.replace(os.path.join(d, "gitignore.template"), os.path.join(d, ".gitignore"))
    for root, _, files in os.walk(d):
        for f in files:
            if f.endswith((".md", ".json")):
                p = os.path.join(root, f)
                t = read(p).replace("<Project name>", a.title).replace("<project-slug>", a.slug)
                write(p, t.replace("YYYY-MM-DD", TODAY).replace("<designer-path>", VAULT.replace("\\", "/")))
    for sub in ("design", "takes", "handoff", "playtests", "packets", "drafts", "research/sources", "lessons"):
        os.makedirs(os.path.join(d, sub), exist_ok=True)
    write(os.path.join(d, "verdicts.md"), VERDICTS_HEADER.format(title=a.title, slug=a.slug, date=TODAY))
    reg = games()
    reg[a.slug] = {"title": a.title, "path": d.replace("\\", "/"), "status": "active", "created": TODAY}
    write(GAMES_JSON, json.dumps(reg, indent=2) + "\n")
    wire(a.slug, d)
    save_state(a.slug, {"title": a.title, "engine": a.engine, "stage": "S0", "rounds": {}, "history": [
        {"date": TODAY, "event": "new"}]})
    print(f"created {d} (engine: {a.engine}), registered in games.json; run `git init` there, then: "
          f"python tools/author.py stage {a.slug} S0")


def cmd_wire(a):
    wire(a.slug, project_dir(a.slug))
    print(f"wired {project_dir(a.slug)}: .claude/settings.json, .claude/agents/, vault.json")


VERDICTS_HEADER = """---
title: {title} — stage verdicts
type: project
project: {slug}
status: draft
created: {date}
updated: {date}
---

# Stage verdicts

Colin's verdict on each stage document. Together with `check`, these are the
in-session ratchet's measurements: `python tools/author.py report` aggregates
them per skin version, across projects.

| Date | Stage | Doc | Lead skin | Verdict | Rating | Riff rounds | Note |
|---|---|---|---|---|---|---|---|
"""


def cmd_status(a):
    slugs = [a.slug] if a.slug else sorted(
        s for s, p in all_projects().items() if os.path.exists(os.path.join(p, "authoring.json")))
    if not slugs:
        print("no projects under the Author Studio yet")
    for s in slugs:
        st = load_state(s)
        d = project_dir(s)
        docs = []
        for sub in ("design", "takes", "handoff", "playtests"):
            p = os.path.join(d, sub)
            if os.path.isdir(p):
                docs += [f"{sub}/{f}" for f in sorted(os.listdir(p)) if f.endswith(".md")]
        print(f"{s}: stage {st.get('stage')} · engine {st.get('engine', '?')} · riff rounds {st.get('rounds', {})}")
        for doc in docs:
            print(f"    {doc}")


# ---------- stage packets ---------------------------------------------------

def next_version(d, stage):
    pat = re.compile(rf"^{re.escape(stage)}-v(\d+)\.md$")
    # superseded versions move to design/archive/; count them so numbers never repeat
    found = [int(m.group(1)) for sub in ("design", os.path.join("design", "archive"))
             if os.path.isdir(os.path.join(d, sub))
             for f in os.listdir(os.path.join(d, sub)) if (m := pat.match(f))]
    return max(found, default=0) + 1


def cmd_stage(a):
    d = pd = project_dir(a.slug)
    # a run (--run) keeps its own design/, takes/ and packets/ under runs/<run>/, blind to the other runs
    run = getattr(a, "run", None)
    if run:
        d = os.path.join(pd, "runs", run)
        for sub in ("design", "takes", "packets"):
            os.makedirs(os.path.join(d, sub), exist_ok=True)
    meta, body = stage_spec(a.stage)
    n = next_version(d, a.stage)
    out = meta.get("output", "").replace("{n}", str(n)).replace("{n+1}", str(n))
    skins = [meta.get("lead")] + list(meta.get("support", []))
    consult = list(meta.get("consult", []))
    loads, forbid, skin_parts = [], set(), []
    for s in [x for x in skins if x]:
        sm, sb, sp = skin(s)
        if sm is None:
            skin_parts.append(f"### {s}\n*Skin file missing: `{rel(sp)}`. Write it before running this stage.*\n")
            continue
        loads += [x for x in sm.get("loads", []) if x not in loads]
        forbid |= set(sm.get("must_not_read", []))
        skin_parts.append(f"### {sm.get('title', s)} — `{s}` v{sm.get('version', '?')} ({sm.get('side', '?')})\n\n{sb.strip()}\n")
    consult_lines = []
    for s in consult:
        sm, _, sp = skin(s)
        consult_lines.append(f"- `{s}`" + (f" v{sm.get('version')} — {sm.get('title')} (vantage {sm.get('vantage', '?')})"
                                             if sm else " (skin not written yet)"))
    # authoring.json "input_map" renames a stage input for this project (or run); null drops it
    st0 = load_state(a.slug)
    imap = dict(st0.get("input_map", {}))
    if run:
        imap.update(st0.get("runs", {}).get(run, {}).get("input_map", {}))
    inputs = []
    for i in meta.get("inputs", []):
        i = imap.get(i, i)
        if not i:
            continue
        p = os.path.join(d, i)
        # a run's takes are its own: never fall back to the project's
        if not os.path.exists(p) and not (run and i.startswith("takes/")):
            p = os.path.join(pd, i)
        inputs.append(f"- `{rel(p)}`" + ("" if os.path.exists(p) else "  *(missing)*"))
    if run and os.path.isdir(os.path.join(pd, "runs")):
        forbid |= {rel(os.path.join(pd, "runs", r)) + "/" for r in os.listdir(os.path.join(pd, "runs")) if r != run}
    # the Director runs every stage, with the project's stance (f008, 2026-10-26); --stance or the run's own overrides it
    stance = getattr(a, "stance", None) or st0.get("runs", {}).get(run, {}).get("stance") or st0.get("stance")
    dm, db, dpath = skin("director")
    director_tag, director_part = "(none)", "*No director skin: `authoring/skins/director.md` is missing.*\n"
    if dm is not None:
        director_tag = f"director@v{dm.get('version', '?')}"
        loads += [x for x in dm.get("loads", []) if x not in loads and "<" not in x]
        forbid |= set(dm.get("must_not_read", []))
        director_part = f"### {dm.get('title', 'Director')} — `director` v{dm.get('version', '?')} ({dm.get('side', '?')})\n\n{db.strip()}\n"
    stance_tag, stance_line = "(none)", "No stance chosen yet. The Director asks Colin which stance this game takes (`authoring/stances/`), and records it in `authoring.json` as `\"stance\"`."
    if stance:
        spath = os.path.join(AUTH, "stances", stance + ".md")
        if os.path.exists(spath):
            sfm = load_doc(spath)[0]
            stance_tag = f"{stance}@v{sfm.get('version', '?')}"
            stance_line = f"`{stance}` v{sfm.get('version', '?')}: `{rel(spath)}`. Leanings, ranked below the brief, Colin's direction and the accepted rulings."
            if f"authoring/stances/{stance}" not in loads:
                loads.append(f"authoring/stances/{stance}")
        else:
            stance_line = f"`{stance}` is named in `authoring.json` but `{rel(spath)}` is missing."
    lead_meta = skin(meta.get("lead"))[0] if meta.get("lead") else None
    lead_tag = f"{meta.get('lead')}@v{lead_meta.get('version')}" if lead_meta else str(meta.get("lead"))
    req = meta.get("required_sections", [])
    packet = f"""---
title: "Packet: {a.slug}{f' ({run})' if run else ''} {a.stage} v{n}"
type: project
project: {a.slug}
run: {run or '(none)'}
stage: {a.stage}
doc_version: v{n}
lead_skin: {lead_tag}
director_skin: {director_tag}
stance: {stance_tag}
status: draft
created: {TODAY}
updated: {TODAY}
---

# Packet: {a.slug}, {a.stage}, version {n}

**Output:** `{rel(os.path.join(d, out))}`, with `provenance: machine-written by {lead_tag} (Author Studio, in-session), {TODAY}` in its frontmatter.

## The Director's stage plan
*The Director writes this first: the seats and their order, what each is asked and its budget, the checks and instruments and when they run, the gate, and the questions for Colin.*

**Stance:** {stance_line}

## Walls
- Never read: {', '.join(f'`{x if os.path.isabs(x) or x.startswith("<") else dref(x)}`' for x in sorted(forbid)) or '—'}. The critic and the playtest-analyst run as separate agents (the named agents; a hook enforces the instrument folders).
- Our own words. Persona skins give craft, never phrasing. No generated game text is ever used as an example (the exemplar wall).
- Colin's directions are vision or means. Vision changes wait for his word.

## Load before working
{chr(10).join(f'- `{dref(x)}.md`' for x in loads) or '- (none listed)'}
- `{dref("authoring/stages/CONVENTIONS.md")}` (units, `deps`, `state` and `clues` blocks)

## Inputs
{chr(10).join(inputs) or '- (none)'}

## Consultants and voices available
{chr(10).join(consult_lines) or '- (none for this stage)'}

## Checks
- Required H2 sections: {', '.join(req) if req else '—'}
- Solutions per unit: at least {meta.get('min_solutions', 0)}{' (first unit only)' if meta.get('solutions_scope') == 'first' else ''}
- `deps` (GOAL reachable, no dead nodes, keys before locks), `state` (each variable set and read), `clues` (at least 2 routes)
- After writing: `python tools/author.py check {rel(os.path.join(d, out))} --stage {a.stage}`
- Then Colin's verdict: `python tools/author.py verdict {a.slug} {a.stage} v{n} accept|revise|reject --rating N`

---

## The stage

{body.strip()}

---

## The Director

{director_part}
## The skins

{chr(10).join(skin_parts)}
"""
    pp = os.path.join(d, "packets", f"{a.stage}-v{n}-packet.md")
    write(pp, packet)
    st = load_state(a.slug)
    st["stage"] = a.stage
    if run:
        st.setdefault("runs", {}).setdefault(run, {})["stance"] = stance
    st.setdefault("history", []).append({"date": TODAY, "event": f"packet {a.stage} v{n}" + (f" (run {run})" if run else "")})
    save_state(a.slug, st)
    print(rel(pp))


# ---------- checks ----------------------------------------------------------

FENCE = re.compile(r"```(\w+)\s*\n(.*?)```", re.S)


def h2_sections(body):
    return [m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", body, re.M)]


def units(body):
    """(id+title, text) for each '### Unit ...' section."""
    out = []
    for m in re.finditer(r"^###\s+Unit\s+(.+?)\s*$", body, re.M):
        start = m.end()
        nxt = re.search(r"^#{2,3}\s", body[start:], re.M)
        out.append((m.group(1), body[start:start + nxt.start()] if nxt else body[start:]))
    return out


def check_deps(block):
    edges, nodes = defaultdict(set), set()
    for line in block.splitlines():
        line = line.split("#")[0].strip()
        if "->" not in line:
            continue
        parts = [p.strip() for p in line.split("->")]
        for src_group, dst_group in zip(parts, parts[1:]):
            srcs = [s.strip() for s in src_group.split(",") if s.strip()]
            dsts = [s.strip() for s in dst_group.split(",") if s.strip()]
            for s in srcs:
                for t in dsts:
                    edges[s].add(t)
                    nodes |= {s, t}
    errs = []
    if "START" not in nodes or "GOAL" not in nodes:
        return ["deps: needs both START and GOAL"], 0
    seen, stack = {"START"}, ["START"]
    while stack:
        for t in edges[stack.pop()]:
            if t not in seen:
                seen.add(t)
                stack.append(t)
    if "GOAL" not in seen:
        errs.append("deps: GOAL is not reachable from START")
    dead = sorted(nodes - seen)
    if dead:
        errs.append(f"deps: unreachable from START: {', '.join(dead)}")
    # ancestors, for key-before-lock
    parents = defaultdict(set)
    for s, ts in edges.items():
        for t in ts:
            parents[t].add(s)

    def ancestors(n):
        acc, st = set(), [n]
        while st:
            for p in parents[st.pop()]:
                if p not in acc:
                    acc.add(p)
                    st.append(p)
        return acc
    for n in nodes:
        if n.startswith("lock:"):
            key = "key:" + n[5:]
            if key not in ancestors(n):
                errs.append(f"deps: {n} has no {key} before it")
    # count simple START->GOAL paths (bounded)
    count, limit = 0, 500

    def dfs(n, path):
        nonlocal count
        if count >= limit:
            return
        if n == "GOAL":
            count += 1
            return
        for t in edges[n]:
            if t not in path:
                dfs(t, path | {t})
    dfs("START", {"START"})
    return errs, count


def table_rows(block):
    rows = []
    for line in block.splitlines():
        line = line.strip().strip("|")
        if not line or set(line) <= set("-| :"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if cells and cells[0].lower() in ("name", "variable", "fact"):
            continue
        rows.append(cells)
    return rows


def cmd_check(a):
    meta, body = load_doc(a.file)
    stage = a.stage or meta.get("stage")
    smeta = stage_spec(stage)[0] if stage in STAGE_FILES else {}
    fails, warns, notes = [], [], []
    # sections
    have = [h.lower() for h in h2_sections(body)]
    for req in smeta.get("required_sections", []):
        if not any(h.startswith(req.lower()) for h in have):
            fails.append(f"missing section: ## {req}")
    # provenance
    if stage in ("W", "N", "S1", "S2", "S3", "S4") and "provenance" not in meta:
        fails.append("frontmatter has no provenance line")
    # units and solutions
    minsol = int(smeta.get("min_solutions", 0) or 0)
    scope_first = smeta.get("solutions_scope") == "first"
    us = units(body)
    if minsol and not us:
        fails.append("no '### Unit <id>: <name>' sections found")
    for i, (name, text) in enumerate(us):
        sols = re.findall(r"^\s*[-*]\s+\*\*([A-Z])[.)]", text, re.M)
        exempt = re.search(r"<!--\s*solutions-exempt:\s*(.+?)-->", text)
        enforced = minsol and not exempt and (not scope_first or i == 0)
        line = f"unit {name}: {len(sols)} solution(s)"
        if exempt:
            line += f" (exempt: {exempt.group(1).strip()})"
        if enforced and len(sols) < minsol:
            fails.append(line + f", needs at least {minsol}")
        else:
            notes.append(line)
        unit_deps = [b for lang, b in FENCE.findall(text) if lang == "deps"]
        if enforced and not unit_deps:
            fails.append(f"unit {name}: no deps block")
        for b in unit_deps:
            errs, paths = check_deps(b)
            fails += [f"unit {name}: {e}" for e in errs]
            notes.append(f"unit {name}: {paths} route(s) START→GOAL in deps")
            if sols and paths and paths < len(sols):
                warns.append(f"unit {name}: deps shows {paths} route(s) but {len(sols)} solutions are listed")
    # state and clues anywhere in the document
    for lang, block in FENCE.findall(body):
        if lang == "state":
            for r in table_rows(block):
                if len(r) < 3:
                    fails.append(f"state: malformed row {' | '.join(r)!r}")
                    continue
                if r[1] in ("", "-"):
                    fails.append(f"state: {r[0]} is never set")
                if r[2] in ("", "-"):
                    fails.append(f"state: {r[0]} is never read (a choice that silently doesn't matter)")
        if lang == "clues":
            for r in table_rows(block):
                routes = [c for c in r[1:] if c and c != "-"]
                if len(routes) < 2:
                    fails.append(f"clues: '{r[0]}' has {len(routes)} route(s); needs at least 2")
    print(f"check {rel(os.path.abspath(a.file))} (stage {stage})")
    for n in notes:
        print("  ·", n)
    for w in warns:
        print("  ! ", w)
    for f in fails:
        print("  ✗", f)
    print("  PASS" if not fails else f"  FAIL ({len(fails)})")
    return 0 if not fails else 1


# ---------- riff and verdict ------------------------------------------------

def run_scope(a, st):
    """A run (--run) keeps its own direction log, verdicts and round counts under runs/<run>/, blind to the others."""
    d = project_dir(a.slug)
    run = getattr(a, "run", None)
    if not run:
        return d, st
    if not os.path.isdir(os.path.join(d, "runs", run)):
        sys.exit(f"no run '{run}' in {rel(d)}/runs/")
    return os.path.join(d, "runs", run), st.setdefault("runs", {}).setdefault(run, {})


def cmd_riff(a):
    st = load_state(a.slug)
    d, sc = run_scope(a, st)
    stage = a.stage or st.get("stage", "?")
    rounds = sc.setdefault("rounds", {})
    rounds[stage] = rounds.get(stage, 0) + 1
    tag = f" (run {a.run})" if a.run else ""
    st.setdefault("history", []).append({"date": TODAY, "event": f"riff {stage}{tag}"})
    save_state(a.slug, st)
    append(os.path.join(d, "direction-log.md"),
           f"\n## [{TODAY}] Riff ({stage}{tag}, round {rounds[stage]})\n"
           f"**Direction (Colin's words):** \"{a.note}\"\n"
           f"**Sorted as:** {a.sort or 'to sort (vision / means)'}\n"
           f"**Author's response:** pending\n")
    print(f"logged riff round {rounds[stage]} for {stage}{tag} in {rel(os.path.join(d, 'direction-log.md'))}")


def cmd_verdict(a):
    st = load_state(a.slug)
    d, sc = run_scope(a, st)
    packet = os.path.join(d, "packets", f"{a.stage}-{a.version}-packet.md")
    if not os.path.exists(packet):
        # a version written in answer to the critic has no packet of its own: use the stage's latest
        pdir = os.path.join(d, "packets")
        older = sorted(f for f in os.listdir(pdir) if f.startswith(f"{a.stage}-v") and f.endswith("-packet.md")) \
            if os.path.isdir(pdir) else []
        packet = os.path.join(pdir, older[-1]) if older else packet
    lead = load_doc(packet)[0].get("lead_skin", "?") if os.path.exists(packet) else "?"
    rounds = sc.get("rounds", {}).get(a.stage, 0)
    vpath = os.path.join(d, "verdicts.md")
    if not os.path.exists(vpath):
        write(vpath, VERDICTS_HEADER.format(title=st.get("title", a.slug), slug=a.slug, date=TODAY))
    append(vpath, f"| {TODAY} | {a.stage} | {a.version} | {lead} | {a.verdict} | {a.rating or ''} | {rounds} | {a.note or ''} |\n")
    if a.verdict == "accept":
        sc.setdefault("accepted", {})[a.stage] = a.version
        sc.setdefault("rounds", {})[a.stage] = 0
        src = os.path.join(d, "design", f"{a.stage}-{a.version}.md")
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(d, "design", f"{a.stage}-accepted.md"))
    tag = f" (run {a.run})" if a.run else ""
    st.setdefault("history", []).append({"date": TODAY, "event": f"verdict {a.stage} {a.version} {a.verdict}{tag}"})
    save_state(a.slug, st)
    print(f"recorded: {a.stage} {a.version} {a.verdict} (lead {lead}, riff rounds {rounds})")


def cmd_report(a):
    agg = defaultdict(lambda: {"accept": 0, "revise": 0, "reject": 0, "ratings": [], "rounds": []})
    paths = []
    for s, pd in sorted(all_projects().items()):
        paths.append(os.path.join(pd, "verdicts.md"))
        rd = os.path.join(pd, "runs")
        if os.path.isdir(rd):
            paths += [os.path.join(rd, r, "verdicts.md") for r in sorted(os.listdir(rd))]
    for p in paths:
        if not os.path.exists(p):
            continue
        for line in read(p).splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 7 or cells[4] not in ("accept", "revise", "reject"):
                continue
            k = (cells[3], cells[1])
            agg[k][cells[4]] += 1
            if cells[5].isdigit():
                agg[k]["ratings"].append(int(cells[5]))
            if cells[6].isdigit():
                agg[k]["rounds"].append(int(cells[6]))
    if not agg:
        print("no verdicts recorded yet")
        return
    print(f"{'lead skin':28} {'stage':6} accept revise reject  mean rating  mean rounds")
    for (sk, stg), v in sorted(agg.items()):
        mr = sum(v['ratings']) / len(v['ratings']) if v['ratings'] else float('nan')
        mo = sum(v['rounds']) / len(v['rounds']) if v['rounds'] else float('nan')
        print(f"{sk:28} {stg:6} {v['accept']:6} {v['revise']:6} {v['reject']:6}  {mr:11.2f}  {mo:11.2f}")
    print("\nSmall numbers: read these as a direction, not a finding (repo rule 31).")


def main():
    for stream in (sys.stdout, sys.stderr):  # the Windows console defaults to cp1252; output uses → and ✗
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new"); p.add_argument("slug"); p.add_argument("--title", required=True)
    p.add_argument("--engine", default="unknown"); p.add_argument("--path", help="the game repo (default ../Games/<slug>)")
    p.set_defaults(fn=cmd_new)
    p = sub.add_parser("wire", help="(re)write a game repo's Claude Code wiring to the Designer")
    p.add_argument("slug"); p.set_defaults(fn=cmd_wire)
    p = sub.add_parser("status"); p.add_argument("slug", nargs="?"); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("stage"); p.add_argument("slug"); p.add_argument("stage")
    p.add_argument("--run", help="a parallel run, kept under runs/<run>/ and blind to the other runs")
    p.add_argument("--stance", help="the stance for this packet (overrides the run's and the project's)")
    p.set_defaults(fn=cmd_stage)
    p = sub.add_parser("check"); p.add_argument("file"); p.add_argument("--stage"); p.set_defaults(fn=cmd_check)
    p = sub.add_parser("riff"); p.add_argument("slug"); p.add_argument("note")
    p.add_argument("--sort", choices=["vision", "means", "unsure"]); p.add_argument("--stage")
    p.add_argument("--run", help="log the riff in runs/<run>/, blind to the other runs"); p.set_defaults(fn=cmd_riff)
    p = sub.add_parser("verdict"); p.add_argument("slug"); p.add_argument("stage"); p.add_argument("version")
    p.add_argument("verdict", choices=["accept", "revise", "reject"]); p.add_argument("--rating", type=int)
    p.add_argument("--note"); p.add_argument("--run", help="record the verdict in runs/<run>/")
    p.set_defaults(fn=cmd_verdict)
    p = sub.add_parser("report"); p.set_defaults(fn=cmd_report)
    a = ap.parse_args()
    sys.exit(a.fn(a) or 0)


if __name__ == "__main__":
    main()
