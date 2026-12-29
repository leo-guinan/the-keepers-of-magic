from common import *
r=np.random.default_rng(52003)
rows=[]
for common in [0,.2]:
    for i in range(128):
        n=100
        def u():return r.random(n)
        good=u()<.67
        local=good^(u()<.045)
        shock=(r.random(10)<common).repeat(10)
        witnesses=[(good^(u()<.095))|shock for j in range(3)]
        report0=witnesses[0]
        high=u()<.18
        for a in range(8):
            # Costs per submitted claim, plus independent checks of issuers
            audit=[np.ones(n,bool),np.zeros(n,bool),np.zeros(n,bool),shock&(u()<.72),u()<.22,high,np.zeros(n,bool),np.ones(n,bool)][a]
            evidence=[local,report0,witnesses[0]&witnesses[1],report0,report0,report0,np.sum(witnesses,0)>=2,good^(u()<.075)][a]
            permit=np.where(audit&bool(a!=7),local,evidence)
            tiers=[0,2,3,2,1,2,1,0][a]
            chain=tiers*10*1.1
            issue=[0,12,24,20,12,17,36,0][a]
            checks=audit.sum()*(.62 if a==7 else 1.2)
            exposure=np.where(high,20.,3.)*(.2 if a==7 else 1)
            harm=exposure[permit&~good].sum()
            reject=(~permit&good).sum()
            rows.append(dict(common=common,id=i,arm=a,issuer=issue,chain=chain,audit=checks,fa=(permit&~good).sum(),
              fr=reject,harm=harm,guarantee=harm*.65*(a==5),burden=chain+issue+checks+harm+3*reject))
report('chain',rows,['common','arm'])
