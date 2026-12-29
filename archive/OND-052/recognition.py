from common import *
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching as match
def load(name):return list(csv.DictReader(open('../OND-051/'+name+'.csv')))
slots=load('slots');tasks=load('tasks')
def col(data,key):return np.array([int(x[key]) for x in data])
worker=col(slots,'worker')
home=col(slots,'institution')
org=col(tasks,'institution')
skill=np.array([list(map(int,x['skills'])) for x in slots])[:,col(tasks,'duty')].astype(bool)
local=home[:,None]==org
time=col(slots,'generation')[:,None]==col(tasks,'generation')
assert len(worker)==841 and len(org)==556
rows=[];results=[]
def ratio(x,y):return x.sum()/max(1,y.sum())
for seed in range(52001,52017):
    r=np.random.default_rng(seed)
    def u():return r.random((384,556))[worker]
    poor=(r.random(384)<.4)[worker,None]
    # Same shortlist for all policies. Local candidates always visible.
    pool=time&((u()<.035)|local)
    foreign=u()<.38
    stale=(r.random(384)<.27)[worker,None]
    decay=stale&(u()<.32)
    ready=skill&~decay
    good=ready&(~foreign|(u()<.57))
    severe=r.random(556)<.18
    harm=np.where(severe,30.,3.)
    bias=(r.random(128)<.11)[home,None]
    misleading=(r.random(384)<.12)[worker,None]
    favor=local&(u()<.28)
    credential=skill^(u()<.09)
    history=(skill^(u()<.045))|bias
    claim=skill|misleading|(u()<.08)
    exam=good^(u()<.04)
    demo=good^(u()<.065)
    recip=(r.random((128,128))<.45)[home[:,None],org]
    solvent=~poor|(u()<.32)
    supervisor=u()<.83
    slip=u()<.012
    current=[]
    for a in range(15):
        idx=1 if a==14 else a
        evidence=[exam,exam,claim,credential,history,demo,credential,credential,history,credential,
                  np.where(severe,demo,history),np.where(foreign|stale,demo,history),good,good][idx]
        recognized=evidence.copy()
        permit=np.ones_like(pool)
        if a==0:recognized=local&(exam|(~good&solvent&supervisor));permit&=solvent
        if a==1:permit&=solvent
        if a in (2,3,6,9):recognized|=favor
        if a in (6,9):recognized&=recip|local
        if a==7:permit&=supervisor
        if a==9:permit&=~severe|(demo&~stale)
        if a in (10,11):permit&=~severe|exam
        allowed=pool&recognized&permit
        if a==12:allowed=time&good
        if a==13:allowed=np.zeros_like(pool)
        # Progressive decisions use observed results of prior assignments only.
        if a==8:
            m=np.full(556,-1);busy=np.zeros(841,bool);level=np.zeros(384,int)
            for j in np.argsort(col(tasks,'generation'),kind='stable'):
                allowed[:,j]&=(level[worker]>=0)&((level[worker]>0)|~severe[j])
                candidates=np.flatnonzero(allowed[:,j]&~busy)
                if candidates.size:
                    z=candidates[0];m[j]=z;busy[z]=True
                    level[worker[z]]+=1 if good[z,j] and not slip[z,j] else -2
        else:m=match(csr_matrix(allowed.T),perm_type='column')
        j=np.flatnonzero(m>=0);s=m[j]
        assert len(set(s))==len(j)
        fail=(~good[s,j])|slip[s,j]
        if a==0:fail&=~(supervisor[s,j]&~slip[s,j])
        if a==7:fail&=~(supervisor[s,j]&(r.random(len(j))<.8))
        n=len(j);ok=n-fail.sum()
        irrev=severe[j]&fail
        loss=harm[j][fail].sum()
        # one cost per distinct reviewed person-task pair
        review=pool&(local if a==0 else True)
        first=np.r_[True,np.diff(worker)!=0]
        qty=review[first].sum()
        assessment=qty*[.38,.32,.005,.018,.034,.16,.02,.018,.035,.025,.07,.09,0,0][idx]
        fixed=[128,0,0,15,27,5,20,15,24,32,32,44,0,0][idx]
        upkeep= [0,0,0,8,14,0,15,8,10,18,13,26,0,0][idx]
        supervision=n*.72*(a==7)
        if a==0:fixed+=1.2*(~good[s,j]).sum()
        if a==13:n=ok=556;fixed=128*7;assessment=0
        cost=assessment+fixed+upkeep+supervision+.12*n
        def errors(mask):
            return ratio(mask&allowed&~good,mask&~good),ratio(mask&~allowed&good,mask&good)
        fa,fr=errors(pool)
        x,y=errors(pool&foreign)
        row=dict(id=seed,arm=a,candidates=pool.sum(),capable=(pool&good).sum(),evidence=(pool&evidence).sum(),
         recognized=(pool&recognized).sum(),authorized=(pool&allowed).sum(),falseAccept=(pool&allowed&~good).sum(),
         falseReject=(pool&~allowed&good).sum(),far=fa,frr=fr,unfamiliar=(x+y)/2,gap=errors(pool&poor)[1]-errors(pool&~poor)[1],
         assigned=n,success=ok,irreversible=irrev.sum(),loss=loss,assessment=assessment,fixed=fixed,maintenance=upkeep,supervision=supervision,
         cost=cost,net=5*ok-loss-cost,sharedPayment=.5*loss*(a==9),unassignedLiability=loss*(a in (2,3,4,6)))
        if a==13:
            for key in list(row)[2:13]:row[key]=float("nan")
        rows.append(row);current.append(row)
    def v(a,k):return current[a][k]
    results.append([v(1,'assessment')-v(4,'assessment'),v(1,'irreversible')-v(4,'irreversible'),v(3,'unfamiliar')-v(5,'unfamiliar'),
        v(6,'success')-v(0,'success'),v(6,'irreversible')-v(9,'irreversible'),v(9,'frr')-v(6,'frr'),
        v(7,'net')-v(3,'net'),v(0,'gap')-v(6,'gap'),v(11,'net')-v(1,'net')])
report('recognition',rows,['arm'])
save('tests',[dict(test=k,first=x,second=y) for k,x,y in zip('H1cost H1harm H2 H3 H4 H4extraRejections H5 H7 H8'.split(),*np.array(results).reshape(2,8,-1).mean(1))])
