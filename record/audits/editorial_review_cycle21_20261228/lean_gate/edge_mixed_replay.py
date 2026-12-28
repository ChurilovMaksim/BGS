#!/usr/bin/env python3
"""Independent matrix powers, coefficient sum and exact sparse certificate table replay."""
import argparse,re
from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def matmul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def matpow(A,n):
    I=((1,0),(0,1))
    while n:
        if n&1:I=matmul(I,A)
        A=matmul(A,A);n//=2
    return I
def apply(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(c,v):return tuple(c*x for x in v)
def qmul(x,y):return(x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cmul(x,y):return(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def psum(l):
    a=b=0
    for x,y in l:a+=x;b+=y
    return (a,b)
def r4(k):return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(k),0)
def coeff(n):
    k,l=n
    if l==0:return ((2000 if abs(k)==7 else 0)+100*r4(k)-(400 if k==0 else 0),5*(r4(k+1)-r4(k-1)))
    if abs(l)==1:
        s=(-1 if k%2 else 1)*r4(k);return(-3*s,-4*l*s)
    return (0,0)
def source(n):
    a,b=coeff(n);w=n[0]-n[1]
    return(-w*b,w*a)
def pell(d):
    terms=[comb(d,j)*3**(d-j)*(-2)**j*2**(j//2) for j in range(d+1)]
    return(sum(terms[0::2]),sum(terms[1::2]))
def linear(d,n,m,v):
    a= -d*(8*n[0]*m[0]-4*n[1]*m[1])
    b=6*n[0]*m[0]+3*n[1]*m[1]-4*(n[0]*m[1]+n[1]*m[0])-4*d*(n[1]*m[0]-n[0]*m[1])
    w=(1 if d==0 else 2)*dot(cmul(coeff(n),coeff(m)),v)
    return scale(w,qmul((a,b),pell(d)))
def parse(s,name,entries):
    m=re.search(r'private def '+re.escape(name)+r'\s*:\s*List '+(r'\(Mode × Pair\)' if entries else 'Mode')+r' :=\s*(\[.*?\])',s,re.S)
    req(m is not None,'missing '+name)
    if entries:return [((int(x),int(y)),(int(a),int(b))) for x,y,a,b in re.findall(r'\(\((-?\d+),(-?\d+)\),\((-?\d+),(-?\d+)\)\)',m[1])]
    return [(int(x),int(y)) for x,y in re.findall(r'\((-?\d+),(-?\d+)\)',m[1])]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('lean',type=Path);a=ap.parse_args();s=a.lean.read_text()
    T=((3,2),(4,3));Ti=((3,-2),(-4,3))
    S=[n for n in product(range(-9,10),range(-1,2)) if coeff(n)!=(0,0)]
    E=[(apply(matpow(F,j),n),source(n)) for n in S for j in range(7) for F in ([T] if j==0 else [T,Ti])]
    req(S==parse(s,'supportExact',False) and E==parse(s,'entriesExact',True),'exact support/entries')
    req(len(S)==32 and len(E)==416,'support/entry size')
    req([x for i in range(8) for x in parse(s,'block_'+str(i),False)]==S,'block support order')
    H=defaultdict(lambda:(0,0))
    for k,v in E:H[k]=add(H[k],v)
    expected=[(0,-359309920),(-344156160,143631680),(-11941632000,8439512000),(0,0),(0,0)]
    bx=[9,27,153,891,5193];by=[1,36,216,1260,7344]
    eligible_counts=[];term_counts=[]
    for d in range(5):
        F=matpow(T,d);R=matpow(Ti,d);drows=[apply(R,n) for n in S]
        req(all(abs(n[0])<=bx[d] and abs(n[1])<=by[d] for n in drows),'support transformed bounds')
        e_trans=[(apply(R,k),v) for k,v in E]
        ed=[(k,v) for k,v in e_trans if abs(k[0])<=bx[d]+9 and abs(k[1])<=by[d]+1]
        req(ed==parse(s,'eligible_'+str(d),True),'literal eligible table')
        eligible_counts.append(len(ed));rows=[];count=0
        for n,r in zip(S,drows):
            # Original 32-term row with real dictionary, not transformed sums.
            direct=psum(linear(d,n,m,H[add(n,apply(F,m))]) for m in S)
            # Independent candidate inverse and finite-domain condition.
            full=psum(linear(d,n,m,v) for k,v in e_trans for m in [sub(k,r)] if m in S)
            clipped=psum(linear(d,n,m,v) for k,v in ed if abs(k[1]-r[1])<=1 for m in [sub(k,r)] if coeff(m)!=(0,0))
            count+=sum(1 for k,v in ed if abs(k[1]-r[1])<=1 and coeff(sub(k,r))!=(0,0))
            req(direct==full==clipped,'row count discrepancy')
            rows.append(clipped)
        term_counts.append(count)
        for i in range(8):
            m=re.search(r'private theorem block_sum_'+str(d)+'_'+str(i)+r'\s*:.*?=\s*\((-?\d+),(-?\d+)\)\s*:= by',s,re.S)
            req(m is not None and psum(rows[4*i:4*i+4])==tuple(map(int,m.groups())),'literal block sum')
        req(psum(rows)==expected[d],'exact full sum')
    req(eligible_counts==[36,108,172,230,230],'clip counts')
    print('PASS 32 original modes, 416 signed lag entries; eligible transformed counts '+str(eligible_counts)+'; nonzero source matches '+str(term_counts)+'; all 160 original rows, transformed/filtered sparse rows, 40 literal block sums and five exact coefficient pairs agree '+str(expected))
if __name__=='__main__':main()
