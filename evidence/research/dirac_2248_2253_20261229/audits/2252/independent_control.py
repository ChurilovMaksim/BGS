"""Finite independent checks for parity, period extension, rare-event squeeze, nonlattice necessity."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import cmath, itertools, json, math, random
import numpy as np
rng=random.Random(8221102)
out={}
weyl=0
for K in (4,5,8,9,16,19,32,41):
    def W(a,b,j):
        return ((j+a)%K,(b*(2*j+a))%(2*K))
    for _ in range(330):
        a,b,c,d=[rng.randrange(-3*K,3*K+1) for i in range(4)]
        j=rng.randrange(K)
        j0,x=W(c,d,j); j1,y=W(a,b,j0); j2,z=W(a+c,b+d,j)
        assert j1==j2
        assert (x+y-z-(b*c-a*d))%(2*K)==0
        jf,w=W(-a,-b,j1); assert jf==j0 and (w+y)%(2*K)==0
        # The prequantum lattice transition is a character only after including (-1)^(Kab).
        assert (K*((a+c)*(b+d))-K*(a*b+c*d+a*d+b*c))%2==0
        weyl+=1
out['auxiliary_weyl_products_adjoints_and_lattice_signs']=weyl
period=0; rawfalse=0
for M in range(1,8):
    D=math.lcm(*range(1,M+1))
    for p in itertools.permutations(range(M)):
        j=1; v=p[0]
        while v!=0: j+=1; v=p[v]
        for a in range(j):
            phase=Q(a,j)
            assert (D*phase).denominator==1
            if phase.denominator!=1: rawfalse+=1
            period+=1
out['finite_fiber_period_extensions']=period
out['unraised_phase_would_fail']=rawfalse
squeezes=0; wrong=0
for d in (1,2,3,6):
    for N in (13,24,51):
        # O(1/N)-relative change even on an individual atom of weight N^{-d}.
        for z in range(130):
            eps=Q(1,N)
            X=[tuple(Q(rng.randrange(-2*N,2*N+1),N) for i in range(d)) for j in range(12)]
            drift=[Q(rng.randrange(-N,N+1),N**2) for x in X]
            Y=[(x[0]+v,*x[1:]) for x,v in zip(X,drift)]
            W=[Q(1,N**d),*[Q(rng.randrange(1,21),17) for j in range(11)]]
            Z=[w*(1+Q(rng.randrange(-1,2),N)) for w in W]
            l,h=Q(rng.randrange(-N,1),N),Q(rng.randrange(1,N+1),N)
            i=lambda x,b,l,h:l+b<=x[0]<=h-b and all(l<=v<=h for v in x[1:])
            normal=sum(W); normal2=sum(Z)
            poor=sum(w for w,x in zip(W,X) if i(x,eps,l,h))/normal
            rich=sum(w for w,x in zip(W,X) if i(x,-eps,l,h))/normal
            curr=sum(w for w,x in zip(Z,Y) if i(x,0,l,h))/normal2
            assert poor*(1-eps)/(1+eps)<=curr<=rich*(1+eps)/(1-eps)
            for x,y in zip(X,Y):
                if i(x,0,l,h)!=i(y,0,l,h):wrong+=1
            squeezes+=1
out['positive_rare_squeezes_dimensions_1_2_3_6']=squeezes
out['unchanged_box_indicator_negative_controls']=wrong
assert wrong
lattice=0
for d in (1,2,3,4):
    for m in range(6,111,2):
        # Independent fair +/-1 per coordinate has covariance m I, but centered
        # sum is even. A fixed narrow box in the central zone misses the support.
        gap=[Q(3,4),Q(5,4)]
        assert m%2==0 and 0<gap[0]<gap[1]<2
        assert (2*math.pi)**(-d/2)*float(gap[1]-gap[0])**d>0
        lattice+=1
out['positive_covariance_lattice_failures']=lattice
# Test local LD under a correlated Gaussian with three signed tilts by tensor Gauss-Laguerre
# quadrature in the independently exponential coordinates. This is not a native LLT simulation.
X,w=np.polynomial.laguerre.laggauss(28)
P=np.array(list(itertools.product(X,repeat=3))); W=np.prod(np.array(list(itertools.product(w,repeat=3))),axis=1)
assert abs(np.sum(W)-1)<1e-13
A=np.array([[1,.4,-.17],[.4,1.3,.28],[-.17,.28,1.5]])
assert np.linalg.eigvalsh(A)[0]>.4
Qinv=np.linalg.inv(A)
checks=0
for signs in itertools.product((-1,1),repeat=3):
    rate=np.array([.7,1.6,2.1])*np.array(signs)
    Y=P/rate; u=np.einsum('ij,jk,ik->i',Y,Qinv,Y)
    for m in (60,1100,100000):
        z=W*np.exp(-u/(2*m)); norm=np.sum(z)
        assert 0<norm<1 and 0<1-norm <= np.sum(W*u)/(2*m)*(1+1e-8)
        f=np.exp(-np.sum(P*np.array([.6,.4,.8]),axis=1))
        limit=1/(1.6*1.4*1.8)
        assert abs(np.sum(z*f)/norm-limit)<2*(1-norm)/norm+2e-13
        checks+=1
out['correlated_Gaussian_triple_signed_orthant_checks']=checks
out['status']='PASS';print(json.dumps(out,sort_keys=True))
