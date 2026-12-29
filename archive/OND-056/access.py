from util import *
from itertools import product
r=np.random.default_rng(56002)
labels='reserve obligations time volatile failure instruments ownership mentor'.split()
grid=np.array(list(product([0,3,12],[0,1],[1,2,3],[0,1],[0,1],[0,1,2],[0,.5,1],[0,1,2])))
n=len(grid)
# randomize economic endowments across exchangeable twins within each history
grid=grid[r.permutation(n)]
R,O,T,V,F,I,W,M=grid.T
draw=r.random((128,12,7))
stats=[];history=[];tests=[]
for paid in (0,1):
    cash=np.tile(R,(128,1))
    rep=cash*0
    ledger={}
    for t in range(12):
        income,success,completion,disclose,invite,amount,access=draw[:,t,:,None].transpose(1,0,2)
        cash+=1.65+V*(income-.5)*3.3-.55-1.05*O+paid*.64
        invitation=invite<np.minimum(.93,.07+.14*rep)
        cash+=invitation*.45
        price=.82+.28*(I==0)+.13*(I==1)
        available=(I==2)|((I==1)&(access<.8))|((I==0)&(access<.22))|invitation
        # Everyone sees one identical question per generation.
        pursue=available&(cash>=price+F*1.2)&((T>=2)|invitation|(M==2))
        abandon=pursue&(completion<.24-.08*M+.09*(T==1))
        found=pursue&~abandon&(success<.55)
        shown=found&(disclose<.60+.17*W+.09*(M>0))
        value=found*(2+6*amount)
        cash-=price*pursue+(pursue&~found)*(.18+1.25*F)
        cash+=.24*value*W
        rep=.85*rep+shown
        metrics=dict(identified=np.ones_like(cash),pursued=pursue,abandoned=abandon,completed=found,disclosed=shown,
          invited=invitation,contribution=value,visible=value*shown,burden=price*pursue+(pursue&~found)*(.18+1.25*F))
        for k,x in metrics.items():ledger[k]=ledger.get(k,0.)+x
        for group,m in [('all',R>=0),('none',R==0),('substantial',R==12)]:
            history.append(dict(dividend=paid,generation=t+1,group=group,**{k:x[:,m].mean() for k,x in metrics.items()},reputation=rep[:,m].mean(),cash=cash[:,m].mean()))
    ledger.update(reputation=rep,cash=cash)
    np.savez_compressed(f'twins{paid}.npz',grid=grid,draw=draw,**ledger)
    for z,f in enumerate(labels):
        for level in np.unique(grid[:,z]):
            m=grid[:,z]==level
            stats.append(dict(dividend=paid,factor=f,level=level,**{k:x[:,m].mean() for k,x in ledger.items()}))
    for name,m in [('low',(R==0)&(O==1)&(T==1)),('high',(R==12)&(O==0)&(T==3))]:
        stats.append(dict(dividend=paid,factor=name,level=-1,**{k:x[:,m].mean() for k,x in ledger.items()}))
    current=ledger['pursued'][:,R==0].mean(1)
    if not paid:baseline=current
    else:
        for i,y in enumerate(np.split(current-baseline,2)):
            se=y.std(ddof=1)/8
            tests.append(dict(block=i,delta=y.mean(),se=se,passed=y.mean()>2.7*se))
save('H5',tests);save('factors',stats);save('history',history)
