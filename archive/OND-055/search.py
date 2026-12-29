from util import *
r=np.random.default_rng(55001)
n=1024
i=np.arange(n)
g=i//128
names='single redundant incremental discontinuity complement change common incomplete'.split()
first=r.integers(1,4,n)
jump=r.integers(9,25,n)
shift=r.integers(17,24,n)
family=r.integers(0,6,(n,32))
draw=r.random((n,32))
# Ex ante opportunities indexed by attempt. First success anchors each path.
def candidate(j,diagnostic=False):
    f=family[i,j]
    valid=(j>=first)&(draw[i,j]>.21)
    valid|=j==first
    f=np.where(j==first,0,f)
    value=np.ones(n)
    valid&=(g!=0)|(f==0)
    value+=.95*(1-np.exp(-.19*(j-first)))*(g==2)
    # representation switch succeeds only after an extended search
    breakpt=jump-(2 if diagnostic else 0)
    switch=(g==3)&(j>=breakpt)
    f=np.where(switch,5,np.where((g==3)&(f==5),2,f))
    valid|=switch
    value+=switch*2.1
    # failed components at attempts 5 and 7; synthesis requires both
    valid&=~((g==4)&((j==5)|(j==7)))
    joint=(g==4)&(j==10)
    valid|=joint
    value+=joint*1.9
    value-=.18*((g>=5)&(f>0))
    return f,valid,value
def simulate(a,cap,delay=0,bias=False,archive=False,keep=False,defer=False,limit=None):
    best=np.zeros((n,6))
    seen=np.zeros_like(best,bool)
    j=np.zeros(n,int);last=j.copy();stop=j.copy();lastGain=np.zeros(n)
    revenue=np.zeros(n);early=revenue.copy();storage=revenue.copy();monitor=revenue.copy();rebuild=revenue.copy()
    failures=j.copy();deployed=j.copy();deceptive=j.copy();artifact=j.copy();done=np.zeros(n,bool)
    pending=[]
    for t in range(40):
        def deliver(mask,f,v,y):
            
            m=mask&v
            prev=best.max(1)
            seen[i[m],f[m]]=True
            best[i[m],f[m]]=np.maximum(best[i[m],f[m]],y[m])
            improved=best.max(1)>prev+1e-9
            lastGain[improved]=best.max(1)[improved]-prev[improved]
            last[improved]=j[improved]
            if not archive:
                rank=best.copy()
                rank[:,1:]*=np.where((g==5)&(t>=shift),2.8,1)[:,None]
                rank[:,:5]*=np.where((g==6)&(t>=shift),.01,1)[:,None]
                rank[:,:4]*=np.where((g==7)&(t>=shift),.01,1)[:,None]
                winner=rank.argmax(1)
                best[np.arange(6)!=winner[:,None]]=0
        if t>=delay and delay:deliver(*pending[t-delay])
        solved=best.max(1)>0
        stale=j-last
        if a==0:done|=solved
        if a==1:done|=solved&(stale>=0)&(j>=first+5)
        if a==5:done|=seen.sum(1)>=3
        if a==6:done|=solved&(stale>=4)
        if a==7:done|=solved&(lastGain*(40-t)/(1+stale)**2<.38)
        if a==11:
            estimate=(.09+.1*np.minimum(1,lastGain))*(40-t)/(1+stale*.35)
            done|=solved&(estimate<.38+.23*(j>=16))
        active=~done&(j<cap)
        if limit is not None:active&=j<limit
        if a==10:
            monitor+=.045*solved
            active&=~solved|((t>=10)&(t%10<3))
        f,v,y=candidate(np.minimum(j,31),a==3)
        if bias:
            repeat=solved&(draw[i,np.minimum(j,31)]<.8)
            f=np.where(repeat,best.argmax(1),f)
            v=v|repeat
            y=np.where(repeat,best.max(1),y)
        component=(g==4)&((j==5)|(j==7))&active
        if keep:artifact+=component
        else:rebuild+=.76*((g==4)&(j==10)&active)
        failures+=active&~v
        j+=active
        stop[active]=t+1
        pending.append((active,f,v,y))
        if not delay:deliver(active,f,v,y)
        # An environmental transition is observable when it occurs, not in advance.
        after=t>=shift
        vals=best.copy()
        vals[:,1:]*=np.where((g==5)&after,2.8,1)[:,None]
        vals[:,:5]*=np.where((g==6)&after,0,1)[:,None]
        vals[:,:4]*=np.where((g==7)&after,0,1)[:,None]
        receipt=vals.max(1)*(not defer or t>=cap)
        deceptive+=((best.max(1)>0)&(receipt==0)&(g>=6)&after)
        revenue+=receipt
        early+=receipt*~after
        deployed[(deployed==0)&(receipt>0)]=t+1
        storage+=.014*(best>0).sum(1)+.006*artifact
    costs=dict(search=.19*j,verification=(.12 if a==3 else .07)*j,displaced=.12*j+.23*np.maximum(0,j-16),
        storage=storage,monitor=monitor,rebuild=rebuild)
    return dict(attempts=j,stop=stop,firstDeploy=deployed,validFamilies=seen.sum(1),failures=failures,
        breakthrough=(best.max(1)>3)*1.,lost=deceptive,service=revenue,late=revenue-early,**costs,net=revenue-sum(costs.values()))
rows=[];tests=[];fac=[]
for cap in (16,32):
    arms=[simulate(a,cap,delay=5 if a==4 else 0,bias=a==2,archive=a==9,keep=a==9) for a in range(12)]
    prefix=[simulate(8,cap,limit=l) for l in range(cap+1)]
    opt=np.argmax([x['net'] for x in prefix],axis=0)
    arms.append({k:np.stack([x[k] for x in prefix])[opt,i] for k in prefix[0]})
    arms.extend([simulate(8,cap,defer=True),simulate(8,cap,keep=True)])
    for a,x in enumerate(arms):
        if a in [0,1,5,6,7,8,11]:assert (x['net']<=arms[12]['net']+1e-8).all()
        for z in i:rows.append(dict(cap=cap,landscape=names[g[z]],arm=a,id=z,**{k:v[z] for k,v in x.items()}))
    def test(label,d,land=None,margin=False):
        for b in range(2):
            y=d[(i%128//64==b)&((g==land) if land!=None else True)]
            if land is None:y=y.reshape(8,64).mean(0)
            se=y.std(ddof=1)/8
            tests.append(dict(cap=cap,test=label,block=b,mean=y.mean(),se=se,passed=y.mean()>=0 if margin else y.mean()>2.7*se))
    def diff(a,b,k='net'):return arms[a][k]-arms[b][k]
    test('H1',diff(8,0))
    for bias in [False,True]:
        for policy in (0,8):
            for wait in (0,5):
                d=simulate(policy,cap,delay=wait,bias=bias)
                fac.append(dict(cap=cap,bias=bias,terminate=policy==0,delay=wait,**{k:v.mean() for k,v in d.items()}))
                if not wait:ref=d
                elif policy==8:test('H2 biased' if bias else 'H2 neutral',d['validFamilies']-ref['validFamilies'])
    test('H3',diff(8,13))
    test('H4',diff(9,8,'late')-diff(9,8,'storage'),5)
    test('H5',diff(14,8),4)
    test('H6',diff(8,6,'breakthrough'),3)
    test('H7',diff(10,0),5)
    test('H8',arms[11]['net']-.9*arms[12]['net'],margin=True)
report('ledger',rows,['cap','landscape','arm'])
save('tests',tests);save('factorial',fac)
