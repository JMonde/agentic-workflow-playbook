#!/usr/bin/env bash
# Pre-submit gate template: never click Submit until this exits 0.
set -euo pipefail

PDF="${1:-<PATH_TO_CV_OUTPUT_PDF>}"
NOTES="${2:-<PATH_TO_APPLICATIONS_FOLDER>}"
URL="${3:?pass the canonical job URL}"

test -s "$PDF" || { echo "FAIL: CV PDF missing or empty"; exit 1; }
grep -rqF "URL: $URL" "$NOTES" || { echo "FAIL: no vault note for $URL"; exit 1; }

NOTE="$(grep -rlF "URL: $URL" "$NOTES" | head -n1)"
grep -qE '^CVJson: .+.json$' "$NOTE" || { echo "FAIL: CVJson missing in note"; exit 1; }
grep -qE '^CVPDF: .+.pdf$' "$NOTE" || { echo "FAIL: CVPDF missing in note"; exit 1; }
grep -qE '^SalaryEstimated: (true|false)$' "$NOTE" || { echo "FAIL: SalaryEstimated missing"; exit 1; }

echo "OK: PDF present and note fields complete; still verify required form fields in the browser snapshot."
