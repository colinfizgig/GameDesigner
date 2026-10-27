"""Retire a superseded page: never delete it, move it to its folder's archive/ and point both ends.

    python tools/retire.py <old-slug> --by <new-slug> [--why "..."] [--root <game repo>]

- moves <folder>/<name>.md to <folder>/archive/<name>.md;
- marks the old page `status: superseded` and `superseded_by: "[[new]]"`; adds the old one to the new page's
  `supersedes:` list (the ADR practice: links written at both ends);
- repoints every wikilink to the old slug at its archive path, so nothing breaks;
- appends a `retire` entry to log.md.
Archive folders are cold: the index and lint leave them out, and searches should too.
"""
import datetime, io, os, re, sys
from vaultlib import VAULT, pages, read

TODAY = datetime.date.today().isoformat()


def rw(path, fn):
    t = io.open(path, encoding="utf-8", newline="").read()
    n = fn(t)
    if n != t:
        io.open(path, "w", encoding="utf-8", newline="").write(n)
        return True
    return False


def set_fm(t, key, value):
    if not t.startswith("---"):
        return t
    end = t.find("\n---", 3)
    fm = t[:end]
    if re.search(rf"^{key}:", fm, re.M):
        fm = re.sub(rf"^{key}:.*$", f"{key}: {value}", fm, count=1, flags=re.M)
    else:
        fm = fm + f"\n{key}: {value}"
    return fm + t[end:]


def main():
    args = [a for a in sys.argv[1:]]
    if "--root" in args:
        i = args.index("--root"); del args[i:i + 2]
    if len(args) < 3 or args[1] != "--by":
        sys.exit(__doc__)
    old, new = args[0].removesuffix(".md"), args[2].removesuffix(".md")
    why = args[args.index("--why") + 1] if "--why" in args else ""
    src = os.path.join(VAULT, old + ".md")
    if not os.path.exists(src) or not os.path.exists(os.path.join(VAULT, new + ".md")):
        sys.exit(f"both pages must exist: {old}, {new}")
    folder, name = os.path.split(old)
    arch = f"{folder}/archive/{name}" if folder else f"archive/{name}"
    os.makedirs(os.path.join(VAULT, os.path.dirname(arch)), exist_ok=True)
    os.replace(src, os.path.join(VAULT, arch + ".md"))
    rw(os.path.join(VAULT, arch + ".md"), lambda t: set_fm(set_fm(set_fm(t, "status", "superseded"),
                                                                     "superseded_by", f'"[[{new}]]"'), "updated", TODAY))

    def add_supersedes(t):
        m = re.search(r"^supersedes:\s*\[(.*)\]\s*$", t, re.M)
        item = f'"[[{arch}]]"'
        if m:
            inner = m.group(1).strip()
            return t[:m.start()] + f"supersedes: [{inner + ', ' if inner else ''}{item}]" + t[m.end():]
        return set_fm(t, "supersedes", f"[{item}]")
    rw(os.path.join(VAULT, new + ".md"), add_supersedes)

    link = re.compile(r"\[\[" + re.escape(old) + r"(?=[\]|#\\])")
    n = 0
    for slug, path in pages(include_archive=True):
        n += rw(path, lambda t: link.sub("[[" + arch, t))
    log = os.path.join(VAULT, "log.md")
    if os.path.exists(log):
        with open(log, "a", encoding="utf-8", newline="") as f:
            f.write(f"\n## [{TODAY}] retire | {old}\nSuperseded by [[{new}]]; moved to [[{arch}]]; "
                    f"links repointed in {n} pages.{' ' + why if why else ''}\n")
    print(f"retired {old} -> {arch} (superseded by {new}); links repointed in {n} pages")


if __name__ == "__main__":
    main()
