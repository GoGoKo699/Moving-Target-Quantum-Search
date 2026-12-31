"""Check equilibrium ages and a stale-mark Grover block by full matrix evolution."""
from fractions import Fraction as Q
from itertools import product
import numpy as np
N=1600
T=4
# Holding times one and seven are equally likely at a renewal.
ticks=[a for length in (1,7) for a in range(1,length+1)]
second=sum(Q(a*a,len(ticks)) for a in ticks)
assert second==Q(141,8)
# Multiplication by the phase oracle and reflection is done on all addresses.
ratios=[]
for age in range(1,T+1):
    for prefix in product(range(3),repeat=T-age):
        psi=np.ones(N)/np.sqrt(N)
        for mark in prefix+(3,)*age:
            psi[mark]*=-1
            psi=2*psi.mean()-psi
        assert abs(psi@psi-1)<1e-12
        ratios.append(N*psi[3]**2/age**2)
assert min(ratios)>1
print('equilibrium second moment',second,'minimum scaled success',round(min(ratios),8))
