"""Finite exact-sector and ordinary center-relative countermodel guards."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
import json
import numpy as np
rng=np.random.default_rng(625);C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def unit(n):return np.linalg.qr(cg(n,n))[0]
def op(x):return np.linalg.norm(x,2)
def sw(d):
    S=np.zeros((d*d,d*d))
    for i,j in product(range(d),repeat=2):S[j*d+i,i*d+j]=1
    return S
for a,b in ((2,3),(3,3),(3,5),(4,5)):
    N=a*b;n=N*N;Fa=np.kron(sw(a),np.eye(b*b));Fb=np.kron(np.eye(a*a),sw(b));I=np.eye(n);F0=Fa@Fb
    P=[((I+u*Fa)@(I+v*Fb))/4 for u,v in product((1,-1),repeat=2)]
    dims=[a*(a+u)*b*(b+v)//4 for u,v in product((1,-1),repeat=2)];dmin=min(dims)
    ck(sum(dims)==n and op(sum(P)-I)<1e-13,'four_inequivalent_sector_dimensions')
    for i,j in product(range(4),repeat=2):
        ck(abs(np.trace(P[i])-dims[i])<1e-13 and op(P[i]@P[j]-(P[i] if i==j else 0))<1e-13,'exact_sector_orthogonal_projectors')
    # All actual factored unitary tensor squares leave the four sectors and
    # extra partial swaps invariant, for independently differing factors.
    for _ in range(3):
        A=unit(a);B=unit(b);T=np.kron(np.kron(A,A),np.kron(B,B))
        ck(op(T@Fa@T.conj().T-Fa)<2e-13 and op(T@Fb@T.conj().T-Fb)<2e-13,'actual_factored_unitary_partial_swap_invariants')
    vv=np.stack([I.ravel(),F0.ravel()],axis=1);proj=vv@np.linalg.lstsq(vv,Fa.ravel(),rcond=None)[0];res=(Fa.ravel()-proj).reshape(n,n)
    ck(np.linalg.norm(res)>1 and abs(np.vdot(I,res))+abs(np.vdot(F0,res))<1e-10,'partial_swap_outside_two_global_pairings')
    for r in (1,2,min(6,dmin),dmin):
        X=np.linalg.qr(cg(n,r))[0];Y=np.linalg.qr(cg(n,r))[0];p=X@X.conj().T;q=Y@Y.conj().T
        pval=[np.trace(px@p).real for px in P];qval=[np.trace(px@q).real for px in P];over=sum(x*y/d for x,y,d in zip(pval,qval,dims))
        ck(over<=r*r/dmin+3e-13,'all_rank_projection_overlap_formula')
    # Every physical arbitrary contraction C, not just trace I, fourth
    # moment governed by exact scalar-block Schur sum.
    A=cg(N,N);A/=op(A);X=np.kron(A,A).reshape(a,b,a,b,a,b,a,b).transpose(0,2,1,3,4,6,5,7).reshape(n,n)
    q=sum(np.linalg.norm(p@X@p)**2/d for p,d in zip(P,dims));ck(q<=4+1e-12,'uniform_all_contractions_fourth_scalar_bound')
    ck(abs(sum(np.vdot(p/np.sqrt(d),p/np.sqrt(d)).real for p,d in zip(P,dims))-4)<1e-12,'exact_balanced_frame_potential_four')
for N in (3,5,7,9):
    n=N*N;x=np.arange(N);half=pow(2,-1,N)
    C0=np.zeros((n,n))
    for i,j in product(range(N),repeat=2):C0[((i+j)*half%N)*N+(j-i)%N,i*N+j]=1
    fam=[]
    for a,b in product(range(N),repeat=2):
        W=np.zeros((N,N),complex);W[x,(x+b)%N]=np.exp(2j*np.pi*a*(x+b/2)/N)
        T=C0@np.kron(W,W)@C0.T
        V=np.zeros((N,N),complex);V[x,(x+b)%N]=np.exp(2j*np.pi*2*a*(x+b/2)/N)
        ck(op(T-np.kron(V,np.eye(N)))<2e-12,'finite_actual_doubled_center_relative_Weyl')
        fam.append(T)
    phase=np.exp(1j*rng.uniform(-np.pi,np.pi,len(fam)));mean=sum(p*U for p,U in zip(phase,fam))/len(fam)
    ck(op(mean)<=1/np.sqrt(N)+2e-13,'all_phase_test_single_Weyl_HS_norm_tariff')
    Y=cg(n,n);avg=sum(T@Y@T.conj().T for T in fam)/len(fam)
    red=np.einsum('acad->cd',Y.reshape(N,N,N,N));exact=np.kron(np.eye(N)/N,red)
    ck(op(avg-exact)<3e-12,'complete_true_finite_relative_conditional_expectation')
    P=np.zeros((N,N));P[1,1]=1;H=np.kron(np.eye(N),P)
    ck(op(sum(T@H@T.conj().T for T in fam)/len(fam)-H)<1e-12,'ordinary_relative_invariant_exact')
for n in (1,2,5,17,50):
    a=b=41**n;N=a*b;D=a*(a-1)*b*(b-1)//4
    ck(F(1,16)<=F(D,N*N)<F(1,4),'literal_even_exponent_tower_full_rank_sector')
    ck(F(N*N,D)<5,'explicit_macro_rank_limit_while_extra_invariant_survives')
print(json.dumps({'scope':'Exact nongeneric high-rank countermodels; not the literal native map','checks':C},sort_keys=True,indent=2))
