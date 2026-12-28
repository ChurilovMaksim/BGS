"""Finite dimensionless mechanisms; no simulation certifies the native asymptotic gap."""
import sys
if not __debug__: raise SystemExit('REFUSED: optimized interpreter')
import numpy as np
from itertools import product,combinations,permutations
from fractions import Fraction as F
import math,json
rng=np.random.default_rng(20261230); C={}
def add(k,n=1):C[k]=C.get(k,0)+n
def check(x,s):
    if not x:raise ValueError(s)
def swap(A):return A.conj().T
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*np.exp(-1j*np.angle(np.diag(r)))
def pov(n,m,kind):
    if kind=='basis':
        q=haar(n)
        return [np.outer(z,z.conj()) for z in q.T]
    h=n if kind=='mixed' else 1
    v=np.linalg.qr(rng.normal(size=(h*m,n))+1j*rng.normal(size=(h*m,n)))[0]
    return [swap(a)@a for a in np.array_split(v,m)]
def sq(a):
    x,v=np.linalg.eigh((a+swap(a))/2);return (v*np.sqrt(np.maximum(0,x)))@swap(v)
def kron(x):
    r=np.array([[1]])
    for a in x:r=np.kron(r,a)
    return r
def tr(a):return np.trace(a).real
def ov(x,z):return np.linalg.norm(sq(x)@sq(z),2)**2
# Exact scalar cap compensation and exact subset mgf for dependent correctness.
for den in range(1,19):
 for j in range(1,2*den+1):
  w=F(j,den)
  for k in range(den+1):
   m=F(k,den);v=min(1,w*m)
   check(w*(v-m)<=max(0,w-1),'sharp cap loss');add('exact_cap_inequalities')
for t in range(1,8):
 xs=list(product((0,1),repeat=t));ws=list(map(int,rng.integers(1,20,size=len(xs))));tot=sum(ws)
 for x in [F(1,3),F(2),F(7,5)]:
    lhs=sum(w*(1+x)**sum(y) for w,y in zip(ws,xs))
    rhs=0
    for m in range(t+1):
     for S in combinations(range(t),m):
        rhs+=x**m*sum(w for w,y in zip(ws,xs) if all(y[a] for a in S))
    check(lhs==rhs,'exact subset mgf');add('exact_correlated_subset_mgf')
# Arbitrary complex POVMs, mixed local alphabets, collective nonproduct detector,
# exact full-string MAP from the classical outcome with all basis labels known.
for t in (1,2,3):
 for trial in range(5):
    n=2;d=n**t
    EE=[];U=[]
    for a in range(t):
        kind=['basis','tight','mixed'][(a+trial)%3]
        E=pov(n,2 if kind=='basis' else 3,kind)
        if trial==4:E=[.62*np.eye(n)]+[.38*e for e in E] # heavy prior
        u=haar(n);EE.append([E,[u@e@swap(u) for e in E]]);U.append(u)
    inds=list(product(*[range(len(e[0])) for e in EE]));Ls=list(product((0,1),repeat=t))
    Dets=pov(d,d+1,'mixed');s=np.array([tr(f)/d for f in Dets]);rho=[f/tr(f) for f in Dets]
    stage={L:[kron([e[l][i] for e,l,i in zip(EE,L,I)]) for I in inds] for L in Ls}
    A=[];ref=[]
    for e in EE:
      out=0
      r=[tr(z)/n for z in e[0]];eta=sum(max(0,y-1/n) for y in r)
      for X,Z in product(e,repeat=2):
        vs=[max(ov(x,z) for z in Z) for x in X];ms=[max(tr(x@z) for z in Z)/tr(x) for x in X]
        check(np.dot(r,vs)<=np.dot(r,ms)+eta+1e-8,'mixed A cap')
        out+=float(np.dot(r,vs))/4
      A.append(out)
    P={};guess={};V={}
    for L,xx in stage.items():
      P[L]=np.array([[tr(R@x) for x in xx] for R in rho]);guess[L]=np.argmax(P[L],axis=1)
      V[L]=[xx[i] for i in guess[L]];check(np.max(abs(P[L].sum(axis=1)-1))<2e-10,'proper posterior')
    G=sum(np.dot(s,P[L].max(axis=1)) for L in Ls)/len(Ls)
    M2=0;Cgram=0;W=0
    for j,(sj,R) in enumerate(zip(s,rho)):
      Y=sum(V[L][j] for L in Ls)/len(Ls);M2+=sj*tr(R@Y@Y)
      for l,h in product(Ls,repeat=2):
        X=V[l][j];Z=V[h][j];p=tr(R@X);p2=tr(R@Z);b=ov(X,Z)
        check(abs(np.trace(R@X@Z))**2<=b*p*p2+1e-10,'local gram')
        Cgram+=sj*math.sqrt(max(0,b*p*p2))/len(Ls)**2;W+=sj*b*p/len(Ls)**2
        add('noncommuting_gram_checks')
    check(G**2<=M2+1e-9 and M2<=Cgram+1e-9 and Cgram**2<=W*G+1e-9 and W<=math.prod(A)+1e-8,'whole cubic chain')
    for mask in product((0,1),repeat=t):
      S=[a for a in range(t) if mask[a]];B=math.prod(A[a] for a in S)**(1/3)
      ev=0
      for L in Ls:
        for j,sj in enumerate(s):
          k=guess[L][j];ev+=sj*sum(P[L][j,i] for i,I in enumerate(inds) if all(I[a]==inds[k][a] for a in S))/len(Ls)
      check(ev<=B+1e-8,'all subset bounds');add('collective_substring_controls')
    for x in (.25,1.3,4):
      MGF=sum(s[j]*P[L][j,k]*(1+x)**sum(i==z for i,z in zip(I,inds[guess[L][j]]))/len(Ls) for L in Ls for j in range(len(s)) for k,I in enumerate(inds))
      check(MGF<=math.prod(1+x*b**(1/3) for b in A)+1e-8,'whole collective mgf');add('quantum_hamming_mgf')
