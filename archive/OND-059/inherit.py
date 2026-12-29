from util import *
F=list(csv.DictReader(open('forecast.csv')))
def col(k):return np.array([float(x[k]) for x in F])
id=col('history').astype(int)
q=id*48+col('question').astype(int)
k=np.array([x['role'] for x in F])
n=len(F)
r=np.random.default_rng(59002)
def u():return r.random((n,12))
use,aware,read,stale,detect=u(),u(),u(),u(),u()
age=np.arange(1,13)
need=(use<col('need')[:,None])&(aware>=col('known')[:,None])
work=col('work')[:,None]
eliminate=np.isin(k,['elimination','negative','impossible','counterexample'])
clocks=np.load('../OND-058/clocks.npz')
ready=clocks['5'][0].ravel()
expired=np.minimum.reduce([clocks[x].ravel() for x in ('expiry','elsewhere','impossible')])
eligible=(ready<=24)&(expired>24)
def group(x):return np.bincount(id,weights=x,minlength=128)
def byq(x):return np.bincount(q,weights=x,minlength=6144)
baseline=byq(work[:,0])+1
budget=r.uniform(1.3,3.5,6144)
def run(a,shift=0):
    lag=age+shift
    retain=[np.zeros(n,bool),np.ones(n,bool),eliminate,np.ones(n,bool),np.isin(k,['negative','impossible']),
        col('bits')>.4,col('estimate')>1.4,np.ones(n,bool),np.ones(n,bool),np.ones(n,bool),col('estimate')>.75,np.ones(n,bool)][a]
    indexed=a in [6,9,10,11]
    access=read<([0,.6,.7,.8,.7,.64,.85,.68,.7,.93,.83,1][a])
    hit=need&access&retain[:,None]
    invalid=stale<np.minimum(.75,lag*.018)
    bad=invalid&hit&(detect>(.94 if a in [8,11] else .38 if a==4 else .16))
    valid=hit&~invalid
    saving=work*valid
    harm=bad*(1+eliminate[:,None]*3)
    transfer=hit*(.08 if indexed else .22)
    retrieve=need*retain[:,None]*(.025 if indexed else .07)
    maintenance=retain*(12+shift)*(.009 if a==10 else .018)
    verify=retain*(.66 if a==8 else .16)
    setup=retain*(.15 if indexed else .04)
    cost=maintenance+verify+setup+(transfer+retrieve+harm).sum(1)
    gross=saving.sum(1)
    # Oracle declines an entire file if its realized use fails to cover incremental costs.
    if a==11:
        retain&=gross>cost
        return masked(retain,valid,bad,saving,maintenance,verify,setup,transfer,retrieve,harm)
    return masked(retain,valid,bad,saving,maintenance,verify,setup,transfer,retrieve,harm)
def masked(retain,valid,bad,saving,maintenance,verify,setup,transfer,retrieve,harm):
    good=valid&retain[:,None]
    bad=bad&retain[:,None]
    gross=(saving*retain[:,None]).sum(1)
    # Single end-of-horizon successor task, separate from repeated use ledger.
    drop=work[:,0]*good[:,-1]
    enough=(baseline-byq(drop)<=budget)&eligible&(byq(bad[:,-1])==0)&(byq(np.ones(n))>0)
    alone=np.zeros(6144)
    np.maximum.at(alone,q,drop)
    joint=enough&(baseline-alone>budget)
    metrics=dict(retained=retain,uses=good.sum(1),mistakes=bad.sum(1),gross=gross,maintain=maintenance,verify=verify,setup=setup,
        interpretation=transfer.sum(1),retrieval=retrieve.sum(1),damage=harm.sum(1))
    y={key:group(v*retain) for key,v in metrics.items()}
    y['cost']=sum(y[key] for key in ['maintain','verify','setup','interpretation','retrieval','damage'])
    y['net']=y['gross']-y['cost']
    y['resolved']=enough.reshape(128,48).sum(1)
    y['joint']=joint.reshape(128,48).sum(1)
    y['questions']=(byq(np.ones(n))>0).reshape(128,48).sum(1)
    y['creation']=group(np.ones(n)*1.18)
    y['displaced']=group(np.ones(n)*.25)
    y['fullNet']=y['net']-y['creation']-y['displaced']
    return y,gross
rows=[];D=[];tests=[]
def test(label,x):
    for j,h in enumerate(np.split(x,2)):
        se=h.std(ddof=1)/8
        tests.append(dict(test=label,half=j,mean=h.mean(),se=se,passed=h.mean()>2.7*se))
for a in range(12):
    result,gross=run(a)
    D.append(result)
    if a==9:
        obs=gross.copy()
        save('use',[dict(id=i,realized=v,forecast=colx) for i,(v,colx) in enumerate(zip(obs,col('estimate')))])
    fees=[0,0,0,0,0,.24,.60,.55,0,0,0,0][a]
    pay=[0*y for y in [result['gross']]][0]
    if a==5:pay=fees*group(col('bits')*(col('bits')>.4))
    if a==6:pay=fees*result['gross']
    if a==7:pay=fees*result['resolved']
    for j in range(128):rows.append(dict(id=j,arm=a,**{key:v[j] for key,v in result.items()},pay=pay[j]))
report('inheritance',rows,['arm'])
test('H1',D[2]['net'])
test('H2',D[9]['net'])
bits=col('bits')
test('H3',group((bits-(group(bits)/group(np.ones(n)))[id])*obs)/group(np.ones(n)))
test('H4',D[9]['joint'])
test('H5',D[9]['net']-run(9,6)[0]['net'])
test('H6',group((obs-col('blind'))**2-(obs-col('estimate'))**2)/group(np.ones(n)))
d=D[6]
for j,h in enumerate(np.split((.6*d['gross']>=d['cost']+d['creation']+d['displaced'])&(d['resolved']<d['questions']),2)):
    tests.append(dict(test='H8',half=j,mean=h.mean(),se=h.std()/8,passed=h.mean()>=.8))
save('tests',tests)
