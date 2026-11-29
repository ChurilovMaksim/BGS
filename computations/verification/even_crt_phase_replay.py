"""Integer checks for ordinary midpoint CRT phases; not the analytic proof."""
from math import gcd

def main():
    count=0
    for d in range(2,21):
        for m in range(2,21):
            if gcd(d,m)!=1: continue
            N=d*m
            r=pow(m,-1,d)
            s=(1-m*r)//d
            if m*r+d*s!=1: raise RuntimeError('Bézout computation')
            for a,b in [(1,0),(0,1),(-3,5),(4,-3),(N+1,2*d+1)]:
                for j,k in [(0,0),(1,0),(0,1),(d-1,m-1)]:
                    pos=(m*r*j+d*s*k)%N
                    if ((pos+a)%d,(pos+a)%m)!=((j+a)%d,(k+a)%m):
                        raise RuntimeError('CRT permutation')
                    local=m*r*b*(2*j+a)+d*s*b*(2*k+a)
                    global_=b*(2*pos+a)
                    if (local-global_)%(2*N):
                        raise RuntimeError('ordinary phases')
                    for shift in [-1,1]:
                        rr=r+shift*d
                        local_shift=m*rr*b*(2*j+a)+d*s*b*(2*k+a)
                        if (local_shift-global_-shift*a*b*N)%(2*N):
                            raise RuntimeError('vacated lift sign')
                    count+=1
    print(f'{count} exact CRT position/phase cases with both lift signs')


if __name__=="__main__":
    main()
