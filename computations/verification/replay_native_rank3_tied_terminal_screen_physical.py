"""Finite literal checks for the two-terminal interval screen; not an asymptotic proof."""
from itertools import product
import mpmath as mp
from replay_native_cyclic_heisenberg_physical import physical, require
mp.mp.dps=145
def test(N,K):
    U=physical(N); S=range(-K,K+1)
    E=lambda z: mp.expjpi(mp.mpf(2*(z%N))/N)
    D=[mp.fsum(E(k*d) for k in S)/N for d in range(N)]
    B=mp.zeros(N); Alt=mp.zeros(N)
    m=mp.mpf(0)
    for x,y,z in product(range(N),repeat=3):
        F=sum(U[a,x]*U[z,a]*U[a,z]*U[y,a] for a in range(N))
        m=max(m,abs(F))
        B[y,x]+=D[(x-z)%N]*D[(y-z)%N]*F
    for x,y,a,z in product(range(N),repeat=4):
        weight=mp.fsum(E(k*(x-z)+l*(y-z)) for k,l in product(S,repeat=2))/N**2
        Alt[y,x]+=weight*U[a,x]*U[z,a]*U[a,z]*U[y,a]
    H=lambda X:mp.sqrt(mp.fsum(abs(a)**2 for a in X)/N)
    err=H(B-Alt)
    require(err<mp.mpf('1e-133'),"anchored two-charge Fourier identity")
    upper=m*mp.fsum(abs(z) for z in D)*mp.sqrt(mp.fsum(abs(z)**2 for z in D))
    require(H(B)<=upper+mp.mpf('1e-135'),"Young and Parseval")
    print(N,K,mp.nstr(err,8),mp.nstr(H(B),8),mp.nstr(upper,8),flush=True)
for N,K in [(5,1),(7,1),(9,2)]:
    test(N,K)
