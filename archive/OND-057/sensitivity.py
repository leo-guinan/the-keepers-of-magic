from util import *
b=np.load('communication.npz')
z=np.load('outcomes.npz')
r=b['anomaly'];hit=z['mechanism']
rows=[]
for cap in [6,12,24,48]:
 for boost in [True,False]:
    for j,name in enumerate('raw informal technical narrative visual demonstration protocol intermediary'.split()):
        score=b['scores'][0,j]-(0 if boost else b['design'][j,3])
        m=(score>.54)&(np.argsort(np.argsort(-score,axis=1),axis=1)<cap)
        raw=b['scores'][0,0]-(0 if boost else b['design'][0,3])
        prior=(raw>.54)&(np.argsort(np.argsort(-raw,axis=1),axis=1)<cap)
        delta=((m&hit).sum()-(prior&hit).sum())/128
        expense=48*b['design'][j,0]+(m.sum()-prior.sum())/128
        rows.append(dict(cap=cap,persuasion=int(boost),form=name,discoveries=(m&hit).sum()/128,additional=delta,
          addedCost=expense,breakEven=expense/delta if delta>0 else ''))
save('sensitivity',rows)
f=np.load('forecast.npz')
sel=np.load('locked.npz')['selected']
gross=z['gross']
print('blocked',np.load('world.npz')['blocked'].sum(),'corrections',z['correction'].sum())
for k in [2,3,4,8,10]:
    print(k,'cost at .04 per rating',round((sel[k]*gross).sum()/128-12-.04*48*[1,1,1,1,1,1,1,1,3,1,1][k],3))
# Ratio of summed counts with matching denominators
for x in csv.DictReader(open('../OND-056/factors.csv')):
    if x['factor']=='reserve' and x['dividend']=='0' and x['level']!='3.0':
        print(x['level'],float(x['completed'])/float(x['pursued']),float(x['disclosed'])/float(x['completed']))
