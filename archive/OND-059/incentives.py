from util import *
r=np.random.default_rng(59003)
n=128
u=lambda:r.random((n,64))
cost=.2+u()
quality=u()
adopt=u()
split=u()
opportunity=quality>.18
verified=quality>adopt
rows=[];tests=[]
for a in range(5):
    # personal baseline, per elimination, subsequent use, lineage, capped preregistered receipt
    expected=[0,.28,.9*quality,.8*quality**2,.44][a]
    attempt=cost<.28+expected
    useful=attempt&verified&opportunity
    extra=np.where((.11+.23*split)<[0,.28,0,0,0][a],1+(quality*14).astype(int),0)
    # fabricated branches may be submitted without a genuine attempt
    units=extra+attempt
    pay=[0*cost,.28*units,.9*useful,.8*(useful&(quality>.6)),.44*attempt][a]
    metrics=dict(attempts=attempt.sum(1),claims=units.sum(1),artificial=extra.sum(1),useful=useful.sum(1),
        payouts=pay.sum(1),net=(useful*2-cost*attempt-.12*units-extra*(.11+.23*split)).sum(1))
    if a==0:baseline=metrics
    if a in [1,2]:
        for key in ['useful','artificial']:
            for b,h in enumerate(np.split(metrics[key]-baseline[key],2)):
                se=h.std(ddof=1)/8
                tests.append(dict(arm=a,key=key,half=b,delta=h.mean(),se=se,passed=h.mean()>2.7*se if key=='useful' else h.mean()<=0))
    rows.extend(dict(id=j,arm=a,**{k:v[j] for k,v in metrics.items()}) for j in range(n))
report('incentives',rows,['arm']);save('H7',tests)
