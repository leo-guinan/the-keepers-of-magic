from util import *
r=np.random.default_rng(55002)
rows=[]
for i in range(128):
    # Separate service demands and audits, distinct from training or invention.
    change=r.random(24)<.27
    shortage=r.random(24)<.18
    restricted=r.random(24)<.23
    defect=r.random()<.32
    baseCost=r.uniform(.4,1.2)
    # methods share evidence lineages, availability and costs
    methods=[]
    for j in range(6):
        methods.append((baseCost if not j else r.uniform(.35,1.5),r.integers(3) if j else 0,
            r.random()<.6 if j else False,r.random()<.5 if j else False,r.random()<.5 if j else False,
            r.random()<.45,r.random()<.32))
    def evaluate(ids):
        cost=np.array([methods[j][0] for j in ids])
        # classify each recovered task by its first binding obstacle
        feasible=np.array([(~change|methods[j][2])&(~shortage|methods[j][3])&(~restricted|methods[j][4]) for j in ids])
        z=np.where(feasible,cost[:,None],3)
        return z.min(0),np.array(ids)[z.argmin(0)],feasible.any(0)
    for order in range(12):
        seq=[0,*r.permutation(np.arange(1,6))]
        for pos in range(1,6):
            ids=seq[:pos];j=seq[pos]
            before,_,available=evaluate(ids)
            after,chosen,served=evaluate(ids+[j])
            deployed=((chosen==j)&served).sum()
            recovered=~available&served
            saving=before-after
            execution=saving[available].sum()
            resilience=saving[recovered&change].sum()
            scarce=saving[recovered&~change&shortage].sum()
            access=saving[recovered&~change&~shortage].sum()
            assert np.isclose(execution+resilience+scarce+access,saving.sum())
            newLine=methods[j][1] not in [methods[k][1] for k in ids]
            audit=.6*newLine
            assumption=2*defect*newLine*(len({methods[k][1] for k in ids})==1)
            teaching=.8*methods[j][5]*(not any(methods[k][5] for k in ids))
            invention=1.5*methods[j][6]*(not any(methods[k][6] for k in ids))
            cost=.38+.014*24
            rows.append(dict(id=i,order=order,rank=pos+1,method=j,deploy=deployed,execution=execution,resilience=resilience,
              scarce=scarce,access=access,audit=audit,hidden=assumption,teaching=teaching,invention=invention,cost=cost,
              net=saving.sum()+audit+assumption+teaching+invention-cost))
save('portfolio',rows)
for p in range(2,7):
    s=[x for x in rows if x['rank']==p]
    never=[x for x in s if not x['deploy']]
    print(p,round(np.mean([x['net'] for x in s]),3),len(never),sum(x['net']>0 for x in never),sum(x['net']<0 for x in s))
