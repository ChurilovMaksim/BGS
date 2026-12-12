"""Moving stable-cap finite guards; not a numerical proof of the physical asymptotic."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import floor, ceil, pi, tau, sin, cos, sqrt, fsum
from cmath import exp


# Coordinates scaled so kappa*d=2*pi. The normalized test density
# f(s,w)=1+p*s*w+q*s^2*w^2 has both axes equal to 1.
def geom(b,t,p,q):
    return p*(b+t/2),q*(b*b+b*t+t*t/3)
def f(s,w,p,q):
    return 1+p*s*w+q*s*s*w*w
def phase(b,t,w,p,q,M):            # z/(2*pi)
    a,c=geom(b,t,p,q)
    return M*t*(w+a*w*w/2+c*w**3/3)
def walls(b,t,p,q,M):
    l,r=sorted(phase(b,t,w,p,q,M) for w in (-1,1))
    return l,l+floor(r-l),r,l+ceil(r-l)
def ledger(l,r):                    # exact exponential endpoint difference
    d={}
    for x,s in ((l,1),(r,-1)):
        d[x%1]=d.get(x%1,0)+s
    return {k:v for k,v in d.items() if v}

def main():
    checks=seams=jumps=changed=0
    for M in (1,2,3,7,13,65):
        for sign in (-1,1):
            for i in range(13):
                t=sign*Q(12+i,12)
                for j in (0,12,17,24):
                    b=sign*Q(j,12)
                    for p,q in ((Q(0),Q(0)),(Q(1,37),Q(1,113)),(-Q(1,47),-Q(1,127))):
                        l,k,r,c=walls(b,t,p,q,M)
                        assert l<=k<=r<=c and r-k<1 and c-r<1
                        assert ledger(l,r)==ledger(k,r)
                        assert not ledger(l,k) and not ledger(l,c)
                        assert ledger(r,c)=={x:-v for x,v in ledger(l,r).items()}
                        seams+=int(k==r)
                        a,v=geom(b,t,p,q)
                        assert r-l==2*M*abs(t)*(1+v/3)
                        for w in (-Q(1),-Q(2,7),Q(3,5),Q(1)):
                            left=f(b,w,p,q); right=f(b+t,w,p,q)
                            mid=f(b+t/2,w,p,q)
                            av=1+a*w+v*w*w
                            assert av==(left+4*mid+right)/6
                            assert Q(1,2)<min(left,right,av) and max(left,right,av)<2
                            # pi-normalized phase Jacobian and squared geometric factor.
                            assert phase(b,t,w,p,q,M)==M*(
                                t*w+p*((b+t)**2-b*b)*w*w/4+q*((b+t)**3-b**3)*w**3/9)
                            assert right**2*(left/right)/av**2==left*right/av**2
                            checks+=1
                        # A moving anchor shifts both endpoints. A floor seam
                        # can insert one complete additional turn, not an arbitrary fragment.
                        if b:
                            b1=b+sign*Q(1,M)
                            r0=walls(b1,t,p,q,M)
                            assert abs((k-l)-(r0[1]-r0[0]))<=1
                            jumps+=int((k-l)!=(r0[1]-r0[0]))
                            changed+=int(r0!= (l,k,r,c))
    assert jumps>0 and seams>0 and changed>0
    print("exact_density_actions",checks,"exact_packings",checks//4,
          "exact_seams",seams,"moving_walls",changed,"crossed_floors",jumps)

    # Build a numerical Gauss-Legendre rule using the standard Legendre recurrence.
    def gl(n):
        def val(x):
            a,b=1.,x
            for k in range(2,n+1):
                a,b=b,((2*k-1)*x*b-(k-1)*a)/k
            return b,n*(a-x*b)/(1.-x*x)
        rule=[]
        for j in range(1,n+1):
            x=cos(pi*(j-.25)/(n+.5))
            for _ in range(10):
                y,dy=val(x); x-=y/dy
            y,dy=val(x)
            rule.append((x,2/((1-x*x)*dy*dy)))
        return rule
    rule=gl(22)
    def integral(g,l,r,n):
        h=(r-l)/n
        return sum((h/2)*wt*g(l+h*(j+(1+x)/2)) for j in range(n) for x,wt in rule)
    def inverse(b,t,p,q,M,z):
        a,c=geom(b,t,p,q)
        w=z/(M*t)
        for _ in range(10):
            w-=(w+a*w*w/2+c*w**3/3-z/(M*t))/(1+a*w+c*w*w)
        assert abs(phase(b,t,w,p,q,M)-z)<3e-13
        return w
    def model_check(b,t,p,q,M):
        l,k,r,c=walls(b,t,p,q,M)
        a,u=geom(b,t,p,q)
        def weight(w):
            return sqrt(f(b,w,p,q)*f(b+t,w,p,q))
        def vz(z):
            w=inverse(b,t,p,q,M,z)
            return tau*exp(-1j*tau*z)*weight(w)/(1+a*w+u*w*w)
        def vertical(w):
            return tau*M*abs(t)*exp(-1j*tau*phase(b,t,w,p,q,M))*weight(w)
        def zint(l,r):
            return integral(vz,l,r,max(1,ceil(r-l)))
        def wint(l,r):
            w0,w1=sorted(inverse(b,t,p,q,M,z) for z in (l,r))
            return integral(vertical,w0,w1,max(1,ceil(2*(r-l))))
        out=[]
        for lower,upper in ((l,r),(l,k),(k,r),(l,c),(r,c)):
            zz,ww=zint(lower,upper),wint(lower,upper)
            assert abs(zz-ww)<3e-11
            out.append(zz)
        cap,packed,rem,complete,added=out
        assert abs(cap-packed-rem)<3e-11 and abs(complete-cap-added)<3e-11
        return out
    numeric=0
    for M in (1,2,4,8):
        for sign in (-1,1):
            for b,t in ((0.,1.24),(1.24,1.66),(1.97,1.04)):
                out=model_check(sign*b,sign*t,1/37,1/113,M)
                numeric+=len(out)
    print("numerical_vertical_jacobians",numeric)
    # The unobstructed bare carrier: 2H_M^2 and its large-M normalization.
    # Absolute IBP error <= 3/(2*(2*pi*M)^2).
    for M in (1,2,4,8,16,32,64,128):
        a=tau*M
        val=integral(lambda x:2*sin(a*x)/x,1.,2.,M)
        folded=integral(lambda x:2*sin(a*x)*(1/x-1/(x+1/(2*M))),1.,1.+1/(2*M),1)
        # Pair all positive half-waves with the negative ones.
        paired=fsum(integral(lambda x:2*sin(a*x)*(1/x-1/(x+1/(2*M))),
                             1.+k/M,1.+(k+.5)/M,1) for k in range(M))
        assert abs(val-paired)<1e-12 and val>0 and folded>0
        assert abs(val-1/a)<=1.5/a**2
        print("M",M,"H",f"{val:.12g}","2H^2",f"{2*val*val:.12g}",
              "scaled",f"{2*M*M*val*val:.12g}")


if __name__ == '__main__':
    main()
