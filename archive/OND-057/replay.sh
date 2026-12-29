set -eu
cd "$(dirname "$0")"
p=${PYTHON:-../.local/vqc/.venv/bin/python}
verify(){ tail -n +2 "$1" | shasum -a 256 -c -; }
verify freeze
"$p" prepare.py
verify prepilot
for module in pilot communication supply; do "$p" "$module.py"; done
verify lock
"$p" evaluate.py
"$p" ancestry.py > ancestry.txt
"$p" sensitivity.py > sensitivity.txt
verify extension.freeze
"$p" translation.py
"$p" question.py
"$p" receipts.py
shasum -a 256 -c evidence.sha256
