import numpy as np
r=np.random.default_rng(57006)
# Same potential questions. Private expected quality is a noisy signal.
potential=r.random((128,48))
belief=np.clip(potential+r.normal(0,.28,potential.shape),0,1)
cost=r.random(potential.shape)
submit=np.array([cost<.23+.17*belief+bonus for bonus in
    [0,.23,.35*belief,.12+.22*belief,.22*belief]])
np.savez_compressed('offers.npz',submit=submit,potential=potential,belief=belief)
