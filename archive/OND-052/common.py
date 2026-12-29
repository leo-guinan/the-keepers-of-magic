import numpy as np,csv
def save(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
def report(name,rows,keys):
    save(name,rows)
    groups={}
    for x in rows:groups.setdefault(tuple(x[k] for k in keys),[]).append(x)
    save(name+'Means',[dict(zip(keys,key),**{k:np.mean([x[k] for x in group]) for k in group[0] if k not in keys+['id']}) for key,group in groups.items()])
