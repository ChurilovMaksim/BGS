"""Independent numerical check of the final flat derivative-log coordinates."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from random import Random
    import mpmath as mp
    mp.mp.dps=180
    rng=Random(20723)
    count=0
    for n in (3,5,7,9,13):
        m=(n-1)//2
        C=mp.fprod((r-mp.mpf('.5'))**2 for r in range(1,m+1))
        fixtures=[[mp.mpf(rng.randrange(1,1000)) for _ in range(n)] for _ in range(8)]
        fixtures.append([mp.mpf('1e-6')]*(n-1)+[mp.mpf(1)])
        for g in fixtures:
            t=[mp.mpf(0)]
            for j in range(n-1): t.append(t[-1]+2*mp.pi*g[j]/sum(g))
            a=[1/mp.fprod(abs(2*mp.sin((t[j]-t[k])/2)) for k in range(n) if k!=j) for j in range(n)]
            a=[x/sum(a) for x in a]
            # Raw log chord derivative, rows relative to the first node, before normalizing weights.
            D=mp.matrix([[mp.cot((t[j]-t[k])/2)/2 if j!=k else -mp.fsum(mp.cot((t[j]-t[l])/2)/2 for l in range(n) if l!=j) for k in range(1,n)] for j in range(n)])
            J=mp.matrix([[D[j,k]-D[0,k] for k in range(n-1)] for j in range(1,n)])
            assert abs(mp.det(J)/C-1)<mp.mpf('1e-50')
            for r in (mp.mpf('0.2'),mp.mpf(1),mp.mpf(2),mp.mpf('3.7')):
                vals=[x**r for x in a]; T=sum(vals); p=[x/T for x in vals]
                L=mp.matrix([[r*(1 if i==j else 0)*a[i]**(r-1)/T-(r/T)*p[i]*(a[j]**(r-1)-a[0]**(r-1)) for j in range(1,n)] for i in range(1,n)])
                target=r**(n-1)*mp.fprod(x**(r-1) for x in a)/T**n
                assert abs(mp.det(L)/target-1)<mp.mpf('1e-50')
                # Directly differentiate ν softmax in log-ratio coordinates and compose with J.
                S=mp.matrix([[p[i]*((1 if i==j else 0)-p[j]) for j in range(1,n)] for i in range(1,n)])
                assert abs(mp.det(S*(r*J))/(r**(n-1)*C*mp.fprod(p))-1)<mp.mpf('1e-50')
                count+=1
    print('PASS constant log-ratio and normalized-power Jacobians',count,'independent direct checks')


if __name__ == "__main__":
    main()
