"""Finite exact bookkeeping for Moyal derivative order and marker mask exponents."""
from fractions import Fraction as Q

def main():
    maximum=[0]
    for r in range(1,41):
        maximum.append(max(maximum[r-j]+2*j+1 for j in range(1,r+1)))
    if any(n>3*r for r,n in enumerate(maximum)):
        raise ValueError('Moyal derivative order')
    count=0
    for K in range(1,201):
        for r in range(81):
            m=max(K-3*r,0)
            if 2*r+Q(m,2)<Q(K,2):
                raise ValueError(('Gaussian zero-order compensation',K,r))
            count+=1
    print(f'exact Moyal/marker compensation: {count} order pairs')
    for epsilon in (Q(1,15),Q(1,5),Q(1,2),Q(1),Q(3,2)):
        K=1
        while Q(K,K+2)<=1-epsilon/16:
            K+=1
        power=-Q(K,K+2)+epsilon/16+epsilon/16
        if power>=-1+epsilon/4:
            raise ValueError('regular coefficient power')
        masked=power+1-epsilon/2
        if masked>=0:
            raise ValueError('Frobenius normalization')
    print('exact regular coefficient and masked Frobenius exponents: 5 margins')
if __name__=='__main__':
    main()
