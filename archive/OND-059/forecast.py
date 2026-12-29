from util import *
raw=list(csv.DictReader(open('../OND-058/contributions.csv')))
src=[x for x in raw if x['verified']=='1' and x['type']!='resolve']
assert len(src)==1158 and sum(x['verified']=='1' and x['type']=='resolve' for x in raw)==3
r=np.random.default_rng(59001)
rows=[]
for j,x in enumerate(src):
    kind=x['type']
    # Extensions are hypotheses about the content of a receipt, never historical classifications.
    role=r.choice(dict(ruleOut=['elimination','negative','impossible','counterexample'],reformulate=['translation'],dependency=['constraint','decomposition'],observation=['observation'],design=['decomposition'],recruit=['translation'],instrument=['instrument','verification'])[kind])
    bits=r.uniform(.05,1.5)
    work=r.uniform(.4,2.5)
    need=r.uniform(.08,.9)
    known=r.random()*.7
    estimate=12*work*need*(1-known)
    rows.append(dict(id=j,**x,role=role,bits=bits,work=work,need=need,known=known,estimate=estimate,blind=5.4*bits))
save('forecast',rows)
