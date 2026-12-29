set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
tail -n +2 lock | shasum -a 256 -c -
for script in plans experiment lost tests supplement; do "$p" "$script.py"; done
shasum -a 256 -c evidence.sha256
