from util import *
from collections import deque
r=np.random.default_rng(56003)
rows=[];events=[];edges=[]
for i in range(128):
    seed=r.integers(14,46,12)
    source=r.integers(0,8,12)
    # participant 0-3 resource-poor, 4-7 secure
    potential,signal,outcome,amount,free=r.random((5,12,8))
    for rate in [0,1,2,5,10,20,50,99]:
      for dest in range(3):
        wallet=[deque() for _ in range(9)]
        release=[[] for _ in range(17)]
        total=0;verified=0;recycled=0;projects=0;nextday=0;poor=0;failed=0;dormant=0
        key=f'{i}-{rate}-{dest}'
        def available(z):return sum(v for _,v in wallet[z])
        for t in range(12):
            release[t].append((f'base{t}',source[t],seed[t]))
            for parent,owner,value in release[t]:
                fraction=rate if rate!=99 else (20 if sum(map(available,range(9)))<330 else 2)
                cash=int(value)*fraction
                z=owner if dest==0 else 8 if dest==1 else int(np.argmax(np.where(np.arange(8)==owner,-1,.55*potential[t]+.45*signal[t]+.14*(np.arange(8)<4))))
                if cash:wallet[z].append([parent,cash])
                total+=cash
                if not parent.startswith('base'):
                    verified+=value
                    recycled+=cash
                    nextday+=cash>=330
                events.append(dict(key=key,period=t,event='receipt',item=parent,owner=owner,recipient=z,value=value,cents=cash))
            order=np.argsort(-(.55*potential[t]+.45*signal[t]))
            for w in order:
                z=8 if dest==1 else w
                if available(z)<330 or free[t,w]<.25:continue
                name=f'Q{t}.{w}';due=330
                while due:
                    parent,cash=wallet[z].popleft()
                    used=min(cash,due);due-=used
                    edges.append(dict(key=key,parent=parent,child=name,cents=used))
                    if cash>used:wallet[z].appendleft([parent,cash-used])
                projects+=1;poor+=w<4
                p=potential[t,w]
                kind='failure' if outcome[t,w]>p else 'instrument' if p>.82 else 'dormant' if p<.55 else 'discovery'
                failed+=kind=='failure';dormant+=kind=='dormant'
                v=0 if kind=='failure' else int(6+24*amount[t,w])
                lag=4 if kind=='dormant' else 2 if kind=='instrument' else 1
                if v:release[t+lag].append((name,w,v))
                events.append(dict(key=key,period=t,event=kind,item=name,owner=w,recipient=w,value=v,cents=-330))
        balance=sum(map(available,range(9)))
        assert total==balance+330*projects
        rows.append(dict(id=i,rate=rate,destination=dest,projects=projects,poor=poor,failed=failed,dormant=dormant,
          diverted=(total-recycled)/100,verified=verified,recycled=recycled/100,selfFunding=nextday,
          closing=balance/100,net=verified-3.3*projects))
report('dividend',rows,['rate','destination'])
save('events',events);save('lineage',edges)
