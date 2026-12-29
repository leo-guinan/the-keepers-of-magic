set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
for module in transitions independent recognition chain hours; do "$p" "$module.py"; done
"$p" -m json.tool records.json >/dev/null
shasum -a 256 -c evidence.sha256
