if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
from math import ceil


def main():
    count=sw=track=0
    for m in range(16,87):
        R=max(1,m//36)
        for k in range(2,min(m,8)):
            for l in range(1,k):
                n=k-l
                for C in range(k+ceil(m/8),m-l-ceil(m/8)+1):
                    A=0;B=k;D=C+l
                    W=list(range(k));X=list(range(k,C));Wp=list(range(C,D));Z=list(range(D,m))
                    target=W+Z+Wp+X
                    assert sorted(target)==list(range(m))
                    Q0=0;T=k+len(Z);dX=C;dZ=C-n
                    assert (T+dZ)%m==0 and (T+dX)%m==n
                    assert (Q0+dX)%m==C and (Q0+dZ)%m==C-n
                    assert (dX-dZ)%m==n and (dZ-dX)%m>7
                    for j,u in enumerate(target):
                        if j<k:
                            assert (j+dZ+k-j)%m==D and (u+k-j)%m==B
                        elif j<T:
                            assert (j+dZ)%m==u
                        elif j<T+l:
                            assert (j+dX+l-(j-T))%m==B and (u+l-(j-T))%m==D
                        else: assert (j+dX)%m==u
                        track+=1
                    for da,dc in product(range(-R,R+1),repeat=2):
                        T2=T+da;Q2=Q0+dc
                        assert (Q2+dX)%m==(C+dc)%m and (T2+dZ)%m==da%m
                        for offset,prime,goal in ((T,T2,da),(Q0,Q2,dc)):
                            for j in range(min(offset,prime),max(offset,prime)):
                                pred1=dZ if j%m<T else dX
                                pred2=dZ if (j-Q2)%m<(T2-Q2)%m else dX
                                assert pred1!=pred2
                        sw+=1
                    count+=1
    print('schedules',count,'individual sites',track,'slide fixtures',sw)
    cases=0
    for x,y,v,t in product([-2,-1,1,2],repeat=4):
        for k,l in product(range(1,7),repeat=2):
            a,b=Q(1,5**k),Q(1,5**l)
            jumps=[(-v,-t),(-x,-y),(v,t),(x,y)]
            post=[(0,t-b*y),(a*v,y),(0,a*y-t),(-b*v,-y)]
            area=sum(Q(w[1]*d[0]-w[0]*d[1],2) for w,d in zip(post,jumps))
            assert area==-x*y-v*t+(a+b)*v*y
            for inv in (a,b):
                assert Q(3,5)<=abs(x-v*inv)<=Q(12,5)
                assert 5*Q(3,5)>Q(12,5)
            cases+=1
    print('wedge and annulus exact cases',cases)


if __name__ == '__main__':
    main()
