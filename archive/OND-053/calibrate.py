from pathlib import Path
# Identical mechanisms with fresh random draws. Keep only calibration prices' inputs.
src=Path('combine.py').read_text().replace('53001','53999').split("report('oracle'")[0]
exec(src)
save('calibration',[{k:x[k] for k in ('setting','arm','id','accepted')} for x in rows])
