"""Independent exact grid/rank and native bare-flux checks for 9224132a and 8b82c014."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math
import numpy as np

rng=np.random.default_rng(2026122818)
# Angles in turns, with exact slightly off-centred cut and no branch ambiguities.
def wrap(x,cut=F(1,2)):
    return x-math.floor(x+1-cut)

def check_grid(a,b,x,y,cut):
    assert sum(x).denominator==1 and sum(y).denominator==1
    S=[[wrap(i+j,cut) for j in y] for i in x]
    B=[[abs(s)>F(1,30) for s in row] for row in S] # strictly inside 1/4 rad
    n=a*b;q=sum(map(sum,B));t=sum(map(sum,S))
    assert t.denominator==1
    g=math.gcd(a,b); d=min(int(t)%g,(-int(t))%g)
    if q*10>=n:
        assert d<=5*q
        return False
    i=min(range(a),key=lambda i:sum(B[i]));j=next(j for j in range(b) if not B[i][j] and sum(B[ii][j] for ii in range(a))*n<=2*q*a)
    yy=[wrap(z+x[i])-x[i] for z in y]
    xx=[wrap(z+yy[j])-yy[j] for z in x]
    assert xx[i]==x[i]
    exc=0
    for ii in range(a):
        for jj in range(b):
            v=xx[ii]+yy[jj]; w=S[ii][jj]
            assert (v-w).denominator==1
            if not B[ii][j] and not B[i][jj]:
                assert abs(v)<=F(1,10) and v==w
            else:
                exc+=1
                assert abs(v-w)<=2
    assert exc<=3*q
    assert abs(t-(b*sum(xx)+a*sum(yy)))<=2*exc
    assert d<=6*q
    return True

def det_one(vals):
    vals=list(vals);vals[-1]-=sum(vals)-round(sum(vals));return vals
counts=[0,0,0]
for a,b in [(3,3),(6,9),(8,12),(11,11),(13,26),(41,41),(41,82)]:
    for i in range(110):
        # Random arbitrary factor spectra and sparse outlier spectra, preserving determinant.
        z=F(int(rng.integers(-500,501)),997)
        amp=F(int(rng.integers(0,8)),1000)
        x=det_one(z+amp*int(rng.integers(-2,3)) for _ in range(a))
        y=det_one(-z+amp*int(rng.integers(-2,3)) for _ in range(b))
        if i%3==0:
            h=F(int(rng.integers(-499,500)),1009);x[0]+=h;x[1]-=h
        if i%3==1:
            h=F(int(rng.integers(-499,500)),1013);y[0]+=h;y[1]-=h
        if i%5==1:
            x=det_one(F(int(rng.integers(-500,501)),1009) for _ in range(a))
        cut=F(1,2)+F(i%7-3,1000)
        counts[0]+=1;counts[1]+=check_grid(a,b,x,y,cut)
# Rank interlacing via explicit Hermitian Cayley matrices and rank-perturbation, in radians.
for d in [7,11,17,29,53]:
    for r in range(1,5):
        for rep in range(9):
            # With cut at omega, Cayley eigenangle of H is omega-2*arccot(H).
            omega=np.pi+float(rng.uniform(-.08,.08))
            orig=np.sort(rng.uniform(-.13,.13,d))
            H=np.diag(1/np.tan((omega-orig)/2)).astype(complex)
            v=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r))
            H2=H+v@np.diag(rng.normal(size=r))@v.conj().T
            angle=np.sort(omega-2*np.arctan2(np.ones(d),np.linalg.eigvalsh(H2)))
            assert abs(sum(angle)-sum(orig)) <= 2*np.pi*r+1e-10
            assert np.count_nonzero(np.abs(angle)>.25)<=2*r
            for u in np.r_[angle,orig,np.linspace(omega-2*np.pi,omega,100)]:
                assert abs(np.sum(angle<=u)-np.sum(orig<=u))<=r
            pole=np.exp(1j*omega); I=np.eye(d)
            # Exact inverse Cayley rational function -> finite numerical rank check.
            K1=pole*np.linalg.solve(H+1j*I,H-1j*I)
            K2=pole*np.linalg.solve(H2+1j*I,H2-1j*I)
            assert np.sum(np.linalg.svd(K2-K1,compute_uv=False)>1e-9)<=r
            counts[2]+=1
# Weyl labels/actual bare physical commutator; rank of radix-carry obstruction.
labels=0; carry=0; sliding=0
for n in [2,3,4,5,6,9,12,16,24,32,49,60]:
    N=41**n
    for p in set([1,n//2,n-1]):
        g=41**min(p,n-p);t=(g-1)//2;q=math.isqrt(t);j=(t+q-1)//q;k=(q,1);l=(q*j-t,j)
        assert k[0]*l[1]-k[1]*l[0]==t
        assert max(*map(abs,k),*map(abs,l))<=math.isqrt(g)+3
        assert 0< t<N//2 and min(t%g,(-t)%g)==t>=g/3
        labels+=1
        R=10*(math.isqrt(g)+1)+20
        span1=max(0,k[0],l[0])-min(0,k[0],l[0]);span2=max(0,k[1],l[1])-min(0,k[1],l[1]);
        assert 2*(2*R+1-span1)*(2*R+1-span2)>=(2*R+1)**2
        sliding+=1
# On genuine first composite tower, verify actual rank-carry and Weyl cocycle by permutations.
N=41**2;a=b=41
x=np.arange(N);clock=np.exp(2j*np.pi*x/N)
for v in [1,2,7,13,20,41,83,123,246]:
    rank=np.count_nonzero((x+v)%N != (x//b)*b+(x+v)%b)
    if v<b:assert rank==a*v
    assert np.max(abs(clock[(x+v)%N]/clock-np.exp(2j*np.pi*v/N)))<2e-15
    carry+=1
assert 2*np.pi/N+4*1e4*1e-80<.25
# Operator-Schmidt purity plus both phase and polar rigidity direction, direct full two-copy swap.
purity=0
for a,b in [(2,2),(2,3),(3,3),(3,4),(4,5)]:
    N=a*b
    f=np.array([((i//b)*b+(j%b))*N+((j//b)*b+(i%b)) for i in range(N) for j in range(N)]) # b-swap equivalent to a-swap under total swap
    for z in range(12):
        G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));W,_=np.linalg.qr(G)
        if z%3==0:
            A,_=np.linalg.qr(G[:a,:a]);C,_=np.linalg.qr(G[:b,:b]);W=np.kron(A,C)
        R=W.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b)/np.sqrt(N)
        U,s,V=np.linalg.svd(R,full_matrices=False); pp=s*s
        WW=np.kron(W,W); measured=np.sum((WW[f,:][:,f])*WW.conj())/N**2
        assert abs(measured-np.sum(pp**2))<2e-13
        u=np.exp(1j*rng.uniform(-np.pi,np.pi));phaseerr=np.linalg.norm(WW[f,:][:,f]-u*WW)/N
        assert abs(phaseerr**2-(2-2*u.real*np.sum(pp**2)))<3e-13
        At=(np.sqrt(N)*s[0]*U[:,0]).reshape(a,a);Bt=V[0].reshape(b,b)
        U1,_,V1=np.linalg.svd(At);U2,_,V2=np.linalg.svd(Bt);P=np.kron(U1@V1,U2@V2)
        assert np.linalg.norm(W-P)/np.sqrt(N)<=2*math.sqrt(max(0,1-s[0]**2))+1e-7
        purity+=1
# Positive discrete Fejer's exact symplectic conjugation multipliers, including odd composite/cut.
fejer=0
for N in [9,15,41,123,205,1681]:
    J=int(N**(1/3));v=np.arange(N);L=np.sum(np.exp(2j*np.pi/N*np.outer(v,np.arange(J+1))),axis=1);p=abs(L)**2/(N*(J+1))
    measured=np.fft.fft(p);cen=np.minimum(v,N-v);want=np.maximum(0,1-cen/(J+1))
    assert np.max(abs(measured-want))<4e-13
    assert np.all(p>=0) and abs(sum(p)-1)<1e-13
    assert np.dot(p,cen)<=4*N*math.log(N)/(J+1)
    fejer+=N
print('PASS independent exact tensor angle grids',counts[0],'of which genuine majority case',counts[1],'; Cayley rank perturbations',counts[2])
print('PASS actual tower integer flux labels',labels,'sliding triples',sliding,'radix carry/cocycle',carry,'; operator-Schmidt swap checks',purity,'Fejer exact multipliers',fejer)
print('All scoped checks only: no numerical extrapolation of nonzero-tau mesoscopic homotopy or balanced full gap')
