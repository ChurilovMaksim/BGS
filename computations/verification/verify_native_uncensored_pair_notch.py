"""Finite full-pair notch, overlap, boundary transport and literal constants."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools,json
from random import Random


def cyc(x,M):
    h=x%M
    return min(h,M-h)


def run():
    rng=Random(336241)
    pack=one=seams=jensen=twins=0
    for M,D in ((12,3),(20,4),(30,5),(48,6)):
        src=list(range(0,M,D))
        for v in range(18):
            target=[rng.randrange(M) for _ in src] if v else [0]*len(src)
            for L in range(1,M+1):
                transitions=[0,0]
                for u in range(M):
                    c=[[],[]]
                    for y,x in zip(src,target):
                        a=(y-u)%M<L;b=(x-u)%M<L
                        if a!=b:
                            idx=int(a)
                            c[idx].append(cyc(x-y,M));transitions[idx]+=1
                    for lengths in c:
                        for j,h in enumerate(sorted(lengths),start=1):assert j<=2+Q(2*h,D)
                        assert max(0,len(lengths)-2)**2<=sum(lengths)*Q(4,D)
                        pack+=1
                assert transitions[0]==transitions[1]<=sum(min(cyc(b-a,M),L) for a,b in zip(src,target))
                one+=1
    # True complex phases and two opposite complex components; notch and triangle are rational on a quarter-turn grid.
    roots=((1,0),(0,1),(-1,0),(0,-1))
    for M in (12,16,20,24):
        for v in range(11):
            x=[rng.randrange(M) for j in range(M)] if v else [0]*M
            for L in range(1,M+1):
                a=b=0
                for u in range(M):
                    ys=[y for y in x if (y-u)%M<L];R=sum(roots[y%4][0] for y in ys);I=sum(roots[y%4][1] for y in ys)
                    a+=len(ys)**2;b+=R*R+I*I
                notch=sum((1-roots[(i-j)%4][0])*sum(max(0,L-abs(i-j+h*M)) for h in (-1,0,1))
                          for i in x for j in x)
                assert a-b==notch>=0
                rr=sum(roots[y%4][0] for y in x);ii=sum(roots[y%4][1] for y in x)
                assert Q(b,M)>=L*L*Q(rr*rr+ii*ii,M*M)
                for q in range(M):assert sum(max(0,L-abs(q+h*M)) for h in (-1,0,1))<=L
                seams+=M;jensen+=1
    W=Q(1,4);pi=Q(22,7);r2=Q(1415,1000);r41=Q(6404,1000)
    assert r2*r2>2 and r41*r41>41
    assert Q(157,1000)**2>Q(1,41) and Q(35,100)**2>Q(5,41)
    assert Q(494,1000)**2>Q(10,41)
    B1=8*Q(35,100)/Q(843,1000)+Q(157,1000)
    A1=r41+2+8*Q(494,1000)/Q(843,1000)+Q(157,1000)
    assert B1<Q(348,100) and A1<Q(1329,100)
    assert ((Q(348,100)+r2*Q(1329,100))/41)**2<Q(30,100)
    assert Q(1834,100)**2>Q(1681,5) and Q(448,1000)**2>Q(1,5)
    assert Q(64,10)**2<41
    B2=8/Q(54,10)+Q(448,1000)
    A2=Q(1834,100)+2*r2+8*r2/Q(54,10)+Q(448,1000)
    assert B2<Q(194,100) and A2<Q(2373,100)
    assert ((Q(194,100)+r2*Q(2373,100))/Q(1681,5))**2<Q(12,1000)
    assert 1-2*pi*Q(43,1000)/Q(41,5)>Q(96,100)
    assert Q(13,10)-Q(9249,10000)**2<Q(45,100)
    assert 1+Q(12,1000)-Q(9249,10000)**2<Q(16,100)
    assert 1-Q(2,41)>Q(95,100) and 1-2/Q(1681,5)>Q(994,1000)
    for m in range(4,85):
        N=m**3;q=m*m
        assert Q(q,N)==Q(1,m) and q*q//N==m
        twins+=1
    return dict(status='PASS',one_sided_circle_crossing_rows=pack,integrated_displacement_censors=one,
        genuine_quarter_phase_Jensen_pairs=jensen,complete_wrapped_triangle_points=seams,
        high_Bragg_hidden_pair_countercontrols=twins,literal_thresholds='33 original native dimensions by prior brackets',
        scope='exact finite controls; not an infinite fixed-coupling disproof')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
