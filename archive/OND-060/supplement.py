from util import *
# Randomized independent donor experiment using preassigned labels on history twins.
# Each history pair has a shared shock. Random label selects delayed member.
P=list(csv.DictReader(open('prior.csv')))
T=list(csv.DictReader(open('twins.csv')))
r=np.random.default_rng(601)
u,v,w,z=r.random((4,len(P)))
pairs=[]
for j,x in enumerate(P[:4608]):
 c,s,m=int(x['level']),int(x['stage']),int(x['expected_end'])
 p=float(x['preference'])
 start=u[j]<min(.995,.54+.105*s+.25*p+.22*(c==1))
 branch=0 if not start else 1 if v[j]>=[.04,.45,.8][c-1] else 2+int(4*w[j])
 delayed=[0,m,np.ceil(m*.25),np.ceil(m*.4),m+8,12][branch]
 early=[1,3+int(5*p),5+int(8*p)][c-1]
 a=int(x['early'])
 costs=[early,delayed] if a==0 else [delayed,early]
 t=T[j]
 pairs.append(dict(id=j,level=c,early=a,left=costs[0],right=costs[1],mae=abs(costs[1-a]-float(t['remaining']))))
print(report('randomized',pairs,['level']))
# Find identical observed trial states at same stage, plan and actual cost
seen={}
for t in T:
 x=P[int(t['row'])]
 if x['level']!='3':continue
 key=(x['stage'],x['steps'],x['intent'],t['actual'],t['output'])
 if key in seen and float(t['saved'])*float(seen[key]['saved'])<0:
  print(key,seen[key],t);break
 seen[key]=t
