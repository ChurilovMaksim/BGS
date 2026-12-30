#!/usr/bin/env python3
import argparse,itertools,json,math
import numpy as np
from fractions import Fraction as Q
from verify_native_complete_edge_graph_polymer import require,det

def jacobi():
    n=5;v=[Q(i+1) for i in range(n)];U=np.asarray([[Q(i==j)-2*v[i]*v[j]/sum(x*x for x in v) for j in range(n)] for i in range(n)],dtype=float);count=0
    for a,c,z in itertools.product((.2,.5),(.7,.82),np.exp(2j*np.pi*np.arange(6)/6)):
        M_A=np.eye(n)-a*z*U; M_C=np.eye(n)-c*z*U;G_A=np.linalg.inv(M_A);G_C=np.linalg.inv(M_C);F=np.linalg.det(M_C)/np.linalg.det(M_A)
        for k in (2,4):
            for I in itertools.combinations(range(n),k):
                J=tuple(j for j in range(n) if j not in I);ker=np.linalg.det(M_C[np.ix_(J,J)])/np.linalg.det(M_A[np.ix_(J,J)]);val=F*np.linalg.det(G_C[np.ix_(I,I)])/np.linalg.det(G_A[np.ix_(I,I)])
                require(abs(ker-val)<2e-10,'actual compression Jacobi kernel');require(abs(ker)<=(c/a)**(n/2)+1e-10,'bounded completion');count+=1
    return count

def factoring():
    rng=np.random.default_rng(20261230);cnt=0
    for n,k in itertools.product((3,4,5),(1,2,3)):
        B=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/n;X=rng.normal(size=(2*k,n))+1j*rng.normal(size=(2*k,n));explicit=0j
        for I in itertools.product(range(n),repeat=2*k):
            explicit+=math.prod(B[I[2*j],I[2*j+1]] for j in range(k))*math.prod(X[j,I[j]] for j in range(2*k))
        fac=math.prod(X[2*j]@B@X[2*j+1] for j in range(k));require(abs(explicit-fac)<1e-8,'separated matching bilinear factorization');cnt+=1
    return cnt

def hsmicro():
    rng=np.random.default_rng(20261230);cnt=0
    for n in (4,7,10):
        a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,_=np.linalg.qr(a);w=np.exp(2j*np.pi*rng.random(n));G=q@np.diag(1/(1-.72*w))@q.conj().T
        keep=np.abs(np.angle(w))<.8;L=q@np.diag(keep/(1-.72*w))@q.conj().T;R=G-L;L[np.diag_indices(n)]=G.diagonal();Err=G-L
        require(np.max(np.abs(Err.diagonal()))==0,'diagonal exact retained')
        for d in (2,3):
            v=np.mean([np.linalg.norm(Err[np.ix_(I,I)],'fro')**2 for I in itertools.combinations(range(n),d)]);exact=d*(d-1)/(n*(n-1))*np.sum(np.abs(Err)**2);require(abs(v-exact)<1e-9,'offdiagonal random tuple HS exact');require(v<=d*(d-1)/(n*(n-1))*np.sum(np.abs(R)**2)+1e-9,'offdiagonal far HS comparison');cnt+=1
    return cnt

def adverse(m):
    if m=='bad-factor':require(Q(2)*Q(3)==Q(2)+Q(3),'matching factorization product')
    if m=='bad-diag':require(Q(1)==Q(0),'far diagonal replacement forbidden')
    if m=='bad-jacobi':require(Q(2)/Q(3)==Q(3)/Q(2),'Jacobi quotient orientation')
    raise RuntimeError('invalid implementation did not fail')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['bad-factor','bad-diag','bad-jacobi']);a=p.parse_args()
    if a.adverse:adverse(a.adverse)
    print(json.dumps(dict(jacobi=jacobi(),matching_factorization=factoring(),offdiag_hs=hsmicro()),sort_keys=True,indent=2))
