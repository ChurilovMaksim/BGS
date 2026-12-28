#!/usr/bin/env python3
"""Pure rational phase intervals of new Line J disks, no Arb or floating trig."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import argparse,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--bundle',required=True,type=Path);p.add_argument('--wrong-winding',action='store_true');a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[1],x[1]-y[0]
def neg(x):return -x[1],-x[0]
def sc(x,q):return (x[0]*q,x[1]*q) if q>=0 else (x[1]*q,x[0]*q)
def atan_small(t,N=100):
    ck(abs(t)<=F(1,2),'small alternating argument domain')
    c=sum((-1)**j*t**(2*j+1)/(2*j+1) for j in range(N));e=(-1)**N*t**(2*N+1)/(2*N+1)
    return min(c,c+e),max(c,c+e)
pi=sub(sc(atan_small(F(1,5)),16),sc(atan_small(F(1,239)),4))
def at(t):
    if t<0:return neg(at(-t))
    if t>1:return sub(sc(pi,F(1,2)),at(1/t))
    if t>F(1,2):return add(sc(pi,F(1,4)),atan_small((t-1)/(t+1)))
    return atan_small(t)
def arg(x,y):
    ck(x!=0,'nonvertical nonzero center')
    t=at(y/x)
    if x>0:return t
    return add(t,pi) if y>=0 else sub(t,pi)
S=10**100
def sqrtlo(q):return F(isqrt(q.numerator*S*S//q.denominator),S)
def angle_disk(x,y,r):
    mod=sqrtlo(x*x+y*y)
    ck(mod>r>0,'positive disk')
    # After rotation center positive real; |imag|<=r, real>=|center|-r.
    # Hence angular error <= atan(r/(mod-r)) <= r/(mod-r).
    err=r/(mod-r);l,u=arg(x,y);return l-err,u+err
def floor_dec(v,n=35):t=v.numerator*10**n//v.denominator;return str(t//10**n)+'.'+str(t%10**n).zfill(n)
def ceil_dec(v,n=35):t=(v.numerator*10**n+v.denominator-1)//v.denominator;return str(t//10**n)+'.'+str(t%10**n).zfill(n)
mu=angle_disk(F('1.3572399242659728227708727178601298'),F('-1.3516424762972735896036200390941797'),F('2e-6')+F('1e-30'))
out=[]
for name,k in [('V_2_s4_b1_disc',-19),('V_-2_s0_b1_disc',37)]:
    f=a.bundle/f'normal-{name}-1e-8.json';q=json.load(open(f));ck(q['certified'] and q['radius']=='1e-8','tight input')
    x,y=map(F.from_float,q['center'])
    if name.startswith('V_-'):y=-y
    z=add(mu,angle_disk(x,y,F('1e-8')));th=sc(z,168)
    k+=1 if a.wrong_winding else 0
    lo,hi=sub(th,sc(pi,2*k))
    ck(F('1.1306888935')<lo<hi<F('1.1310423387'),'pure rational theta enclosure')
    out.append({'case':name,'input_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'theta_interval':[floor_dec(lo),ceil_dec(hi)],'winding_integer':k})
print(json.dumps({'rational_theta':out,'scope':'Pure rational alternative to directed Arb phase calculation. On authenticated finite discs only.'},indent=2))
