from util import *
from pathlib import Path
# Pair within 8-person pools. Same personal resources, choice, payment and technology.
src=Path('funding.py').read_text().split('D=[simulate')[0]
exec(src)
def pool(z):return z.reshape(8,128).sum(0)
# regroup across landscapes for risk pooling
def control(shared):
    cash=wealth.copy()
    receipts=np.zeros((17,n))
    net=np.zeros(n);count=np.zeros(n)
    for t in range(12):
        j=insight[t].argmax(1)
        p=potential[t,i,j]
        netPay=yieldScale*(.45+.55*p)*((success[t,i,j]<(.22+.72*p)*(.84+.16*center[t,i,j]))|(g==1))
        netPay[(g==2)&(p<=.81)]=0
        # Isolated one-period opportunities only
        netPay[g==5]=0
        cash+=np.maximum(0,employment[t]-2.7)+receipts[t]*.16
        if shared:
            balance=pool(cash)
            rank=np.argsort(np.argsort(-insight[t,i,j].reshape(8,128),axis=0),axis=0)
            active=((rank+1)*3.4<=balance).ravel()
            cash=np.tile((balance-3.4*pool(active))/8,8)
        else:
            active=cash>=3.28
            cash-=active*3.28
        assert cash.min()>-1e-7
        receipts[t+lag+1,i]=netPay*active
        net+=active*(netPay*(t+lag<12)-outside[t]-(.4 if shared else .28))
        count+=active
    return pool(net)/8,pool(count)/8
one,x=control(False);many,y=control(True)
save('pool',[dict(id=j,personal=one[j],pool=many[j],gain=many[j]-one[j],soloAttempts=x[j],pooledAttempts=y[j]) for j in range(128)])
print('pool',one.mean(),many.mean(),(many-one).std(ddof=1)/128**.5)
for group in ['overall','cashless','secure']:
    z=np.load('twins0.npz')
    m={'overall':z['grid'][:,0]>=0,'cashless':z['grid'][:,0]==0,'secure':z['grid'][:,0]==12}[group]
    print(group,'zero record',np.mean(z['disclosed'][:,m]==0),'three plus',np.mean(z['disclosed'][:,m]>=3))
# Validate every lineage payment, including descendants financed across releases.
from collections import Counter
cost=Counter();credit=Counter();children=Counter();direct=Counter()
for a in csv.DictReader(open('events.csv')):
    k=(a['key'],a['item'])
    if a['event']=='receipt':credit[k]+=int(a['cents'])
    else:cost[k]=-int(a['cents'])
used=Counter()
for a in csv.DictReader(open('lineage.csv')):
    k=a['key']
    used[k,a['parent']]+=int(a['cents'])
    children[k,a['child']]+=int(a['cents'])
    if not a['parent'].startswith('base'):direct[k,a['child']]+=int(a['cents'])
assert cost==children and all(used[k]<=credit[k] for k in used)
print('fully recycled',sum(v==330 and k[0].endswith('-20-1') for k,v in direct.items())/128)
print('H7 among active',np.mean([float(x['closing'])>=9 for x in csv.DictReader(open('funding.csv')) if x['arm']=='11' and float(x['projects'])>0]))
