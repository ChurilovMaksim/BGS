"""Independent finite geometric/word challenges to the physical entropy horizon."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import cmath
import itertools
import json
import math
import random
import numpy as np


def run():
    rng=random.Random(631231)
    deck=blocks=tilts=words=seams=annih=0
    worst=0.
    def S(q,p):return -(3*q*q-2*q*p+3*p*p)/8
    for N in (5,9,17,41,83):
        for b in (-2,-1,0,1,2):
            for d in (-2,-1,0,1,2):
                a,c=3*b-4*d,-2*b+3*d
                X,Y=F(13,17),F(-11,19)
                base=c*X-d*Y+F(c*a-d*b,2)
                assert S(X+a,Y+b)-S(X,Y)==base
                for l,k in ((-N//2, N//2),(N+1,-2*N),(-3,4),(0,0),(1,0)):
                    def osc(x,y):return S(x+F(l,N),y)+F(k,N)*(x+F(l,2*N))
                    assert N*(osc(X+a,Y+b)-osc(X,Y)-base)==c*l+k*a
                    deck+=1
    # General noncommuting finite POVM exact score characteristic. No reliance
    # on the author's replay or on any torus numerical diagonalizer.
    for dim in (3,5):
        phase=np.exp(2j*np.pi*np.arange(dim)**2/(dim+.125))
        U=np.exp(2j*np.pi*np.arange(dim)[:,None]*np.arange(dim)[None,:]/dim)/math.sqrt(dim)
        U=U@np.diag(phase)
        eye=np.eye(dim,dtype=complex)
        D0=np.diag(np.linspace(.07,.38,dim))
        D1=U@np.diag(np.linspace(.12,.32,dim))@U.conj().T
        Ds=[D0,D1,eye-D0-D1]
        assert all(np.linalg.eigvalsh(D).min()>.05 for D in Ds)
        assert np.linalg.norm(D0@D1-D1@D0)>.001
        score=[-.7,.4,1.3]
        for L in range(1,6):
            states=[]
            for sig in itertools.product(range(3),repeat=L):
                M=eye.copy()
                for ind in sig:M=Ds[ind]@U@M
                states.append((sum(score[i] for i in sig)/L,M))
                words+=1
            for t in (0.,.61,2.4,-5.7):
                G=sum(np.exp(1j*t*c/L)*D for c,D in zip(score,Ds))
                Wsum=sum(np.exp(1j*t*x)*M for x,M in states)
                err=float(np.linalg.norm(Wsum-np.linalg.matrix_power(G@U,L),ord=2))
                assert err<1e-12 and np.linalg.norm(G,ord=2)<=1+1e-14
                worst=max(worst,err);blocks+=1
            # Actual each-date classical weights (deliberately different).
            for _ in range(6):
                ps=[]
                for l in range(L):
                    temp=[.1+rng.random() for j in range(3)]
                    ps.append([x/sum(temp) for x in temp])
                u=.15;eps=.25
                raw=sum(math.prod(ps[l][a] for l,a in enumerate(sig)) for sig in itertools.product(range(3),repeat=L)
                         if abs(sum(score[a] for a in sig)/L-u)<=eps)
                upper=math.exp((u+eps)*L/2)*math.prod(sum(p*math.exp(-c/2) for p,c in zip(pj,score)) for pj in ps)
                assert raw<=upper+3e-14;tilts+=1
    # At zero-order the driven minus undriven finite periodic state has the
    # same integer end deck; check seam placement before/after last pulse.
    LL=np.array([[3.,-4.],[-2.,3.]])
    for m in range(1,13):
        mat=np.zeros((2*m,2*m))
        for j in range(m):
            mat[2*j:2*j+2,2*j:2*j+2]-=LL
            l=(j+1)%m
            mat[2*j:2*j+2,2*l:2*l+2]+=np.eye(2)
        for _ in range(12):
            rhs=np.zeros((m,2))
            for j in rng.sample(range(m),min(m,3)):
                rhs[j]=[rng.randint(-20,20)/41,rng.randint(-20,20)/41]
            w=np.linalg.solve(mat,rhs.ravel()).reshape(m,2)
            assert all(np.linalg.norm(w[(j+1)%m]-LL@w[j]-rhs[j])<2e-14 for j in range(m))
            assert np.linalg.norm(np.linalg.solve(mat,(-rhs).ravel())+w.ravel())<2e-14
            seams+=1
    # Mixed graph product cancels for nonconstant itinerary. End frames differ,
    # so replacing all rank-one projectors by one fixed projector is invalid.
    for L in range(1,9):
        for sig in itertools.product((0,1),repeat=L):
            d=[.2+.67*((j+sig[j])%4)/3 for j in range(L)]
            gam=[.998+.001*((j+sig[j])%3) for j in range(L)]
            bases=[]
            for j in range(L):
                t=.43*j+.18*sig[j]
                bases.append(np.array([[math.cos(t),-math.sin(t)],[math.sin(t),math.cos(t)]]))
            M=np.eye(2)
            for j in range(L):
                B=bases[(j+1)%L]@np.diag([gam[j],.13])@bases[j].T
                M=d[j]*B@M
            assert abs(np.trace(M)-math.prod(d)*(math.prod(gam)+.13**L))<2e-14
            annih+=1
    return dict(exact_ordinary_deck_pulse_controls=deck,quantum_words=words,
                noncommuting_characteristic_blocks=blocks,rooted_score_tilts=tilts,
                sparse_cyclic_driven_inversions=seams,relative_graph_products=annih,
                max_quantum_block_error=worst)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
