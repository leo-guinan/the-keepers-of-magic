from util import *
z=np.load('clocks.npz')
z=dict(z)
states={}
for event in csv.DictReader(open('contributions.csv')):
    key=(event['history'],event['question'])
    start=int(event['openBefore'])
    assert start==states.get(key,start)
    states[key]=start-int(event['verified'])
    assert states[key]==int(event['openAfter']) and states[key]>=0
    if states[key]==0:assert event['type']=='resolve' and z['5'][0,int(key[0]),int(key[1])]<=12
for a in range(12):
    ready,found,opened,resolved,applied=z[str(a)]
    assert (found>=ready).all() and (opened>=found).all() and (resolved>=opened).all() and (applied>=resolved).all()
    assert all(((opened==t).sum(1)<=2).all() for t in range(32))
print('validated clocks, capacity and',len(states),'unique inquiry histories')
# Stress steady overlapping cohorts, two slots total, sampled A10 discovery traces.
for interval in [32,12,8,4]:
    arrivals=[]
    for h in range(128):
        tasks=[]
        for start in range(0,128,interval):
            j=(h+start//interval)%128
            for f in z['10'][1,j]:
                if f<99:tasks.append(start+int(f))
        queue=0
        for t in range(128):queue=max(0,queue+tasks.count(t)-2)
        arrivals.append(queue)
    print(interval,np.mean(arrivals))
with open('timeline.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow('arm history question observation formulation recognition feasibility rediscovery activation resolution application relevanceEnds impossible externalResolution'.split())
    base=[z[key] for key in ['observation','formulation','recognition']]
    ends=[z[key] for key in ['expiry','impossible','elsewhere']]
    for a in range(12):
        for (i,j),v in np.ndenumerate(base[0]):
            w.writerow([a,i,j,*[x[i,j] if x[i,j]!=99 else '' for x in base+list(z[str(a)])+ends]])
