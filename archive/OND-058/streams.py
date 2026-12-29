from util import *
r=np.random.default_rng(58002)
n=128*48
o,q,k=r.integers(0,20,(3,n))
loc=r.integers(0,4,(3,n))
permission,match,replicable,issuer,quality=r.random((5,n))
delay=r.integers(1,7,n)
expiry=q+r.integers(5,18,n)
rows=[];stats=[]
for stress in (0,1):
    e=o if not stress else q
    tech=k if not stress else q
    inst=loc if not stress else np.broadcast_to(np.arange(3)[:,None],loc.shape)
    separate=inst[0]!=inst[1]
    remote=inst[2]!=inst[1]
    feasible=np.maximum.reduce([e,q,tech])
    order=np.array(['tie' if len(set(x))<3 else ''.join('OQK'[j] for j in np.argsort(x)) for x in zip(e,q,tech)])
    for a in range(6):
        # Conventional local discovery of a technique versus federated indexing.
        indexed=a in (3,4,5)
        aware=np.maximum(q,tech)+remote*np.where(indexed,1,4)
        access=(permission<np.where(separate,.78,1))&(issuer<np.where(remote,.91,1))
        archive=feasible+delay
        if a==1:archive=np.where(e<=q,np.maximum(q,aware)+1,99)
        elif a==2:archive=np.maximum(feasible,aware)+delay+separate*2
        else:archive=np.maximum(feasible,aware)+(match>.77)*2
        hit=(match<(.93 if indexed else .8))&access
        if a==0:hit[:]=False
        found=np.where(hit,archive,99)
        start=aware+np.where(a==4,2,0)
        create=(a==0)|(a==5)|((a==4)&(found>start))
        create=create&(start<expiry)
        fresh=np.where(create&(replicable<.86)&(~remote|(issuer<.91)),start+3,99)
        when=np.minimum(found,fresh)
        timely=(when<expiry)&(quality<.96)
        setup=.45*indexed+.08*remote
        lookup=(.15+.06*(np.maximum(0,np.minimum(when,expiry)-q)))*(a!=0)
        checks=.22*(a!=0)+.16*(when<expiry)
        acquisition=2.1*create
        cost=setup+lookup+checks+acquisition
        net=timely*6-cost
        metrics=dict(eligible=feasible<expiry,detected=when<expiry,timely=timely,
            waiting=np.minimum(when,expiry)-q,archive=timely&(found<=fresh),new=timely&(fresh<found),
            setup=setup,lookup=lookup,checks=checks,acquisition=acquisition,cost=cost,net=net)
        for label,mask in [('all',np.ones(n,bool)),('preexisting',(e<=q)&(tech<=q))]+[(j,order==j) for j in np.unique(order)]:
            stats.append(dict(stress=stress,arm=a,order=label,n=mask.sum(),**{key:v[mask].mean() for key,v in metrics.items()}))
        for j in range(128):
            rows.append(dict(stress=stress,arm=a,id=j,**{key:v.reshape(128,48)[j].mean() for key,v in metrics.items()}))
        if a==0:raw=[e,q,tech,*inst,expiry,feasible]
        raw.extend([found,fresh,timely,net])
    np.savez_compressed('stream'+str(stress),records=np.array(raw))
save('streamOrders',stats);save('panels',rows)
