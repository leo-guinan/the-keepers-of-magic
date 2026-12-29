set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
gzip -dc ../OND-050/appointments.csv.gz | shasum -a 256 | cmp - ../OND-050/ledger.digest
"$p" network.py > historical.txt
"$p" policies.py
"$p" activation.py > activation.txt
"$p" waiting.py
shasum -a 256 -c evidence.sha256
