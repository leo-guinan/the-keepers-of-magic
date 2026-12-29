from network import *
rows=[];tests=[]
for seed in range(51001,51017):
    G,d,auth,lesson,perf,wage,money=overlay(seed)
    rng=np.random.default_rng(seed+1000)
    shock=rng.random(128)<.12
    common=shock[org]
    pooled=money.sum()
    # Additional arms 13 limited, 14 joint, 15 labor and finance, 16 permanent
    results=[]
    for a in range(17):
        gates=G.copy()
        if a in (0,11,12):gates[0]=np.ones_like(local)
        elif a!=13:gates[0]=d<{1:.80,2:.83,9:.97}.get(a,.92)
        if a in (4,10,14):
            gates[4]=np.ones_like(local)
            gates[9]=np.ones_like(local)
            gates[5]=local|(auth<.025)
        if a in (5,10,14,15):
            gates[5]=np.ones_like(local)
            gates[6]=auth<.92
        if a in (6,10,12,14):gates[1]=abs(gap)<=1
        if a in (8,10,15):gates[8]=np.ones_like(local)
        if a==9:gates[0]=gates[0]&G[7]
        if a==7:gates[3]=skill|(lesson<.5)
        mask=np.logical_and.reduce(gates)
        if a==12:mask&=(perf<.95)
        m=original.copy() if a==0 else solve(mask)
        # Apprentices must consume another idle slot of their own.
        if a==7:
            busy=set(m[m>=0])
            for j in np.flatnonzero(m>=0):
                s=m[j]
                if skill[s,j]:continue
                extra=next((z for z in np.flatnonzero(worker==worker[s]) if z not in busy),None)
                if extra is None:m[j]=-1
                else:busy.add(extra)
        j=np.flatnonzero(m>=0);s=m[j]
        if a in (8,10,15):
            ix=np.argsort(wage[s,0],kind='stable')
            take=ix[np.cumsum(wage[s[ix],0])<=pooled]
            j=j[take];s=m[j]
        n=len(j)
        apprentice=~skill[s,j]
        transfer=wage[s,0].sum()
        if a!=0:assert transfer<=pooled
        passed=perf[s,j]<np.where(apprentice,.72,.95)
        bad=passed&~common[j]
        reg=[0,5,6,10,13,15,12,10,13,14,26,0,0,2,22,18,0][a]
        verify=(.3 if a in (4,10,14) else .14)*n
        coord=reg+verify+.04*n+.09*n+(.18 if a in (9,10) else .05)*n
        train=apprentice.sum()
        delay=abs(gap[s,j]).sum()
        expense=coord+1.1*train+.4*delay
        displaced=1.25*(n+train)
        good=passed.sum()
        prior=bad.sum()
        if a==16:
            n=good=prior=556
            coord=128*6+.2*n;expense=coord;displaced=.7*n;transfer=train=delay=0
        fee=.8*good
        net=5*good-expense-displaced
        results.append(dict(seed=seed,arm=a,matched=n,success=good,crisis=prior,fail=1-good/max(1,n),wages=transfer,
            train=train,shift=delay,coord=coord,expense=expense,displaced=displaced,net=net,margin=fee-coord,
            recipient=5*good-transfer-fee-(expense-coord),equalRecipient=5*good-1.5*n-fee-(expense-coord)))
    rows.extend(results)
    def v(a,key='matched'):return results[a][key]
    tests.append([v(3)-v(13)-20,v(4)-v(3),v(3,'fail')-v(4,'fail'),v(6)-v(3),
        v(14)-sum(v(a) for a in [4,5,6])+2*v(3),v(7,'net')-v(3,'net'),
        v(15,'success')-v(3,'success'),v(15,'crisis')-v(3,'crisis'),v(10,'net'),v(10,'margin'),v(10,'recipient')])
keys=list(rows[0])
save('policies',' '.join(keys),[x.values() for x in rows])
save('means',' '.join(keys[1:]),[[np.mean([x[key] for x in rows if x['arm']==a]) for key in keys[1:]] for a in range(17)])
save('tests','screen first second',zip('H1 H2matches H2failure H3 H4 H5 H6ind H6common H7 H8margin H8recipient'.split(),*np.array(tests).reshape(2,8,-1).mean(1)))
