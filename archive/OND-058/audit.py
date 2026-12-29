from registry import *
rows=[]
for a in range(12):
    ready,notice,open_,resolve,apply=clocks[str(a)]
    seen=notice<99
    assert (notice[seen]>=ready[seen]).all() and (open_>=notice).all() and (resolve>=open_).all() and (apply>=resolve).all()
    valid=(ready<end)&(ready<32)
    lag=(notice-ready)[seen]
    rows.append(dict(arm=a,n=valid.sum(),detected=seen.sum(),miss=(valid&~seen).sum(),mean=lag.mean(),
        median=np.median(lag),p90=np.quantile(lag,.9),censoredExposure=(np.minimum(np.minimum(end,notice),32)-ready)[valid].sum()/valid.sum(),
        queue=(open_-notice)[open_<99].mean()))
save('latency',rows)
rows=[]
original=known.copy()
for quality in ['observed','complete','missing']:
    known[:]=original if quality=='observed' else quality=='complete'
    for a in [5,6,10]:
        for cap in [1,2,4]:
            d,_=run(a,capacity=cap)
            rows.append(dict(description=quality,arm=a,cap=cap,**{k:v.mean() for k,v in d.items()}))
save('stress',rows)
known[:]=original
# snapshot before assignments at period 16
rows=[]
for a in (0,1,5,6,9,10):
    ready,notice,opened,_,_=clocks[str(a)]
    alive=(ready<=16)&(end>16)&(opened>=16)
    hidden=alive&(notice>16)
    screened=(q<=16)&(end>16)&(opened>=16)
    rows.append(dict(arm=a,pending=alive.sum(),hidden=hidden.sum(),age=(16-ready)[hidden].mean() if hidden.any() else '',reviewAll=screened.sum()*.042))
save('snapshot',rows)