# Commuting shared-label negative: equal-prior mutually unbiased qubit bases.
for t in (16,32,63):
    g=F(1,2)*(1+F(1,2)**t)
    check(float(g)**3>(.75)**t,'shared label product failure');add('shared_label_counterexamples')
# Fourth-moment op perturbation, monomial distance, both row/column MAP scores.
for n in (2,3,4,5):
 for trial in range(6):
    u=haar(n);q=haar(n);v=u@q@np.diag(np.exp(1j*rng.uniform(-.01,.01,size=n)))@swap(q)
    delta=np.linalg.norm(v-u,2);T=abs(u)**2;E=abs(v)**2
    g=1-(T*T).sum()/n
    for axis in (0,1):
      a=1-T.max(axis=axis).mean();ap=1-E.max(axis=axis).mean()
      check(a-1e-10<=g<=2*a+1e-9 and abs(a-ap)<=2*delta+1e-9,'both axes')
    hs=2-2*max(sum(abs(u[i,j]) for i,j in enumerate(pi)) for pi in permutations(range(n)))/n
    check(hs>=1-T.max(axis=1).mean()-1e-9,'phase-permutation distance');add('fourth_moment_and_monomial_perturbations')
# Exact finite quotient of the literal toral B=(3,2;4,3), integer matrix powers.
B=np.array([[3,2],[4,3]],dtype=object);BI=np.array([[3,-2],[-4,3]],dtype=object);I2=np.eye(2,dtype=object)
def power(t):return np.linalg.matrix_power(B if t>=0 else BI,abs(t))
for R,ts,ms in [(1,[0,8,12,16],[29,30]),(2,[0,12,18],[36,37])]:
 vals=list(product(range(-R,R+1),repeat=2));mid=(ts[0]+ts[-1])//2
 G=[dict((v,power(t-mid)@np.array(v,dtype=object)) for v in vals) for t in ts]
 for m in ms:
    M=power(m)-I2;aa,bb,cc,dd=M.reshape(-1);det=abs(aa*dd-bb*cc)
    Q=np.array([[dd,-bb],[-cc,aa]],dtype=object)@power(m//2)
    seen=set()
    for suffix in product(vals,repeat=len(ts)-1):
      fixed=sum((p[k] for k,p in zip(suffix,G[1:])),np.array([0,0],dtype=object))
      key={tuple((Q@(fixed+h))%det) for h in G[0].values()}
      check(len(key)==len(vals) and not key.intersection(seen),'compatible quotient cylinder');seen.update(key);add('exact_compatible_suffix_cylinders')
    add('exact_middle_twists',len(seen))
print(json.dumps({'status':'PASS','coverage':C,'boundary':'exact/numerical finite kernels and true compatible quotient arithmetic; not analytic or physical N-asymptotic proof'},sort_keys=True))
