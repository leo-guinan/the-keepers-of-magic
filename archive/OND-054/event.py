from keeper import *
from copy import deepcopy
from random import Random
from itertools import product
S,T,W=[read('../OND-051',x) for x in ['slots','tasks','witness']]
assert verify(S,T,W)==144
for mode in range(5):
    v=deepcopy(W)
    if mode==0:v.pop()
    if mode==1:v[1]['optimal']=v[0]['optimal']
    if mode==2:v[0]['optimal']='842'
    if mode==3:v[0]['optimal']='-1'
    if mode==4:v[0]['deficientSet']='2'
    try:verify(S,T,v)
    except ValueError as e:print('rejected',e)
    else:raise AssertionError
# Compare against brute-force optimal assignments on tiny unfamiliar instances.
r=Random(54004)
for test in range(100):
    s=[dict(slot=i,institution='0',generation='0',skills=''.join(r.choices('01',k=4))) for i in range(4)]
    t=[dict(task=i,institution='0',generation='0',duty=str(i)) for i in range(4)]
    def edges(i):return [j for j,row in enumerate(s) if row['skills'][i]=='1']
    m=max((z for z in product(*[[-1]+edges(i) for i in range(4)]) if len(set(z)-{-1})==4-z.count(-1)),key=lambda z:-z.count(-1))
    subset=min(product([0,1],repeat=4),key=lambda b:4-sum(b)+len({j for i in range(4) if b[i] for j in edges(i)}))
    assert verify(s,t,[dict(task=i,optimal=m[i],deficientSet=str(subset[i])) for i in range(4)])==4-m.count(-1)
print('100 fresh instances passed')
