import numpy as np
r=np.random.default_rng(57002)
world=np.load('world.npz')
f=np.load('forecast.npz')
# Predeclared pilot readout, measured independently from outcome noise
l=world['latent']
pilot=np.clip((.55*l[2]+.45*l[1])*(~world['blocked'])+r.normal(0,.17,l[0].shape),0,1)
s=f['scores'].copy()
s[10]=.36*s[4]+.64*pilot
sel=f['selected'].copy()
sel[10]=np.argsort(np.argsort(-s[10],axis=1),axis=1)<10
assert np.all(sel.sum(2)==np.array([12]*10+[10,12])[:,None])
np.savez_compressed('locked.npz',score=s,selected=sel,pilot=pilot)
