# Signed even returns and a finite Pell void certificate

Use the [both-parity quantization](all_dimensions_midpoint_quantization_20261129.md)
of the fixed cat and the [literal real midpoint kick](fixed_map_path_model.md).
There are three distinct conclusions:

1. For \(N=2^s n\), \(s\ge1\) and \(n\) odd, the bare projective period
   is \(\operatorname{lcm}(2^s,\operatorname{ord}_n S)=\operatorname{ord}_{2N}S\);
   set \(\operatorname{ord}_1 S=1\).
2. At the **single** even dimension \(N=2u_{203}\) and the literal
   fixed \(\tau=10^{-80}\), an interval of one mean spacing has void
   probability greater than \(0.73\) in the uniform-origin process.
   Finite Haar CUE at the same dimension gives at most \(e^{-1}\).
3. Along even Pell sizes \(N=2^s u_r\), with \(s\) fixed and \(r\to\infty\)
   odd, varying couplings \(\tau_r\) such that
   \(|N\tau_r|\sqrt r\to0\) give the empty weak process.

These conclusions do not settle the fixed-coupling Sine₂ limit in either
parity. The [exact arithmetic replay](../../computations/verification/even_pell_return_certificate.py)
checks the finite input values below; it is not a formal proof of the
operator or probability inequalities. The [Lean module](../../formalization/Bgs/EvenPellVoidArithmetic.lean)
checks the dimension and rational outer comparisons, taking the block
variances as inputs.

## 1. The signed adjoint trace

Put \(K=\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)\),
\(P=I+K\), \(S=P^2\), \(P^k=u_k I+v_kK\). Then \(u_k\) is odd,
\(u_k^2-2v_k^2=(-1)^k\), and \(\nu_2(v_k)=\nu_2(k)\) for \(k\ge1\):
\(v_k\) is odd at odd \(k\), and \(v_{2k}=2u_kv_k\).

The \(N^2\) least-residue Weyl matrices form an orthonormal basis for
normalized Hilbert–Schmidt products. Exact covariance acts on them as a
signed permutation. At a fixed residue \(w=(x,y)\) write
\((S^k-I)w=N(z_1,z_2)\); since \(N\) is even, the diagonal entry of the
adjoint action is \((-1)^{xz_2+yz_1}\). The trace of that action is
\(|\operatorname{Tr}M_N^k|^2\), by diagonalizing \(M_N\).

If \(k\) is odd, \(S^k-I=2u_kP^k\), and \(P^k\) is invertible over
\(\mathbb Z/N\). Let \(g=\gcd(N,2u_k)\). The fixed labels are
\((N/g)(a,b)\) for \(a,b\bmod g\). Modulo two, \(P^k\) has rows
\((1,0),(1,1)\); the exponent is
\((N/g)(2u_k/g)a^2\). If \(s=1\), the prefactor is odd and summing the
sign over the even number \(g\) of values of \(a\) gives zero. If
\(s\ge2\), the prefactor is even and the trace square is \(g^2\).

If \(k\) is even, \(S^k-I=2v_kP^k K\) with \(P^k=I\bmod2\).
Define \(g_1=\gcd(N,2v_k)\), \(g_2=\gcd(N,4v_k)\). The fixed labels
are \(((N/g_1)a,(N/g_2)b)\), and the sign exponent modulo two is
\[
 (N/g_1)(2v_k/g_1)a^2+(N/g_2)(4v_k/g_2)b^2.
\]
The first prefactor is odd precisely when \(s=\nu_2(k)+1\), and
the second precisely when \(s=\nu_2(k)+2\). In each case the
relevant residue count is even, so the signed sum vanishes. Otherwise
it equals \(g_1g_2\). For example, \(N=4,k=2\) has sixteen fixed
residues and zero trace, not four in trace modulus.

A unitary is scalar iff its trace has modulus \(N\). An odd power
cannot be scalar for even \(N\). An even power is scalar iff
\(2^s\mid k\) and \(n\mid v_k\), by the signed formula. For even
\(k\), the latter is exactly \(S^k=I\bmod n\), because \(2,P,K\)
are invertible at odd modulus. At modulus \(2^{s+1}\) the matrix
identity requires \(2^s\mid k\): the smallest entry valuation in
\(S^k-I\) is \(1\) for odd \(k\) and \(1+\nu_2(k)\) for even \(k\),
as follows from the two factorizations and their mod-two reductions.
CRT now yields the projective period stated above.

For odd \(r\ge3\), \(S^r=I\bmod u_r\). If its order were a proper
divisor \(d\mid r\), \(u_r\) would divide \(2u_d\) by the odd
factorization. This is impossible since \(u_r\) is odd and
\(0<u_d<u_r\). Thus the even Pell projective period is \(T=2^s r\).

## 2. Exact return estimate for the kicked operator

Let \(t=N\tau\), \(A_j=M_N^j A_N M_N^{-j}\), and
\(\|H\|_2^2=N^{-1}\operatorname{Tr}(H^*H)\).
Write \(g=\sum c_{kl}e(kq+lp)\), \(w=(l,k)\).
The 32 nonzero \(c_{kl}\) have total absolute mass less than \(1.151\);
every label is nonzero and has length at most 10. These properties
follow by expanding the literal trigonometric polynomial (see replay).
For every odd \(r\ge31\), each support label has period \(r\) modulo
\(u_r\). Indeed its period divides \(r\); a proper divisor \(d\le r/3\)
would force \(u_r\mid u_dw_i\) for each coordinate, by invertibility
of \(2P^d\bmod u_r\). For a nonzero coordinate,
\(0<|u_dw_i|\le10u_d<u_r\). The last strict inequality follows
from \(u_{j+2}=2u_{j+1}+u_j\) and \(r-d\ge4\).
For a block \(I\) of at most \(r\) consecutive times, orthogonal
residues for each individual support vector, followed by the triangle
inequality over support vectors, give
\(\|\sum_{j\in I}A_j\|_2\le1.151\sqrt{|I|}\).

