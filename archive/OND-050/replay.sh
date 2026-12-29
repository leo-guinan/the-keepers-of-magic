set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
tail -n +2 freeze | shasum -a 256 -c -
for file in study finance stewards bridge; do "$p" "$file.py"; done
"$p" audit.py > audit.txt
"$p" separation.py > factors.txt
gzip -dc appointments.csv.gz | shasum -a 256 > ledger.digest
shasum -a 256 -c evidence.sha256
