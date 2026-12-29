from pathlib import Path
import itertools,csv
source=Path('../OND-053/masters.py').read_text().split("report('masters'")[0]
out=[]
for learn,gate in itertools.product([0,1],repeat=2):
    scope={}
    exec(source.replace('skill+.008','skill+'+str(.008*learn)).replace('.98 if a==5',str(.93+.05*gate)+' if a==5'),scope)
    for x in scope['rows']:
        if x['arm']==5 and x['horizon']==12:out.append(dict(learn=learn,gate=gate,**x))
from util import *
report('factorial',out,['demand','learn','gate'])
for d in range(2):
    orig=[float(x['added']) for x in csv.DictReader(open('../OND-053/masters.csv')) if int(x['arm'])==5 and int(x['horizon'])==12 and int(x['demand'])==d]
    assert orig==[x['added'] for x in out if x['gate'] and x['learn'] and x['demand']==d]
versions=[]
for version in ['initial/masters.py','masters.py']:
    env={}
    exec(Path('../OND-053',version).read_text().split("report('masters'")[0],env)
    for d in range(2):
        for a in range(1,7):
            sample=[x for x in env['rows'] if x['arm']==a and x['demand']==d and x['horizon']==12]
            versions.append(dict(version=version,demand=d,arm=a,multiplier=np.mean([x['multiplier'] for x in sample])))
save('versions',versions)
