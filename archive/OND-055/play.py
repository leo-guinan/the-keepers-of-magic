from util import *
r=np.random.default_rng(55003)
rows=[]
follow=np.random.default_rng(55103)
for i in range(128):
    n=64
    u=lambda:r.random(n)
    skill=.3+.55*u()
    first=2+np.floor(8*(1-skill)+u()).astype(int)
    taste=u();pressure=u();fear=u()
    assigned=r.permutation(np.arange(n)%8)
    draws=r.random((4,n,12))
    later=follow.random((3,n))
    for a in range(8):
        # Shares decided after completion, negotiation uses both preferences
        research=[.04,.12+.55*taste,.95,.92,.08,.23,.85,.3+.45*taste][a]
        autonomy=[0,1,.12,1,.35,.5,1,.75][a]
        conceal=pressure*(1-autonomy)>.35+.6*fear
        hidden=conceal*np.minimum(12-first,1+np.floor(4*pressure).astype(int))
        left=12-first-hidden
        time=np.arange(12)[None,:]<left[:,None]
        search=time&(draws[0]<np.broadcast_to(research,n)[:,None])
        broad=[.25,.6,.09,.84,.4,.52,.95,.65][a]
        family=np.where(draws[1]<broad,1+(draws[2]*5).astype(int),0)
        success=search&(draws[3]<skill[:,None])
        diversity=sum(((family==k)&success).any(1) for k in range(1,6))
        attempts=search.sum(1)
        remaining=left-attempts
        discovery=(success&(family>=3)&(draws[3]<.12)).any(1)
        mastery=np.minimum(1,skill+.015*attempts+.018*diversity+remaining*[.005,.0,0,.01,.026,.02,.012,.013][a])
        invention=later[0]<(.015+.05*diversity+.16*discovery+.04*(a==5))
        transfer=later[1]<mastery
        sensitivity=pressure*(1-.6*autonomy)>.35+.6*fear
        for j in range(n):
            rows.append(dict(id=i*n+j,arm=a,assigned=int(assigned[j]==a),first=first[j],concealed=int(conceal[j]),hidden=hidden[j],
             attempts=attempts[j],diversity=diversity[j],discovery=int(discovery[j]),invention=int(invention[j]),transfer=int(transfer[j]),sensitivity=int(sensitivity[j]),mastery=mastery[j],other=remaining[j]))
report('play',rows,['arm','assigned'])
