from util import *
import sys
sys.path.append('../OND-055')
from verify import check
assert check([[0,1],[2,3],[0,2],[1,3],[1,2]])[0]
r=np.random.default_rng(56001)
n=1024;i=np.arange(n);g=i//128
land='exhausted incremental hidden external delayed complement reversal expiry'.split()
def u():return r.random((12,n,4))
potential,local,center,known,fun,success,noise=[u() for _ in range(7)]
# Independent insight and performance signals. Same four options in every arm.
insight=.74*potential+.26*local
desk=.28*potential+.72*center
rest=.9+r.random((12,n))*2.3
leisure=1.2+r.random((12,n))*1.8
employment=1.8+r.random((12,n))*1.7
outside=np.maximum.reduce([rest,leisure,employment])
bestUse=np.argmax([rest,leisure,employment],0)
wealth=r.uniform(0,9,n)
# Verified service receipts mature at different dates
lag=np.choose(g,[0,0,1,1,4,0,3,0])
yieldScale=np.choose(g,[0.,5.,19.,12.,19.,17.,15.,2.])
# Backward induction on disjoint two-period options, allowing skipped starts.
pairChoice=np.zeros((12,n),int)
pairStart=np.zeros((12,n),bool)
best=np.zeros((14,n))
for h in range(10,-1,-1):
    p=potential[h+1]
    y=(success[h+1]<(.22+.72*p)*(.84+.16*center[h+1]))*17*(.45+.55*p)
    pairChoice[h]=y.argmax(1)
    gain=y.max(1)-outside[h]-outside[h+1]-.56+best[h+2]
    pairStart[h]=gain>best[h+1]
    best[h]=np.maximum(gain,best[h+1])
def simulate(a,finance=None,choice=None,performer=None,royalty=.16,continuous=True,externalShare=.22):
    f=a if finance is None else finance
    c=a if choice is None else choice
    worker=(a in [6,9]) if performer is None else performer
    cash=wealth.copy() if f==1 else np.full(n,9.)
    start=cash.copy()
    pending=np.zeros((17,n))
    prev=np.full(n,-1)
    totals={}
    gross=np.zeros(n);ext=np.zeros(n);fin=np.zeros(n)
    for t in range(12):
        public=g==3
        talent=potential[t]
        signal=insight[t] if c in (1,4,5,9,10,11,13) else desk[t]
        score=signal.copy()
        if c==10:score=.6*score+.4*fun[t]
        if c==2:score*=known[t]
        if c==11:score+=.08*fun[t]
        if c==3:score=known[t]
        if c==7:score=.7*desk[t]+.3*insight[t]
        fit=.84+.16*(local[t] if worker else center[t])
        valid=(success[t]<(.22+.72*talent)*fit)
        valid[g==1]=True
        reward=valid*yieldScale[:,None]*(.45+.55*talent)
        reward[g==2]*=talent[g==2]>.81
        # oracle sees outcomes, chooses the highest immediate realizable receipt
        if c==12:score=reward.copy()
        if continuous:
            m=(g==5)&(prev>=0)
            score[i[m],prev[m]]+=100
        j=score.argmax(1)
        amount=reward[i,j]
        paired=(j==prev)&(prev>=0)
        amount=np.where((g==5)&~paired,0.,amount)
        settled=(t+lag)<12
        fees=.28+.12*(a in (6,9,11))+.16*(a in (8,10,11))
        price=3+fees
        contribution=np.where(f==3,2.4,np.where(f==4,2.,np.where(f==5,2.5,np.where(f==6,2.4,np.where(f==9,2.,0.)))))
        if f==1:contribution=np.maximum(0,employment[t]-2.7)
        if f in [2,7,8,10,11,12]:contribution=0.
        cash+=contribution+royalty*pending[t]
        take=np.ones(n,bool)
        if a==0:take[:]=False
        if f in (1,3,4,5,6,9):take&=cash>=price
        if f==2:take&=~public&(known[t,i,j]>.37)
        if f==7:take&=wealth>=price
        if f==8:take&=desk[t,i,j]>.65
        if f==10:take&=fun[t,i,j]>.54
        if f==11:
            take&=(cash>=price)&(signal[i,j]>.55)&((np.isin(g,[0,7])&(noise[t,i,j]<.025))|(~np.isin(g,[0,7])&(noise[t,i,j]<.94)))
        if a==12:
            take&=(amount>outside[t]+fees)&settled
            m=(g==5)&(prev<0)
            j[m]=pairChoice[t,m]
            take[m]=pairStart[t,m]
            amount[m]=0
        amount=amount*take
        paid=amount*settled
        # current receipts credited after the spending decision
        pending[t+lag,i]+=amount
        cash+=royalty*amount*(lag==0)
        sponsor=take*np.where(f==8,price,np.where(f==11,1.45,0.))
        audience=take*fun[t,i,j]*np.where(f==10,5.,np.where(f==11,2.7,0.))
        other=take*price*((f==2)|(f==12))
        prize=take*(amount>0)*5*(f==7)
        cash+=sponsor+audience+other+prize-take*price
        gross+=paid
        ext+=paid*np.where(public,1.,externalShare)
        prev=np.where(take&(g==5)&~paired,j,-1)
        fin+=take*price
        data=dict(projects=take.astype(int),late=take*(t>=8),discovery=amount>0,unmatured=amount-paid,
            displaced=take*outside[t],rest=~take&(bestUse[t]==0),leisure=~take&(bestUse[t]==1),job=~take&(bestUse[t]==2),
            sponsor=sponsor,audience=audience,commission=other,prize=prize,admin=take*fees,deposit=contribution+np.zeros(n))
        for k,x in data.items():totals[k]=totals.get(k,0)+x
    assert np.allclose(cash,start+totals['deposit']+totals['sponsor']+totals['audience']+totals['commission']+totals['prize']+royalty*gross-fin)
    return dict(**totals,opening=start,closing=cash,output=gross,external=ext,original=gross-ext,dividend=royalty*gross,outlay=fin,
                net=gross-totals['admin']-totals['displaced'])
