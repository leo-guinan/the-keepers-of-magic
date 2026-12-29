set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
"$p" streams.py
"$p" audit.py
"$p" waiting.py >waiting.txt
"$p" checks.py >checks.txt
"$p" queue_review.py
shasum -a 256 -c evidence.sha256
