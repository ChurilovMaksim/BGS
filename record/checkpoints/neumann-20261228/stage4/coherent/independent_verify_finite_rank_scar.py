#!/usr/bin/env python3
"""Independent rank surgery and common phase audit; finite matrix checks, not a limit proof."""
if not __debug__:raise RuntimeError('Refusing optimized verification')
import numpy as np,itertools,math,json
def ch(b,s):
    if not b:raise ValueError(s)
def half(A,p):
    d,M=np.linalg.eigh(A);return (M*d**p)@M.conj().T
def run():
    rng=np.random.default_rng(411)
    matrices=entries=traces=less=0
    for N in [7,11,17,29]:
        x=np.arange(N);Fourier=np.exp(2j*np.pi*x[:,None]*x/N)/np.sqrt(N)
        for t in range(3):
            U=Fourier*rng.uniform(.8,1.3,size=N) if t==2 else (np.exp(1j*rng.normal(size=N))[:,None]*Fourier*np.exp(1j*rng.normal(size=N))[None,:])
            if t==2:U=np.linalg.qr(U)[0]
            for s in [1,2,3]:
                D,C,B,A=U[:s,:s],U[:s,s:],U[s:,:s],U[s:,s:]
                F=B@half(np.eye(s)-D.conj().T@D,-.5);J=C.conj().T@half(np.eye(s)-D@D.conj().T,-.5)
                W=A+F@(np.eye(s)+D.conj().T)@J.conj().T
                V=np.eye(N,dtype=complex);V[s:,s:]=W
                E=U-V;rank=np.linalg.matrix_rank(E,tol=1e-10)
                ch(rank<=2*s and abs(np.sum(abs(E)**2)-4*s)<2e-11,'correct rank/norm');ch(np.linalg.norm(V.conj().T@V-np.eye(N))<2e-12,'unitarity')
                ch(np.linalg.norm(A@J+F@D.conj().T)<1e-12 and np.linalg.norm(W@J-F)<1e-12,'polar frames')
                for Z,L,tail,change in [(A@W.conj().T,F,D.conj().T,C@W.conj().T),(A.conj().T@W,J,D,B.conj().T@W)]:
                    ch(np.linalg.norm(Z-np.eye(N-s)+L@(np.eye(s)+tail)@L.conj().T)<4e-12,'two mixed shores')
                    ch(abs(np.trace(Z)-(N-s-s-np.trace(tail)))<2e-12,'trace')
                    ch(abs(np.diag(np.eye(N-s)-Z)).max()<=(1+np.linalg.norm(tail,2))*np.max(np.sum(abs(L)**2,axis=1))+1e-12,'diagonal leakage');entries+=2*(N-s)
                for m in [2,3,7]:
                    marks=rng.integers(0,N,size=m);Y=np.eye(N,dtype=complex);T=np.eye(N-s,dtype=complex)
                    for a in marks:
                        d=np.exp(2j*np.pi*x*a/N);Y=(d[:,None]*V)@Y;T=(d[s:,None]*W)@T
                    # Here scar coordinates are 0,...,s-1, so use those coordinates
                    # for this standalone identity; the paper uses 1,...,s.
                    ideal=np.sum(np.exp(2j*np.pi*x[:s]*sum(marks)/N));ch(abs(np.trace(Y)-np.trace(T)-ideal)<1e-11,'shared phase not independent phases');traces+=1
                matrices+=1
    # E|H+e^{iTh}|^4 counted by independent proper H and uniform circle.
    # Gaussian k,k has expectation k!, circle k,k has expectation one.
    def moment(p,q):
        return sum(math.comb(p,a)*math.comb(q,b)*math.factorial(a) for a in range(p+1) for b in range(q+1) if a==b and p-a==q-b)
    ch(moment(2,2)==7 and moment(1,1)==2 and moment(2,0)==0 and 2*2**2!=7,'nonGaussian contrast')
    print(json.dumps(dict(status='PASS',unitary_cut_and_repair_cases=matrices,exact_block_trace_and_diagonal_entries=entries,cyclic_common_angle_identities=traces,unit_scar_variance=2,unit_scar_fourth=7,same_variance_complex_gaussian_fourth=8),sort_keys=True,indent=2))
if __name__=='__main__':run()
