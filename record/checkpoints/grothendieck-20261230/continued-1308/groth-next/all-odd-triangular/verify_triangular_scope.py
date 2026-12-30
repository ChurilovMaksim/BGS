#!/usr/bin/env python3
import argparse,itertools,json

def require(c,msg):
    if not c:raise RuntimeError(msg)

def check(N,p,r,s,wrong=False):
    lim=2*N+2; arr=[0]*(lim+1)
    def H(q,u,v,c):
        if u+v<=N and q<=lim:arr[q]+=c*u*v
        z=q+N-u-v
        if u+v<N and z<=lim:arr[z]+=c*(N-v)*(N-u)
    if wrong:
        if r+s<=N:arr[p]+=r*s
    else:H(p,r,s,1)
    for m0 in range(1,lim-p+1):
        for n in range(m0):
            for a,b in itertools.product((0,1),repeat=2):H(p+m0,r+n+a,s+n+b,(-1)**(a+b))
    D=N-r-s
    for m,v in enumerate(arr):
        ans=(r*s*(m==p)+min(max(m-p,0),D)) if D>=1 else (r*s*(m>=p) if D==0 else 0)
        require(v==ans,'triangular seam mismatch')
    return len(arr)

def main():
    p=argparse.ArgumentParser();p.add_argument('--adverse',action='store_true');a=p.parse_args()
    if a.adverse: check(5,0,0,0,wrong=True);raise RuntimeError('invalid implementation did not fail')
    ns=[3,5,7,9,11,13,15,21,25,27,35,41,49,63];rows=0
    for N in ns:
        for p in range(0,min(N+1,7)):
            for r,s in itertools.product(range(p+1),repeat=2):rows+=check(N,p,r,s)
        for p,r,s in [(N,N,0),(N,0,N),(N,N,N),(N,(N+1)//2,(N-1)//2),(N,(N+1)//2,(N+1)//2),(N,(N-1)//2,(N-1)//2)]:rows+=check(N,p,r,s)
    print(json.dumps({'odd_dimension_count':len(ns),'exact_coeff_rows':rows,'scope':'formula D algebra only'},sort_keys=True))
if __name__=='__main__':main()