D=[simulate(a) for a in range(13)]
assert np.allclose(D[12]["net"][g==5],best[0,g==5])
rows=[dict(id=z,landscape=land[g[z]],arm=a,**{k:v[z] for k,v in d.items()}) for a,d in enumerate(D) for z in i]
report('funding',[{k:v for k,v in row.items() if k!='landscape'} for row in rows],['arm'])
report('landscapes',rows,['landscape','arm'])
tests=[]
def test(label,value,domain=None,threshold=False):
    for b in range(2):
        sel=(i%128//64==b)
        if domain is not None:sel&=g==domain
        y=value[sel].reshape(-1,64).mean(0)
        se=y.std(ddof=1)/8
        tests.append(dict(test=label,half=b,mean=y.mean(),se=se,passed=y.mean()>=.8 if threshold else y.mean()>2.7*se))
test('H1',D[6]['external']-D[2]['external'],3)
test('H2',simulate(6,choice=13)['net']-D[6]['net'],2)
test('H3',D[4]['net'])
test('H4',D[6]['net']-D[1]['net'])
test('H6',D[6]['net']-simulate(6,continuous=False)['net'],5)
d=D[11]
test('H7',((d['closing']>=d['opening'])&(d['projects']>0))*1.,threshold=True)
test('H8',((d['closing']>=d['opening'])&(d['closing']>=0)&np.where(g==0,d['projects']==0,d['late']>0))*1.,threshold=True)
save('tests',tests)
roles=[]
for f in (1,6):
 for c in (6,13):
  for w in (False,True):
   for share in (0,.16):
    for recipient in (.22,.8):
        z=simulate(6,f,c,w,share,externalShare=recipient)
        roles.append(dict(funder=f,chooser=c,peer=w,share=share,externalShare=recipient,**{k:v.mean() for k,v in z.items()}))
save('roles',roles)
