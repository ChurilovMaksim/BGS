"""Exact costs for contiguous signed-block partitions at 8u_r."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import argparse
import runpy
from return_void_rounding_replay import check as require, pi_bracket, rearrangement_lo, restricted


def pell(r):
    n,v=1,0
    for _ in range(r): n,v=n+2*v,n+v
    return n,v


def check(cap_path,r):
    coeff=runpy.run_path(str(cap_path))['literal_coefficients']()
    n,v=pell(r)
    N=8*n; T=8*r; V=2*N; t=Q(N,10**80)
    table={}
    x=[(p%V,q%V,a,b) for (p,q),(a,b) in coeff.items()]
    for ell in range(1,115):
        for a,b,c,d in x:
            p,q=a%N,b%N
            sg=(-1)**((p*(b//N)+q*(a//N))%2)
            re,im=table.get((p,q),(0,0))
            table[p,q]=(re+sg*c,im+sg*d)
        x=[((3*a+4*b)%V,(2*a+3*b)%V,c,d) for a,b,c,d in x]
        s=sum(a*a+b*b for a,b in table.values())
        root=isqrt(s-1)+1 if s else 0
        yield t*Q(root,4000)+t*t/2*(ell*(ell-1)//2)*2000*Q(583,100)**(ell-1)/N,s


def main(replay):
    lo,hi=pi_bracket()
    for r,blocks,energies,d,void in [
        (199,{93:6,94:11},{93:614096596,94:620699784},Q(63,1000),Q(8933,10000)),
        (201,{94:7,95:10},{94:620699784,95:627302972},Q(3699,10000),Q(6463,10000)),
    ]:
        T=8*r
        require(sum(l*k for l,k in blocks.items())==T,"blocks cover period")
        N=8*pell(r)[0]
        for e in ((1,0),(0,1)):
            a,b=e
            for _ in range(T):
                a,b=(3*a+4*b)%(2*N),(2*a+3*b)%(2*N)
            require((a,b)==e,"scalar period")
        c=[(Q(0),0)]+list(check(replay,r))
        for l in blocks:
            require(c[l][1]==energies[l],"signed generator energy")
        total=sum(c[l][0]*k for l,k in blocks.items())
        require(total<d,"return bound")
        restricted(8,r,T)
        margin=rearrangement_lo(void,lo,hi)-d*d/2-Q(1,10**8)
        require(margin>0,"void bound")
        print(f"literal 8u{r}: chord <{float(d):.6f}, void >{float(void):.6f}")


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=Path(__file__).with_name('even_pell_return_certificate.py'))
    main(p.parse_args().source)
