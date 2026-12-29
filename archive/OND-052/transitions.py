from common import *
r=np.random.default_rng(52002)
def u():return r.random((256,10))
fit,exam,scope,risk,slip,delay=[u() for _ in range(6)]
loss=np.where(risk<.16,18.,3.)
rows=[]
for env,threshold in enumerate([1,.8,.35]):
    good=fit<threshold
    for a in range(5):
        # retest, passport, scoped passport, supervised, unsupported claim
        flag=scope<np.where(good,.06,.87)
        retest=[np.ones_like(good),np.zeros_like(good),flag,np.zeros_like(good),np.zeros_like(good)][a]
        examPass=exam<np.where(good,.975,.055)
        ok=~retest|examPass
        wait=.25+.5*delay+1.75*retest+.25*(a==3)
        missed=(delay<wait/4)
        work=ok&~missed
        bad=work&((~good)|(slip<.015))
        damage=bad*loss*(.22 if a==3 else 1)
        demo=1.2*retest
        admin=.12+.18*retest
        transfer=[0,.24,.36,.30,0][a]
        upkeep=[0,.14,.2,.14,0][a]
        supervisor=.85*work*(a==3)
        # Public test subsidy leaves only .03 in variable test cost to receiver
        participant=-demo-.25*wait-.08*retest
        institution=-.12-.03*retest-transfer-upkeep-.25*damage-supervisor
        beneficiaries=3*work-.75*damage-.07*retest
        total=participant+institution+beneficiaries
        if a==0:base=(demo+admin,wait,work,damage,total,institution)
        avoided=base[0]-demo-admin
        earlier=.25*(base[1]-wait)+3*(work.astype(float)-base[2])
        change=damage-base[3]
        inherited=avoided+earlier-transfer-upkeep-supervisor-change
        assert np.allclose(inherited,total-base[4])
        data=dict(repeated=demo,admin=admin,wait=wait,missed=missed,rejected=~ok,wrong=bad,damage=damage,
            participant=participant,institution=institution,beneficiary=beneficiaries,avoided=avoided,
            deployment=earlier,incrementalLoss=change,supervision=supervisor,value=inherited,receiverGain=institution-base[5],
            divergence=(inherited>0)&(institution<base[5]))
        for i in range(256):
            rows.append(dict(env=env,arm=a,id=i,acquisition=8,originalDemo=1.2,decay=0,transfer=10*transfer,
                maintenance=10*upkeep,**{k:v[i].sum() for k,v in data.items()}))
report('moves',rows,['env','arm'])
save('expiry',[dict(rate=p,idle=t,maintenance=p*t,test=1.5,cheaper=int(p*t>1.5)) for p in [.04,.14,.3] for t in range(1,25)])
# Counterfactual burden sharing and a high-consequence setting.
out=[]
for env in range(3):
    for a in [1,2,3]:
        sample=[row for row in rows if row['env']==env and row['arm']==a]
        for mult in (1,4):
            value=np.mean([row['value']-(mult-1)*row['incrementalLoss'] for row in sample])
            receiver=np.mean([row['receiverGain']-.25*(mult-1)*row['incrementalLoss'] for row in sample])
            out.append(dict(env=env,arm=a,mult=mult,value=value,receiver=receiver,minimumSubsidy=max(0,-receiver)))
save('sensitivity',out)
