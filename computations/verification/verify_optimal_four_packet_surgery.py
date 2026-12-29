"""Exact Gram/readout/radius/tower/arc controls, independently executed
nonlinear qubit inversions including many degenerate spectator angles."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools,math,random,json
from collections import Counter
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linear_sum_assignment
c=Counter();rg=np.random.default_rng(998126);rr=random.Random(38491)
for k in (3,4):
 G=[[Q(1) if i==j else -Q(1,k-1) for j in range(k)] for i in range(k)]
 mult=Q(k-1,2)
 for y in itertools.product((Q(-1),Q(1)),repeat=k):
    a=sum(y)/2
    bdot=[mult*sum(y[j]*G[i][j] for j in range(k)) for i in range(k)]
    out=tuple(Q(2,k)*(a+d) for d in bdot)
    assert y==out
    b2=mult*sum(u*v for u,v in zip(y,bdot))
    assert b2<=(4-abs(a))**2
    if k==4 and abs(sum(y))==2:assert b2==(4-abs(a))**2
    c['exact_trine_tetra_sign_vertices']+=1
# Costs across every tuple of four multiplicities in a substantial bounded box.
for m in itertools.combinations_with_replacement(range(1,21),4):
 sizes=m[::-1]
 ranks=[(1 if sum(n>=l for n in sizes)==1 else 2) for l in range(1,sizes[0]+1)]
 assert sum(ranks)==sum(sizes[:2])
 c['exact_layer_rank_profiles']+=1
assert Q(16*47,15*64)==Q(47,60)<1 and Q(1,2)+Q(47,120)<1
assert Q(1,10)+Q(1,100)<=Q(11,100)
for n in range(1,49):
 N=41**n; ep=Q(26*N,25*10**80)
 a=Q(101,100)*ep;R=Q(1,128)
 assert ep<Q(3,1000) and 2*a<R
 assert Q(7,6)-2*ep>1
 assert Q(101,100)**2*(1-(ep/2)**2)>1
 tot=1+sum(8*5*(41**(v-1)) for v in range(1,n+1))
 assert tot==N
 masses=(8*n+1,8*n,8*n,8*n)
 assert sum(masses)==32*n+1 and sum(masses[:2])==16*n+1
 assert (32*48+1,16*48+1)==(1537,769)
 c['literal_tower_levels']+=1
# Finite oriented-arc witness with rational coordinates, arbitrary old spectators.
for k in range(140):
 m1,m2=rr.randint(1,29),rr.randint(1,29)
 r=Q(1,128);a=r*Q(7,17)
 first=[r*Q(rr.randint(-70,70),170) for _ in range(m1)]
 second=[1+r*Q(rr.randint(-70,70),170) for _ in range(m2)]
 other=[Q(rr.randint(-37,70),32) for i in range(rr.randint(1,25))]
 lo=r/2;hi=1-r/2
 infun=lambda x:lo<x<=hi
 old=sum(map(infun,first+second+other))
 new=sum(map(infun,[x+r for x in first]+[x-r for x in second]+other))
 assert new-old==m1+m2
 c['exact_two_packet_oriented_sweeps']+=1
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.array([[1,0],[0,-1]],complex)
tri=np.array([[1,0,0],[-.5,math.sqrt(3)/2,0],[-.5,-math.sqrt(3)/2,0]])
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/math.sqrt(3)
def actuator(k):
 if k<3:return lambda y:np.diag(y)
 v=tri if k==3 else tet
 psi=np.array([[math.sqrt((1+z)/2),(x+1j*y)/math.sqrt(2*(1+z))] for x,y,z in v])
 T=math.sqrt(2/k)*psi.conj()
 assert np.linalg.norm(T.conj().T@T-np.eye(2))<9e-16
 def L(y):
    a=sum(y)/2;b=(k-1)/2*(y@v)
    H=T@(a*np.eye(2)+b[0]*sx+b[1]*sy+b[2]*sz)@T.conj().T
    assert np.max(abs(np.diag(H)-y))<4e-15
    assert np.linalg.norm(H,2)<=4*np.max(abs(y))+1e-14
    return H
 return L
maxerr=0.
for k in (1,2,3,4):
 L=actuator(k)
 for j in range(75):
    old=np.exp(1j*(2*np.pi*np.arange(k)/k+.001*rg.normal(size=k)))
    delta=min([1]+[abs(x-y) for x,y in itertools.combinations(old,2)])
    d=rg.uniform(-1,1,k);d*=delta/(128*max(abs(d)))
    def lifts(y):
        es=np.linalg.eigvals(expm(1j*L(y))*old);i,w=linear_sum_assignment(abs(old[:,None]-es[None,:]))
        return np.angle(es[w]/old)
    y=d.copy()
    for _ in range(16):
        res=d-lifts(y)
        if max(abs(res))<5e-14:break
        y+=res
    er=max(abs(d-lifts(y)));maxerr=max(maxerr,er)
    assert er<5e-14 and max(abs(y))<2*max(abs(d))
    c['true_nonlinear_packet_edge_inversions']+=1
# Fully assembled repeated eigenvalue packets and unchanged equal-eigenvalue spectators.
for masses in ((4,3,2,1),(3,3,3,3),(7,1,1),(4,2),(4,)):
 chosen=sum(masses); n=chosen+len(masses)
 old=np.zeros(n,complex);H=np.zeros((n,n),complex);tg=np.zeros(n,complex)
 theta=2*np.pi*np.arange(len(masses))/len(masses); off=0
 for level in range(1,masses[0]+1):
    sel=[k for k,m in enumerate(masses) if m>=level]
    k=len(sel); L=actuator(k);z=np.exp(1j*theta[sel]);d=rg.uniform(-1,1,k)/128
    y=d.copy()
    for _ in range(12):
        es=np.linalg.eigvals(expm(1j*L(y))*z);ii,jj=linear_sum_assignment(abs(z[:,None]-es[None,:]))
        e=d-np.angle(es[jj]/z);y+=e
        if max(abs(e))<1e-14:break
    old[off:off+k]=z;tg[off:off+k]=z*np.exp(1j*d)
    H[off:off+k,off:off+k]=L(y);off+=k
 old[chosen:]=np.exp(1j*theta);tg[chosen:]=old[chosen:]
 Qb=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
 Um=(Qb*old)@Qb.conj().T;Ha=Qb@H@Qb.conj().T;Nm=expm(1j*Ha)@Um
 uu=np.linalg.eigvals(Nm);i,j=linear_sum_assignment(abs(tg[:,None]-uu[None,:]))
 assert max(abs(tg[i]-uu[j]))<5e-14
 assert np.linalg.norm(Nm@Qb[:,chosen:]-Qb[:,chosen:]*old[chosen:])<1e-14
 assert np.linalg.matrix_rank(H,tol=1.e-12)<=sum(masses[:2])
 c['assembled_degenerate_spectator_inversions']+=1
print(json.dumps(dict(status='PASS',max_numerical_phase_error=format(maxerr,'.3e'),**c),sort_keys=True))
