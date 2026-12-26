"""TRACE-1066. Rational guards for the literal marked observables.

Verify the Weyl mass, orbit length on the whole primitive support, centered
averaging bounds at n=31..35, and implications of the old trace floors.
The trace floors and angle cage are inputs. No spectral simulation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F


def power(k, n):
    # Multiplication by (3 + 2 sqrt(2))^k on the split module.
    a,b,u,v = 1,0,3,2
    while k:
        if k%2:
            a,b = (a*u+2*b*v)%n,(a*v+b*u)%n
        u,v = (u*u+2*v*v)%n,2*u*v%n
        k //= 2
    return a,b


def main():
    def r(j):
        return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(j),0)
    modes = []
    for j in range(-9,10):
        modes.append((2000*(abs(j)==7)+100*r(j)-400*(j==0),5*(r(j+1)-r(j-1))))
        for sign in (-1,1):
            t = (1-2*(j%2))*r(j)
            modes.append((-3*t,-4*sign*t))
    c = F(sum(x*x+y*y for x,y in modes),4000**2)
    L = F(sum(abs(x)+abs(y) for x,y in modes),4000)
    assert sum((x,y)!=(0,0) for x,y in modes)==32
    assert c == F(66033,160000) and L == F(1186,1000)
    assert L*L-c < 1 and L*L*c*(L*L-c) < F(77,100)**2
    guards = {}
    for n,s in zip(range(31,36), (11000,3200,920,266,77)):
        N = 41**n
        T = 5*(N//41)
        assert power(T,N) == (1,0)
        # Excluding the two maximal proper divisors suffices for every label.
        for p in (5,41):
            a,b = power(T//p,N)
            for x in range(-18,19):
                for y in range(-2,3):
                    if x or y:
                        assert ((a-1)*x+2*b*y)%N or (b*x+(a-1)*y)%N
        root = s*10**6
        J = root**2
        assert J%2==0 and J <= T
        e = F(1,root) + F(77,100)*F(N,10**80)*J/2
        assert e < F(2,10**8)
        guards[n]=e
        print(n, root, e)
    e = F(3,10**8)
    assert max(guards.values()) < e and c*c+e*e < F(".170327")
    weights = [F(i,1681) for i in (3600,19600,11664,784)]
    floors = [[F(".99666")]*4,[F(".6592")]*4,
              [F(58531379,156000000),F(4755863,13000000),
               F(4416841,12000000),F(5933297,15600000)]]
    targets = [[".16919"]*4,[".074014"]*4,[".02397",".02279",".02307",".02463"]]
    for n, (row,lower,goal) in enumerate(zip(floors,targets,["3.5879265","1.5695814",".4887457"]),31):
        assert all(c*t > e and (c*t-e)**2 > F(z) for t,z in zip(row,lower))
        energy = sum(w*(c*t-e)**2 for w,t in zip(weights,row))
        assert energy > F(goal)
        print(n, "energy above",energy)
    h = 1-F(".88")**2/2
    assert h*c-2*(1+h)*(F(".122")*c+e) > F(".09049")
    for t,echo,comb in [(F(".99666"),".40720",".98666"),(F(".925"),".29353",".71124")]:
        assert c*(2*t*t-1)-8*e > F(echo)
        assert 2*(c*t-e)**2/(c*c+e*e)-1 > F(comb)
    assert (c*F(".925")-e)**2 > F(".14573")


if __name__ == "__main__":
    main()
