import numpy as np,csv
def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
def table(name,rows,keys):
    save(name,rows)
    groups={}
    for x in rows:groups.setdefault(tuple(x[k] for k in keys),[]).append(x)
    save(name+'Means',[dict(zip(keys,key),**{k:np.mean([x[k] for x in group]) for k in group[0] if k not in keys+['id']}) for key,group in groups.items()])
names='preservation verification maintenance protection compensation correction education reactivation'.split()
proof='restore-copy applicability-retest repair-test permission-audit receipt corrected-replay teach-back restart-drill'.split()
t=np.arange(1,25)
disc=1.03**-t.astype(float)
unit=np.array([1,1.3,2,1.4,1,3,1.6,4])
def world(seed,n,g):
    r=np.random.default_rng(seed+100*g)
    shape=(n,8,24)
    crisis=r.random((n,1,24))< [.01,.14,.025][g]
    live=np.broadcast_to(t<=np.array([24,18,24,24,12,24,18,24])[:,None],shape).copy()
    live[:,5,:9]=False
    demand=(r.random(shape)<np.array([.35,.22,.13,.28,.25,.07,.14,.06])[:,None])|crisis
    if g==2:demand|=r.random(shape)<.85
    due=demand&live
    cost=due*unit[None,:,None]*r.lognormal(-.08,.4,shape)*(1+1.4*crisis)
    monitor=.055*live
    move=.24*live*((t%6==1)&(t>1))
    return due,cost,monitor,move,crisis
def price(g):
    _,c,m,h,_=world(50001,2048,g)
    return np.stack([(x@disc).mean(0) for x in (m,c,h)])
if __name__=='__main__':
    save('prices',[dict(regime=g,duty=names[k],creation=.4,monitor=a,fulfill=b,transfer=c,total=.4+a+b+c) for g in range(3) for k,(a,b,c) in enumerate(price(g).T)])
