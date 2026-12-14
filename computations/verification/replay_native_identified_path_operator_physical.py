"""Finite exact-structure and high-precision fixed physical test; not an asymptotic proof."""
from itertools import product
import mpmath as mp
from replay_native_cyclic_heisenberg_physical import physical, require
mp.mp.dps=125

def kernel(U,p):
    N=U.rows; count=max(p)+1
    a,b=p[0],p[-1]
    require(a!=b,"two ends")
    inside=tuple(i for i in range(count) if i not in (a,b))
    out=mp.zeros(N); rows=U.tolist()
    for x,y in product(range(N),repeat=2):
        terms=[]
        t=[0]*count; t[a]=x; t[b]=y
        for z in product(range(N),repeat=len(inside)):
            for i,v in zip(inside,z): t[i]=v
            terms.append(mp.fprod(rows[t[right]][t[left]] for left,right in zip(p,p[1:])))
        out[y,x]=mp.fsum(terms)
    return out

def main():
    for N in (3,5,7,9,11,15,17):
        U=physical(N)
        inv=pow(8,-1,N)
        S=mp.matrix([[mp.expjpi(mp.mpf(2*(-inv*(3*i*i-2*i*j+3*j*j)%N))/N)/mp.sqrt(N)
                    for j in range(N)] for i in range(N)])
        norms=[]
        shapes=[(0,1,0,1),(0,0,0,1),(0,1,2,1,2),(0,1,0,2,2),(0,1,2,1,0,2)]
        for p in shapes:
            j=len(p)-max(p)-1
            L=kernel(U,p); B=kernel(S,p); Q=L.H*L
            v=mp.eighe(Q,eigvals_only=True)
            x=mp.sqrt(max(v))
            n=x*N**(mp.mpf(j)/2)
            require(n<10, "finite scaled sanity")
            if p==shapes[0]:
                expected=(mp.sqrt(3) if N%3==0 else mp.mpf(1))
                # After exact diagonal chirps, Gram=(1/N^2) indicator of 3(x-x')=0 mod N.
                J=B.H*B
                for a,b in product(range(N),repeat=2):
                    exact=mp.mpf(1)/N**2 if 3*(a-b)%N==0 else 0
                    require(abs(abs(J[a,b])-exact)<mp.mpf('1e-113'),"bare cyclic Fourier Gram")
                require(abs(n-expected)<mp.mpf('1e-74'),"literal crossover check")
                require(mp.norm(L-B)>mp.mpf('1e-86'),"literal matrix differs")
            norms.append(mp.nstr(n,12))
        print(N,' '.join(norms),flush=True)

if __name__=="__main__": main()
