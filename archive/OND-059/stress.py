from util import *
from pathlib import Path
# Shadow price: how many independently corroborated uses are needed per historical receipt?
p=Path('inherit.py').read_text().split('rows=[];D=[]')[0]
exec(p)
print('joint eligibility',sum((byq(np.ones(n))>=2)&eligible),'multi',sum(byq(np.ones(n))>=2))
print('A9 realization RMSE',*[np.sqrt(np.mean((run(9)[1]-col(x))**2)) for x in ['estimate','blind']])
for a in (1,6,8,9):
    d,record=run(a)
    print(a,'zero uses',sum(record==0),'net',d['net'].mean(),'strict ledger', (d['net']-d['creation']-d['displaced']).mean())
for factor in (0,.12,.25,.5,1.):
    original=need.copy()
    need=original&(use<col('need')[:,None]*factor)
    d,_=run(9)
    need=original
    print('use fraction',factor,d['fullNet'].mean())
# Equal fixed purse with submitted claims and collusive evidence stress
from itertools import product
r=np.random.default_rng(59003)
cost=.2+r.random((128,64));quality=r.random((128,64));adopt=r.random((128,64));split=r.random((128,64))
useful=(quality>.18)&(quality>adopt)
rows=[]
for mode,leak in product(['piece','work'],[0,.1,.3,.6]):
    for payout in np.arange(0,1.51,.01):
        attempts=cost<.28+payout*(quality if mode=='work' else 1)
        rate=payout*(leak if mode=='work' else 1)
        extra=(.11+.23*split<rate)*(1+(quality*14).astype(int))
        genuine=attempts&useful
        payment=payout*(genuine if mode=='work' else attempts)+rate*extra
        rows.append(dict(mode=mode,leak=leak,price=payout,paid=payment.sum()/128,extra=extra.sum()/128,valid=genuine.sum()/128))
save('gaming',rows)
for mode in ['piece','work']:
    for leak in [0,.3,.6]:
        print(min((x for x in rows if x['mode']==mode and x['leak']==leak),key=lambda x:abs(x['paid']-19.37)))
