from study import *
rows=[]
for g in range(3):
    due,c,m,h,shock=world(50002,128,g)
    pv=price(g).sum(0)[None,:]
    r=np.random.default_rng(50800+g)
    revenue=r.lognormal(-.18,.6,(128,1,24))*(1-.8*shock)
    renew=r.random((128,8,3))<.8
    for a in range(9):
        # 7 is a separate stressed-capital diagnostic
        balance=np.zeros((128,8))
        pooled=a==3
        initial=[0,1,0,1,0,1,1,1.5,0][a]
        balance+=pv*initial
        funds=balance.sum(1)
        missed=np.zeros(128);expired=missed.copy();paid=missed.copy();lost=missed.copy()
        active=np.ones_like(balance,bool)
        for j in range(24):
            if a==6 and j and j%6==0:active&=renew[:,:,j//6-1]
            balance*=1.03
            flow=pv/disc.sum()*(1 if a==2 else revenue[:,:,j]/(1-.8*[.01,.14,.025][g]) if a==4 else revenue[:,:,j]*disc.sum()/(revenue@disc).mean() if a==8 else 0)
            balance+=flow
            funds=funds+flow.sum(1)*disc[j]
            # depletion during shocks, plus succession leakage without portable account
            loss=balance*(.05*shock[:,:,j]+.08*(j in (6,12,18) and a!=5))
            lost+=loss.sum(1)*disc[j]
            balance-=loss
            bill=(c[:,:,j]+m[:,:,j]+h[:,:,j])*active
            if pooled:
                bal=balance.sum(1,keepdims=True)
                fraction=np.minimum(1,bal/np.maximum(1e-12,bill.sum(1,keepdims=True)))
                balance=np.broadcast_to((bal-fraction*bill.sum(1,keepdims=True))/8,balance.shape).copy()
            else:
                fraction=np.minimum(1,balance/np.maximum(1e-12,bill))
                balance-=bill*fraction
            paid+=(bill*fraction).sum(1)*disc[j]
            missed+=(due[:,:,j]*active*(1-fraction)).sum(1)
            expired+=(due[:,:,j]*~active).sum(1)
        end=balance.sum(1)*disc[-1]
        assert np.allclose(funds,paid+lost+end)
        for i in range(128):
            n=due[i].sum()
            rows.append(dict(regime=g,arm=a,id=i,promised=3.2+pv.sum(),actual=3.2+((c[i]+m[i]+h[i])@disc).sum(),
             funded=3.2+funds[i],paid=3.2+paid[i],depleted=lost[i],remaining=end[i],coverage=1-(missed[i]+expired[i])/n,
             expired=expired[i],intact=int(missed[i]+expired[i]<1e-7)))
table('finance',rows,['regime','arm'])
