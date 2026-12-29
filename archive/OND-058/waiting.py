from util import *
r=np.random.default_rng(58003)
baseline=[x for x in csv.DictReader(open('../OND-051/waiting.csv')) if x['mode'] in ['1','9']]
z=np.load('clocks.npz')
tags='reformulate dependency observation design ruleOut recruit instrument resolve'.split()
rows=[];events=[]
for i in range(128):
    # A5 questions not yet activated at period 12. Each contribution closes a different open check.
    available=np.flatnonzero((z['formulation'][i]<=12)&(z['5'][2,i]>12)&(z['expiry'][i]>12)&(z['impossible'][i]>12)&(z['elsewhere'][i]>12))
    remaining={int(j):set(r.choice(7,size=int(r.integers(0,5)),replace=False).tolist()) for j in available}
    active=set(remaining)
    value=r.uniform(3,9,48)
    adoption=r.random(48)<.52
    labor=r.uniform(.25,1.5,(48,7))
    for h in range(3):
        j=3*i+h
        creative,steward=baseline[2*j:2*j+2]
        assert creative['id']==steward['id']==str(j)
        gap=int(creative['gap'])
        can=r.random(8)<.58
        checks=used=solved=attempts=0
        receipts=avoided=0
        for t in range(gap):
            options=[(x,k) for x in sorted(active) for k in sorted(remaining[x] or {7}) if can[k] and (k!=7 or z["5"][0,i,x]<=12)]
            if not options:break
            x,k=options[int(r.integers(len(options)))]
            attempts+=1
            submitted=r.random()<.81
            verified=submitted and r.random()<.93
            gross=0
            before=len(remaining[x])+1
            if verified:
                if k==7:
                    active.remove(x);solved+=1
                    gross=value[x]*adoption[x]
                    receipts+=gross
                else:
                    remaining[x].remove(k);checks+=1
                    # separate archived duplicate-work counterfactual, never added to output
                    avoided+=labor[x,k]*adoption[x]
            events.append(dict(history=i,worker=j,question=x,slot=t,type=tags[k],openBefore=before,verified=int(verified),
                 openAfter=before-int(verified),applied=gross))
        for mode,ref in [('creative',creative),('stewardship',steward),('research',None)]:
            if ref:
                net=float(ref['total']);future=float(ref['next']);late=int(ref['late'])
            else:
                future=(12-gap)*(1+.045*attempts+.025*(gap-attempts))
                net=future+receipts+(gap-attempts)-.18*attempts-.10
                late=0
            rows.append(dict(id=j,arm=mode,gap=gap,attempts=attempts if not ref else 0,partial=checks if not ref else 0,
              solved=solved if not ref else 0,receipts=receipts if not ref else 0,avoided=avoided if not ref else 0,
              late=late,future=future,net=net))
report('waiting',rows,['arm']);save('contributions',events)
for k in tags:
    entries=[x for x in events if x['type']==k]
    print(k,len(entries),sum(x['verified'] for x in entries))
