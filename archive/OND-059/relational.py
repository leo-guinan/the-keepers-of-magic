from util import *
from pathlib import Path
exec(Path('inherit.py').read_text().split('rows=[];D=[]')[0])
# Sensitivity to prospective correlation and prior knowledge. No refitting.
z=run(9)[1]
out=[]
for weight in (0,.25,.5,.75,1):
    x=(1-weight)*col('bits')+weight*col('work')
    out.append(dict(workWeight=weight,correlation=np.corrcoef(x,z)[0,1]))
save('correlation',out)
# Separate recipient cash and quality consequences, deduplicate on source and cycle
d=[]
for t in range(12):
    hit=need[:,t]&(read[:,t]<.93)
    outdated=stale[:,t]<(t+1)*.018
    mistaken=hit&outdated&(detect[:,t]>.16)
    for j in range(n):
        gross=work[j,0]*int(hit[j] and not outdated[j])
        direct=.025*need[j,t]+.08*hit[j]
        harm=mistaken[j]*(1+3*eliminate[j])
        d.append(dict(id=j,cycle=t+1,requested=int(need[j,t]),reused=int(hit[j]),mistake=int(mistaken[j]),workAvoided=gross,
                      transfer=direct,harm=harm,recipientNet=gross-direct-harm))
save('receipts',d)
assert np.allclose(sum(x['recipientNet'] for x in d)-n*(.018*12+.16+.15),run(9)[0]['net'].sum())
print('unique questions',len(set(q)),'zero uses',sum(z==0),'verified reuse',sum(x['workAvoided']>0 for x in d))
