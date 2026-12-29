"""Isolated teaching fixtures. No external engines or live authorization."""
import itertools
from util import save
rows=[]
def record(domain,case,passes,valid):
    rows.append(dict(domain=domain,case=case,checker=int(passes),requirement=int(valid)))
# Finite classical basis action, including clean scratch restoration.
for mask in range(16):
    cases=list(itertools.product([0,1],repeat=2))
    outputs=[(a,b^a^((mask>>(2*a+b))&1),a if mask==0 else 0) for a,b in cases]
    target=[(0,0,0),(0,1,0),(1,1,0),(1,0,0)]
    record('VQC',mask,[x[:2] for x in outputs]==[x[:2] for x in target],outputs==target)
record('VQC','clean',True,True)
# Finite proof by enumeration: submitted proof must list each witness.
# Manuscript requires all three inputs, formal premise may omit the endpoint.
for bound in [2,3]:
    for limit in [2,3]:
        proof=[(n,n+1) for n in range(bound)]
        valid=proof==[(n,n+1) for n in range(bound)] and all(x<=limit for n,x in proof)
        record('LANG',f'{bound}-{limit}',valid,valid and bound==3)
# A receipt can be authentic but insufficient for this action.
for signed,scope,current,accepted in itertools.product([0,1],repeat=4):
    record('EPI',f'{signed}{scope}{current}{accepted}',signed and accepted,signed and scope and current and accepted)
for domain in ['VQC','LANG','EPI']:
    assert any(x['domain']==domain and x['checker'] and not x['requirement'] for x in rows)
save('interfaces',rows)
