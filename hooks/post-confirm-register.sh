#!/usr/bin/env bash
# After a confirmation page/email exists, register status in the canonical note.
# Usage: post-confirm-register.sh <canonical_url> <confirmation_url> [YYYY-MM-DD]
set -euo pipefail

URL="${1:?canonical job URL}"
CONF="${2:?confirmation URL}"
DATE="${3:-$(date +%F)}"
NOTES="${NOTES:-<PATH_TO_APPLICATIONS_FOLDER>}"

NOTE="$(grep -rlF "URL: $URL" "$NOTES" | head -n1)"
test -n "$NOTE" || { echo "FAIL: note not found"; exit 1; }

python - "$NOTE" "$CONF" "$DATE" <<'PY'
import re, sys
path, conf, date = sys.argv[1:4]
txt = open(path, encoding="utf-8").read()
def put(key, val):
    global txt
    if re.search(r"(?m)^" + re.escape(key) + r":.*$", txt):
        txt = re.sub(r"(?m)^" + re.escape(key) + r":.*$", f"{key}: {val}", txt, count=1)
    else:
        txt = re.sub(r"(?m)^---\s*$", f"---\n{key}: {val}", txt, count=1)
put("Status", "Applied")
put("Applied", date)
line = f"- Confirmación: {conf}"
if line not in txt:
    txt = txt.rstrip() + "\n" + line + "\n"
open(path, "w", encoding="utf-8", newline="\n").write(txt)
PY
echo "Registered Applied in $NOTE"
