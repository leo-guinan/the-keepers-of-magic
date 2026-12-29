from util import *
r=np.random.default_rng(53001)
shape=(128,24)
def u():return r.random(shape)
p=.15+.75*u()
noise=r.normal(size=shape)
prior,attempt,second,error,fix,leak,check,need,master,marker,novel,unrelated,history=[u() for _ in range(13)]
future=r.random((12,*shape))
adopt=r.random((12,*shape))
rows=[];tests=[]
def screen(label,v,margin=False):
    for j,h in enumerate(np.split(v,2)):
        se=h.std(ddof=1)/8
        tests.append(dict(test=label,block=j,mean=h.mean(),se=se,passed=h.mean()>=(0 if margin else 2.7*se)))
oracle=[]
for g in range(5):
    result=[]; options=[]
    strict=g==2
    cap=6 if g==3 else 24
    quick=1/6 if g==4 else .8
    fit=.1+.8*unrelated if g==1 else p
    target=novel<p
    for a in range(12):
        # Candidate challenge and real attempt are distinct when an exercise precedes deployment
        real=a in (5,6,7,8,9,10)
        direct=a==11
        adaptive=(history<.45)
        raw=fit if real else p
        sigma=[0,.15,.105,.25,.18,.19,.16,.15,.16,.19,.13,0,0][a]
        score=np.clip(raw+sigma*noise,0,1)
        if a in (0,11):score=np.full(shape,.525)
        if a==10:score=np.where(adaptive,score,np.clip(p+.24*noise,0,1))
        if a==12:score=p
        admitted=score>.42 if a in (1,2,3,4) else np.ones(shape,bool)
        if a==7:admitted=score>.32
        if a==12:admitted=(attempt<fit)
        hours=np.broadcast_to([0,0,0,0,0,.55,.12,.48,.98,.55,np.where(adaptive,.52,.12),quick,0][a],shape)
        if strict and not direct:hours=np.maximum(hours,.48)
        staffed=np.cumsum(hours*admitted,axis=1)<=cap+1e-8
        run=admitted&staffed
        mh=hours*run
        # Paid participant-hours capped at 2 per requirement
        ch=[run,.6+run,.95+run,.15+run,1.+run,run,2.*run,1.5*run+.35*(~run),1.35*run,run,run*1.,0.*run,run][a]*1.
        if real:score=np.where(run,score,.525)
        assert ch.max()<=2 and mh.sum(1).max()<=cap+1e-7
        rawOK=attempt<fit
        if a==6:rawOK=rawOK|(second<fit)
        if direct:rawOK=master<.995
        failed=run&~rawOK
        corrected=failed&(fix<[0,.05,.05,0,.05,.8,.1,.66,.94,.8,.65,0,0][a])
        correct=run&rawOK|corrected
        # Independent acceptance, rejected outputs generate no revenue
        accepted=correct&(check<.99)
        hazard=failed&~corrected&(leak<(.0 if strict else .28))
        loss=hazard*18.
        production=accepted*6.
        design=np.ones(shape)*[0,.18,.34,.04,.24,.16,.18,.3,.15,.21,.25,0,0][a]
        verify=.22*run+.14*(a==6)*run+.16*strict*run
        repair=.38*corrected
        scrap=.12*failed
        delay=.25*~accepted+.09*ch
        displaced=.55*mh
        preserve=accepted*.34*(a==9)
        admin=np.ones(shape)*.12
        overhead=design+verify+repair+scrap+preserve+admin
        cost=ch+1.45*mh+overhead+delay+displaced+loss
        # Four accounts. Compensation paid for unsuccessful work too.
        wage=1.14*ch
        pay=2.2*mh
        fee=4.1*accepted
        operator=fee-wage-pay-overhead
        beneficiary=production-fee-delay-loss
        candidate=wage-ch
        teacher=pay-2*mh
        assert np.allclose(operator+beneficiary+candidate+teacher,production-cost)
        # Information trial has no instruction effect. Separate future production panel.
        decision=score>=.6
        info=decision*np.where(target,1.,-1.5)
        gain=[.01,.02,.025,0,.07,.115,.065,.16,.17,.115,.09,0,0][a]
        gain=gain*(run if real or a in (0,11,12) else 1)
        after=np.minimum(.99,p+gain)
        later=future<after
        delta=later.astype(int)-(future<p)
        # Independent future demand for reusable instruction
        reuse=(adopt<.24)*accepted*(a==9)*.36
        helpRate=(need>after)
        metrics=dict(production=production,loss=loss,accepted=accepted,failed=failed,attempted=run,ch=ch,mh=mh,
            design=design,verify=verify,scrap=scrap,repair=repair,delay=delay,displaced=displaced,preserve=preserve,
            admin=admin,cost=cost,fee=fee,wage=wage,masterPay=pay,operator=operator,beneficiary=beneficiary,
            candidate=candidate,teacher=teacher,brier=(score-target)**2,prior=(.525-target)**2,
            future=later.mean(0),help=helpRate,masterGain=(marker<.5*mh)&(master>=.995))
        options.append((mh,[production-cost+(t>0)*info+.65*delta[:t].sum(0)+reuse[:t].sum(0) for t in (0,4,12)]))
        m={k:v.mean(1) for k,v in metrics.items()}
        for t in (0,4,12):
            m['info'+str(t)]=info.mean(1)*(t>0)
            m['development'+str(t)]=delta[:t].sum(0).mean(1)*.65
            m['reuse'+str(t)]=reuse[:t].sum(0).mean(1)
            m['net'+str(t)]=m['production']-m['cost']+m['info'+str(t)]+m['development'+str(t)]+m['reuse'+str(t)]
        result.append(m)
        for i in range(128):rows.append(dict(setting=g,arm=a,id=i,**{k:v[i] for k,v in m.items()}))
    # Hindsight multiple-choice knapsack over actual offered actions, including abstention.
    for h,t in enumerate((0,4,12)):
        if g!=3:
            best=np.maximum(0,np.max([z[h] for hours,z in options],axis=0)).mean(1)
        else:
            dp=np.zeros((128,601))
            for j in range(24):
                nxt=dp.copy()
                for hours,z in options:
                    weights=np.rint(hours[:,j]*100).astype(int)
                    for w in np.unique(weights):
                        idx=np.flatnonzero(weights==w)
                        nxt[idx,w:]=np.maximum(nxt[idx,w:],dp[idx,:601-w]+z[h][idx,j,None])
                dp=nxt
            best=dp[:,-1]/24
        assert all((best+1e-8>=m['net'+str(t)]).all() for m in result)
        for i,b in enumerate(best):oracle.append(dict(setting=g,arm=12,horizon=t,id=i,net=b))
    def v(a,k):return result[a][k]
    if g<2:screen('H4 '+str(g),v(5,'prior')-v(5,'brier'))
    if g==0:
        screen('H1 output',v(5,'accepted')-.6,True)
        screen('H1 accuracy',v(1,'brier')+.02-v(5,'brier'),True)
        screen('H2',v(5,'future')-v(4,'future'))
        screen('H3',v(0,'cost')-v(5,'cost'))
        screen('H5',v(5,'help')-v(7,'help'))
        screen('H6',v(9,'reuse12')-v(9,'preserve'))
        for k in ['operator','candidate','teacher','beneficiary']:screen('H7 '+k,v(9,k),True)
        screen('H8',(v(9,'operator')>=0)*1.-.8,True)
report('oracle',oracle,['setting','arm','horizon'])
means=report('combine',rows,['setting','arm'])
save('tests',tests)
contrasts=[]
for x in means:
    for t in ['0','4','12']:
        best=max([z for z in means if z['setting']==x['setting'] and z['arm'] not in [x['arm'],12]],key=lambda z:z['net'+t])
        contrasts.append(dict(setting=x['setting'],arm=x['arm'],horizon=t,comparator=best['arm'],
            **{k:x[k]-best[k] for k in ['production','info'+t,'development'+t,'reuse'+t,'cost','net'+t]}))
save('contrasts',[dict(zip('setting arm horizon comparator production information development reuse cost net'.split(),x.values())) for x in contrasts])
