"""Finite guards for the intrinsic half-density cell, not a proof of the analytic estimate."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import comb
from itertools import product


def main():
    assert 172**100*5829**99 < 1000**199
    assert Q(172,1000)**2*6<1 and 6**3<25**2
    schedules=ties2=ties4=closed=ties1=0
    for m in range(8,70):
        L=2
        raw=[0,0,0,0,0]; picked=[0,0,0,0,0]
        for k in range(L,m-3*L+1):
            for X in range(L,m-k-2*L+1):
                for l in range(L,m-k-X-L+1):
                    Z=m-k-X-l; C=k+X; D=C+l
                    # A=0.  Q_0 rotates the target clock.
                    Q0=(5*k+7*l+11*C)%m; T0=Q0+k+Z
                    starts=[Q0,Q0+k,T0,T0+l]
                    lengths=[k,Z,l,X]; source=[0,D,C,k]
                    ds=[-Q0,C-Q0-k+l,C-T0,C-Q0]
                    gaps=[-C,D-k,C,k-D]
                    assert [(ds[i]-ds[i-1])%m for i in range(4)]==[a%m for a in gaps]
                    assert all(g%m for g in gaps)
                    for i in range(4):
                        assert (starts[i]+ds[i])%m==source[i]
                        assert (starts[i]+ds[i-1])%m==[(C,0),(k,D),(0,C),(D,k)][i][0]
                        assert (starts[i]+ds[i]+lengths[i])%m==(source[i]+lengths[i])%m
                        closed+=1
                    words=[tuple((lengths[i:]+lengths[:i])[2:]+(lengths[i:]+lengths[:i])[:2]) for i in range(4)]
                    candidates=[i for i in range(4) if words[i]==min(words)]
                    e=len(candidates)
                    assert e in (1,2,4)
                    assert (e>1)==(k==l and X==Z)
                    assert (e==4)==(k==X==l==Z)
                    # A deterministic, injective source value on these four dates.
                    labels=[(a+Q0)%m for a in source]
                    t=min(candidates,key=lambda i:labels[i])
                    assert sum(all((words[i],labels[i])<=(words[j],labels[j]) for j in range(4)) for i in range(4))==1
                    if e==2:
                        assert (t+2)%4 in candidates and labels[t]<labels[(t+2)%4]
                    raw[e]+=1
                    if words[0]==min(words): picked[e]+=1
                    schedules+=1
        assert sum(raw)==comb(m-4*L+3,3)
        assert raw[4]==int(m%4==0)
        assert raw[2]+raw[4]==(max(0,m//2-2*L+1) if m%2==0 else 0)
        assert all(4*picked[i]==raw[i]*i for i in (1,2,4))
        ties1+=raw[1];ties2+=raw[2];ties4+=raw[4]
    # Four-corner density ratio. Forward and backward products are represented
    # independently, not using the conclusion of the real-amplitude identity.
    corner=0
    for p in product((Q(2,3),Q(1),Q(5,4)), repeat=8):
        Aa,Ab,Ar,As,Ba,Bb,Br,Bs=p
        tplus=(Ab/Ar)*(Aa/As); tminus=(Ba/Br)*(Bb/Bs)
        rho_a=Aa*Ba;rho_b=Ab*Bb;rho_R=Ar*Br;rho_S=As*Bs
        assert tplus*tminus==rho_a*rho_b/(rho_R*rho_S)
        # Square both sides to avoid introducing approximate radicals.
        assert rho_b**2/(tplus*tminus)==rho_b*rho_R*rho_S/rho_a
        corner+=1
    # Nonconstant normalized model rho=1+c*u*v > 0.
    # j=z+c*z^2/4, z=u*v. At fixed j the variable z is fixed.
    # Z=r*(r/r0)^(a-1), a=sqrt(1+c*z)/(1+c*z/2).
    # Check exactly [|j_v| * d log Z / dr]^2 = rho, including j=0.
    models=zeros=0
    for c0,i,jj in product(range(-4,5),range(-12,13),range(-12,13)):
        if i==0: continue
        c=Q(c0,7); u=Q(i,17);v=Q(jj,19);z=u*v
        rho=1+c*z;act=z+c*z*z/4; jv=u*(1+c*z/2)
        assert Q(1,2)<=rho<=2 and abs(jv)>=abs(u)/2
        assert (act==0)==(v==0)
        a2=rho/(1+c*z/2)**2
        assert (jv/u)**2*a2==rho
        if not act:
            assert a2==1
            zeros+=1
        models+=1
    # Every signed action cell uses dq = d(x*y)/pi and density d log |x|.
    # Opposite q and q+1 give exactly antipodal phases.
    pairs=0
    for n in range(1,101):
        for i in range(n):
            q=Q(i,n)-1
            assert -1<=q<0<=q+1<1
            assert ((q+1)/2-q/2)%1==Q(1,2)
            pairs+=1
    print('raw length words',schedules,'generic',ties1,'twofold',ties2,'fourfold',ties4)
    print('closed switches',closed,'corner identities',corner,'nonconstant charts',models,'zero line',zeros,'antipodal pairs',pairs)


if __name__ == '__main__':
    main()
