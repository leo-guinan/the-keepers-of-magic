from util import *
r=np.random.default_rng(54001)
N=128
def u():return r.random((N,24))
base=.23+.49*u()
poor=u()<.35
novice=u()<.5
draws=r.random((12,10,N,24))
latent=r.random((N,1))
testing=r.random((N,1))
drift=r.random((N,1))
transfer=u()
rows=[];tests=[]
def test(label,delta):
    for i,y in enumerate(np.split(delta,2)):
        se=y.std(ddof=1)/8
        tests.append(dict(test=label,half=i,delta=y.mean(),se=se,passScreen=y.mean()>2.7*se))
for regime in range(3):
 for demand in [.02,.10,.25,.50,.85]:
    results=[]
    for a in range(12):
        tool=6<=a<=10
        # Development, testing, correction, installation. All hours charged.
        dev,qa,patch,install=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[4,1,0,1],[0,0,0,0],[3,1,1,1],
            [3,1,1,1],[3.5,.75,.75,1],[3,1.5,.5,1],[2.5,1,1,1.5],[2,.75,.5,.75],[0,0,0,0]][a]
        invest=sum([dev,qa,patch,install])
        other=[6,6,6,0,6,0,0,0,0,0,2,0][a]
        assert invest+other<=6
        residual=(latent<.55/(1+dev))&(testing>qa*patch*.52)
        wrong=(latent<(.77 if regime==1 else .055)) if tool else np.zeros_like(latent,bool)
        initial=wrong.copy()
        skill=base.copy()
        if a==2:skill+=.135
        if a==3:skill+=.08
        if a==4:skill[:,:4]+=.27
        if a==10:skill+=.045
        if a==1:skill[:,:6]+=.31
        totals={}
        for t,(ask,try1,try2,miss,accept,access,idea,flag,othercheck,retest) in enumerate(draws):
            due=ask<demand
            # Master assigns up to one outstanding case each period before retirement.
            direct=due&(due.cumsum(1)==1)&(t<6)&(a==0)
            work=due&~direct
            broken=(drift<.30)&(t>=6)&(t<8)
            available=access<np.where(poor,.90 if tool else .32,.98 if tool else .82)
            if a==11:available=np.ones_like(work)
            if regime==2 and tool:available&=access<.42
            if a==4 and t>=3:available|=access<.84
            if a==1 and t<6:available[:,t]=True
            live=available&work
            fit=np.clip(skill-(.32 if regime==2 else 0),.04,.98)
            valid=try1<fit
            alternative=(idea<.25)&novice
            # A defective specification disagrees with actual need on a subset.
            mismatch=wrong&(idea<.46)
            def check(ok,draw1,draw2):
                if a==11:return ok
                if not tool:return np.where(ok,draw1<(.95 if a==5 else .90),draw2<.055)
                formal=ok^mismatch
                fp=.018+.24*residual+.19*broken+.2*(regime==2)
                fn=.025+.17*residual+.13*broken
                result=np.where(formal,draw1>=fn,draw2<fp)
                if a==8:result&=np.where(ok,othercheck>.035,othercheck<.04)
                return result
            first=check(valid,miss,accept)
            retry=live&~first&(flag<(.82 if tool else .15))
            if a==11:retry=live&~first
            second=try2<np.minimum(.99,fit+.11*(a==7))
            ok=np.where(retry,second,valid)
            passed=np.where(retry,check(second,retest,1-retest),first)
            good=live&passed&ok
            false=live&passed&~ok
            reject=live&~passed&ok
            dispute=live&((first!=valid)&(flag<.45)|(flag>.985))&(a==9)
            repair=dispute&(first!=valid)&(othercheck<.94)
            wrong=wrong&~repair.any(1,keepdims=True)
            residual=residual&~repair.any(1,keepdims=True)
            skill=np.clip(skill+retry*([.005,.011,.012,.008,.012,.007,.009,.035,.009,.009,.018,.009][a]),0,.99)
            if a==4 and t==3:skill[:,4:12]+=.12
            def count(x):return x.sum(1)
            attempts=count(live)+count(retry)
            maintenance=np.full(N,.19 if tool else .03)+.65*broken[:,0]*tool
            checks=attempts*([.22,.22,.22,.18,.19,.13,.025,.04,.065,.035,.04,0][a])
            adjudication=count(dispute)*.65
            operating=checks+maintenance+adjudication+attempts*.17
            verified=count(good|direct)
            net=verified-operating-count(false)*3.
            cash=.23*count(live&passed)-checks-maintenance-adjudication
            metrics=dict(demand=count(due),attempts=attempts,access=count(live),correct=verified,
                observed=verified+count(false),falseAccept=count(false),falseReject=count(reject),
                invalid=count(live&~ok),valid=count(live&ok),mismatch=count(mismatch&live),
                novel=count(good&alternative),excluded=count(good&poor),checks=checks,maintain=maintenance,
                challenge=adjudication,learner=.17*attempts,postCash=cash*(t>=6),postCorrect=verified*(t>=6),
                preCorrect=verified*(t<6),net=net)
            for k,x in metrics.items():totals[k]=totals.get(k,0)+x
        totals.update(dev=np.full(N,dev),qa=np.full(N,qa),patch=np.full(N,patch),install=np.full(N,install),
            other=np.full(N,other),transfer=(transfer<skill).mean(1),defect=initial[:,0]*1.,remaining=wrong[:,0]*1.)
        totals['net']-=invest+other
        results.append(totals)
        rows.extend(dict(regime=regime,demandRate=demand,arm=a,id=i,**{k:v[i] for k,v in totals.items()}) for i in range(N))
    def delta(a,b,k):return results[a][k]-results[b][k]
    if regime==0:
        test('H2 '+str(demand),delta(6,0,'net'))
        if demand==.85:
            for name,a,b,k in [('H1',6,2,'correct'),('H3',6,3,'novel'),('H4',6,1,'excluded'),('H5',7,6,'transfer'),('H6 ordinary',6,2,'net')]:test(name,delta(a,b,k))
            test('H8',results[7]['postCash'])
    if regime==1 and demand==.85:
        test('H6 shared',delta(2,6,'net'))
        test('H7',delta(9,6,'net'))
report('study',rows,['regime','demandRate','arm'])
save('tests',tests)
