from util import *
r=np.random.default_rng(53002)
rows=[]
for i in range(128):
    n=24
    base=r.uniform(.15,.8,n)
    passdraw=r.random((12,n))
    check=r.random((12,n))
    demand=r.random((12,n))
    strength=r.random(n)
    train=r.random(n)
    for g,p in enumerate([.15,.85]):
        for a in range(7):
            hours=[0,1,2,3,4,3,4][a]
            skill=base.copy()
            leaders=[]; nextStudent=1
            master=12-hours
            current=0
            for t in range(12):
                if t==0:
                    count=[0,6,1,4,0,0,1][a]
                    skill[:count]+=[0,.07,.35,.18,0,0,.26][a]
                    if a==6 and strength[0]<skill[0]*.84:leaders.append(0)
                if a==4 and t<6:skill[4*t:4*t+4]+=.09
                if a==5:skill=np.minimum(1,skill+.008)
                occupied=np.zeros(n,bool)
                if a==6 and leaders and t>0:
                    # one teaching hour replaces one independent production hour
                    for tutor in leaders.copy():
                        if nextStudent==n:break
                        j=nextStudent
                        nextStudent+=1
                        occupied[tutor]=True
                        skill[j]+=.22
                        if train[j]<.62*skill[j]:leaders.append(j)
                good=(passdraw[t]<skill)&(check[t]<(.98 if a==5 else .93))&~occupied
                current+=(good&(demand[t]<p)).sum()
                if a==0:
                    if t==0:baseline=[]
                    baseline.append(current)
                if t in (3,11):
                    added=current-baseline[t]
                    rows.append(dict(id=i,demand=g,arm=a,horizon=t+1,invest=hours,direct=t+1-hours,independent=current,added=added,
                        multiplier=added/hours if hours else float('nan'),netHours=added-hours,supervisors=len(leaders)))
report('masters',rows,['demand','arm','horizon'])
