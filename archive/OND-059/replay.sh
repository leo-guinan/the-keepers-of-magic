set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
"$p" forecast.py
tail -n +2 lock | shasum -a 256 -c -
for f in inherit notebook incentives; do "$p" "$f.py"; done
"$p" relational.py >relational.txt
"$p" box.py >box.txt
"$p" stress.py >stress.txt
"$p" proof/review.py >proof/counts.txt
lean +leanprover/lean4:v4.36.0 proof/Obligations.lean >proof/check.txt
if grep -q sorryAx proof/check.txt; then exit 1; fi
"$p" -m json.tool contribution.json >/dev/null
shasum -a 256 -c evidence.sha256
