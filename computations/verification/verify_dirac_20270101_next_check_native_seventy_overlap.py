"""Exact native arithmetic/phase-frequency constituents of the fixed 70-clock overlap proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
from fractions import Fraction as Q
import hashlib,math
src=Path(__file__).resolve().parents[2]/'mathematics/fixed-map'/'native_quantitative_stationary_intensity_seventy_modes.md'
sha=hashlib.sha256(src.read_bytes()).hexdigest()
assert sha=='911a83d5746f38a948b9d37a29a1d37546cd25d95070460b923a00ea0e0bbc52'
A=[1];B=[0]
for m in range(70):
    A.append(3*A[-1]+2*B[-1]);B.append(4*A[-2]+3*B[-1])
# Fourier support of physical symbol (complex rational coefficients as pairs).
def add(P,k,l,x):
    a,b=P.get((k,l),(Q(0),Q(0)));P[k,l]=(a+x[0],b+x[1])
r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:-Q(1,2),-7:-Q(1,2),8:-Q(1,4),-8:-Q(1,4),6:-Q(1,4),-6:-Q(1,4)}
F={}
for k in (7,-7):add(F,k,0,(Q(1,2),0))
add(F,0,0,(-Q(1,10),0))
for k,v in r.items():
    add(F,k,0,(v/10,0))
    add(F,k+1,0,(0,-v/200))
    add(F,k-1,0,(0,v/200))
    for l in (-1,1):
        add(F,k,l,(v*(-1)**(abs(k)%2)*Q(-3,1000),v*(-1)**(abs(k)%2)*Q(-4*l,1000)))
F={kl:v for kl,v in F.items() if any(v)}
assert max(abs(k) for k,l in F)==9 and max(abs(k) for k,l in F if l)!=9
assert sum(x*x for x in F[(8,-1)])==Q(1,800)**2
# Real phi branch Hessian slopes, exact bare determinant and phase-frequency uniqueness.
slopes=[];freq=0;aliases=0;err=[]
det_before=Q(1);det_prev=None
for m in range(1,71):
    assert A[m]*A[m]-B[m]*B[m]//2==1
    assert B[m] <= 6**m
    h=-2*Q(A[m]-1,B[m]);slopes.append(h)
    if m==1:det=Q(1)
    elif m==2:det=Q(3,2)
    else:det=Q(3,2)*det_prev-Q(1,16)*det_before
    assert det==Q(B[m],4**m)
    if m>=2:det_before=det_prev
    det_prev=det
    target=8+Q(A[m]-1,B[m]);roots=[]
    assert 8<target<9
    for j in range(1,m+1):
        q=Q(B[m-j]+B[j],B[m]);p=Q(A[m-j]-A[j],B[m])
        for k,l in F:
            nu=k*q+l*p
            assert (nu*B[m]).denominator==1
            if nu==target:roots.append((j,k,l))
            freq+=1
        if j<m:assert q<=Q(1,2) and abs(p)<=Q(3,4)
        else:assert q==1 and p==Q(1-A[m],B[m])
    assert roots==[(m,8,-1)]
    # At least one exact bare integer-slope alias in every considered clock:
    delta=B[m]//math.gcd(B[m],A[m]-1)
    assert 0<delta<B[m] and Q((A[m]-1)*delta,B[m]).denominator==1
    aliases+=1
    # Compare exact coefficient lower bound |t|/(200b) against safe remainder 2e9*m*t².
    ratio=Q(400*10**9*m*B[m],10**80)
    assert ratio < 1
    err.append(ratio)
assert all(slopes[m]-slopes[m+1]>Q(1,6**70) for m in range(69))
assert Q(2*10**12,10**80)<Q(1,6**70)
print(f"{sha}; {freq} exact native intermediate harmonic controls, {aliases} bare aliased witnesses, 70 Gaussian Hessian determinant controls; max separation-error ratio={float(max(err)):.3e}; PASS finite scoped")
