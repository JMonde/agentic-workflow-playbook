"""Update an Obsidian application note found by its canonical URL.

Use this instead of maintaining a hand-written table: the base view is generated
from the notes, so changing a single note is the single source of truth.
"""
import glob, json, os, re, sys

APPDIR = os.environ.get("APPDIR", "<PATH_TO_APPLICATIONS_FOLDER>")


def find_note(url):
    for p in glob.glob(os.path.join(APPDIR, "*.md")):
        with open(p, encoding="utf-8") as f:
            txt = f.read()
        if re.search(r"(?m)^URL:\s*" + re.escape(url) + r"\s*$", txt):
            return p, txt
    return None, None


def set_field(txt, key, value):
    esc = re.escape(key)
    if re.search(r"(?m)^" + esc + r":.*$", txt):
        return re.sub(r"(?m)^" + esc + r":.*$", f"{key}: {value}", txt, count=1)
    return re.sub(r"(?m)^---\s*$", f"---\n{key}: {value}", txt, count=1)


def update(url, fields, body_lines=None):
    path, txt = find_note(url)
    if not path:
        return {"error": "note not found", "url": url}
    for k, v in fields.items():
        if v is not None:
            txt = set_field(txt, k, str(v))
    for line in (body_lines or []):
        if line not in txt:
            txt = txt.rstrip() + "\n" + line + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)
    return {"path": path, "fields": fields}


if __name__ == "__main__":
    arg = sys.argv[1]
    data = json.loads(open(arg, encoding="utf-8").read() if os.path.exists(arg) else arg)
    items = data if isinstance(data, list) else [data]
    for d in items:
        print(json.dumps(update(d["url"], d.get("fields", {}), d.get("body_lines")), ensure_ascii=False))
