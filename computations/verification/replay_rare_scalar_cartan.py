from fractions import Fraction as Q
import json

D = 10**80
A = Q(1151, 1000)
p = 41
cat = ((3, 4), (2, 3))
I = ((1, 0), (0, 1))
def product(u, v):
    return tuple(tuple(sum(u[i][k] * v[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))
def require(x, label):
    if not x:
        raise ArithmeticError(label)
v = I
for k in range(1, 6):
    v = product(v, cat)
    if k < 5:
        require((2 - 2 * v[0][0]) % p != 0, "lower bare order")
q = tuple(tuple((v[i][j] - I[i][j]) // p for j in range(2)) for i in range(2))
require(q == ((82, 116), (58, 82)), "Cartan lift")
require((q[0][0] * q[1][1] - q[0][1] * q[1][0]) % p == 37, "invertible lift")
require(all(2 * j*j % p not in (0, 1) for j in range(1, 10)), "native norm guard")
weights = sum(16 * (1 - 4 * abs(Q(5*k, 41) - Q(3, 2)))**2 
              for k in range(11, 15))
require(weights == Q(16 * 2228, 1681), "clock weights")
for n in range(26, 30):
    N = p**n
    s = Q(N, D)
    L = D // N
    require(L <= 5*N//41 and s < Q(1, 10**32), "first Abel ranges")
    require(N**5 * 10**12 < 845**2 * D**3, "first Abel scale")
    first = Q(204, 100) * (Q(70, 41) * Q(845, 10**6) + Q(1, 10**16))
    require(first < Q(3, 1000), "first Abel distance")
    require(weights * (1 - first**2) > Q(106, 5), "26-29 canonical excess")
N = p**30
x = 2**20
L = x * D // N
require(L <= 5*N//41 and L*10**10 < N and L*L > N, "second Abel block ranges")
require(N**5 * 100 < 91**2 * D**3, "second Abel first scale")
require(N**3 * 10**17 < 142 * D**2, "second Abel second scale")
require(Q(70*N, 41)+L < Q(1708, 1000)*N, "clock endpoint")
require(Q(L*N, D) > 1023**2, "square root floor")
require(Q(28) + Q(270*30*L, N) < 36, "collision constants")
first = A * Q(1708, 1000) * Q(91, 10) / 1023
rest = Q(1708, 1000) * Q(142, 10**17) * (Q(663, 1000) + (1 + A*x)*(8+2*x))
require(first < Q(175, 10000) and rest < Q(614, 100000), "distance split")
require(first+rest < Q(24, 1000), "distance total")
require(weights * (1 - Q(24, 1000)**2) > Q(2119, 100), "n=30 canonical excess")
print(json.dumps({"tower":41,"checked_exponents":list(range(26,31)),"full_canonical_lower_n30":"2119/100","weights":str(weights),"scope":"finite"}, sort_keys=True))

