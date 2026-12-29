set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
for f in search summarize play test_event; do "$p" "$f.py"; done
"$p" portfolio.py > portfolio.txt
"$p" combine.py > examples.txt
shasum -a 256 -c evidence.sha256
