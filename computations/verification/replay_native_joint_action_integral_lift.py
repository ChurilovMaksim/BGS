#!/usr/bin/env python3
"""Reconstruct all high real action jets from split primes with an a-priori analytic archimedean and integral-denominator certificate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import sys,json,subprocess,tempfile
from math import factorial,gcd
from functools import reduce
from pathlib import Path
import sympy as sp
HERE=Path(__file__).parent

def calc(J):
    p=700000001;X=(p-1)//56*56+1;M=1;pr=[];D={m:[4000*factorial(n)*(4000*(8 if m==2 else 14))**n for n in range(J+1)] for m in (2,3)};lim=10**21*D[3][-1]*10**(4*J);B={};spac={}
    for m in (2,3):B[m]=None
    with tempfile.TemporaryDirectory() as d:
        exe=str(Path(d)/'jet');subprocess.run(['c++','-std=c++17','-O2',str(HERE/'native_joint_action_bivariate_flow.cpp'),'-o',exe],check=True)
        while M<=2*lim:
            while not sp.isprime(X):X+=56
            p=X;X+=56;g=int(sp.primitive_root(p));t8=pow(g,(p-1)//8,p);t28=pow(g,(p-1)//28,p);data=subprocess.check_output([exe,str(p),str(t8),str(t28),str(J)],text=True);lines=[list(map(int,l.split())) for l in data.splitlines()];im=pow(M,-1,p)
            for m,root,Dgrid,em in [(2,t8,8,[1,5]),(3,t28,14,[1,5,9,13,17,25])]:
                degree=len(em);S=[r for r in lines if r[0]==m];z=[(r[1],r[2]) for r in S];nat=[r[3:] for r in S];spac[m]=z;look={}
                for i,(a,b) in enumerate(z):
                    for _ in range(m):look[a,b]=i;a,b=(3*a-4*b)%Dgrid,(-2*a+3*b)%Dgrid
                chart=[[look[(a*u%Dgrid,b*u%Dgrid)] for a,b in z] for u in em];vals=[(pow(root,u,p)+pow(root,-u,p))%p for u in em];pol=[]
                for i,v in enumerate(vals):
                    w=[1];div=1
                    for j,u in enumerate(vals):
                        if i==j:continue
                        div=div*(v-u)%p;w=[((0 if k==0 else w[k-1])-u*(w[k] if k<len(w) else 0))%p for k in range(len(w)+1)]
                    iv=pow(div,-1,p);pol.append([a*iv%p for a in w])
                if B[m] is None:B[m]=[[[0]*degree for n in range(J+1)] for i in z]
                for k in range(len(S)):
                    for n in range(J+1):
                        arr=[nat[c[k]][n]*D[m][n]%p for c in chart];v=B[m][k][n]
                        for b in range(degree):
                            y=sum(w*P[b] for w,P in zip(arr,pol))%p;v[b]+=M*((y-v[b])*im%p)
            pr.append([p,t8,t28]);M*=p
    raw={}
    for m in (2,3):
        H=[]
        for k,r in enumerate(B[m]):
            v=[]
            for n,w in enumerate(r):
                a=[t if t<=M//2 else t-M for t in w];den=D[m][n];bound=10**21*den*10**(4*n);assert max(map(abs,a))<=bound;d=reduce(gcd,a,den);v.append([*(u//d for u in a),den//d])
            H.append(v)
        raw[m]=H
    second=[[[1,0,5] if n==0 else [0,0,1]]+[r[n] for r in raw[2]] for n in range(J+1)];third=[dict(z=z,jets=r) for z,r in zip(spac[3],raw[3])];J2=json.load(open(HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-low-clock-filtration'/'native_two_clock_exact_action_filtration.json'))['exact_action_derivative_jets'];J3=json.load(open(HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-three-clock-filtration'/'native_third_clock_action_splitting.json'))['jet_data'];extra={tuple(h['z']):h['d3'] for h in json.load(open(HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-three-clock-filtration'/'native_third_clock_connected_fourth.json'))['all_fourth_action_jets']};ref={tuple(h['z']):h['jets']+[extra[tuple(h['z'])]] for h in J3}
    assert second[:7]==J2 and all(r['jets'][:4]==ref[r['z']] for r in third)
    return dict(highest_derivative_coefficient=J,primes_root8_root28=pr,CRT_modulus=str(M),signed_integer_uniqueness_height=str(lim),third=third,second=second)
if __name__=='__main__':print(json.dumps(calc(int(sys.argv[1]) if len(sys.argv)>1 else 22),separators=(',',':')))
