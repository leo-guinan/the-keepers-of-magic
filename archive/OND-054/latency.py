from util import *
r=np.random.default_rng(54003)
rows=[];trace=[]
for i in range(256):
    # Learn which of 16 methods solve the task. Untested methods remain possible.
    correct=r.random(16)<.2
    correct[0]=True
    draws=r.random((100,16))
    errors=r.random(100)<.04
    review=r.random(100)<.18
    transfer=r.random(16)<.75
    for a in range(7):
        score=np.zeros(16);seen=set();pending=[];discovered=set()
        mistakes=duplicates=delivered=0
        mastery=101
        streak=0
        for t in range(100):
            # 5 attempts per period, 25 per week, project ends at 100
            if a==5 and review[t]:pending=[(t,x,y) for _,x,y in pending]
            ready=[q for q in pending if q[0]<=t]
            pending=[q for q in pending if q[0]>t]
            for _,x,y in ready:score[x]+=1 if y else -1
            delivered+=len(ready)
            x=int(np.argmax(score+draws[t]))
            duplicates+=int(x in seen and not correct[x])
            seen.add(x)
            if correct[x]:discovered.add(x)
            mistakes+=int(not correct[x])
            streak=streak+1 if correct[x] else 0
            if streak>=5:mastery=min(mastery,t+1)
            at=[t+1,10*(t//10+1),5*(t//5+1),25*(t//25+1),100,101,102][a]
            pending.append((at,x,correct[x]^errors[t]))
            trace.append((i,a,t,x,int(correct[x]),len(ready),len(discovered)))
        for at,x,y in pending:
            if at==100:score[x]+=1 if y else -1
        chosen=int(np.argmax(score+draws[0]))
        rows.append(dict(id=i,arm=a,mistakes=mistakes,duplicates=duplicates,methods=len(discovered),novel=len(discovered-{0}),
            delivered=delivered,mastery=mastery,censored=int(mastery==101),transfer=int(correct[chosen]&transfer[chosen])))
report('latency',rows,['arm'])
with open('trace.csv','w') as f:
    w=csv.writer(f);w.writerow('learner arm attempt method correct feedback methods'.split());w.writerows(trace)
