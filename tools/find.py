"""Query pages by frontmatter (and optionally text), so a session asks instead of loading a catalogue.

    python tools/find.py type=concept domains=narrative status!=stub [--text "regex"] [--archive] [--root <game repo>]

Each filter is key=value (the field contains value; lists match any item), key!=value, or key? (the field exists).
Prints one line per page: slug | title | status.
"""
import re, sys
from vaultlib import pages, read, split_frontmatter, fm_value


def main():
    args = sys.argv[1:]
    if "--root" in args:
        i = args.index("--root"); del args[i:i + 2]
    text = None
    if "--text" in args:
        i = args.index("--text"); text = re.compile(args[i + 1], re.I); del args[i:i + 2]
    archive = "--archive" in args
    args = [a for a in args if a != "--archive"]
    filters = []
    for a in args:
        m = re.match(r"^([\w-]+)(!=|=|\?)(.*)$", a)
        if not m:
            sys.exit(__doc__)
        filters.append(m.groups())
    hits = 0
    for slug, path in pages(include_archive=archive):
        t = read(path)
        fm, body = split_frontmatter(t)
        ok = True
        for key, op, val in filters:
            v = fm_value(fm, key)
            if op == "?":
                ok = v is not None
            elif op == "=":
                ok = v is not None and val.lower() in v.lower()
            else:
                ok = v is None or val.lower() not in v.lower()
            if not ok:
                break
        if ok and text and not text.search(body):
            ok = False
        if ok:
            hits += 1
            print(f"{slug} | {fm_value(fm, 'title') or ''} | {fm_value(fm, 'status') or ''}")
    print(f"({hits} pages)", file=sys.stderr)


if __name__ == "__main__":
    main()
