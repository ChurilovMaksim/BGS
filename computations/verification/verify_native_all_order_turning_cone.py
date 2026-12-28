#!/usr/bin/env python3
"""Finite exact tests of true shared-multiplicity extraction, Laguerre sign cone,
Christoffel--Darboux, binomial mode, and Hermitian contour bounds. These
finite surrogates do not determine the true trace, nor prove an asymptotic."""
import sys
if sys.flags.optimize or not __debug__: raise RuntimeError("optimized Python refused")
from fractions import Fraction as F
from math import comb,factorial
from itertools import product
from collections import Counter
import json

def ck(p,s):
    if not p: raise ArithmeticError(s)
def Ls(x,n):
    l=[F(1),1-x]
    for k in range(1,n):l.append(((2*k+1-x)*l[-1]-k*l[-2])/(k+1))
    return l
def signed(x,n):
    l=Ls(x,n)
    return [(-1)**k*v for k,v in enumerate(l)]
def cd():
    count=0;plus=0;floor=0;mu=0
    for x in [F(0),F(1,10**9),F(1,400),F(1,16),F(1,2),F(4),F(9,2),F(30),F(103),F(819,2),F(50000)]:
        l=Ls(x,102);K=0;v0=F(1)
        for n in range(101):
            K+=l[n]**2
            ck(x*K==(n+1)*((n+1)*(l[n+1]-l[n])**2+x*l[n]*l[n+1]),'exact CD');count+=1
            floor+=1;M=max(abs(l[n]),abs(l[n+1]))
            ck(17*(n+1)**3*M*M>=1,'global polynomial floor')
            if x:
                ck((4*(n+1)**2+(n+1)*x)*M*M>=x,'parameter-dependent floor')
            if 4*n<=x:
                v=(-1)**n*l[n];ck(v>=v0>=1,'true frozen sector increasing');v0=v;plus+=1
            if (n+1)*x<F(1,4):ck(abs(l[n]-1)<F(1,2),'tiny x');mu+=1
    return dict(exact_diagonal_cd=count,global_adjacent_floors=floor,positive_cone=plus,tiny_parameters=mu)
def block():
    cnt=cnt2=0;stats=[]
    for x in map(F,(0,1,7,23,49,100,175,300,511,1024)):
        n=max(120,int(x)//4+70);V=signed(x,n+33)
        for q in range(max(4,int(x)//4),n):
            if x>F(15,4)*q:continue
            w=V[q:q+33];M=max(abs(w[0]),abs(w[1]))
            ck(max(w)>=M/100 and min(w)<=-M/100,'two signed actual-polynomial margins');cnt+=1
        if x>=23:
            a=next(j for j,z in enumerate(V) if z<0)
            ck(4*a>x,'first negative not too early');stats.append([int(x),a])
    for a in map(F,(-2,F(-199,100),F(-3,2),0,F(2,3),F(17,10),F(39,20),F(199,100))):
        for i,j in product(range(-4,5),repeat=2):
            if not i and not j:continue
            w=[F(i),F(j)]
            for k in range(75):w.append(a*w[-1]-w[-2])
            M=max(abs(w[0]),abs(w[1]));ck(max(w)>M/10 and min(w)<-M/10,'constant transfer strict signs');cnt2+=1
    # a=2 is genuinely different: the constant solution stays positive.
    w=[1,1]
    for _ in range(70):w.append(2*w[-1]-w[-2])
    ck(min(w)==1,'turning-point exclusion')
    return dict(variable_two_sign_windows=cnt,constant_compact_model_controls=cnt2,first_negative_degree_examples=stats)
def mult(z,w):return(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z):return(z[0],-z[1])
def unit(t):return((1-t*t)/(1+t*t),2*t/(1+t*t))
def contour():
    cnt=mods=edges=0
    us=[unit(F(k,3))for k in range(-8,9)]+[(F(-1),F(0))]
    for a,b in product(us,repeat=2):
        for S in [(F(0),F(0)),(F(2),F(-1)),(F(-1,4),F(5,3))]:
            for A,R in [(F(1),F(1)),(F(7),F(2,3))]:
                x=(S[0]**2+S[1]**2)/A;q=A*R*R
                lhs=R*(mult(S,a)[0]+mult(conj(S),b)[0])-q*mult(a,b)[0]
                ck(lhs<=q+x/2,'genuine conjugate angular pair');cnt+=1
    wrong=2*mult((0,-1),(0,1))[0]+1
    ck(wrong>1+F(1,2),'wrong same-sign complex phase defeats angular gain')
    for r in range(1,96):
        for q in range(r+1):
            j=r-q; b=comb(r,q)*q**q*j**j
            ck((r+1)*b>=r**r,'binomial modal probability');mods+=1
            if 0<q<r:
                ck(b>=comb(r,q+1)*q**(q+1)*j**(j-1),'right mode')
                ck(b>=comb(r,q-1)*q**(q-1)*j**(j+1),'left mode')
            else:edges+=1
    return dict(true_conjugate_angle_bounds=cnt,binomial_mode_normalizations=mods,edge_normalizations=edges,wrong_phase_counterexample=1)
def exact_coeff():
    # Direct true same-label count vs per-orbit exponential generating function.
    # No phase randomization: finite identical, opposite and uneven complex data.
    checks=quad=0
    sets=[[(1,0),(0,1),(-1,1)],[(1,2),(-2,1)],[(1,0),(-1,0)],[(1,1)]]
    for z in sets:
        for r in range(1,5):
            direct=[(0,0)]*(r+1)
            words=[]
            for w in product(range(len(z)),repeat=r):
                ph=(1,0)
                for i in w:ph=mult(ph,z[i])
                words.append((Counter(w),ph))
            for na,a in words:
                for nb,b in words:
                    j=sum(min(v,nb[i]) for i,v in na.items());v=mult(a,conj(b));s=direct[j]
                    direct[j]=(s[0]+v[0],s[1]+v[1])
            Fp={(0,0,0):(F(1),F(0))}
            for g in z:
                new={};gp=[(1,0)];gh=[(1,0)]
                for _ in range(r):gp.append(mult(gp[-1],g));gh.append(mult(gh[-1],conj(g)))
                for (u,v,j),c in Fp.items():
                    for a,b in product(range(r-u+1),range(r-v+1)):
                        key=(u+a,v+b,j+min(a,b));t=mult(c,mult(gp[a],gh[b]));d=factorial(a)*factorial(b);o=new.get(key,(0,0))
                        new[key]=(o[0]+F(t[0],d),o[1]+F(t[1],d))
                Fp=new
            for j in range(r+1):
                e=Fp.get((r,r,j),(0,0));ck(tuple(v*factorial(r)**2 for v in e)==direct[j],'literal C grouped by j');checks+=1
            A=sum(a*a+b*b for a,b in z);x=F(sum(a for a,b in z)**2+sum(b for a,b in z)**2,A)
            V=signed(x,r)
            for q in range(r+1):
                j=r-q
                y=F(factorial(r),factorial(j))*sum(F((-1)**h,factorial(h)*factorial(q-h)**2)*x**(q-h) for h in range(q+1))
                ck(y==comb(r,q)*V[q],'quadratic coefficient');quad+=1
    return dict(literal_shared_layer_coefficients=checks,true_scalar_quadratic_symbols=quad)
print(json.dumps(dict(scope='finite exact rational algebra; not a measured physical trace or asymptotic proof',**cd(),**block(),**contour(),**exact_coeff()),indent=2,sort_keys=True))
