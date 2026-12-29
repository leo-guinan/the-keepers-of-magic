from study import *
def draw(seed,n):
    r=np.random.default_rng(seed)
    return r.random((9,n,6))
def award(x,a):
    return [0*x[0],np.ones_like(x[0]),.9+.2*x[0],4*(x[1]<.25),2*x[2],.5+x[3],x[4]*2,2*(x[5]<.5)][a]
train=draw(50104,4096)
x=draw(50004,384)
gap=1+(x[6,:,0]*5).astype(int)
mask=np.arange(6)<gap[:,None]
rows=[]
for a in range(8):
    pay=award(x,a)*mask/max(.001,award(train,a).mean())
    for match in range(2):
        income=pay*(mask.sum()/max(1,pay.sum()) if match else 1)
        distress=(np.cumsum(.72*mask-income,axis=1)>.85)&mask
        work=mask&(x[7]<[0,0,.92,.75,.72,.7,.88,0][a])
        discoveries=work&(x[2]<[0,0,.04,.12,.21,.05,.1,0][a])
        change=.06*work.sum(1)-.04*gap-.04*distress.sum(1)
        fit=np.clip(.5+.32*x[8,:,0]+.13*change+.04*discoveries.sum(1)-.025*distress.sum(1),0,1)
        later=(24-gap)*fit*(1+change)
        interim=work.sum(1)*[0,0,.25,.4,.35,.82,.55,0][a]
        # replace a separate contractor only when the bridge actually serves a task
        for i in range(384):
            rows.append(dict(match=match,arm=a,id=i,gap=gap[i],income=income[i].sum(),distress=distress[i].sum(),
                skillChange=change[i],fit=fit[i],discoveries=discoveries[i].sum(),interim=interim[i],
                future=later[i],production=later[i]+interim[i],stewardTasks=work[i].sum()*(a==5)))
table('bridge',rows,['match','arm'])
