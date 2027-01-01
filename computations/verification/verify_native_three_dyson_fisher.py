#!/usr/bin/env python3
"""True N=3 exp(i*3*10^-80*A)M, SU charge-zero heat quadrature; finite control only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, combinations
import json, math
import numpy as np
import mpmath as mp
mp.mp.dps = 135
N = 3
R = mp.mpf

def add(*songs):
    z={}
    for song in songs:
        for k,v in song.items(): z[k]=z.get(k,0)+v
    return {k:v for k,v in z.items() if v}
def scale(song,c): return {k:v*c for k,v in song.items() if v*c}
def mul(a,b):
    z={}
    for (q,p),u in a.items():
        for (r,s),v in b.items(): z[q+r,p+s]=z.get((q+r,p+s),0)+u*v
    return {k:v for k,v in z.items() if v}
one={(0,0):R(1)}
c1={(1,0):R('.5'),(-1,0):R('.5')}; c7={(7,0):R('.5'),(-7,0):R('.5')}
s1={(1,0):mp.mpc(0,'-.5'),(-1,0):mp.mpc(0,'.5')}
cp={(0,1):mp.mpc(-3,-4)/10,(0,-1):mp.mpc(-3,4)/10}
r=mul(add(one,scale(c7,-1)),add(one,c1))
f=add(c7,scale(r,R('.1')),scale(mul(r,s1),R('.01')),scale(mul(r,cp),R('.01')),scale(one,R('-.1')))
e=lambda t:mp.exp(2j*mp.pi*t/N)
A=mp.zeros(N,N)
for (k,l),w in f.items():
    for x in range(N): A[x,(x+l)%N]+=w*e((k*(x+pow(2,-1,N)*l))%N)
M=mp.matrix(N,N)
for x in range(N):
    for y in range(N): M[x,y]=e((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/mp.sqrt(N)
assert mp.norm(A-A.H) < R('1e-125') and mp.norm(M.H*M-mp.eye(3)) < R('1e-125')
U=mp.expm(3j*R('1e-80')*A)*M
assert mp.norm(U.H*U-mp.eye(3)) < R('1e-125') and R('1e-81') < mp.norm(U-M) < R('1e-78')
lams,_=mp.eig(U); turns=sorted([(mp.arg(z)/(2*mp.pi))%1 for z in lams]); bare=[R(0),R('.25'),R('.5')]
# Align small phases modulo 1, not by a possibly moving branch cut.
signed=lambda u: (u+R('.5'))%1-R('.5')
deltas=[min([signed(u-b) for u in turns],key=abs) for b in bare]
assert max(map(abs,deltas))<R('1e-79') and max(map(abs,deltas))>R('1e-82')
angles=np.array([float(b+d) for b,d in zip(bare,deltas)])
perms=list(permutations(range(3))); signs={p:(-1)**sum(p[a]>p[b] for a in range(3) for b in range(a+1,3)) for p in perms}
base=(-1,0,1)
def alternant_x(k): return np.linalg.det(np.exp(2j*np.pi*np.array(k)[:,None]*angles[None,:]))
A_x=alternant_x(base)
assert abs(A_x)>1

def quad(t,K,g,offset=(.19,.61)):
    grids = np.zeros((2,4,g,g),complex)
    terms=0
    for k in combinations(range(-K,K+1),3):
        if sum(k): continue
        coeff=math.exp(-2*math.pi**2*t/9*(sum(v*v for v in k)-2))*np.conj(alternant_x(k)/A_x)
        terms+=1
        for prm in perms:
            vals=[k[j] for j in prm]; a,b,c=vals
            wave=np.exp(2j*np.pi*(a*offset[0]+b*offset[1])/g)*signs[prm]
            jet=wave*np.r_[1,2j*np.pi/3*np.array(vals)]
            grids[1,:,a%g,b%g]+=coeff*jet
            if k==base: grids[0,:,a%g,b%g]+=jet
    dat=np.fft.ifft2(grids,axes=(-2,-1))*g*g
    aa,ww=dat
    a,w=aa[0],ww[0]; fc=w/a; f=fc.real
    assert f.min()>0 and max(abs(fc.imag).flat)<5e-8
    dq=abs(a)**2/6; p=dq*f
    df=(ww[1:]*a-w*aa[1:])/a**2
    I=np.mean(dq*np.sum(abs(df)**2,axis=0)/f)
    H=np.mean(p*np.log(f)); Z=np.mean(p)
    assert abs(Z-1)<1e-11 and abs(np.mean(dq)-1)<1e-11
    return [float(H),float(I),terms]
rows=[]
for t in (.04,.07,.12,.21):
    small=quad(t,13,65); big=quad(t,16,100); wide=quad(t,19,145,offset=(.31,.73))
    assert np.max(np.abs(np.array(small[:2])-wide[:2]))<2e-6
    assert np.max(np.abs(np.array(big[:2])-wide[:2]))<1e-9
    eps=5e-6
    Hp=quad(t+eps,16,84)[0]; Hm=quad(t-eps,16,84)[0]
    theo=-(Hp-Hm)/eps
    assert abs(theo-wide[1])<2e-7*max(1,wide[1]) and all(x>0 for x in wide[:2]); rows.append({'s':t,'heat_entropy':float('%.12g'%wide[0]),'heat_fisher':float('%.12g'%wide[1]),'de_bruijn_abs_error':float('%.4g'%abs(theo-wide[1]))})
assert all(rows[i]['heat_fisher']>rows[i+1]['heat_fisher'] for i in range(len(rows)-1))
print(json.dumps({'dimension':3,'mpmath_dps':mp.mp.dps,'native_start_eigenangle_turn_shifts_from_bare_0_quarter_half':[mp.nstr(d,30) for d in deltas],'actual_vs_bare_matrix_frobenius':mp.nstr(mp.norm(U-M),30),'quadrature_note':'Native roots computed before conversion; at these finite ages the 10^-80 perturbation is below binary64 quadrature resolution. Charge-zero character expansion is common-rotation marginal, not fixed-origin law.','cutoffs_grids':[[13,65],[16,100],[19,145]],'ages':rows},indent=2,sort_keys=True))
