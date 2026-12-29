set -eu
cd "$(dirname "$0")"
p=${PYTHON:-$PWD/../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
tmp=$(mktemp -d)
cp *.py "$tmp/"
(cd "$tmp"; for f in decide apprentices futures sensitivity audit; do "$p" "$f.py"; done)
for f in *.csv; do cmp "$f" "$tmp/$f"; done
shasum -a 256 -c evidence.sha256
