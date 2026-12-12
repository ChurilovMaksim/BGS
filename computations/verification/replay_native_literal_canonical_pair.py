#!/usr/bin/env python3
"""Exact canonical Fourier-weight controls at two finite odd dimensions."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q


def samples(n,D):
    # Directed binary powering: (1-u/B)^B <= exp(-u) <= (1+u/B)^(-B).
    B=1<<80
    W=B*B
    row=[]
    for j in range(n):
        h=n*n-j*j
        u=n*n
        if u>=80*h:
            row.append(0)
            continue
        lo=W*(B*h-u)//(B*h)
        hi=(W*B*h+B*h+u-1)//(B*h+u)
        for _ in range(80):
            lo=(lo*lo)//W
            hi=(hi*hi+W-1)//W
        x=lo*D//W
        assert 0<=x<=D and x*W<=D*lo<=D*hi<=(x+2)*W
        row.append(x)
    return row[:0:-1]+row


def moments(n=4096):
    D=1<<60
    f=samples(n,D)
    assert len(f)==2*n-1
    # Positive coefficient Kronecker square with no base carry.
    k=((2*n*D*D).bit_length()+7)//8
    assert (1<<(8*k))>2*n*D*D
    F=int.from_bytes(b''.join(x.to_bytes(k,'little') for x in f),'little')
    raw=(F*F).to_bytes(k*(4*n-3),'little')
    c=[int.from_bytes(raw[i:i+k],'little') for i in range(0,len(raw),k)]
    assert c==c[::-1] and sum(c)==sum(f)**2
    for z in [0,1,n-1,n,2*n-2,2*n-1,3*n-2,4*n-4]:
        assert c[z]==sum(f[j]*f[z-j] for j in range(len(f)) if 0<=z-j<len(f))
    B8=40320*32**8
    e=Q(4*B8,(6*n)**8)
    eI=2*e+Q(4,D)
    eF=18*e+Q(8,D)
    eS=2*45*64*4*e+512*eF
    I=Q(sum(f),n*D)
    assert Q(1,4)<I-eI<I+eI<Q(1,2)
    ans={}
    for q in (0,2,4,6):
        S=Q(sum((i-2*n+2)**q*x*x for i,x in enumerate(c)),2*n**(3+q)*D**4)
        l=(S-eS)/(4*(I+eI)**4)
        h=(S+eS)/(4*(I-eI)**4)
        assert 0<l<h and h-l<Q(1,10**11)
        ans[q]=l,h
    return ans


def band(r,N,M,refined=False):
    # Inputs: clock comparison and fourth moment from the raw proof.
    beta=Q(N*N,10**80)
    v=Q(1650797,4000000*r)
    c2=beta*beta*v
    L=Q(593,500)
    t=beta/N
    D=8*N*r*t*t+4*r*t
    assert 4*c2<1 and 2*beta*L<10
    # G is the residual estimate on V before paying D.
    G=Q(1,10**15)
    err=4*r*D+2*r*G**2+Q(r,N)*(3+4*beta*L)
    assert err<Q(1,10**20)
    fourth=Q(12*r*r-6*r,16*r**4)*L**4
    if refined:
        # Optional: independent grouped-convolution replay.
        fourth=Q({105:46162395646,108:43638251679}[r],10**15)
    lo=M[0][0]-c2*M[2][1]+c2**2*M[4][0]/3-2*c2**3*M[6][1]/45-err
    hi=M[0][1]-c2*M[2][0]+beta**4*(2*fourth+6*v**2)*M[4][1]/24+err
    assert lo<hi
    if r==105:
        assert lo>Q(609177824,10**10) and hi<Q(609177898,10**10)
        assert lo*N/r>45078738*10**29 and hi*N/r<45078744*10**29
        if refined:
            assert hi<Q(609177844,10**10) and hi*N/r<45078740*10**29
    else:
        assert r==108
        assert lo>Q(603550517,10**10) and hi<Q(603650978,10**10)
        assert lo*N/r>10800874*10**30 and hi*N/r<10802672*10**30
        if refined:
            assert hi<Q(603576768,10**10) and hi*N/r<10801344*10**30
    return float(lo),float(hi),float(lo*N/r),float(hi*N/r)


def main():
    M=moments()
    assert M[0][1] < Q(60933458562,10**12)
    fine=moments(8192)
    assert all(lo<fine[q][0]<fine[q][1]<hi for q,(lo,hi) in M.items())
    print("moment intervals",[(q,float(a),float(b)) for q,(a,b) in M.items()])
    for r,N in [(105,7769927470067109254612252866121474934193),
                (108,19327204043555040941574116445308350591185)]:
        print("R, normalized and original defects, raw fourth:",r,band(r,N,M))
        print("R, normalized and original defects, grouped:",r,band(r,N,M,True))


if __name__=="__main__":
    main()
