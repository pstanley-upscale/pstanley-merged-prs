#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp)"
gh api --paginate "search/issues?q=author:pstanley-upscale+is:pr+is:merged&per_page=100&sort=updated&order=desc" \
  --jq '.items[] | [.repository_url, (.number|tostring), .title, .closed_at, .html_url] | @tsv' \
  | sed 's|https://api.github.com/repos/||' > "$TMP"
python3 "$ROOT/scripts/rebuild_from_tsv.py" "$TMP" "$ROOT"
rm -f "$TMP"
