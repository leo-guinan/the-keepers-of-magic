import numpy as np,csv,gzip,math
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
def save(name,keys,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(keys.split());w.writerows(rows)
def read(name):return list(csv.DictReader(open('../OND-050/'+name+'.csv')))
names='preservation verification maintenance protection compensation correction education reactivation'.split()
tasks=[]
with gzip.open('../OND-050/appointments.csv.gz','rt') as f:
    for x in csv.DictReader(f):
        if (x['regime'],x['arm'],x['candidate'])==('0','7','0'):
            tasks.extend([(int(x['institution']),names.index(x['duty']),int(x['generation']))]*(int(x['due'])-int(x['fulfilled'])))
tasks.sort()
org,k,time=np.array(tasks).T
r=np.random.default_rng(50005)
slots=[]; skills=[];original=np.full(len(k),-1)
jobs=[x for x in read('bridge') if x['arm']=='5' and x['match']=='1']
for j,x in enumerate(read('matches')):
    g=r.integers(4)
    q=r.random(8)<.55
    skills.append(q)
    n=int(jobs[j]['stewardTasks'])
    indices=np.flatnonzero((org==j//3)&(time==g)&q[k]&(original<0))[:n]
    assert list(map(int,x.values()))==[j,j//3,g,n,len(indices)]
    original[indices]=np.arange(len(slots),len(slots)+len(indices))
    slots.extend([(j,j//3,g)]*n)
worker,home,when=np.array(slots).T
skill=np.array(skills)[worker[:,None],k]
local=home[:,None]==org
gap=time-when[:,None]
historical=local&skill&(gap==0)
assert (len(worker),len(k),(original>=0).sum())==(841,556,143)
labels='discovery time geography capability freshness affiliation authority consent compensation verification'.split()
def overlay(seed):
    rng=np.random.default_rng(seed)
    def draw():return rng.random((384,len(k)))[worker]
    d,geo,fresh,auth,yes,proof,lesson,perf=[draw() for _ in range(8)]
    wage=np.where(rng.random(384)[worker]<.5,1,2)[:,None]
    money=rng.permutation(np.repeat([1,2],278))[None,:]
    gates=[(d<.43)|(local&(d<.72)),gap==0,geo<.78,skill,fresh<.8,local,auth<.76,yes<.84,
           np.broadcast_to(wage<=money,local.shape),proof<.83]
    return gates,d,auth,lesson,perf,wage,money
def solve(mask,cert=False):
    mat=csr_matrix(mask.T)
    m=maximum_bipartite_matching(mat,perm_type='column')
    if cert:
        left=m<0
        while True:
            right=mask[:,left].any(1)
            more=left|right[m]
            if np.array_equal(more,left):break
            left=more
        assert (~left).sum()+right.sum()==(m>=0).sum()
        return m,left,right
    return m
if __name__=='__main__':
    save('slots','slot worker institution generation skills',[(i,*s,''.join(map(str,np.array(skills[s[0]],int)))) for i,s in enumerate(slots)])
    save('tasks','task institution duty generation originalSlot',[(i,*s,original[i]) for i,s in enumerate(tasks)])
    m,L,R=solve(historical,True)
    save('witness','task original optimal deficientSet',zip(range(556),original,m,L.astype(int)))
    print('historical',sum(m>=0),L.sum(),R.sum(),'isolated',sum(~historical.any(0)))
    G=overlay(51001)[0]
    bits=sum(g.astype(np.uint16)<<i for i,g in enumerate(G))
    rows=[]
    for a in range(1024):
        mask=bits&a==a
        m,l,r=solve(mask,True)
        rows.append((a,mask.sum(),sum(m>=0),l.sum(),r.sum()))
    save('subsets','mask edges maximum deficientTasks neighborSlots',rows)
    v=[int(x[2]) for x in rows]
    save('orders','gate alone sequential releaseLast meanLoss',[(label,v[1<<i],v[(2<<i)-1],v[1023^(1<<i)]-v[-1],sum((v[a]-v[a|1<<i])/10/math.comb(9,a.bit_count()) for a in range(1024) if not a&(1<<i))) for i,label in enumerate(labels)])
