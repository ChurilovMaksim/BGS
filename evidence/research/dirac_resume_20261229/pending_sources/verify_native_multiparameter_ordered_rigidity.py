if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import floor
from random import Random
import json
import mpmath as mp

def periodic_sort(a,k,P):
    n=len(a); a=sorted(a)
    return [a[(j+k)%n]+((j+k)//n)*P for j in range(n)]

def exact():
    P=7; count=0; checklag=0; rng=Random(47119)
    for n in range(1,7):
        for a in combinations_with_replacement(range(P),n):
            prev=None
            for k in range(-n-1,n+2):
                b=periodic_sort(a,k,P); assert b==sorted(b) and b[-1]-b[0]<=P
                assert sorted(x%P for x in b)==list(a) and sum(b)==sum(a)+k*P
                assert prev is None or sum(b)-sum(prev)==P
                prev=b; count+=1
    for _ in range(150):
        n=rng.randrange(2,30); base=sorted(F(rng.randrange(-40,41),3) for _ in range(n));
        # True ordered paths obtained by sorting crossing linear motions. All samples stay in one period.
        t=[F(k,13) for k in range(14)]; v=[F(rng.randrange(-27,28),5) for j in range(n)]
        paths=[sorted(x+s*y for x,y in zip(base,v)) for s in t]; g=F(rng.randrange(-10,11),3)
        ds=[max(abs(y[j]-base[j]-s*g) for s,y in zip(t,paths)) for j in range(n)]
        for h in [-2*n,-1,0,1,n//2,n+1,2*n+3]:
            c=sum(max(abs((y[(j+h)%n]-y[j])-(base[(j+h)%n]-base[j]))for y in paths)**2 for j in range(n)); assert c<=4*sum(x*x for x in ds);checklag+=1
    # Swept-image integration at genuine boundaries, including sweeps longer than the circle.
    swept=0
    for _ in range(360):
        n=rng.randrange(2,29); x=F(rng.randrange(-6*n,6*n),5); lo=F(rng.randrange(-15*n,1),3); hi=F(rng.randrange(0,15*n),3); a=F(-rng.randrange(1,20),4); b=F(rng.randrange(1,20),4)
        mass=sum(max(0,min(F(n),x+hi+j*n-a)-max(F(0),x+lo+j*n-b)) for j in range(-20,21)); assert mass==(b-a)+(hi-lo);swept+=1
    return dict(exact_repeated_cut_and_determinant_cases=count,exact_ordered_gap_inequalities=checklag,exact_swept_origin_identities=swept)

def native(n):
    j=mp.j;p=mp.pi;R=lambda q:(1-mp.cos(14*p*q))*(1+mp.cos(2*p*q));A=mp.matrix(n);M=mp.matrix(n);B=mp.matrix(n);C=mp.matrix(n)
    for x in range(n):
        q=mp.mpf(x)/n
        A[x,x]=mp.cos(14*p*q)+R(q)*(Fmp(1,10)+mp.sin(2*p*q)/100)-Fmp(1,10)
        l=(x+1)%n; a=mp.mpc(-3,-4)/1000*R(q+(1+Fmp(1,n))/2);A[x,l]+=a;A[l,x]+=a.conjugate()
        B[x,x]=mp.cos(2*p*q); C[x,l]+=Fmp(1,2);C[l,x]+=Fmp(1,2)
        for y in range(n):M[x,y]=mp.exp(2*p*j*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n)
    assert mp.norm(A-A.H)<mp.mpf('1e-100') and mp.norm(M.H*M-mp.eye(n))<mp.mpf('1e-100')
    U=mp.expm(j*n*mp.mpf('1e-80')*A)*M
    ratio=mp.norm(U-M)/(n*mp.mpf('1e-80')*mp.norm(A)); assert abs(ratio-1)<mp.mpf('1e-20')
    assert mp.norm(B*C-C*B)>mp.mpf('.1')
    return U,[B,C]

def Fmp(x,y):return mp.mpf(x)/y

def num():
    mp.mp.dps=115; e=mp.mpf('1e-17'); maxerr=mp.mpf(0); maxnaive=mp.mpf(0); count=0
    for n in (3,5,9):
        U,Bs=native(n); s=[Fmp(3,5),Fmp(-4,7)]; H=s[0]*Bs[0]+s[1]*Bs[1]; d,E=mp.eighe(H); W=mp.expm(mp.j*H/n)*U; z,V=mp.eig(W);
        assert min(abs(z[i]-z[k]) for i in range(n) for k in range(i))>mp.mpf('1e-7')
        for B in Bs:
            bh=E.H*B*E
            for i in range(n):
                for j in range(n):
                    h=mp.j*(d[i]-d[j])/n; bh[i,j]*=mp.expm1(h)/h if h else 1
            eff=E*bh*E.H; assert mp.norm(eff-B)<=2*mp.norm(H)*mp.norm(B)/n
            za=mp.eig(mp.expm(mp.j*(H+e*B)/n)*U,left=False,right=False);zb=mp.eig(mp.expm(mp.j*(H-e*B)/n)*U,left=False,right=False)
            for i in range(n):
                a=min(za,key=lambda x:abs(x-z[i]));b=min(zb,key=lambda x:abs(x-z[i]));v=V[:,i];v=v/mp.norm(v); expected=mp.re((v.H*eff*v)[0]);true=n*mp.arg(a/b)/(2*e)
                err=abs(true-expected); maxerr=max(maxerr,err);maxnaive=max(maxnaive,abs(true-mp.re((v.H*B*v)[0])));assert err<mp.mpf('1e-27');count+=1
    assert maxnaive>mp.mpf('1e-5')
    return dict(native_pinned_dimensions=[3,5,9],mpmath_decimal_digits=mp.mp.dps,resolved_native_kick='1e-80 not rounded to zero',native_noncommuting_directional_derivatives=count,max_finite_difference_error=mp.nstr(maxerr,5),reject_unconjugated_generator_max_velocity_error=mp.nstr(maxnaive,6))
if __name__=='__main__':print(json.dumps(dict(**exact(),**num(),scope='finite ordering, path transport, and resolved native derivative controls only; no numerical test of any asymptotic spectral law'),indent=2,sort_keys=True))
