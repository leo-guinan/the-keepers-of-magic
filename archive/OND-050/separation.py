from study import *
import itertools
# Controlled rights experiment. Compare a steward to the same person without an appointment.
rng=np.random.default_rng(50006)
u=rng.random((384,4))
out=[]
for own,authority,knowledge,benefit,reputation,obligation in itertools.product([0,1],repeat=6):
    consent=u[:,0]<.65+.2*benefit
    accepted=consent&bool(obligation)
    competent=u[:,1]<.4+.5*knowledge
    # limited, consented service warrant independent of administrative control
    warrant=accepted&(u[:,2]<.92)
    actual=accepted&competent&(warrant|bool(authority))&(u[:,3]<.9)
    out.append(dict(owner=own,admin=authority,knowledge=knowledge,benefit=benefit,reputation=reputation,
        duty=obligation,accepted=accepted.mean(),fulfilled=actual.mean(),nominal=(accepted&~actual).mean()))
save('rights',out)
# Equal realized PV diagnostic for variable maintenance flows. Rescale before replay.
for g in range(3):
    _,_,_,_,shock=world(50002,128,g)
    revenue=np.random.default_rng(50800+g).lognormal(-.18,.6,(128,1,24))*(1-.8*shock)
    print(g,disc.sum()/(revenue@disc).mean())
