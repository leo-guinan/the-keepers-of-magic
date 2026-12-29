set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
for f in audit study robustness challenges latency interfaces; do "$p" "$f.py"; done
"$p" stress.py > stress.txt
"$p" event.py > event.txt
"$p" -I keeper.py ../OND-051 >> event.txt
shasum -a 256 -c evidence.sha256
