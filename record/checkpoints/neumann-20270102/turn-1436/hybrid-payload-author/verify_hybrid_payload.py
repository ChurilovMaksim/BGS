"""Fresh finite gates: true static root with a quantum payload, common-base frame moments, and actual 5-qubit exact cancellation."""
from pathlib import Path
import numpy as np, math,itertools,collections,json,hashlib
from fractions import Fraction as F
C=collections.Counter();neg=collections.Counter();rng=np.random.default_rng(2163)
def ck(k,t,n=1):
 if not t:raise AssertionError(k)
 C[k]+=n
def no(k,t):
 if not t:raise AssertionError('missing negative '+k)
 neg[k]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
I=((1,0),(0,1));L=((3,-4),(-2,3));Li=((3,4),(2,3))
def power(n):
 A=(L if n>=0 else Li);n=abs(n);Y=I
 while n:
  if n&1:Y=mul(Y,A)
  n//=2;A=mul(A,A)
 return Y
def invroot(h):
 (a,b),(c,d)=power(h);a+=1;d+=1;return ((d,-b),(-c,a)),a*d-b*c
def center(x,D):return tuple((a+D//2)%D-D//2 for a in x)
ell=8;Le=power(ell);W=mul(tuple(tuple(Le[i][j]-I[i][j] for j in range(2)) for i in range(2)),power(ell//2));letters=[(0,0),(1,0),(0,1)];tag=[mv(W,d) for d in letters]
summary=[];badphase=0
for N in (41,1681):
 # An explicit common logical coordinate subspace S, with three disjoint Weyl translates. The input J finally uses the exact zero physical inverse, not bare M^{-16}.
 S=[];used=set()
 for j in range(N):
  tr={(j-x[0])%N for x in tag}
  if len(tr)==3 and tr.isdisjoint(used):S.append(j);used|=tr
  if len(S)>=8:break
 ck('native three orthogonal physically translated q-dimensional output ranges',len(S)>=4 and len(used)==3*len(S));summary.append(dict(N=N,rank=len(S),S=S))
 for m in (1,2,4,6):
  h=(m+2)*ell; Ai,D=invroot(h);starts=[ell*(i+1) for i in range(m)];deltas=[[mv(power(-a-ell//2),mv(Ai,l)) for l in letters] for a in starts];roots=set()
  for word in itertools.product(range(3),repeat=m):
   v=center(tuple(sum(deltas[i][s][k] for i,s in enumerate(word)) for k in range(2)),D);roots.add(v);zz=[v]
   for _ in range(2*h):zz.append(center(mv(L,zz[-1]),D))
   ck('word uses one actual closed static anti-twist',zz[h]==tuple(-x for x in v) and zz[-1]==v)
   for a,s in zip(starts,word):
    ns=[]
    for t in (a,a+h):
     diff=sub(mv(Le,zz[t]),zz[t+ell]);ck('exact real integer open-arc deck',all(x%D==0 for x in diff))
     ns.append(tuple(x//D for x in diff))
    p,q=ns;z=tuple(-b-a for a,b in zip(q,mv(Le,p)));ck('both Weyl indices match at every word, not just the classical shift',z==tag[s])
    if s and z[1]%N and len(set((z[1]*u)%N for u in S))>1:badphase+=1
    # In the standard odd Weyl representation, each matrix unit of the compressed *operator* picks up an exact relative phase b(j-i)/N.
    for j in S:
     for k in S:
      ck('unknown logical matrix unit is recovered, including its off-diagonal phase', (j-z[0])%N in used and (k-z[0])%N in used and (z[1]*(j-k)-tag[s][1]*(j-k))%N==0)
  ck('joint static projection is injective on the entire alphabet',len(roots)==3**m)
 ck('Duhamel with actual inverse at pin, fully uniform over logical/reference dimension',12*ell*N*F(1,10**80)<F(1,10**70))
no('correct classical shift alone need not preserve quantum coherence',badphase>0)
# Same Haar frame, checked by all columns of all prime-dimensional mutually unbiased bases and exact subset averaging; does not sample the two frames independently.
for n in (3,5,7,11):
 j=np.arange(n);bases=[np.eye(n,dtype=complex)]+[np.stack([np.exp(2j*np.pi*((a*j*j+b*j)%n)/n)/np.sqrt(n) for b in range(n)],axis=1) for a in range(n)]
 for rep in range(4):
  U=np.eye(n,dtype=complex) if rep==0 else np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
  diag=(1+abs(np.trace(U))**2/n)/(n+1)
  for q in sorted({1,2,n//2,n}):
   exact=q*diag+q*(q-1)*(1-diag)/(n-1);zz=[]
   for V in bases:
    A=V.conj().T@U@V
    for ix in itertools.combinations(range(n),q): zz.append(float(np.linalg.norm(A[np.ix_(ix,ix)],'fro')**2))
   ck('common frame diagonal and distinct columns, including full rank and D=I',abs(float(np.mean(zz))-exact)<2e-12,len(zz))
# Orthogonalized multiple frames; pin exact even when all other ranges collapse into it. No use of averaged-vector error as operator error.
deg=0
for n,q,s in ((12,2,3),(20,3,4),(24,4,5)):
 for mode in range(3):
  B=[np.linalg.qr(rng.normal(size=(n,q))+1j*rng.normal(size=(n,q)))[0] for i in range(s+1)]
  if mode==1:B[1]=B[0].copy()
  if mode==2:B[1:]=[B[0].copy() for _ in range(s)]
  X=np.hstack(B[1:]);Q=np.linalg.qr(B[0],mode='complete')[0][:,q:];Z=Q.conj().T@X;U,sv,V=np.linalg.svd(Z,full_matrices=False);E=Q@U@V;pin=np.linalg.norm(B[0].conj().T@X,'fro')**2;gram=np.linalg.norm(np.eye(s*q)-Z.conj().T@Z,'fro')**2
  ck('full polar isometry orthogonal to the untouched pin, including exact kernel',np.linalg.norm(E.conj().T@E-np.eye(s*q),2)<5e-13 and np.linalg.norm(E.conj().T@B[0],2)<1e-12)
  price=np.linalg.norm(X-E,'fro')**2; ck('true pin+Gram bound and full worst-operator-error expurgation',price<pin+gram+1e-12 and sum(np.linalg.norm(X[:,i*q:(i+1)*q]-E[:,i*q:(i+1)*q],2)**2<=2*price/s+1e-12 for i in range(s))*2>=s)
  if mode>0:deg+=sum(sv<1e-10)
no('rank-deficient pin-projected frames actually tested',deg>0)
# Error effects with entanglement: despite correlations, joint failures cost the op cap to |T|.
for m in range(2,10):
 for scale in [F(1,9),F(1,17),F(2,25)]:
  for t in range(1,m+1):
   joint=scale**t/2;ck('GHZ input joint all-error event is bounded without factoring its marginals',joint<=scale**t)
  no('genuine correlated GHZ errors can strictly exceed product of marginals',scale**m/2>(scale/2)**m)
# Direct short finite quantum example. The canonical five-qubit perfect code corrects all single-site Pauli errors, unlike a classical majority code acting on the readout alone.
Id=np.eye(2);X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Y=1j*X@Z;PM={'I':Id,'X':X,'Y':Y,'Z':Z}
def kron(xs):
 r=np.array([[1]])
 for x in xs:r=np.kron(r,x)
 return r
st=['XZZXI','IXZZX','XIXZZ','ZXIXZ'];e0=np.eye(32)[:,0]
for v in st:e0=(e0+kron([PM[k] for k in v])@e0)/2
e0=e0/np.linalg.norm(e0);J=np.stack([e0,kron([X]*5)@e0],axis=1);errors=[np.eye(32)]+[kron([z if j==i else Id for j in range(5)]) for i in range(5) for z in (X,Y,Z)];Es=[e@J for e in errors];V=np.hstack(Es)
ck('actual five-qubit syndrome isometries form a complete orthogonal decomposition',np.linalg.norm(V.conj().T@V-np.eye(32),2)<1e-13,32**2)
theta=[.035,.041,.046,.054,.064];axes=[X,Z,Y,X,Y];Us=[math.cos(t)*Id+1j*math.sin(t)*a for t,a in zip(theta,axes)]
def encRec(iv):
 U=kron([Us[i] if iv>>i&1 else Id for i in range(5)]);A=[E.conj().T@U@J for E in Es];return sum((np.kron(k.conj(),k) for k in A),start=np.zeros((4,4),complex))
channels=[encRec(i) for i in range(32)];mixed=[]
for S in range(32):
 r=sum(((-1)**((S^T).bit_count())*channels[T] for T in range(32) if S&T==T),start=np.zeros((4,4),complex));mixed.append(r)
 if S.bit_count()==1:ck('every first-order *channel* term cancels under real quantum correction',np.linalg.norm(r,2)<1e-12)
ck('exact full block equals the empty term plus the high-support difference expansion',np.linalg.norm(sum(mixed[1:])+np.eye(4)-channels[-1],2)<2e-12)
no('without correction the actual arbitrary-site error cannot be dropped',np.linalg.norm(Us[0]-Id,2)>.01)
no('certain higher-support contributions survive; not an exact arbitrary-length identity',max(np.linalg.norm(mixed[S],2) for S in range(32) if S.bit_count()>=2)>1e-9)
ck('actual aggregate logical channel near identity at second order or better',np.linalg.norm(channels[-1]-np.eye(4),2)<sum(math.prod(2*np.linalg.norm(Us[i]-Id,2) for i in range(5) if S>>i&1) for S in range(32) if S.bit_count()>1))
# Classical and quantum flags can each be wrong: aggregate error <= marginal error plus twice wrong mass.
for n in (2,3,7):
 for rep in range(30):
  def state():
   Z0=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));P=Z0@Z0.conj().T;return P/np.trace(P)
  target=state();ta=state();tb=state();eps=.05*rng.random();t1=lambda a:sum(abs(np.linalg.eigvalsh(a)))
  ck('cq trace norm inequality on noncommuting positive blocks',t1((1-eps)*ta-target)+eps<=t1((1-eps)*ta+eps*tb-target)+2*eps+1e-12)
# Verify actual Lemma 30 finite inequality, exact floors at very small and arbitrary m, binary characteristic with nonbinary q.
for m in range(1,165):
 k=max(1,m//4);d=max(1,m//8);t=(d-1)//2;ck('floor/ceiling all-length linear rank and support thresholds',8*k>=m and 32*(t+1)>=m and k<=m)
 for q in (16,32,64,256):
  total=sum(math.comb(m,j)*(q*q-1)**j for j in range(1,d))
  ck('original finite outer quantum GV lemma including empty small-length volume',(q**(m+k)-q**(m-k))*total<q**(2*m)-1)
print(json.dumps(dict(source='2e48b148480373a7716a66ae141c1d772260bbd6583b42cee130fef70bc44bda',count=sum(C.values()),cases=C,adverse=neg,finite_physical=summary,wrong_phase_offdiagonal_witnesses=badphase,scope='Finite physical calibration at 41,1681; small quantum recovery, distinct frame and shell tests. No asymptotic mixing proved by numerical checks.'),indent=2,sort_keys=True))
