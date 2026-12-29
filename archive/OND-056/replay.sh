set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
for module in access funding dividend; do "$p" "$module.py"; done
"$p" controls.py > controls.txt
"$p" -m json.tool inquiry.json >/dev/null
shasum -a 256 -c evidence.sha256
