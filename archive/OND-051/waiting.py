from network import *
rng=np.random.default_rng(51100)
rows=[]
for i in range(384):
    start=int(rng.integers(1,8))
    duration=rng.integers(1,5,8)
    urgent=rng.random(8)<.42
    backup=rng.random(8)<.62
    for mode in range(11):
        production=skillgain=late=handoffs=finished=wasted=0
        counts=[0]*7
        t=0
        while t<start:
            a=mode if mode<7 else 2 if mode==7 or urgent[t] else [0,1,3,4,5,6][(i+t)%6]
            if mode==10 and a==2 and duration[t]>1 and not backup[t]:a=6
            if a!=2:
                production+=[0,1,0,.2,.45,.7,.15][a]
                skillgain+=[.06,.025,0,.09,.05,.045,.08][a]
                counts[a]+=1;t+=1
                continue
            need=duration[t]
            available=min(need,start-t)
            counts[2]+=available
            if available==need:finished+=1
            elif mode==7:
                late=need-available
                finished+=1
            elif mode>=9 and backup[t]:handoffs+=1;finished+=1
            else:wasted+=available
            if finished>0 and (available==need or mode==7 or (mode>=9 and backup[t])):
                production+=(4 if urgent[t] else 2)-(need-available)*1.1
            skillgain+=.04*available
            t+=available
        future=(12-start-late)*(1+skillgain)-1.5*late
        assert sum(counts)==start
        rows.append([i,mode,start,*counts,late,handoffs,finished,wasted,production,future,production+future-.45*handoffs])
keys='id mode gap rest creative steward apprenticeship research teaching preparation late transfers finished wasted now next total'
save('waiting',keys,rows)
save('waitingMeans',' '.join(keys.split()[1:]),np.array(rows).reshape(384,11,-1).mean(0)[:,1:])
