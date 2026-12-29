from util import *
src=open('communication.py').read().split('np.savez')[0]
exec(src.replace('57004','57107'))
realized=anomaly&(u()<.71)
raw=scores[0]
target=np.where(raw<.54,raw,-1)
def top(x,k):return np.argsort(np.argsort(-x,axis=1),axis=1)<k
out=[]
for cap in [12,24]:
    for label,mask in [('none',raw<0),('random',top(u(),6)),('near',top(target,6)&(raw<.54)),('all',raw>=0)]:
        x=np.where(mask,scores[3],raw)
        accepted=x>.54
        selected=accepted&top(x,cap)
        data=dict(translations=mask.sum(1),recognized=(accepted&anomaly).sum(1),alarms=(accepted&~anomaly).sum(1),
          opened=selected.sum(1),discoveries=(selected&realized).sum(1),cost=mask.sum(1)*.38+selected.sum(1))
        for i in range(128):out.append(dict(id=i,cap=cap,policy=label,**{k:v[i] for k,v in data.items()}))
report('translation',out,['cap','policy'])
