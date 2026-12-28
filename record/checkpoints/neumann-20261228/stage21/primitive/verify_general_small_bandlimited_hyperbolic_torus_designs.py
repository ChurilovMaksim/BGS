"""Finite arbitrary theta-subgroup cats, ordinary Weyl relifts, adapted conic and code controls."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product
from random import Random
from math import pi,log
import json
import numpy as np
from scipy.linalg import expm
C=Counter();rg=Random(625)
def op(x):return np.linalg.norm(x,2)
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def trans(A):return tuple(zip(*A))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def adj(A):
    (a,b),(c,d)=A;return ((d,-b),(-c,a))
def BP(B,j):
    M=B if j>=0 else adj(B);A=((1,0),(0,1))
    for _ in range(abs(j)):A=mul(M,A)
    return A
I=((1,0),(0,1));J=((0,1),(-1,0))
def U(c):return ((1,c),(0,1))
def D(c):return ((1,0),(c,1))
def ordinary(N,a,b):
    x=np.arange(N);W=np.zeros((N,N),complex);phase=np.exp(2j*pi*np.array([(a*(2*int(j)+b))%(2*N) for j in x])/(2*N))
    W[x,(x+b%N)%N]=phase;return W
def chirp(N,c):
    h=pow(2,-1,N);return np.diag(np.exp(2j*pi*np.array([(-c*h*x*x)%N for x in range(N)])/N))
def implement(N,words):
    x=np.arange(N);F0=np.exp(2j*pi*x[:,None]*x[None,:]/N)/np.sqrt(N)
    M=np.eye(N,dtype=complex);B0=I
    for axis,c in words:
        if axis==0:P=U(c);A=chirp(N,c)
        else:P=D(c);A=F0@chirp(N,-c)@F0.conj().T
        M=M@A;B0=mul(B0,P)
    return B0,M
families=[((0,2),(1,2)),((0,2),(1,4)),((0,-2),(1,-4)),((0,4),(1,2)),((0,3),(1,2),(0,2),(1,-4),(0,-3)),((0,6),(1,2),(0,2))]
# All selected products are hyperbolic theta cats; the fifth is a skew
# conjugated cat and tests non-coordinate-monotone adapted eigenframes.
families[4]=((0,3),(0,2),(1,2),(0,-3))
for words in families:
  B,M=implement(9,words)
  ck(det(*B)==1 and B[0][0]%2==B[1][1]%2==1 and B[0][1]%2==B[1][0]%2==0 and B[0][0]+B[1][1]>2,'positive_theta_hyperbolic_class')
  la,vec=np.linalg.eig(np.array(B,float));i=int(np.argmax(la));jj=1-i;l=float(la[i]);Ivec=np.linalg.inv(vec[:,[i,jj]])
  def geo(v):
    u,s=Ivec@np.asarray(v,float);r=max(abs(u),abs(s));cone=1 if abs(s)>=2*abs(u) else (-1 if abs(u)>=2*abs(s) else 0)
    return r,cone
  for N in (5,9,15,41):
    B,M=implement(N,words);ck(op(M.conj().T@M-np.eye(N))<3e-12,'actual_elementary_metaplectic_product_unitary')
    for _ in range(24):
      v=tuple(rg.randrange(-5*N,5*N+1) for i in range(2));w=mv(B,v)
      ck(op(M@ordinary(N,*v)@M.conj().T-ordinary(N,*w))<6e-12,'ordinary_half_theta_covariance_all_odd_including_composite')
  # Actual general finite Fourier support with non-real coefficients;
  # at each tag exact Hermiticity and unitary adjoint folding.
  N=9;B,M=implement(N,words);freq=[(1,2),(2,-1),(-3,1)]
  A=np.zeros((N,N),complex)
  for n in freq:
    c=complex(rg.random(),rg.random())*1e-4;W=ordinary(N,*n);A+=c*W+c.conjugate()*W.conj().T
  Q=expm(1j*N*A)@M
  ck(op(A-A.conj().T)<1e-15 and op(Q.conj().T@Q-np.eye(N))<3e-12,'arbitrary_real_finite_Fourier_support_physical_kick')
  # All centered pairs in actual small shell blocks; allow aliases in bad
  # order tests. Good entire block weights include noncore coefficients.
  labels={v:geo(v) for v in product(range(-9,10),repeat=2) if v!=(0,0) and geo(v)[0]<=9}
  g=1.006;zeta=min(.005,(l/2-1)/100,1/(100*l))
  bins=defaultdict(list);index={}
  for v,(r,c) in labels.items():i=(int(log(2*r)/log(g)),c);bins[i].append(v);index[v]=i
  good=set()
  for a in labels:
    for d in labels:
       if geo(sub(d,mv(B,a)))[0]<=zeta*labels[a][0]:good.add((index[a],index[d]))
  for i,j in good:
    b0=max((1+labels[d][0])**(24*labels[d][1]) for d in bins[j])
    b1=min((1+labels[a][0])**(24*labels[a][1]) for a in bins[i])
    ck(b0/b1<.3,'general_complete_good_shell_cone_ratio')
  normeq=np.linalg.norm(Ivec,np.inf)*np.linalg.norm(np.linalg.inv(Ivec),np.inf)
  for _ in range(200):
    w=tuple(rg.randrange(-150,151) for i in range(2));cen=tuple((a+N//2)%N-N//2 for a in w)
    ck(geo(cen)[0]<=normeq*geo(w)[0]+1e-12,'general_centering_norm_equivalence_not_monotonicity')
  # Exact finite-character selection on a true compatible lattice.
  for m in (2,3,5,8):
    P=BP(B,m);E=tuple(sub(a,b) for a,b in zip(P,I));Et=trans(E);dm=det(*E)
    for it in range(200):
       N=rg.choice((3,5,9,15));v=tuple(rg.randrange(-N//2+1,N//2+1) for i in range(2));x=v
       for t in range(m):x=add(mv(B,x),rg.choice(freq))
       a=tuple(rg.randrange(-N//2+1,N//2+1) for i in range(2));raw=add(sub(x,v),a);d=tuple((q+N//2)%N-N//2 for q in raw);h=tuple(q//N for q in sub(raw,d))
       jh=mv(J,h)
       if it%2:r=add(jh,mv(Et,(rg.randrange(-3,4),rg.randrange(-3,4))))
       else:r=tuple(rg.randrange(-5,6) for i in range(2))
       z=mv(adj(Et),sub(r,jh));ok=all(v%dm==0 for v in z)
       k=mv(adj(E),sub(tuple(-v for v in mv(J,r)),h));closed=all(v%dm==0 for v in k)
       ck(ok==closed,'actual_general_dual_character_iff_unique_integer_relift')
       if closed:
          lift=tuple(v//dm for v in k)
          ck(add(add(h,mv(E,lift)),mv(J,r))==(0,0),'actual_general_closing_impulse_sign')
  # Actual complete balanced compatible code injection for each cat.
  for m,gap in ((21,5),(26,6)):
    E=tuple(sub(a,b) for a,b in zip(BP(B,m),I));dm=det(*E);labels=list(product(range(-1,2),repeat=2));res=set()
    for seq in product(labels,repeat=3):
       v=(0,0)
       for k,t in zip(seq,(-gap,0,gap)):v=add(v,mv(BP(B,t),k))
       h=mv(adj(E),v);res.add(tuple(q%abs(dm) for q in h))
    ck(len(res)==len(labels)**3,'true_general_compatible_code_injection')
  # Pure bare exact holonomy scalar is ordinary Weyl, pulse correction
  # equals tiny chronological stable×unstable cross (not reversed huge).
  for a,b in (((1,2),(-2,1)),((2,0),(1,-1)),((0,-1),(-1,3))):
    ell=mv(BP(B,4),b);s1=vec[:,jj]*float((Ivec@a)[1]);u1=s1-np.array(a)
    s2=vec[:,jj]*float((Ivec@ell)[1]);u2=s2-np.array(ell);z=np.array(add(a,ell));ss=s1+s2;uu=u1+u2
    n=9;H1=np.exp(2j*pi*det(s1,u1)/(2*n))*ordinary(n,*a);H2=np.exp(2j*pi*det(s2,u2)/(2*n))*ordinary(n,*ell)
    H=np.exp(2j*pi*det(ss,uu)/(2*n))*ordinary(n,*map(int,z))
    phase=np.exp(-2j*pi*det(u1,s2)/n)
    ck(op(H-phase*H1@H2)<2e-6,'bare_class_exact_chronological_symplectic_phase')
# Exact general relative core margin symbolic rational K>1, not fixed original eta.
for num,den in ((101,100),(3,2),(2,1),(17,4),(91,90),(10**12+1,10**12)):
    k=F(num,den);b=1-(k-1)/(4*k)
    ck((k-(k-1)/8)*b>1+(k-1)/2,'general_prescribed_K_core_rate_margin')
print(json.dumps({'scope':'Finite varied actual theta cats and arbitrary Hermitian Fourier support, general relifts and codes; no universality claim','checks':C},sort_keys=True,indent=2))
