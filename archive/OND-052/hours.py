from common import *
import itertools
r=np.random.default_rng(52004)
rows=[]
for i in range(256):
    errors=r.random(8)
    rights=r.random(7)
    detection=r.random(8)
    for minimum,context,record,portable in itertools.product([15,60,120,480],[0,5,15],[0,1],[0,1]):
        for team in (1,8):
            budget=480//team
            progress=used=miss=repair=0
            for j in range(team):
                if j and not portable and rights[j-1]<.15:break
                hand=(team>1 and j<7)
                cost=(context+2*record+2 if j else 0)+hand*(3*record+1)
                work=((budget-cost)//minimum)*minimum
                if not work:break
                used+=budget
                progress+=work
                if j and errors[j]<(.025 if record else .13):
                    if detection[j]<(.92 if record else .3):repair+=15
                    else:miss+=1
            useful=max(0,progress-repair)
            rows.append(dict(id=i,minimum=minimum,context=context,record=record,portable=portable,team=team,
                used=used,minutes=useful,repair=repair,inherited=miss,complete=int(useful>=480 and not miss),
                shorter=int(useful>=360 and not miss),loss=miss*60,receiverLiability=miss*60*(1-record),senderLiability=miss*60*record))
report('hours',rows,['minimum','context','record','portable','team'])
save('ideal',[dict(minimum=m,team=n,complete=int(480//n>=m),minutes=480 if 480//n>=m else 0) for m in [15,60,120,480] for n in [1,8]])
