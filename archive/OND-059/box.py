"""Fictional causal interventions. One active cause, exact isolation tests."""
from util import save
suspects=['case seam','loose grille','button spring','lid hinge','switch contact','battery clip',
          'wire against case','transformer','lamp mount','speaker cone','relay armature','knob washer',
          'loose screw','dial glass','rubber foot','cable strain relief','terminal lug','metal tongue']
def sound(source,isolated):
    return source!=isolated
rows=[]
for scenario,then,now in [('unchanged','metal tongue','metal tongue'),('changed','metal tongue','case seam'),
                          ('outside','bench resonance','bench resonance')]:
    crossed=[]
    for suspect in suspects[:-1]:
        if sound(then,suspect):crossed.append(suspect)
    assert len(crossed)==17
    survivor=next(s for s in suspects if s not in crossed)
    for suspect in suspects+['bench resonance']:
        rows.append(dict(scenario=scenario,cause=suspect,eliminatedThen=suspect in crossed,
            survivesNow=not sound(now,suspect),inOriginalList=suspect in suspects))
    print(scenario,survivor,'confirmed' if not sound(now,survivor) else 'reopen')
save('box',rows)
