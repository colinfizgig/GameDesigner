"""Mechanical lint for the vault (CLAUDE.md §4 Lint). Run: python tools/lint.py

Checks: broken wikilinks; orphan pages (no inbound links); missing frontmatter
fields; concept pages without a `## Use` section; the handbook wall (quotes,
measurement language); generated-text markers outside projects/*/drafts/.
The semantic checks (contradictions, stale claims) remain the LLM's job.
"""
import re, sys
from collections import defaultdict
from vaultlib import CONFIG, pages, read, split_frontmatter, fm_value, links, is_redirect

# Pages a link may point at before they exist: the research agenda lists them
# (synthesis/research-agenda.md). They are reported as "wanted", not as broken.
WANTED_PREFIXES = ("concepts/", "frameworks/", "lit/")

# Words that suggest instrument language leaking into the handbook (Goodhart wall).
WALL_TERMS = re.compile(r"\b(rubric|judges?|metric[s]?|threshold[s]?|"
                        r"walker[s]?|false-choice rate|quit depth|the house)\b", re.I)
PROVENANCE_RE = re.compile(r"^\s*(<!--|//|#)?\s*provenance\s*:", re.I | re.M)
QUOTE_RE = re.compile(r"[\"“]([^\"”]{25,})[\"”]")
REQUIRED = {"title", "type", "status", "created", "updated"}
# a game repo's vault.json "lint_dirs" limits the page checks (frontmatter, orphans, generated text) to its wiki
# folders (research/, lessons/); its drafts, playtests and builds are working material
LINT_DIRS = tuple(d + "/" for d in CONFIG.get("lint_dirs", []))


def strict(slug):
    return not LINT_DIRS or slug.startswith(LINT_DIRS)


def main():
    all_pages = dict(pages())  # archive/ folders are cold: linked to, never scanned
    slugs = set(dict(pages(include_archive=True)))
    short = defaultdict(list)  # bare filename -> slugs (Obsidian resolves bare names too)
    for s in slugs:
        short[s.split("/")[-1]].append(s)
    inbound = defaultdict(int)
    problems = defaultdict(list)

    for slug, path in all_pages.items():
        text = read(path)
        fm, body = split_frontmatter(text)
        for target in links(text):
            t = target.removesuffix(".md")
            if t in slugs:
                inbound[t] += 1
            elif t in short and len(short[t]) == 1:
                inbound[short[t][0]] += 1
            elif t.startswith("raw/") or "/raw/" in t or t.startswith("_staging/"):
                continue
            elif t in ("…", "...") or t.endswith(("/...", "/…")):
                continue  # schema placeholders like [[concepts/...]]
            elif t.startswith(WANTED_PREFIXES) and "..." not in t:
                problems["wanted page (linked, not yet written)"].append(f"[[{t}]] <- {slug}")
            elif "..." in t:
                continue  # schema placeholders like [[concepts/...]]
            else:
                problems["broken link"].append(f"{slug} -> [[{target}]]")
        if "/" in slug and not slug.endswith("README") and strict(slug):
            keys = set(re.findall(r"^(\w+):", fm, re.M))
            missing = REQUIRED - keys
            if missing:
                problems["missing frontmatter"].append(f"{slug}: {', '.join(sorted(missing))}")
        if slug.startswith("concepts/") and not is_redirect(fm, body) and "## Use" not in body:
            problems["concept without ## Use"].append(slug)
        if slug.startswith("handbook/") and not slug.endswith("README"):
            for i, raw_line in enumerate(body.splitlines(), 1):
                # wikilinks are stripped when a page is compiled into a spec, so slugs don't count
                line = re.sub(r"\[\[[^\]]*\]\]", "", raw_line)
                if WALL_TERMS.search(line):
                    problems["handbook wall: measurement term"].append(
                        f"{slug}:{i}: {WALL_TERMS.search(line).group(0)!r} in: {line.strip()[:110]}")
                if QUOTE_RE.search(line):
                    problems["handbook wall: quotation"].append(f"{slug}:{i}: {line.strip()[:110]}")
        # provenance headers mark generated game text (CLAUDE.md §6); it belongs only in projects/*/drafts/
        # ...or in a project's Author Studio folders (CLAUDE.md §6b)
        if PROVENANCE_RE.search(text) and strict(slug) and not any(
                f"/{d}/" in slug for d in ("drafts", "conceptions", "design", "takes", "handoff", "playtests", "packets")):
            problems["generated-text marker outside drafts"].append(slug)

    # staleness by dependency: a compiled page (handbook, instrument, skin, standing) is stale when a page in its
    # compiled_from was updated after it was
    updated = {}
    for slug, path in all_pages.items():
        u = fm_value(split_frontmatter(read(path))[0], "updated")
        if u and re.match(r"\d{4}-\d{2}-\d{2}", u):
            updated[slug] = u[:10]
    for slug, path in all_pages.items():
        fm = split_frontmatter(read(path))[0]
        cf = fm_value(fm, "compiled_from")
        if not cf or slug not in updated or fm_value(fm, "status") == "stale":
            continue
        newer = [t for t in re.findall(r"\[\[([^\]|#]+)", cf) if updated.get(t.strip(), "") > updated[slug]]
        if newer:
            problems["stale compile (a source changed after it)"].append(
                f"{slug} ({updated[slug]}) <- {', '.join(sorted(set(newer))[:4])}{' …' if len(set(newer)) > 4 else ''}")

    for slug in all_pages:
        if "/" in slug and not slug.endswith("README") and inbound[slug] == 0 and strict(slug):
            problems["orphan (no inbound links)"].append(slug)

    print(f"{len(slugs)} pages scanned")
    for kind, items in sorted(problems.items()):
        print(f"\n## {kind} ({len(items)})")
        for it in sorted(items)[:400]:
            print("  " + it)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
