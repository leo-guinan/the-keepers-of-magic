from util import *
r=np.random.default_rng(53003)
rows=[]
for i in range(128):
    n=140
    defect=r.random(n)<.16
    insight=r.random(n)<np.where(defect,.72,.035)
    strategic=(~insight)&(r.random(n)<.12)
    first=r.random(n)<np.where(defect,.92,.08)
    second=r.random(n)<np.where(defect,.94,.03)
    third=r.random(n)<np.where(defect,.95,.04)
    base=(r.random(n)<np.where(defect,.28,.73))
    for a in range(3):
        claim=(insight|strategic)&(a>0)
        upheld=claim&((first.astype(int)+second+third)>=2)
        corrected=upheld&defect
        wrong=upheld&~defect
        for k in range(7):
            m=np.arange(n)%7==k
            def count(x):return (m&x).sum()
            # credit and public correction benefit are distinct
            score=base.astype(int)+(a==2)*upheld*2
            expense=.2*count(claim)+.6*count(claim)+.3*count(claim&(first!=second))+.4*count(upheld)
            rows.append(dict(id=i,arm=a,type=k,defects=count(defect),claims=count(claim),strategic=count(claim&strategic),
             invalid=count(claim&~defect),correct=count(corrected),wrong=count(wrong),missed=count(defect&~corrected),
             points=score[m].sum(),expense=expense,net=4*count(corrected)-6*count(wrong)-expense))
report('challenges',rows,['arm','type'])
