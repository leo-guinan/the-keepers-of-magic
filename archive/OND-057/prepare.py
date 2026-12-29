import numpy as np
n,m=128,48
r=np.random.default_rng(57001)
def u():return r.random((n,m))
# World facts known to simulator, inaccessible to assessors
nov,stakes,feasible,contrast,branch,scope,deadline,attention,link=[u() for _ in range(9)]
latent=np.stack([nov,stakes,feasible,contrast,branch,scope,deadline,1-attention,link])
rep=u()
outside=nov>.72
fashion=attention>.78
unanswerable=u()<.14
old=(nov<.24)&(attention>.52)
# Different observers see noisy signs of the same facts
def ratings():
    return np.clip(latent+r.normal(0,.24,latent.shape),0,1)
x=ratings()
def assess(x):
    o,s,t,d,b,w,e,h,c=x
    return .27*s+.24*t+.14*d+.15*b+.1*c+.1*w-.15*outside+.09*fashion
anon=assess(x)
expert=anon+.30*(rep-.5)
immediate=x[1]*x[2]*(1-.55*x[6])
information=x[3]*x[2]
generative=x[4]*(.4+.6*x[8])
multi=(anon+assess(ratings())+assess(ratings()))/3+.12*outside
base=np.stack([u(),u(),rep,expert,anon,immediate,information,generative,multi,anon,anon,multi])
def top(s,k=12):
    return np.argsort(np.argsort(-s,axis=1),axis=1)<k
def budget(s):
    selected=np.array([top(y) for y in s])
    reserved=top(np.where(outside,anon,-10),4)&outside
    selected[9]=top(anon+2*reserved)
    return selected
selection=budget(base)
# Adaptive marginal ranking by underserved evidence dimensions, no outcome access
counts=np.zeros((n,9))
bucket=x.argmax(0)
selection[11]=False
for step in range(12):
    scores=multi-.06*np.take_along_axis(counts,bucket,axis=1)
    j=np.where(selection[11],-np.inf,scores).argmax(1)
    selection[11,np.arange(n),j]=True
    counts[np.arange(n),bucket[np.arange(n),j]]+=1
np.savez_compressed('world.npz',latent=latent,blocked=unanswerable,old=old)
np.savez_compressed('forecast.npz',ratings=x,rep=rep,outside=outside,fashion=fashion,scores=base,selected=selection)
