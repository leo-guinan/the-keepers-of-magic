from util import *
D=list(csv.DictReader(open('combine.csv')))
def data(g,a,k):return np.array([float(x[k]) for x in D if int(x['setting'])==g and int(x['arm'])==a])
rows=[]
for g in range(5):
    for a in range(12):
        def v(k):return data(g,a,k)
        # Control at equal expected receipts on a separate seed panel, and ex post realized volume.
        rate=3.5/float(np.mean([float(x['accepted']) for x in csv.DictReader(open('calibration.csv')) if int(x['setting'])==g and int(x['arm'])==a]))
        for control,f in enumerate([4.1,rate,3.5/v('accepted').mean()]):
            delta=v('accepted')*(f-4.1)
            op=v('operator')+delta
            ben=v('beneficiary')-delta
            assert np.allclose(op+ben+v('teacher')+v('candidate'),v('net0'))
            rows.append(dict(setting=g,arm=a,control=control,fee=f,meanReceipt=(v('fee')+delta).mean(),operator=op.mean(),
                beneficiary=ben.mean(),covered=(op>=0).mean(),allNonnegative=((op>=0)&(ben>=0)&(v('teacher')>=0)&(v('candidate')>=0)).mean(),
                breakEven=(v('fee')-v('operator')).mean()/v('accepted').mean()))
save('pricing',rows)
# Additional future decisions, each with distinct consequences
for stake in (1,10,50):
    print('narrow',stake,[(a,round((data(1,a,'net12')+(stake-1)*data(1,a,'info12')).mean(),3)) for a in (1,5,9,11)])
print('reuse threshold',.24*(data(0,11,'net12').mean()-data(0,9,'net12').mean()+data(0,9,'reuse12').mean())/data(0,9,'reuse12').mean())
