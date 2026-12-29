if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,random
import numpy as np

def ps2(x):return x*(x+1)*(2*x+1)//6
def ps1(x):return x*(x+1)//2
def linear2(qQ,a,b,l,h):
    if l>h:return F(0)
    return F((h-l+1)*a*a+2*a*b*(ps1(h)-ps1(l-1))+b*b*(ps2(h)-ps2(l-1)),qQ*qQ)
def tent_sum(x): # exact sum_j w(j/x) for positive rational x
    x=F(x);a,b=x.numerator,x.denominator
    lo=-(-(5*a)//(4*b));mid=3*a//(2*b);hi=7*a//(4*b)
    return linear2(a,-20*a,16*b,lo,mid)+linear2(a,28*a,-16*b,mid+1,hi)
def w(m,N):return max(0,4-16*abs(F(m,N)-F(3,2)))**2
def horder(n):
    u,v=1,0
    for j in range(1,2*n+2):
        u,v=(3*u+4*v)%n,(2*u+3*v)%n
        if (u,v)==(1,0):return j
    assert False
def bare_direct(n):
    s=[(a,b)for a in range(n)for b in range(n)];v=list(s);t=F(0);ct=0
    for m in range(1,7*n//4+1):
        v=[((3*a+4*b)%n,(2*a+3*b)%n)for a,b in v]
        if 4*m>=5*n:
            fx=sum(z==y for z,y in zip(s,v));t+=w(m,n)*fx/n**2;ct+=1
    return t,ct
def tower(p,n):
    n0=p**n;d=tent_sum(n0)
    for a in range(1,n+1):d+=(p**(2*a)-p**(2*a-2))*tent_sum(F(n0,horder(p**a)))
    return d/n0**2
def interpolation():
    def solve(A,y):
        a=[list(r)+[s]for r,s in zip(A,y)]
        for j in range(4):
            k=next(k for k in range(j,4)if a[k][j]);a[j],a[k]=a[k],a[j];r=a[j][j];a[j]=[z/r for z in a[j]]
            for k in range(4):
                if k!=j:
                    r=a[k][j];a[k]=[u-r*v for u,v in zip(a[k],a[j])]
        return [r[-1] for r in a]
    powers=(1,0,-1,-2);basis=lambda k:[F(41**(k+1))**e for e in powers]
    cf=solve([basis(k)for k in range(4)],[tent_sum(F(41**(k+1),5))for k in range(4)])
    for k in range(30):assert sum(x*y for x,y in zip(cf,basis(k)))==tent_sum(F(41**(k+1),5))
    # Since 41^k == 1 mod 20 all three integer endpoints in tent_sum are affine
    # in 41^k, and its quadratic progression formula is identically this Laurent polynomial.
    assert 41%20==1
    v=(1-F(1,41**2))*sum(c*F(41)**e/(1-F(41)**(e-2))for c,e in zip(cf,powers))
    assert v==F(157511996,7245215)
    return [str(v),list(map(str,cf))]
def intervals():
    rng=random.Random(834816);ct=0;worst=0;charge=0
    for p,r0,f,n in ((3,2,2,6),(5,3,2,5),(41,5,8,2),(41,5,8,3),(7,3,2,4)):
        h=r0*p**(n-1);vals=np.array([f*sum(j%p**a==0 for a in range(n))+(j==0)for j in range(h)],dtype=np.int64)
        for t in range(400):
            j=rng.randrange(h);l=rng.randrange(1,min(300,h)+1);v=vals[(j+np.arange(l))%h];sm=int(v.sum()); bound=f*p/(p-1)*l+max(v)+1;assert sm<=bound+1e-8;worst=max(worst,sm/bound);ct+=1
        # Independently inspect every arrived-bin bucket in many mixed-length moves.
        src=np.repeat(np.arange(h),vals);rr=np.random.default_rng(rng.randrange(2**32))
        for t in range(10):
            off=rr.choice([0,2,3,9,-2,-5,21,-24],size=len(src));off[rr.random(len(src))>.2]=0
            if t%2==0:
                jj=rng.randrange(h);mask=(src-jj)%h<min(60,h//3);off[mask]=jj-src[mask]
            dst=(src+off)%h;ds=np.minimum((dst-src)%h,(src-dst)%h);mask=ds>1
            q=np.bincount(dst[mask],minlength=h);d=np.bincount(dst[mask],weights=ds[mask],minlength=h)
            for j in np.nonzero(q>=32)[0]:
                bj=int(q[j]);R=bj//(16*f);ii=(j+np.arange(-R,R+1))%h
                assert (bj*bj<=64*f*d[j]+1e-9)or(int(vals[ii].max())>=bj/4);charge+=1
    return ct,worst,charge
def fejer():
    rng=np.random.default_rng(4137);ct=0;err=0
    for n in (3,5,7,11,17,31):
        g=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(g)[0];t=rng.uniform(-.5,.5,n);s=np.arange(n)/n
        A=(U*np.exp(2j*np.pi*t))@U.conj().T;M=np.diag(np.exp(2j*np.pi*s));d=np.abs((t[:,None]-s+.5)%1-.5);weights=abs(U.T)**2/n
        dp={}
        for j in range(1,n+1):
            v=np.linalg.norm(np.linalg.matrix_power(A,j)-np.linalg.matrix_power(M,j),'fro')**2/n
            direct=np.sum(weights*4*np.sin(np.pi*j*d)**2);assert abs(v-direct)<6e-14;err=max(err,abs(v-direct));dp[j]=v;ct+=1
        for J in range(2,n+1,2):
            mix=sum((J-j)*dp[j]for j in range(1,J))/J**2
            assert np.sum(weights*np.minimum(1,J*d)**2)<=4*mix/3+1e-13;ct+=1
    return ct,err
def one_label():
    ans=[]
    for n in (1,2,3,4):
        N=41**n;h=5*41**(n-1);m=np.arange((5*N+3)//4,7*N//4+1);w0=(4-16*abs(m/N-1.5))**2; traces=np.ones(len(m))
        for j in range(n):
            t=h//41**j;traces+=8*t*(m%t==0)
        sig=1-np.exp(2j*np.pi*m/h);dv=np.sum(w0*(2*traces*sig.real+abs(sig)**2))/N**2
        f0=np.sum(w0*sig.real)/N;remainder=N*dv-2*(8*n+1)*f0
        assert dv>0 and abs(remainder)<80 and f0>1.8
        ans.append({'n':n,'N_deltaV_over_n':N*dv/n,'kernel_edge':f0,'off_peak_bounded_remainder':remainder})
    return ans
def main():
    cc=0; dims=[]
    for p,n in ((3,1),(3,2),(3,3),(3,4),(5,1),(5,2),(7,1),(7,2),(11,1),(13,1),(17,1),(19,1),(23,1),(41,1)):
        z,c=bare_direct(p**n);assert z==tower(p,n);dims.append(p**n);cc+=c
    ref,cf=interpolation();ct,ratio,ch=intervals();fc,er=fejer()
    return dict(authority='Finite arithmetic and perturbation controls; the shrinking-coupling bound is analytic, not a limit for fixed tau.',native_odd_prime_power_grid_fixed_label_checks=cc,complete_bare_dimensions=dims,exact_41_limit=ref,forty_one_laurent_coefficients=cf,exact_arithmetic_consecutive_interval_checks=ct,maximum_interval_density_ratio=ratio,crowded_destination_charge_checks=ch,quantum_overlap_and_positive_fejer_checks=fc,largest_overlap_numeric_error=er,actual_bare_one_label_diagnostic=one_label())
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
