"""Independent finite Vandermonde, actual circular clock band and conditioned geometry controls."""
import sys,json
import numpy as np
from math import pi,log,sqrt
def ck(x,m):
    if not x: raise ValueError(m)
bad=set(sys.argv[1:])
def calc(th,mode):
    n=len(th); m=np.arange(n,2*n+1)
    w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2; b=w.sum()/n
    p=np.exp(2j*pi*np.outer(m,th)).sum(1)
    x=float(w@abs(p)**2/(n**3*b))
    d=abs(th[:,None]-th); d=np.minimum(d,1-d); nd=n*d
    mask=~np.eye(n,dtype=bool); R=log(2*n)
    t=d[mask]; dd=nd[mask]; vv=abs(2*np.sin(pi*t))
    A=float((-np.log(np.minimum(1,2*pi*t))).sum()/(n*n*log(n)))
    q=np.count_nonzero(dd<=R)/(n*n); h=1-log(2*pi*R)/log(n)
    v=float(np.log(vv).sum()/2)
    if 'unordered' in bad: v*=2
    ck(v<=-A*n*n*log(n)/2+n*(n-1)*log(2)/2+1e-8,"Vandermonde unordered vs pair exponent")
    ck(A+1e-10>=h*q,"close-pair exponent")
    if n<=201:
        k=np.zeros_like(d)
        for mm,weight in zip(m,w): k+=weight*np.cos(2*pi*mm*d)/(n*b)
        ck(abs(k.sum()/(n*n)-x)<1e-11,"true canonical pair/traces normalization")
        if 'drop-diagonals' in bad: ck(abs(k[mask].sum()/(n*n)-x)<1e-11,"deleted N self pairs")
        tail=np.max(np.abs(k[nd>R]),initial=0)
        ck(x<=q+1/n+tail+1e-10,"uniform true-window bound")
        if any((dd>.25)&(dd<R)):
            c=1-np.max(k[(nd>=.25)&mask]); qa=np.sum((dd>.25)&(dd<=R))/(n*n)
            ck(c>0 and x<=q-c*qa+1/n+tail+1e-10,"punctured-window strict gap")
    return [int(n),mode,round(x,7),round(q,7), round(A,7),round(-v/(n*n*log(n)),7)]
def main():
    rows=[]; points=0
    for n in [41,83,151,257,509]:
        for y in [.0625,.25,.5,.75,.9375]:
            k=int(n*sqrt(y))
            th=np.r_[.05*np.arange(k)/k/(n*log(2*n)),.25+(np.arange(n-k)+.5)/(4*(n-k))]
            r=calc(th,y); rows.append(r); points+=n*(n-1)
            ck(abs(r[2]-y)<.12,"actual local LDP witness scaled with quadratic particle mass")
        roots=np.arange(n)/n
        got=calc(roots,0)
        ck(abs(got[2])<5e-14,"canonical band vanishes on clock")
        ck(abs(got[5]+1/(2*n))<2e-6,"exact equally-spaced Vandermonde n^(n/2)")
        rows.append(got);points+=n*(n-1)
    print(json.dumps(dict(genuine_ordered_distances=points,configurations=len(rows),smallest_largest_examples=[rows[0],rows[-2]],largest_conditioned_mass_error=round(max(abs(row[1]-row[2]) for row in rows),7)),sort_keys=True,indent=2))
if __name__=="__main__": main()
