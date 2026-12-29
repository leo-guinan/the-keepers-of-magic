from util import *
from datetime import datetime,timezone,timedelta
r=np.random.default_rng(57005)
events=[];results=[];payouts=[]
for i in range(128):
    # Two possible roots. B is independently obtained and sometimes earlier to resolve.
    haveB=r.random()<.68
    aOK=r.random()<.72
    bOK=r.random()<.74
    seedA=int(r.integers(2,6))
    seedB=int(r.integers(3,7))
    def add(tag,t,who,kind,parents,detail):
        events.append(dict(story=i,event=f'{i}.{tag}',generation=t,syntheticUTC=(datetime(2000,1,1,tzinfo=timezone.utc)+timedelta(days=365*t+i)).isoformat(),role=who,
          kind=kind,depends=' '.join(f'{i}.{x}' for x in parents.split()),evidence=detail))
    add('obs',0,'observer','observation','','vibration before acceptance in trial '+str(i))
    add('A',0,'author-A','asked','obs','Does pre-acceptance vibration predict later wear?')
    add('T',1,'translator','reformulation','A','Compare spectral onset and service records')
    add('I',1,'sponsor','opened','T','one funded bench test')
    add('failure',1,'investigator','failed','I','wear record inconclusive')
    add('surprise',2,'investigator','observation','failure','phase drift also present in a reference clock')
    add('child',2,'investigator','asked','surprise','Can phase drift predict loss of synchronization?')
    if haveB:
        add('B',1,'author-B','independent rediscovery','','separate clock log, no access to A')
        add('IB',2,'other team','opened','B','independent synchronization test')
    ta=seedA+1 if aOK else 99
    tb=seedB if haveB and bOK else 99
    if ta<99:add('proofA',ta,'solver-A','resolved','child','clock drift test reproduced')
    else:add('missA',6,'solver-A','failed','child','no replicated effect')
    if haveB:add('proofB' if bOK else 'missB',seedB,'solver-B','resolved' if bOK else 'failed','IB','independent test result')
    t=min(ta,tb)
    if t<99:
        add('use',t+1,'beneficiary','discovery','proofA' if ta<=tb else 'proofB','unrelated relay scheduling fault resolved')
    def value(x):return max(0,8-x)
    both=value(t)
    a=value(ta);b=value(tb)
    results.append(dict(id=i,independent=int(haveB),benefit=both,removeA=both-b,removeB=both-a,firstUsed=int(ta<=tb and t<99),
        shareA=(a+both-b)/2,shareB=(b+both-a)/2))
    # Equal ex ante cap 1. Retain unspent credit.
    for policy in range(4):
        if policy==0:x,y=1/(1+haveB),int(haveB)/(1+haveB)
        elif not both:x,y=0.,0.
        elif policy==1:x,y=float(ta<=tb),float(tb<ta)
        elif policy==2:x,y=(a+both-b)/(2*both),(b+both-a)/(2*both)
        else:x,y=float(ta<=tb and t+1<=4),float(tb<ta and t+1<=5)
        assert x+y<=1+1e-8
        payouts.append(dict(id=i,policy=policy,A=x,B=y,unspent=1-x-y,noMarginal=x*(both==b)+y*(both==a)))
save('ancestry',sorted(events,key=lambda x:(x['story'],x['generation'])))
save('deletion',results)
report('credit',payouts,['policy'])
print('success',sum(x['benefit']>0 for x in results),'priority zero',sum(x['benefit']>0 and not x['removeA'] for x in results))
