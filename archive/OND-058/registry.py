from util import *
r=np.random.default_rng(58001)
shape=(128,48)
def u():return r.random(shape)
def days(a,b):return r.integers(a,b,shape)
q=days(0,10)
obs=days(0,18)
recognition=q+days(0,4)
dead=u()<.12
fund=q+days(0,12)
expensive=u()<.16
fund[expensive]=99
skill=days(0,23)
vocab=days(0,21)
team=q+days(0,10)
relevance=np.where(dead,99,days(0,15))
close=np.where(u()<.25,q+days(5,20),99)
impossible=np.where(u()<.11,q+days(3,18),99)
external=np.where(u()<.16,q+days(5,20),99)
end=np.minimum.reduce([close,impossible,external])
rep=u();known=u()<.68;impact=4+10*u()
paired=(r.random((128,24))<.33).repeat(2,axis=1)
team[paired]=99
pledges=np.sort(r.integers(1,17,(*shape,4)),axis=2)[:,:,2]+q
match=days(0,4)
review=r.random((32,*shape))
investigator=days(0,16)
institution=days(0,4)
def run(a,pair=True,pool=True,frozen=False,assigned=True,capacity=2):
    money=np.minimum(fund,pledges) if a==4 and pool else fund
    coord=team.copy()
    if a==8 and pair:
        # Each partner holds the missing link. Require both to remain live at the meeting.
        meeting=np.maximum(recognition,recognition[:,np.arange(48)^1])+1
        both=(meeting<end)&(meeting<end[:,np.arange(48)^1])
        coord=np.where(paired&both,meeting,team)
    words=np.where(vocab>q,99,vocab) if frozen else vocab
    ready=np.maximum.reduce([money,obs,skill,words,coord,relevance,q])
    feasible=(ready<end)&(ready<32)
    noticed=np.full(shape,99);opened=noticed.copy()
    value=np.zeros(128);store=value.copy();monitor=value.copy();archive=value.copy()
    setup=np.full(128,[0,0,0,.3,.6,0,2.,1.4,1.8,1.,2.4,0][a])
    backlog=[];pending=[]
    if a==11:
        from scipy.optimize import linear_sum_assignment
        slots=np.arange(30*capacity)//capacity
        schedule=np.full(shape,99)
        for i in range(128):
            start=np.maximum(ready[i],recognition[i])
            eligible=(slots>=start[:,None])&((slots+2)<end[i,:,None])
            gains=np.where(eligible,impact[i,:,None]-1.5+.011*(31-slots),-1)
            x,y=linear_sum_assignment(-np.c_[gains,np.zeros((48,48))])
            take=y<len(slots)
            schedule[i,x[take]]=slots[y[take]]
    for t in range(32):
        alive=(recognition<=t)&(opened==99)&(end>t)
        age=t-q
        save=(q<=t)&(opened==99)
        if a==0:save&=age==0
        if a==2:save&=age<10
        if a==3:save&=(rep>.4)|(age<3)
        if a in (4,5,6,7,8,9,10):save&=end>t
        if a==10:
            hot=save&((age<4)|(noticed<99))
            store+=.002*save.sum(1)+.009*hot.sum(1)
        else:store+=.011*save.sum(1)
        # Unrecorded prerequisites cannot trigger a review.
        trigger=(obs==t)|(skill==t)|(words==t)|(coord==t)|(money==t)|(relevance==t)
        if a in [6,7,8,9,10]:monitor+=save.sum(1)*[.004,.003,.006,.008,.005][a-6]
        reviewNow=[(age==0)|(review[t]<.055),np.ones(shape,bool),np.ones(shape,bool),rep>.4,
          ((age%3)==0)|(money==t),age%4==0,known&trigger,(skill==t)|(review[t]<.08),
          (age%4==0)|(coord==t),((age%3==0)|(known&trigger)) if assigned else (age%4==0),
          (known&trigger)|(age%7==0),ready<=t][a]
        if a!=0:reviewNow=reviewNow&save
        inspect=alive&(noticed==99)&(reviewNow|((recognition==t)&save))
        if a==11:inspect=alive&(ready<=t)&(noticed==99)
        monitor+=inspect.sum(1)*(.85 if a==0 else .042)
        found=inspect&(ready<=t)
        noticed[found]=t
        queue=alive&(noticed<=t)
        # Work goes to highest stated impact, oracle sees the deadline too
        rank=impact if a!=11 else impact+30*(end==t+3)
        selected=queue&(np.argsort(np.argsort(-np.where(queue,rank,-1),axis=1),axis=1)<capacity)
        if a==11:selected=schedule==t
        assert not (selected&~queue).any() and selected.sum(1).max()<=capacity
        opened[selected]=t
        backlog.append((save&(end>t)).sum(1))
        pending.append((alive&(ready<=t)&(opened==99)).sum(1))
    resolved=np.where((opened+1<end)&(opened<31),opened+1,99)
    applied=np.where((resolved+1<end)&(resolved<31),resolved+1,99)
    def count(x):return x.sum(1)
    detected=noticed<99
    cost=store+monitor+setup
    gross=count((applied<99)*impact)
    expense=count(opened<99)*1.5
    unseen=feasible&~detected
    late=feasible&(ready<end)&(end>31)&(opened==99)
    wait=count(np.where(detected,noticed-ready,0))
    data=dict(feasible=count(feasible),detected=count(detected),wait=wait,activated=count(opened<99),resolved=count(resolved<99),
        applied=count(applied<99),missed=count(unseen),closing=count(late),invisible=count(late&unseen),liveArchive=np.mean(backlog,0),
        lag=wait/np.maximum(1,count(detected)),carrying=store,monitor=monitor,setup=setup,perFound=cost/np.maximum(1,count(detected)),
        investigation=expense,gross=gross,net=gross-cost-expense)
    return data,[ready,noticed,opened,resolved,applied,np.array(backlog),np.array(pending)]
