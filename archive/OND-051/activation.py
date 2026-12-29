from network import *
from scipy.optimize import linear_sum_assignment
G,d,auth,lesson,perf,wage,money=overlay(51001)
free=~np.isin(np.arange(841),original[original>=0])
todo=np.flatnonzero(original<0)
# A half-hour module uses slack within one reserved slot. Major retraining excluded.
near=(lesson<.45)&~skill
familiar=(lesson<.14)&near
base=free[:,None]&G[2]&G[7]&(abs(gap)<=1)&(auth<.93)&(skill|near)
parts=[.1*~G[0],.4*abs(gap),.35*~G[4],.2*~G[9],.35*~local,.25*~G[6],
       .45*familiar,.75*(near&~familiar),np.maximum(wage-money,0)]
price=sum(parts)
prob=np.where(skill,.95,np.where(familiar,.87,.72))
cost=np.where(base,price,np.inf)
# recruitment and postponement outside fixed-population comparison
loss=price-parts[-1]+wage+(1-prob)*5
recruit=3.5+.05*5
postpone=1+2+.3*5
best=np.where(base,loss,1e5)
a,b=linear_sum_assignment(np.c_[best[:,todo].T,np.full((413,413),recruit)])
rows=[]
for j,z in zip(todo,b):
    s=np.argmin(cost[:,j]);p=np.argmin(best[:,j])
    assert base[s,j]
    rows.append([j,s,cost[s,j],*[x[s,j] for x in parts],prob[s,j],int(perf[s,j]<prob[s,j]),p,best[p,j],recruit,postpone,5,z if z<841 else -1])
save('activation','task nearest activation discovery shift refresh credential affiliation warrant instrument lesson topup probability success economical expected recruit postpone abandon jointSlot',rows)
print('nearest distinct',len(set(x[1] for x in rows)),'mean',np.mean([x[2] for x in rows]),'near',sum(x[10]>0 or x[9]>0 for x in rows),'success',sum(x[13] for x in rows),'joint',sum(b<841))
print('joint success',sum(perf[s,j]<prob[s,j] for j,s in zip(todo,b) if s<841),'local training adds',sum((base&local)[:,todo].any(0)&~(base&local&skill)[:,todo].any(0)))
