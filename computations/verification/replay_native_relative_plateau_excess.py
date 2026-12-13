"""Finite exact arithmetic for opposite signs and relative band obstruction."""
from fractions import Fraction as Q
def req(b):
    if not b:
        raise ArithmeticError
def w(t):
    return max(Q(0),1-4*abs(t))
h=sum(w(Q(3*k,49)-Q(3,2)) for k in range(1,49) if k%7)/49
l=2*sum(w(Q(3*k,49)) for k in range(1,49) if k%7)/49
req(h==Q(186,2401) and l==Q(152,2401))
req(Q(2,7)+h-l-Q(1,36)-Q(1,686)==Q(23393,86436))
req(Q(49,18)+Q(49,48)+Q(1,343)+Q(2,343**2)<4)
req(Q(7**90,10**80)<Q(1,8000))
epsilon=24*Q(1,8000)+47*Q(1,8000)**2
req(Q(23393,86436)-epsilon*(4+epsilon)>Q(129,500)>Q(1,4)+Q(2,343))
req(Q(1,4)-Q(1,48)==Q(11,48))
checks=0
for N in range(343,514,2):
    H=sum(w(Q(m,N)-Q(3,2)) for m in range(N,2*N))/N
    L=sum(2*Q(m,N)*w(Q(m,N)) for m in range(1,N))/N
    req(H<=Q(1,4)+Q(2,N))
    req(H>=Q(1,4)-Q(2,N) and abs(L-Q(1,48))<Q(2,N))
    checks+=3
print("exact j=0/1 and chronological controls; finite comparator checks",checks)
for N in range(343,514,2):
    H=sum(w(Q(m,N)-Q(3,2)) for m in range(N,2*N))/N
    L=sum(2*Q(m,N)*w(Q(m,N)) for m in range(1,N))/N
    r=1 if N%4==3 else -1
    req(H==Q(1,4)-Q(1,4*N*N))
    req(L==Q(1,48)-Q(7,48*N*N)-Q(r,8*N**3))
    req(H-L<Q(11,48))
req(Q(129,500)-Q(1,4)+Q(1,6)-Q(2,3*343**2)-Q(1,2*343**3)-Q(9,64)>Q(1,30))
req(804<=3*343 and Q(16,9*400)+Q(32,9*343**2)<Q(1,192))
print('exact finite CUE spectral formulas and clipping controls passed')
# Exact Poisson identity on fourth-root spectra, with arbitrary multiplicity.
# i^u has integer real/imaginary parts and the symmetric harmonic sum is real.
re=(1,0,-1,0)
im=(0,1,0,-1)
identities=0
for N in range(3,62,2):
    weights={m:w(Q(m,N))-(w(Q(m,N)-Q(3,2))+w(Q(m,N)+Q(3,2)))/2
             for m in range(-2*N,2*N+1)}
    spatial=[sum(c*re[m*j%4] for m,c in weights.items())/N for j in range(4)]
    req(all(v>=0 for v in spatial))
    for k in range(min(N,6)+1):
        for l in range(min(N-k,5)+1):
            occ=(k,l,(N-k-l)//2,(N-k-l+1)//2)
            space=sum(occ[j]*occ[i]*spatial[(j-i)%4]
                      for i in range(4) for j in range(4))/N
            spec=sum(c*Q(sum(occ[j]*re[m*j%4] for j in range(4))**2+
                         sum(occ[j]*im[m*j%4] for j in range(4))**2,N*N)
                     for m,c in weights.items())
            req(space==spec)
            identities+=1
print('exact positive Poisson identities',identities)

# Disjoint center and side windows: exact rational controls.
def center(x):
    return max(Q(0),1-8*abs(x-Q(3,2)))
s=sum(center(Q(3*k,49)) for k in range(1,49) if k%7)/49
r=Q(57,10000)
req(s==Q(100,2401) and Q(1,72)+Q(1,2352)==Q(101,7056))
req(s+Q(101,7056)+Q(1,4*343)+Q(1,343**2)<Q(6,25)**2)
req(12*r+Q(70,3)*r*r<Q(7,100) and (Q(6,25)+Q(7,100))**2<Q(1,10))
req(343>7**2 and Q(99,100)**2>Q(49,50))
lo, hi=Q(9,7),Q(12,7)
req(Q(5,4)<lo-Q(1,35)<lo+Q(1,35)<Q(11,8))
req(Q(13,8)<hi-Q(1,35)<hi+Q(1,35)<Q(7,4))
req(Q(2,35)+Q(1,343)<Q(1,10)<Q(1,8)-Q(2,343**2))
for n in range(3,47):
    N=7**n
    req((N*lo).denominator==(N*hi).denominator==1)
    req(Q(N*N,10**80)<r)
    L=(N+4)//8
    req(abs(Q(L)-Q(N,8))<=Q(1,2))
    if n<=5:
        B=sum(center(Q(m,N)) for m in range(11*N//8,13*N//8+2))/N
        req(B==Q(2*L,N)-Q(8*L**2,N*N))
print('exact disjoint frequency, resonant, and finite comparator controls passed')
