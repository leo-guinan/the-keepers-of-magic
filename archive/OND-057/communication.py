import numpy as np
r=np.random.default_rng(57004)
# Identical receivers, budgets and observations across communication treatments.
n,m=128,48
def u():return r.random((n,m))
anomaly=u()<.63
signal=.33+.37*anomaly+.26*(u()-.5)
ability=u()
means=.15+u()*.55
willing=u()
recipient=u()
# cost, recoverable signal, dependence on author's translation skill, persuasion
design=[[0,.39,0,.01],[.1,.46,.15,.01],[.65,.84,.44,0],[.38,.76,.18,.08],
        [.49,.82,.23,.03],[.94,.96,.15,0],[.79,.9,.26,0],[.73,.88,.03,.035]]
rows=[]
for cost,fidelity,depend,persuasion in design:
    score=.35+(signal-.35)*(fidelity-depend*(1-ability))+.3*(recipient-.5)+persuasion
    rows.append(score)
scores=np.array(rows)
cost=np.array(design)[:,0,None,None]
# constrained investigators can still submit the raw observation
effective=np.where(means>=cost,scores,scores[0])
panel=np.stack([scores,effective,scores])
recognized=panel>.54
order=np.argsort(np.argsort(-panel,axis=3),axis=3)
funded=recognized&(order<12)
np.savez_compressed('communication.npz',anomaly=anomaly,ability=ability,means=means,design=design,
                     scores=panel,recognized=recognized,funded=funded)
