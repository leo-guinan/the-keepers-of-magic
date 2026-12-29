from study import *
def data(f):
    rows=list(csv.DictReader(open(f+'.csv')))
    return lambda g,a,k:np.array([float(x[k]) for x in rows if int(x['regime'])==g and int(x['arm'])==a])
s=data('stewards')
b=data('finance')
def x(a,k='coverage',g=0):return s(g,a,k)
tests=[]
def test(name,v,threshold=False):
    for j,y in enumerate(np.split(v,2)):
        se=y.std(ddof=1)/8
        tests.append(dict(name=name,block=j,delta=y.mean(),se=se,passed=y.mean()>=(0 if threshold else 2.7*se)))
test('H1 cost',x(1,'cost')-x(5,'cost'))
test('H1 service',x(5)-x(1)+.05,True)
test('H2',x(6)-x(2))
test('H3',x(12,'unrecognized')-x(2,'unrecognized'))
test('H4',b(0,1,'coverage')-.95,True)
test('H5',x(7,'value',1)-x(13,'value',1))
test('H6',x(5,'decayed'))
test('H7',x(14,'nominal')-x(10,'nominal'))
test('H8 coverage',x(7,'last')-x(7,'first')+.05,True)
test('H8 cost',1.25*x(7,'firstFee')-x(7,'lastFee'),True)
save('tests',tests)
for g in range(3):
    print(g,'pool',b(g,3,'coverage').mean(),'separate',b(g,1,'coverage').mean(),'break-even overhead', (x(1,'value',g)-x(5,'value',g)).mean()+28)
# Zero-demand sensitivity and a capacity-constrained bridge to uncovered tasks.
import gzip
counts=np.zeros((128,8,4,2))
with gzip.open('appointments.csv.gz','rt') as f:
    for row in csv.DictReader(f):
        if row['regime']=='0' and row['arm']=='7' and row['candidate']=='0':
            counts[int(row['institution']),names.index(row['duty']),int(row['generation'])]=[int(row['due']),int(row['fulfilled'])]
d,h=counts.sum(1).transpose(2,0,1)
valid=(d[:,0]>0)&(d[:,3]>0)
print('H8 both active',valid.sum(),(h[valid,3]/d[valid,3]-h[valid,0]/d[valid,0]).mean())
# Three independent workers per institution, randomly timed gaps.
r=np.random.default_rng(50005)
jobs=[row for row in csv.DictReader(open('bridge.csv')) if row['arm']=='5' and row['match']=='1']
match=[]
for j,row in enumerate(jobs):
    i=j//3
    gen=r.integers(4)
    qualified=r.random(8)<.55
    slots=int(row['stewardTasks'])
    used=0
    for k in range(8):
        n=min(slots,int(counts[i,k,gen,0]-counts[i,k,gen,1])) if qualified[k] else 0
        slots-=n
        counts[i,k,gen,1]+=n
        used+=n
    match.append(dict(worker=j,institution=i,generation=gen,offered=row['stewardTasks'],served=used))
save('matches',match)
print('match',sum(x['served'] for x in match),sum(float(x['offered']) for x in match),d.sum()-h.sum())
