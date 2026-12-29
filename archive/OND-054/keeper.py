"""Independent certificate verifier, Python standard library only."""
import csv,sys
from pathlib import Path
def verify(slots,tasks,proof):
    if len(proof)!=len(tasks):raise ValueError('missing task')
    index={}
    for i,s in enumerate(slots):
        if int(s['slot'])!=i:raise ValueError('slot order')
        for k,bit in enumerate(s['skills']):
            if bit=='1':index.setdefault((s['institution'],s['generation'],str(k)),set()).add(i)
    seen=set();neighbors=set();outside=0
    for i,(t,row) in enumerate(zip(tasks,proof)):
        if int(row['task'])!=i or int(t['task'])!=i:raise ValueError('task order')
        candidates=index.get((t['institution'],t['generation'],t['duty']),set())
        z=int(row['optimal'])
        if z!=-1:
            if z in seen:raise ValueError('slot reused')
            if z not in candidates:raise ValueError('ineligible edge')
            seen.add(z)
        if row['deficientSet']=='1':neighbors.update(candidates)
        elif row['deficientSet']=='0':outside+=1
        else:raise ValueError('bad subset')
    if len(seen)!=outside+len(neighbors):raise ValueError('upper bound not attained')
    return len(seen)
def read(root,name):
    with open(Path(root)/(name+'.csv')) as f:return list(csv.DictReader(f))
if __name__=='__main__':
    print(verify(*(read(sys.argv[1],name) for name in ['slots','tasks','witness'])))
