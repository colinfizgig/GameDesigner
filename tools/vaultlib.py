"""Shared helpers for the vault tools: page discovery, frontmatter, wikilinks."""
import json, os, re, sys

# The Designer by default; a game repo with `--root <path>` (or VAULT_ROOT). A root's vault.json may set
# "wiki_dirs" (folders to scan), "skip_dirs" (path fragments to leave out) and "root_pages" (scan root *.md too).
VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if "--root" in sys.argv:
    VAULT = os.path.abspath(sys.argv[sys.argv.index("--root") + 1])
elif os.environ.get("VAULT_ROOT"):
    VAULT = os.path.abspath(os.environ["VAULT_ROOT"])
DESIGNER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_cfg_path = os.path.join(VAULT, "vault.json")
CONFIG = json.load(open(_cfg_path, encoding="utf-8")) if os.path.exists(_cfg_path) else {}
WIKI_DIRS = CONFIG.get("wiki_dirs", ["sources", "concepts", "frameworks", "lit", "studio", "synthesis",
                                     "handbook", "instruments", "outputs", "authoring", "field-reports", "index"])
SKIP_DIRS = CONFIG.get("skip_dirs", []) + ["_template", "game-template", "archive", "node_modules", "vendor"]
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
# cross-repo references are plain text, never wikilinks: designer:concepts/flow, game:out-of-bounds/brief
XREF_RE = re.compile(r"\b(designer|game):([a-z0-9-]+(?:/[A-Za-z0-9._ -]+?)*?)(?=[\s,;)\]`*]|$|\.(?:\s|$))", re.M)


def pages(include_archive=False):
    """Yield (slug, path) for every wiki page; slug is the vault-relative path without .md.
    Archive folders (superseded pages) are left out unless asked for."""
    for d in WIKI_DIRS:
        root = os.path.join(VAULT, d)
        for dirpath, _, files in os.walk(root):
            dp = dirpath.replace("\\", "/")
            if any(f"/{s}" in dp + "/" and (s != "archive" or not include_archive) for s in SKIP_DIRS):
                continue
            for f in files:
                if f.endswith(".md"):
                    p = os.path.join(dirpath, f)
                    rel = os.path.relpath(p, VAULT).replace("\\", "/")[:-3]
                    yield rel, p
    if CONFIG.get("root_pages"):
        for f in sorted(os.listdir(VAULT)):
            if f.endswith(".md"):
                yield f[:-3], os.path.join(VAULT, f)
    else:
        for top in ("index", "log", "CLAUDE", "README", "SEED"):
            p = os.path.join(VAULT, top + ".md")
            if os.path.exists(p):
                yield top, p


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def split_frontmatter(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end], text[end + 4:]
    return "", text


def fm_value(fm, key):
    m = re.search(rf"^{key}:\s*(.*)$", fm, re.M)
    return m.group(1).strip().strip('"') if m else None


def links(text):
    # code spans and fences are not links; a trailing backslash is Obsidian's escaped pipe in a table: [[a\|b]]
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return [m.group(1).strip().rstrip("\\") for m in LINK_RE.finditer(text)]


def is_redirect(fm, body):
    tags = fm_value(fm, "tags") or ""
    return (fm_value(fm, "status") == "redirect" or "redirect" in tags
            or body.strip().lower().startswith("see [[")
            or re.search(r"^#[^\n]*\n+see \[\[", body.strip(), re.I) is not None)


def first_sentence(body, limit=150):
    """First sentence of the first prose paragraph (paragraphs may be hard-wrapped)."""
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    for para in re.split(r"\n\s*\n", body):
        lines = [l.strip() for l in para.strip().splitlines()]
        if not lines or lines[0].startswith(("#", ">", "|", "-", "```", "<!--", "!", "1.")) \
                or re.match(r"^\*[^*]", lines[0]):
            continue
        s = " ".join(lines)
        label = re.match(r"^\*\*([^*]{1,40}?)[.:]?\*\*[.:]?\s*", s)
        if label:
            if label.group(1).strip().lower() in ("citation", "source", "sources", "url"):
                continue
            s = s[label.end():]
            if not s:
                continue
        s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
        s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
        s = re.sub(r"[*_`]", "", s)
        m = re.match(r"(.{12,}?(?<!\b[A-Z])(?<!\bal)(?<!\bet)(?<!\bp)(?<!\bpp)(?<!\be\.g)(?<!\bi\.e)[.!?])(\s|$)", s)
        s = m.group(1) if m else s
        return s if len(s) <= limit else s[:limit - 1].rstrip() + "…"
    return ""
