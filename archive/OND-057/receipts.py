from util import *
f=np.load('forecast.npz');l=np.load('locked.npz');z=np.load('outcomes.npz')
f,l,z=[dict(x) for x in (f,l,z)]
names='originality relevance tractability discrimination generativity transferability urgency neglectedness complementarity'.split()
rows=[]
for i,j in np.ndindex(z['gross'].shape):
    row=dict(panel=i,question=j,reputation=f['rep'][i,j],unconventional=int(f['outside'][i,j]),fashion=int(f['fashion'][i,j]))
    row.update(zip(names,f['ratings'][:,i,j]))
    row.update({f'A{k}':int(v) for k,v in enumerate(l['selected'][:,i,j])})
    row.update({k:z[k][i,j] for k in ['solved','immediate','spread','desc','gross']})
    rows.append(row)
save('proposals',rows)
assert np.allclose(z['gross'],z['immediate']+z['desc']+z['spread'])
assert np.array_equal(l['selected'][:10],f['selected'][:10])
assert np.array_equal(l['selected'][11],f['selected'][11])
events={}
for row in csv.DictReader(open('ancestry.csv')):
    assert row['event'] not in events
    for parent in row['depends'].split():
        assert events[parent]['story']==row['story'] and events[parent]['syntheticUTC']<=row['syntheticUTC']
    events[row['event']]=row
for row in csv.DictReader(open('deletion.csv')):
    assert float(row['shareA'])+float(row['shareB'])==float(row['benefit'])
print('verified',len(rows),'proposals and',len(events),'lineage events')
