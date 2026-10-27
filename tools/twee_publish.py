#!/usr/bin/env python3
"""Publish a Twee 3 file as a playable SugarCube 2 HTML page.

This does what Twine 2's "Publish to File" does: it fills the story format's
HTML template with a <tw-storydata> block built from the passages.

    python tools/twee_publish.py story.twee story.html

The story format is tools/vendor/sugarcube-2.37.3-format.js (SugarCube 2 by
Thomas Michael Edwards, BSD 2-Clause). Pass --format to use another copy.
"""
import argparse, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_FORMAT = os.path.join(HERE, "vendor", "sugarcube-2.37.3-format.js")
HEAD = re.compile(r"^::\s*(.+?)\s*(\[[^\]]*\])?\s*(\{.*\})?\s*$")


def parse_twee(text):
    """Twee 3 passages: ':: Name [tags] {metadata}', then the body."""
    passages, cur = [], None
    for line in text.splitlines():
        m = HEAD.match(line) if line.startswith("::") else None
        if m:
            if cur:
                passages.append(cur)
            tags = m.group(2)[1:-1].split() if m.group(2) else []
            meta = json.loads(m.group(3)) if m.group(3) else {}
            cur = {"name": m.group(1).strip(), "tags": tags, "meta": meta, "lines": []}
        elif cur is not None:
            cur["lines"].append(line)
    if cur:
        passages.append(cur)
    for p in passages:
        p["content"] = "\n".join(p.pop("lines")).strip("\n")
    return passages


def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;").replace("'", "&#39;"))


def publish(twee_path, html_path, format_path=DEFAULT_FORMAT, creator="tools/twee_publish.py"):
    fmt_js = io.open(format_path, encoding="utf-8").read()
    fmt = json.loads(fmt_js[fmt_js.index("(") + 1: fmt_js.rindex(")")])
    passages = parse_twee(io.open(twee_path, encoding="utf-8").read())
    data, css, js, title, pdata = {}, "", "", "Story", []
    for p in passages:
        if p["name"] == "StoryTitle":
            title = p["content"].strip()
        elif p["name"] == "StoryData":
            data = json.loads(p["content"])
        elif "stylesheet" in p["tags"]:
            css += p["content"] + "\n"
        elif "script" in p["tags"]:
            js += p["content"] + "\n"
        else:
            pdata.append(p)
    start_pid, rows = 1, []
    for i, p in enumerate(pdata, 1):
        if p["name"] == data.get("start", "Start"):
            start_pid = i
        pos = p["meta"].get("position", "%d,%d" % (100 + 150 * ((i - 1) % 8), 100 + 150 * ((i - 1) // 8)))
        rows.append('<tw-passagedata pid="%d" name="%s" tags="%s" position="%s" size="100,100">%s</tw-passagedata>'
                    % (i, esc(p["name"]), esc(" ".join(p["tags"])), pos, esc(p["content"])))
    # <style> and <script> are raw-text elements, so their contents go in unescaped
    storydata = (
        '<tw-storydata name="%s" startnode="%d" creator="%s" creator-version="1" ifid="%s" zoom="1" '
        'format="SugarCube" format-version="%s" options="" hidden>' % (esc(title), start_pid, esc(creator), data.get("ifid", ""), fmt["version"])
        + '<style role="stylesheet" id="twine-user-stylesheet" type="text/twine-css">%s</style>' % css.replace("</style", "<\\/style")
        + '<script role="script" id="twine-user-script" type="text/twine-javascript">%s</script>' % js.replace("</script", "<\\/script")
        + "".join(rows) + "</tw-storydata>")
    html = fmt["source"].replace("{{STORY_NAME}}", esc(title)).replace("{{STORY_DATA}}", storydata)
    io.open(html_path, "w", encoding="utf-8", newline="\n").write(html)
    return len(pdata)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("twee")
    ap.add_argument("html")
    ap.add_argument("--format", default=DEFAULT_FORMAT)
    a = ap.parse_args()
    n = publish(a.twee, a.html, a.format)
    print("published %d passages to %s" % (n, a.html))