Let \(\lambda=3+2\sqrt2\).
The exact Weyl product yields
\[
 \|[A_j,A_{j+d}]\|_2\le 2000\,\lambda^d/N.
\]
Indeed a pair contributes at most \(2\pi|\det(w,S^d w')|/N\)
times its coefficient product, since \(|\sin x|\le |x|\).
The eigenbasis with columns \((\sqrt2,1)\), \((\sqrt2,-1)\)
has condition number \(\sqrt2\), so
\(|\det(w,S^d w')|\le100\sqrt2\,\lambda^d\); summing the mass
and using \(2\pi\,100\sqrt2(1.151)^2<2000\) proves the bound.

If \(M_N^T=\rho I\), then \(V=\rho^{-1}U_N^T\) is the
time-ordered product of \(e^{itA_j}\), \(0\le j<T\).
For self-adjoint \(X,Y\) the two-factor error between
\(e^{itX}e^{itY}\) and \(e^{it(X+Y)}\) in normalized
Hilbert–Schmidt norm is at most \(|t|^2\|[X,Y]\|_2/2\).
For \(t\ge0\), differentiate
\(e^{-it(X+Y)}e^{itX}e^{itY}\) and bound its derivative by
\(\|e^{itX}Ye^{-itX}-Y\|_2\le t\|[X,Y]\|_2\)
using a second differentiation. Negative \(t\) follows by
negating both operators. Iteration and unitarity give the sum
over unordered pairs in each block; also
\(\|e^{itH}-I\|_2\le |t|\|H\|_2\).

Split each stretch of \(r\) into three consecutive blocks of
size at most \(m=\lceil r/3\rceil\). Telescoping the blocks gives
\[
 \delta:=\|V-I\|_2\le
 3\cdot2^s\left(1.151|t|\sqrt m+
             2000t^2m^2\lambda^{m-1}/N\right).
\]
The factor in the second term is a deliberate upper bound on
\(t^2/2\) times the number of commutator pairs and their largest bound.

## 3. Folded eigenphases and the certificate

For eigenphases \(\theta_j\) in turns, fold to
\(h_j=T\theta_j-\arg(\rho)/(2\pi)\pmod1\).
Then \(N^{-1}\sum_j(1-\cos(2\pi h_j))=\delta^2/2\).
For \(0<a<1/2\), the bad fraction with distance at least \(a\) from
zero is at most \(\delta^2/[2(1-\cos(2\pi a))]\).
The other phases lie in \(T\) arcs of total relative length \(2a\).
An unfolded window of length \(L\) with uniform origin meets these
arcs with probability at most \(2a+LT/N\), by enlarging each
arc in one direction by \(L/N\). It sees a bad phase with probability
at most \(L\) times the bad fraction, by a union bound counting
multiplicity.

For \(r=203,s=1\), split each stretch into lengths \(67,68,68\),
so \(T=406\). Exact expansion and grouping in the
least-residue Weyl basis gives squared block norms
\(442413708/4000^2\) and \(449016896/4000^2\), both less than
\((53/10)^2\). At each step propagate the integer label by \(S\);
reducing it to least residues \((a_0,b_0)\) adds sign
\((-1)^{b_0(a-a_0)/N+a_0(b-b_0)/N}\). Sum coefficients with
this sign before squaring each group. Blocks of the same size
have identical norms by unitary conjugacy, so only the two sums
need be computed.

Here \(N=505200909329229109407039540510101653069230069294423132385919272505712293741678\),
and the exact integer recurrence gives \(t<506/100000\).
The rational remainder bound with \(\lambda<6\) is below \(10^{-22}\),
so \(\delta<6(53/10)(506/100000)+10^{-22}<0.161\).
Take \(a=1/10\) and \(L=1\). Since
\(\cos(\pi/5)=(1+\sqrt5)/4<81/100\), the preceding occupancy
bound gives
\[
 \mathbb P(C_1=0)\ge
 1-\tfrac15-\tfrac{406}{N}-\frac{\delta^2}{2(1-\cos(\pi/5))}
 >0.73.
\]
For Haar CUE the restricted determinantal kernel on this unfolded
window is a positive contraction with trace one. Its void probability
is the product of \(1-\mu_i\) over the eigenvalues of the restriction,
hence at most \(\exp(-\sum_i\mu_i)=e^{-1}\).
See [Charlier and Claeys, §1.2](https://arxiv.org/abs/1604.08399)
for the finite CUE determinantal law.

For fixed \(s\), \(N=2^s u_r\) grows proportionally to
\(\lambda^{r/2}\). If \(|t|\sqrt r\to0\), then \(\delta\to0\)
by the block estimate and \(T/N\to0\). For each fixed \(L\),
let \(r\to\infty\) and then \(a\downarrow0\) in the occupancy
bound. The chance of a point in any fixed compact window tends
to zero, proving weak convergence to the empty configuration.
This does not contradict exact unit intensity at each finite \(N\);
local first moments need not be uniformly integrable.
