if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite rational margins and exact 2x2 generator/gradient controls.
Does not numerically resimulate 41^32 levels or prove a stochastic tail by sampling."""
from fractions import Fraction as Q
from math import factorial
from collections import Counter
import json
C=Counter()
def ok(k,v):
    if not v:raise ArithmeticError(k)
    C[k]+=1
def exp_lo(x,n=45):return sum(x**j/factorial(j) for j in range(n+1))
def w(x):return Q(16)*max(Q(0),1-4*abs(x-Q(3,2)))**2
def z(a=0,b=0):return(Q(a),Q(b))
def pl(a,b):return(a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def re(a,v):return(a[0]*v,a[1]*v)
def ab(a):return a[0]*a[0]+a[1]*a[1]
def sm(xs):
    ans=z()
    for x in xs:ans=pl(ans,x)
    return ans
def mat(A,B):return [[sm(mul(A[i][k],B[k][j]) for k in range(2)) for j in range(2)] for i in range(2)]
def tr(A):return pl(A[0][0],A[1][1])
I=[[z(1),z()],[z(),z(1)]]; U1=[[z(1),z()],[z(),z(0,1)]]
def rot(c,t):return [[z(c),z(-t)],[z(t),z(c)]]
def pw(A,n):
    T=[I]
    for _ in range(n): T.append(mat(T[-1],A))
    return T
def finite_matrix_tests():
    P=[([[z(1),z()],[z(),z()]],Q(1)),([[z(),z()],[z(),z(1)]],Q(1)),([[z(),z(1)],[z(1),z()]],Q(1,2)),([[z(),z(0,-1)],[z(0,1),z()]],Q(1,2))]
    for c,t in [(Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13)),(Q(7,25),Q(24,25))]:
        X=mat(rot(c,t),U1); Powers=pw(X,18);D=2
        for m in range(1,19):
            u=Powers[m]; mu=re(tr(u),Q(1,D));drift=z();qv=Q(0)
            for E,weight in P:
                derivative=re(mul(z(0,1),tr(mat(E,u))),Q(m,D))
                qv+=weight*ab(derivative)/D
                second=re(tr(mat(mat(E,E),u)),Q(-m,D))
                for j in range(1,m):second=pl(second,re(tr(mat(mat(mat(E,Powers[j]),E),Powers[m-j])),Q(-2*(m-j),D)))
                drift=pl(drift,re(second,weight/Q(2*D)))
            bj=pl(re(mu,Q(-m,2)),re(sm(mul(tr(Powers[j]),tr(Powers[m-j])) for j in range(1,m)),Q(-m,2*D*D)))
            ok('direct_generator_basis_matches_split_join',drift==bj)
            ok('gradient_bracket_normalization',qv==Q(m,D)**2)
            ok('drift_bound',ab(drift)<=Q(m*m,2)**2)
            # Pythagorean phase gives true noncommuting same left rotation.
            oth=[[z(1),z()],[z(),z(Q(3,5),Q(4,5))]]; Y=mat(rot(c,t),oth)
            h=re(pl(tr(u),re(tr(pw(Y,m)[m]),-1)),Q(1,D))
            ok('noncommuting_common_left_transport',ab(h)<=Q(m,D)**2*Q(2,5))
def main():
    u=Q(5,41);es=Q(1,20);G=[];e=Q(0);path=Q(0);W=Q(43,1000);small=Q(39,10**6)
    for j in range(11,15):
        v=j*u;B=v/200;x=u*B
        K=(1-B/82)*8*u*(1-x)*(1-(j+6)*x/2)*(1-Q(7,2)*(j-1)*x/(1-x))-Q(15,4*41)
        D=K*(1-B/82)-Q(44,7)*v*W; Ds=K*(1-B/82)-Q(44,7)*v*small
        G.append(str(D));e+=w(v)*D*D;path+=w(v)*(D-es)**2
        ok('exact_four_positive_means',D>[Q(48610,100000),Q(44650,100000),Q(40633,100000),Q(36560,100000)][j-11])
        ok('stronger_level1_means',Ds>Q(82,100))
        for n in range(1,33):
            N=41**n;dt=Q(1,200*N*N);T=N*dt
            ok('one_clock_correct_common_time',N*T==Q(1,200) and D>es and v*v<3)
            ok('terminal_martingale_exponent',Q(1,40)**2/(4*v*v*T)>=Q(N,100))
            ok('step_martingale_exponent',Q(3,200)**2/(4*v*v*dt)>=Q(N,100))
            ok('stronger_level1_exponent',Q(1,5)**2/(4*v*v*T)>=Q(2*N,3) and Q(3,20)**2/(4*v*v*dt)>=Q(2*N,3))
    ok('expectation_guard',e>Q(403856,100000))
    ok('path_guard',path>Q(31678,10000))
    ok('level1_path_guard',sum(w(j*u) for j in range(11,15))*(Q(82,100)-Q(36,100))**2>Q(448,100))
    ok('time_mesh_modulus_budget',Q(1,40)+Q(3,200)+Q(3,400)<Q(1,20) and Q(1,5)+Q(3,20)+Q(3,400)<Q(36,100))
    ok('n2_exceptionless_probability',exp_lo(Q(1681,100))>3200*(1681+1))
    ok('n1_exceptionless_probability',exp_lo(Q(82,3))>3200*(41+1))
    finite_matrix_tests()
    print(json.dumps({'scope':'exact deterministic finite guards; no empirical Brownian concentration claim','C_j':G,'expectation_guard':str(e),'path_guard':str(path),'checks':dict(sorted(C.items())),'total':sum(C.values())},sort_keys=True))
if __name__=='__main__':main()
