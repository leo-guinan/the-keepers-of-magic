from study import *
import gzip
rows=[]
f=gzip.open('appointments.csv.gz','wt')
w=csv.writer(f)
w.writerow('regime arm institution duty generation candidate understood resources consent accepted capable scope evidence due fulfilled'.split())
for g in range(3):
    due,c,m,h,shock=world(50002,128,g)
    r=np.random.default_rng(50003+100*g)
    shape=(128,8,4,3)
    understand,resources,consent,skill,check=[r.random(shape) for _ in range(5)]
    outage=r.random((128,8,24,3))<.06
    common=shock&(r.random((128,1,24))<.45)
    decay=r.random((128,8,24))<(.025*(t//6)+.01)
    live=(m>0).reshape(128,8,4,6).any(3)
    for a in range(15):
        # 12 automatic, 13 single federation, 14 unchecked hybrid
        quality=[0,1,.76,.8,.87,.99,.96,.94,.89,.97,.95,1,.76,.94,.95][a]
        slots=[0,1,1,1,1,2,2,2,1,3,3,1,1,1,3][a]
        knows=understand<quality
        funded=resources<quality
        agrees=consent<quality
        capable=skill<quality
        valid=knows&funded&agrees
        allowed=np.arange(3)<slots
        accept=valid&allowed&live[...,None]
        if a==12:accept=allowed&live[...,None]
        if a==10:accept&=capable|(check<.08)
        if a in (5,6,9,10,14):
            score=accept*(1+(skill<quality+.03)*(a==9)+.1*(1-resources))
            accept&=np.arange(3)==score.argmax(3)[...,None]
        eligible=accept&valid&capable
        ready=np.repeat(eligible,6,axis=2)
        available=ready&~outage&~common[...,None]
        if a in (1,11):available=ready
        before=available.any(3)
        forget=decay&(a not in (1,11))
        ok=before&~forget
        if a==8:ok&=np.roll(due,1,axis=2);ok[:,:,0]=False
        done=due&ok
        coord=live.sum(1)*([0,0,.15,.2,.13,.3,.26,.45,.09,.38,.52,0,.04,.23,.38][a])*(1+.055*np.arange(4))
        cost=coord.sum(1)+[0,28,2,2,3,6,3,4,2,4,5,0,2,4,5][a]+(c*done).sum((1,2))*[0,.57,1,1,1,.93,.86,.95,1,.91,.91,.57,1,.95,.91][a]
        counts=due.reshape(128,8,4,6).sum(3)
        hits=done.reshape(128,8,4,6).sum(3)
        for i in range(128):
            n=counts[i].sum()
            b=hits[i].sum()
            rows.append(dict(regime=g,arm=a,id=i,coverage=b/n,cost=cost[i],value=8*b-cost[i],
             unrecognized=(accept&~valid)[i].sum(),nominal=(accept&~capable)[i].sum(),
             uncovered=(live&~accept.any(3))[i].sum(),decayed=(due&before&forget)[i,:,6:].sum(),
             first=hits[i,:,0].sum()/max(1,counts[i,:,0].sum()),last=hits[i,:,3].sum()/max(1,counts[i,:,3].sum()),
             firstFee=coord[i,0]/live[i,:,0].sum(),lastFee=coord[i,3]/live[i,:,3].sum()))
        if a not in (0,1,12):
            for i,k,j,s in zip(*np.where(live[...,None]&allowed)):
                idx=(i,k,j,s)
                w.writerow([g,a,i,names[k],j,s,*[int(x[idx]) for x in (knows,funded,agrees,accept,capable)],'duty-only',proof[k],counts[i,k,j],hits[i,k,j]])
f.close()
table('stewards',rows,['regime','arm'])
