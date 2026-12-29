from util import *
tests=[]
def test(label,delta):
    for half,y in enumerate(np.split(delta,2)):
        se=y.std(ddof=1)/8
        tests.append(dict(test=label,half=half,mean=y.mean(),se=se,passed=y.mean()>2.7*se))
b=np.load('communication.npz')
r=np.random.default_rng(57104)
real=b['anomaly']
mechanism=real&(r.random(real.shape)<.71)
forms='raw informal technical narrative visual demonstration protocol intermediary'.split()
rows=[]
def count(x):return x.sum(-1)
for mode in range(3):
    for j,name in enumerate(forms):
        recognized=b['recognized'][mode,j]
        funded=b['funded'][mode,j]
        expense=b['design'][j,0]
        blocked=b['means']<expense
        spent=expense*(~blocked if mode==1 else np.ones_like(real))
        subsidy=np.maximum(0,expense-b['means']) if mode==2 else np.zeros_like(spent)
        hit=funded&mechanism
        metrics=dict(real=count(real),recognized=count(recognized&real),falseAlarms=count(recognized&~real),
            financed=count(funded),misdirected=count(funded&~real),discovered=count(hit),
            fellBack=count(blocked)*(mode==1),translation=count(spent),subsidy=count(subsidy),
            breakEven=count(spent)+count(funded),weakAuthor=count(hit&(b['ability']<.5)))
        for i in range(128):rows.append(dict(id=i,mode=mode,form=name,**{k:x[i] for k,x in metrics.items()}))
report('communication',rows,['mode','form'])
test('H6',count(b['recognized'][0,7]&real)-count(b['recognized'][0,1]&real))
w=np.load('world.npz');f=np.load('forecast.npz');L=np.load('locked.npz')
o,s,t,d,g,v,e,h,c=w['latent']
r=np.random.default_rng(57003)
def u():return r.random(o.shape)
solved=(u()<.1+.86*t)&~w['blocked']
timely=u()>.52*e
changed=solved&timely&(u()<d)
correction=solved&w['old']&(u()<.4)
immediate=changed*(2+9*s)*(1-.6*(1-h))+correction*6
spread=changed*(u()<v)*3
# Distinct later receipt net of follow-up expense, even possible on failed parent
spawn=u()<(.03+.35*g+.16*o)
desc=spawn*((u()<(.08+.49*c))*9.-1.)
gross=immediate+spread+desc
sel=np.concatenate([L['selected'],(np.argsort(np.argsort(-gross,axis=1),axis=1)<12)[None]])
out=[]
low=f['rep']<.33
for a,mask in enumerate(sel):
    data=dict(funded=count(mask),net=count(mask*gross)-12,immediate=count(mask*immediate),transfer=count(mask*spread),
        descendant=count(mask*desc),overlooked=count(mask*low*gross),unanswered=count(mask&~solved),
        impossible=count(mask&w['blocked']),corrected=count(mask&correction),unconventional=count(mask&f['outside']))
    for i in range(128):out.append(dict(id=i,arm=a,**{k:z[i] for k,z in data.items()}))
report('allocation',out,['arm'])
def cov(x,y):return ((x-x.mean(1,keepdims=True))*(y-y.mean(1,keepdims=True))).mean(1)
def gain(x):
    X=x.reshape(len(x),-1).T
    X=np.c_[np.ones(len(X)),X]
    pred=np.empty_like(gross)
    for half in range(2):
        m=np.arange(len(X))//(64*48)==half
        pred[half*64:half*64+64]=(X[m]@np.linalg.lstsq(X[~m],gross.ravel()[~m],rcond=None)[0]).reshape(64,48)
    return ((pred-gross)**2).mean(1)
test('H1',gain(f['rep'][None])-gain(np.concatenate([f['rep'][None],f['ratings']])))
test('H2',count((sel[4]*1.-sel[3])*low*gross))
for label,a,z in [('H3',6,5),('H5',10,4),('H7',9,4)]:test(label,count((sel[a]*1.-sel[z])*gross))
test('H4',cov(L['score'][7],desc))
names='originality relevance tractability discrimination generativity transferability urgency neglectedness complementarity'.split()
save('properties',[dict(name=name,r=np.corrcoef(x.ravel(),gross.ravel())[0,1],desc=np.corrcoef(x.ravel(),desc.ravel())[0,1]) for name,x in zip(names,f['ratings'])])
np.savez_compressed('outcomes.npz',gross=gross,solved=solved,desc=desc,immediate=immediate,spread=spread,correction=correction,mechanism=mechanism)
a=np.load('offers.npz')
quality=(u()<a['potential'])*1.
supply=[]
for j,mask in enumerate(a['submit']):
    volume=count(mask);mean=count(mask*quality)/volume
    if j==0:baseline=(volume,mean)
    if j==3:
        test('H8 quantity',volume-baseline[0]);test('H8 quality',mean-baseline[1])
    for i in range(128):supply.append(dict(id=i,policy=j,volume=volume[i],quality=mean[i]))
report('supply',supply,['policy'])
save('tests',tests)
