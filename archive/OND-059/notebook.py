from util import *
from itertools import product
r=np.random.default_rng(59004)
n=1024
# Candidate 17 survives. An incorrect notebook swaps in a spurious exclusion.
order=r.random((n,18)).argsort(1)
ranks=order.argsort(1)+1
old=r.integers(0,17,n)
new=(old+r.integers(1,17,n))%17
work=r.uniform(.7,1.3,n)
rows=[]
for bits in product([0,1],repeat=7):
    sound,documented,read,trust,shift,inside,repeat=bits
    # Outside case: even correct exclusions do not prove the survivor. In the unsound
    # outside case one exclusion lacks support despite coincidental truth.
    truth=np.where(shift,new,17 if sound else old) if inside else np.full(n,18)
    true17=truth==17
    checkAll=np.where(inside,ranks[np.arange(n),np.minimum(truth,17)],19)
    fresh=work*np.where(repeat,checkAll,1)
    access=bool(documented and read and trust)
    overhead=.2*documented+.35*documented*read+.15*access
    for a in range(4):
        # Independent search can recognize the out-of-set cause at extra cost.
        tested=fresh.copy()
        wrong=np.zeros(n,bool)
        if a and access:
            if a==1:
                tested=np.zeros(n)
                wrong=~true17
            elif a==2:
                tested=work+np.where(true17,0,fresh-work*(repeat&(ranks[:,17]<checkAll)))
            elif a==3:
                # scope guard demands current signed exhaustive coverage and valid exclusions
                if sound and not shift and inside:tested=work
        cost=tested+(overhead if a else 0)
        loss=wrong*24
        saved=fresh-cost
        rows.append(dict(zip('correct documented intelligible trusted changed inside repeat'.split(),bits),
            arm=a,cases=n,available=int(access),fresh=fresh.mean(),tests=tested.mean(),workSaved=saved.mean(),
            error=wrong.mean(),success=(~wrong).mean(),net=(saved-loss).mean(),
            fullNet=(saved-loss).mean()-(17*.15+1.1+.5 if a else 0)))
save('notebook',rows)
