from util import *
import itertools
# Additional expert-only service for irreplaceable cases. Gate autonomy completely.
# No retired master and no reserve means no later production here.
rows=list(csv.DictReader(open('study.csv')))
for g in range(3):
    for p in [.02,.1,.25,.5,.85]:
        def sample(a):return [x for x in rows if int(x['arm'])==a and int(x['regime'])==g and float(x['demandRate'])==p]
        if g==2:
            print('specialist',p,[(a,round(np.mean([float(x['net']) for x in sample(a)]),2)) for a in range(11)])
        if g==0 and p==.85:
            print('cash coverage',*[np.mean([float(x['postCash'])>=0 for x in b]) for b in [sample(7)[:64],sample(7)[64:]]])
