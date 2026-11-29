"""Dense diagnostic of the CRT minor; not the perturbative proof."""
import argparse
from pathlib import Path
import runpy
import numpy as np
from scipy.linalg import expm


def weyl(n,a,b):
    j=np.arange(n)
    matrix=np.zeros((n,n),dtype=complex)
    matrix[j,(j+a)%n]=np.exp(2j*np.pi*b*(j+a/2)/n)
    return matrix


def main(src):
    coeffs=runpy.run_path(str(src))["literal_coefficients"]()
    total=0
    worst=1
    for d,m in ((2,3),(2,5),(2,7),(3,4),(3,5),(3,7),(4,5),(5,6),(5,7)):
        n=d*m
        r=pow(m,-1,d)
        s=(1-m*r)//d
        a=sum(complex(x,y)*np.kron(weyl(d,l,r*k),weyl(m,l,s*k))/4000
              for (l,k),(x,y) in coeffs.items())
        bases=[np.kron(p,q) for p in (np.eye(d),weyl(d,0,r))
                             for q in (np.eye(m),weyl(m,0,s))]
        def align(mat):
            return np.array([np.vdot(b,mat)/n for b in bases]).reshape(2,2)
        if not np.allclose(a,a.conj().T,atol=1e-13): raise ValueError("not Hermitian")
        ca=align(a)[1,1]
        if abs(ca.real-(0.5 if n==6 else 0.05))>1e-12:
            raise ValueError(("first derivative",d,m,ca))
        for x in (-1/60,-1/100,-1/10_000,1/10_000,1/100,1/60):
            det=abs(np.linalg.det(align(expm(1j*x*a))))
            if det<abs(x)/40: raise ValueError(("lower bound",d,m,x,det))
            worst=min(worst,det/abs(x));total+=1
    print(f"{total} dense signed CRT checks; minimum |minor|/(N|t|)={worst:.9f}")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,
        default=Path(__file__).with_name("even_pell_return_certificate.py"))
    main(parser.parse_args().source)
