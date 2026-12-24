#!/usr/bin/env python3
"""Integer replay of the native two-kick forbidden chord certificate.

Floating point generates proposals only. The accepted q,q' cell membership
and all four gradient residuals are checked in fixed-point integers. The
analytic Taylor, rounding, contraction and actual-flow error margins are in
mathematics/fixed-map/actual_two_kick_forbidden_macro_chord_smooth_gate.md.
"""
import math

SCALE = 10**60

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def tdiv(a, b):
    return (abs(a) // abs(b)) * (1 if (a >= 0) == (b >= 0) else -1)

def mul(a, b):
    return tdiv(a*b, SCALE)

def atinv(d):
    return sum((1 if i % 2 == 0 else -1) * (SCALE // ((2*i+1)*d**(2*i+1))) for i in range(100))

PI = 16*atinv(5)-4*atinv(239)
TWOPI = 2*PI
A = 4*SCALE//17

def cs(turns):
    y = (turns+SCALE//2) % SCALE - SCALE//2
    x = mul(TWOPI, y)
    c, s, t = SCALE, 0, SCALE
    for j in range(1,49):
        t = tdiv(mul(t,x),j)
        mod = j%4
        if mod == 0: c += t
        elif mod == 1: s += t
        elif mod == 2: c -= t
        else: s -= t
    return c,s

def gradient(q,p):
    c,s = cs(q); cn,sn = cs(7*q); cv,sv = cs(p)
    r = mul(SCALE-cn,SCALE+c)
    rp = mul(TWOPI,7*mul(sn,SCALE+c)-mul(SCALE-cn,s))
    h = mul(SCALE+cn,SCALE-c)
    hp = mul(TWOPI,-7*mul(sn,SCALE-c)+mul(SCALE+cn,s))
    ct = tdiv(-3*cv+4*sv,5); st = tdiv(-3*sv-4*cv,5)
    return (-7*mul(TWOPI,sn)+tdiv(rp,10)+tdiv(mul(rp,s)+mul(TWOPI,mul(r,c)),100)+tdiv(mul(hp,ct),100),
            -tdiv(mul(TWOPI,mul(h,st)),100))

def diff(q,p,a,b):
    x,y=gradient(q+a,p+b),gradient(q,p)
    return x[0]-y[0],x[1]-y[1]

def gfloat(q,p):
    u,v=2*math.pi*q,2*math.pi*p
    c,cn,s,sn=math.cos(u),math.cos(7*u),math.sin(u),math.sin(7*u)
    r=(1-cn)*(1+c); rp=2*math.pi*(7*sn*(1+c)-(1-cn)*s)
    h=(1+cn)*(1-c); hp=2*math.pi*(-7*sn*(1-c)+(1+cn)*s)
    ct=(-3*math.cos(v)+4*math.sin(v))/5; st=(-3*math.sin(v)-4*math.cos(v))/5
    return -14*math.pi*sn+rp/10+(rp*s+2*math.pi*r*c)/100+hp*ct/100,-2*math.pi*h*st/100

def dfloat(q,p,a,b):
    x,y=gfloat(q+a,p+b),gfloat(q,p)
    return x[0]-y[0],x[1]-y[1]

def proposal(i,j,k):
    a=4/17; aa=-a; bb=a
    q0=(i+.5)/14-a/2; z0=(j+.5)/14-aa/2
    q,z=q0,z0
    b1=28*math.pi*((-1)**i)*math.sin(7*math.pi*a)
    b2=28*math.pi*((-1)**j)*math.sin(7*math.pi*aa)
    for _ in range(25):
        p=(3*q-z+k)/4; p2=-2*q+3*p
        h1=dfloat(q,p,a,a)[0]-b1*math.sin(14*math.pi*(q-q0))
        h2=dfloat(z,p2,aa,bb)[0]-b2*math.sin(14*math.pi*(z-z0))
        q=q0+math.asin(-h1/b1)/(14*math.pi)
        z=z0+math.asin(-h2/b2)/(14*math.pi)
    return tdiv(round(q*10**12)*SCALE,10**12),tdiv(round(z*10**12)*SCALE,10**12)

def main():
    count=0; min_gap=SCALE; max_res=0
    for i in range(14):
        for j in range(14):
            for k in range(4):
                q,z=proposal(i,j,k)
                c1=(2*i+1)*SCALE//28-A//2
                c2=(2*j+1)*SCALE//28+A//2
                require(abs(q-c1)<=7*SCALE//1000 and abs(z-c2)<=7*SCALE//1000,'wrong cell')
                p=tdiv(3*q-z+k*SCALE,4); p2=tdiv(q-3*z+3*k*SCALE,4)
                v1,v2=diff(q,p,A,A); u1,u2=diff(z,p2,-A,A)
                res=max(abs(v1),abs(u1)); gap=max(abs(v2),abs(u2))
                require(res<SCALE//10**7,'large q residual')
                require(gap>26*SCALE//10000,'small p gap')
                min_gap=min(min_gap,gap);max_res=max(max_res,res);count+=1
    require(count==784,'missing stationary cells')
    x,y=4,4
    for j in range(1,9):
        x,y=(3*x-4*y)%17,(-2*x+3*y)%17
        require(((x,y)==(4,4))==(j==8),'wrong mod-17 period')
    print(f'PASS: {count} cells; q residual {max_res/SCALE:.12g}; min p gap {min_gap/SCALE:.12g}; exact period 8')

if __name__=='__main__':
    main()
