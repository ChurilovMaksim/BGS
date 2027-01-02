"""Finite constituent checks for paper 6113b9ca, not a finite test of the limit."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib,itertools,json,math,numpy as np
C=Counter(); A=Counter(); sample={}
def ck(k,x,n=1):
 if not bool(np.all(x)):raise ValueError(k)
 C[k]+=int(n)
def w(k,x):A[k]+=int(x)
def near(k,x,y,tol=3e-9):
 x,y=np.broadcast_arrays(x,y);ck(k,(abs(x-y)<tol).all(),x.size)
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(s*t for s,t in zip(row,x)) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def col(a,b):return tuple(zip(a,b))
def sm(s,A):return tuple(tuple(s*x for x in row) for row in A)
def mod(A,N):return tuple(tuple(x%N for x in row) for row in A)
I=((1,0),(0,1));L=((3,-4),(-2,3));H=((3,2),(4,3))
def power(A,m,N):
 R=I
 while m:
  if m&1:R=mod(mm(A,R),N)
  A=mod(mm(A,A),N);m//=2
 return R
sha='6113b9cadcd099021e7e962bf7161c49756caa837d07ee23b5100091790238b8'
ck('frozen theorem',hashlib.sha256(next(Path('jan2-handoff/allclock').glob('native_*.md')).read_bytes()).hexdigest()==sha)
# A fixed, genuinely nonintegral norm-one E congruent to L^d on the first five levels. Test forward powers at prescribed actual band times, NOT a hypothesis that this E recurs on all n.
s=41**5; den=1-2*s*s;R=((1+2*s*s,4*s),(2*s,1+2*s*s));Q=mm(L,R);E=sm(F(1,den),Q);ck('fixed rational graph is hyperbolic, determinant 1',det(E)==1 and abs(E[0][0]+E[1][1])>2);ck('genuinely nonintegral E',any(z.denominator>1 for row in E for z in row));ck('norm-one rational centralizer',mm(L,E)==mm(E,L));w('E is not a map on original real torus since unit periodic lift fails',any(z.denominator>1 for z in mv(E,(1,0))))
for n in range(1,6):
 N=41**n; per=5*41**(n-1);m=per*((3*N//2)//per)+1;T=power(L,m,N);ck('actual physical band and true finite order',5*N<=4*m<=7*N and power(L,per,N)==I and power(L,per//5,N)!=I)
 for x in [(1,0),(2,-3),(-7,1),(3,7),(8,-11)]:
  for extra in [1,41,41**2]:
   u=tuple(z*den*extra for z in x);v=mv(E,u);ck('integer target',all(t.denominator==1 for t in v));v=tuple(map(int,v));U=col(u,mv(L,u));V=col(v,mv(L,v));D=det(U);P=mm(V,adj(U));ck('fixed labels mapped by actual forward monodromy',all((a-b)%N==0 for a,b in zip(mv(T,u),v)));ck('undivided return congruence with p-adic loss',mod(sm(D,T),N)==mod(P,N));ck('rational correspondence exact',P==sm(D,E) and det(P)==D*D and mm(P,L)==mm(L,P));w('Delta not invertible mod 41',D%41==0);w('cannot replace rational graph by integer torus map',any(z%D for row in P for z in row));
 # Having identical undivided relation need not mean T≡I mod N when E=I.
 if n>=2:
  t=(per//41)*((3*N//2)//(per//41)); t-= (per//41) if t%per==0 else 0;T1=power(L,t,N);ck('actual scalar correspondence only mod lower modulus',5*N<=4*t<=7*N and mod(T1,N//41)==I and T1!=I);ck('undivided relation holds exactly on finite ring',mod(sm(41,T1),N)==mod(sm(41,I),N));w('division by nonunit predicts false scalar return',T1!=I)
 sample[str(n)]={'N':N,'m_with_fixed_rational_correspondence':m}
# Complete true H action on each orbit at N=41; bounded nonzero residues across the actual increasing moduli test their return lengths via direct forward period powers.
for u in itertools.product(range(-3,4),repeat=2):
 if u==(0,0):continue
 prev=0
 for n in range(1,6):
  M=41**n;p=5*41**(n-1);ck('fixed nonzero short residue exact period',all((a-b)%M==0 for a,b in zip(mv(power(H,p,M),u),u)) and any((a-b)%M!=0 for a,b in zip(mv(power(H,p//5,M),u),u)) and (n==1 or any((a-b)%M!=0 for a,b in zip(mv(power(H,p//41,M),u),u))));ck('length grows along fixed short residue',p>prev);prev=p
# True N=41 metaplectic ordinary half-comb. Both Haar marginals and Choi relations directly checked against full finite matrices, including genuine deck phases from an actual returning characteristic represented by (L^{Tm}−I)^(-1)seed.
N=41;ii=np.arange(N);jj,kk=np.meshgrid(ii,ii,indexing='ij');met=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*jj*jj-2*jj*kk+3*kk*kk))%N)/N)/math.sqrt(N);eye=np.eye(N);tr=lambda x:np.trace(x)/N;star=lambda x:x.conj().T
# Reduce ordinary W arguments mod 2N before exponentiation, including huge fixed rational-correspondence denominators.
def W(v):
 x,z=(int(t)%(2*N) for t in v);a=np.zeros((N,N),complex);a[ii,(ii-x)%N]=np.exp(2j*np.pi*(((2*ii-x)*z)%(2*N))/(2*N));return a
def ex(A,m):
 R=I
 while m:
  if m&1:R=mm(R,A)
  A=mm(A,A);m//=2
 return R
for m,seed in [(56,(3,1)),(61,(-4,2)),(66,(2,6)),(60,(0,0)),(65,(3,5))]:
 T=ex(L,m);D=((T[0][0]-1,T[1][0]),(T[0][1],T[1][1]-1));zz=tuple(F(z,det(D))%1 for z in mv(adj(D),seed));dx,dz=mv(D,zz);ck('true deck is integral',dx.denominator==dz.denominator==1);bare=np.linalg.matrix_power(met,m)@W((-dz,dx));near('exact normalized Choi norm',tr(star(bare)@bare),1.)
 for u in [(0,0),(1,0),(0,1),(3,-5),(-2,4)]:
  a=W(u);near('finite Choi left Haar marginal',tr(star(bare)@a@bare),tr(a));near('finite Choi right Haar marginal',tr(star(bare)@bare@a),tr(a));
  for fac in (1,41,-2):
   cf=det(col((den*fac,0),mv(L,(den*fac,0))));Pi=sm(cf,E) if m%5==1 else sm(cf,I);v=mv(Pi,u);wi=tuple(cf*z for z in u);op=star(W(v))@bare@W(wi);gamma=tr(star(bare)@op);near('exact Choi eigenrelation both axes with arbitrary ordinary alias',op,gamma*bare);near('modulus one extreme',abs(gamma),1.);w('throwing away phase gives wrong Choi relation',abs(gamma-1)>.05)
 # If no scalar projection, the claimed stationary-test implication already fails for identity Y on scalar returns.
 Y=eye;cent=bare-tr(bare)*eye;near('center kills entire true scalar atom on stationary identity test',tr(star(cent)@Y),0.);near('true trace is entire identity-test amplitude',tr(star(bare)@Y),np.conjugate(tr(bare)));w('false uncentered all-clock theorem has actual scalar counterexample',abs(tr(bare))>.99)
 for k in (3,7):
  U=np.diag(np.exp(2j*np.pi*np.sin(2*np.pi*k*ii/N)));c=tr(star(bare)@U@bare@star(U));near('traceless short correlation exact',tr(star(cent)@U@cent@star(U)),c-abs(tr(bare))**2);w('centering additive term not optional',abs(c-tr(star(cent)@U@cent@star(U)))>.01)
# Full cyclic stationary adaptive-phase Fejer in a deliberately noncommuting finite family; compare exact construction, not treating phases as constant along the orbit.
rng=np.random.default_rng(6251);n=4;ell=11;unit=lambda:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];bare0=unit();F0=unit();M=[unit() for _ in range(ell-1)];V=[unit() for _ in range(ell-1)]
def total(M):
 out=np.eye(n)
 for t in M:out=t@out
 return out
M.append(bare0@star(total(M)));V.append(F0@star(total(V))); mt=bare0;ft=F0;B=[];Y=[];t=lambda z:np.trace(z)/n
for i in range(ell):
 B.append(mt-t(mt)*np.eye(n));Y.append(ft);mt=M[i]@mt@star(M[i]);ft=V[i]@ft@star(V[i]);
near('constructed true finite cyclic covariance bare',mt,bare0);near('constructed true finite cyclic covariance reference',ft,F0)
def shift(X):return [V[(i-1)%ell]@X[(i-1)%ell]@star(V[(i-1)%ell]) for i in range(ell)]
def ip(X,Z):return sum(t(star(x)@z) for x,z in zip(X,Z))/ell
ss=[t(star(x)@y) for x,y in zip(B,Y)];X=[s*b for s,b in zip(ss,B)];p=sum(abs(s)**2 for s in ss)/ell;near('adaptive centering inner product equals mean square',ip(X,Y),p);w('genuine varying phase for adaptive Fejer',max(abs(z-ss[0]) for z in ss)>.08);ck('stationary Fejer initial norm',ip(X,X).real<=p+1e-10)
for h in (1,2,4,8,17):
 bx=X;bb=B;Fsum=[np.zeros_like(X[0]) for _ in X];ub=p/h
 for r in range(h):
  if r:
   cr=sum(abs(t(star(b)@z)) for b,z in zip(B,bb))/ell;ck('full absolute Gram bounded at fixed positive lag',abs(ip(X,bx))<=cr+1e-9);ub+=2*(h-r)*cr/h**2
  Fsum=[f+b/h for f,b in zip(Fsum,bx)];bx=shift(bx);bb=shift(bb)
 near('Q fixing true changing-sheet Y',ip(Fsum,Y),p);ck('exact all positive Fejer weights and test projection',p*p<=ip(Fsum,Fsum).real+1e-10 and ip(Fsum,Fsum).real<=ub+1e-10)
for k in ('E is not a map on original real torus since unit periodic lift fails','Delta not invertible mod 41','cannot replace rational graph by integer torus map','division by nonunit predicts false scalar return','throwing away phase gives wrong Choi relation','false uncentered all-clock theorem has actual scalar counterexample','centering additive term not optional','genuine varying phase for adaptive Fejer'):ck('active negative: '+k,A[k]>0)
print(json.dumps({'source':sha,'checks':dict(C),'total':sum(C.values()),'adverse':dict(A),'finite_clocks':sample,'scope':'Algebraic correspondence, rational-center/finite-defect distinctions; true N=41 metaplectic/return Choi matrix checks; scalar and Fejer mathematics. Not proof by finite experiment, no numerical test of infinite Egorov/stationary-phase/mutual-singularity limits.'},sort_keys=True,indent=2))