D=[];rows=[];tests=[];clocks={}
for a in range(12):
    result,meta=run(a)
    D.append(result)
    clocks[str(a)]=np.stack(meta[:5])
    for i in range(128):rows.append(dict(id=i,arm=a,**{k:v[i] for k,v in result.items()}))
report('registry',rows,['arm'])
np.savez_compressed('clocks',observation=obs,formulation=q,recognition=recognition,expiry=close,elsewhere=external,
 impossible=impossible,funding=fund,capability=skill,representation=vocab,coordination=team,relevance=relevance,
 investigator=investigator,institution=institution,known=known,pledges=pledges,**clocks)
def test(name,x,threshold=False):
    for h,v in enumerate(np.split(x,2)):
        se=v.std(ddof=1)/8
        tests.append(dict(test=name,block=h,delta=v.mean(),se=se,passed=v.mean()>=0 if threshold else v.mean()>2.7*se))
test('H1',D[0]['perFound']-D[1]['perFound'])
test('H2',D[6]['net']-D[5]['net'])
test('H3',D[8]['resolved']-run(8,pair=False)[0]['resolved'])
def specific(a,control,m):
    return (((clocks[str(a)][3]<99)*1.-(control[1][3]<99))*m).sum(1)
test('H4',specific(1,run(1,frozen=True),(obs<=q)&(vocab>q)))
test('H5',specific(4,run(4,pool=False),expensive))
test('H6 expense',D[1]['carrying']-D[2]['carrying'])
test('H6 retention',D[2]['applied']-.95*D[1]['applied'],True)
test('H7',D[9]['resolved']-run(9,assigned=False)[0]['resolved'])
test('H8 archive',D[10]['liveArchive']-2,True)
test('H8 throughput',D[10]['resolved']-.8*D[10]['feasible'],True)
test('H8 queue',2-D[10]['closing'],True)
save('tests',tests)
