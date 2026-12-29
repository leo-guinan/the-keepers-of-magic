from pathlib import Path
from util import *
src=Path('study.py').read_text().split("report('study'")[0]
rows2=[]
for label,edit in [('equal access',('.90 if tool else .32,.98 if tool else .82','.32,.82')),
 ('equal retry',('.82 if tool else .15','.15')),('equal processing',('.025,.04,.065,.035,.04,0','.22,.22,.22,.22,.22,0')),
 ('no challenge repair',('repair=dispute','repair=False&dispute')),
 ('specialist direct',('live=available&work','live=available&work\n            if a==0:live[:]=False'))]:
    env={}
    exec(src.replace(*edit),env)
    for g in range(3):
        for a in [0,2,6,7,9]:
            sample=[x for x in env['rows'] if x['regime']==g and x['demandRate']==.85 and x['arm']==a]
            rows2.append(dict(change=label,regime=g,arm=a,correct=np.mean([x['correct'] for x in sample]),net=np.mean([x['net'] for x in sample])))
save('robustness',rows2)
