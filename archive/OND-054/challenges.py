from util import *
r=np.random.default_rng(54002)
rows=[]
types='key ambiguity impossible incomplete assumption alternative drift translation'.split()
for i in range(128):
    n=800
    def u():return r.random(n)
    k=np.arange(n)%8
    policy=r.integers(4,size=n)
    wrong=u()<.25
    capable=u()<.72
    knows=wrong&capable&(u()<.8)
    eliminated=wrong&capable&(u()<np.array([.9,.55,.92,.2,.87,.96,.62,.66])[k])
    seen=knows&(u()<np.where(eliminated,.6,.98))
    # Random outside cost and risk. Strategic claims respond to expected reward.
    cost=u()+.15
    honest=seen|(u()<.025)
    belief=np.where(honest,.85,.08)
    payoff=np.choose(policy,[.52,0,-.4,1.05*belief])
    interested=honest|(u()<.23)
    file=interested&(cost<.38*honest+payoff)
    review=file&(policy!=1)
    votes=sum((u()<np.where(wrong,.93,.08)).astype(int) for _ in range(3))
    upheld=review&(votes>=2)
    corrected=wrong&upheld
    future=r.binomial(12,.42,n)
    avoided=future*corrected
    new=future*(upheld&~wrong)
    cash=np.where(policy==0,file*.52,np.where(policy==3,upheld*1.05,-.4*file*(policy==2)))
    for p in range(4):
        for category in range(-1,8):
            m=(policy==p)&((k==category)|(category==-1))
            def total(x):return x[m].sum()
            rows.append(dict(id=i,policy=p,kind='all' if category<0 else types[category],cases=m.sum(),errors=total(wrong),
                able=total(knows),eliminated=total(knows&eliminated),silent=total(knows&~file),filed=total(file),
                strategic=total(file&~honest),unneeded=total(review&~wrong),corrected=total(corrected),prevented=total(avoided),
                introduced=total(new),cash=total(cash),cost=total(file*cost+.48*review+.33*upheld)))
report('challenges',rows,['policy','kind'])
