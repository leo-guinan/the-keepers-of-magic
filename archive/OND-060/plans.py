from util import *
r=np.random.default_rng(600)
# rows partitioned into independent historical, calibration and trial cohorts
rows=[]
for cohort in ['history','calibration','trial']:
 for b in range(128):
  for c,s,k in np.ndindex(3,6,2):
   n=int(r.integers(18,31))
   spent=[0,0,0,1,3,17][s]
   rows.append(dict(cohort=cohort,block=b,level=c+1,stage=s,price=k,
    requirement=['compute','diagnose','design'][c],known=spent,method='sequential',steps=n,
    allocated=[0,0,4,8,12,18][s],sunk=spent,expected_end=n-spent,
    alternative='shortcut or stop',intent=max(0,n-spent+round(r.normal(0,4))),
    early=int(r.integers(2)),preference=r.random(),budget=40))
save('prior',rows)
