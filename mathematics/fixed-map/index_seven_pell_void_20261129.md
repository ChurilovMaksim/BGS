# Bare cat projective orders and finite void bounds for the index-seven cover

This is the ordinary midpoint quantization of the **transformed** symbol
\(g_B(q,p)=g(3q+2p,q+3p+1/2)\) at odd dimension \(L=7u_r\), not
the literal source symbol at that dimension. Write \(P=I+K\),
\(K=\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)\),
\(P^r=u_r I+v_r K\), \(S=P^2\) and \(B=3I+K\). In the transfer
theorem the vector is \((l,k)\): \(B(l,k)=(3l+2k,l+3k)\), so
\(q_2(B(l,k))-q_2(l,k)\equiv l\pmod 2\). The corrected
coefficients therefore give the stated half-shift in the second argument.

## Exact orders for every odd Pell index

For odd \(r\ge3\), the norm identity \(u_r^2-2v_r^2=-1\) gives
\(S^r-I=2u_r P^r\). The order of \(S\) modulo \(u_r\) is exactly
\(r\): it divides \(r\), and for a proper divisor \(j\mid r\) one
has \(j\le r/3\) and \(0<2v_{2j}<u_{2j+1}\le u_r\). In
particular the upper-right entry of \(S^j\) is nonzero modulo \(u_r\).
Modulo seven, \(S^3=I\) and \(S\ne I\), and the same Pell identity
with \(P^r\) invertible implies \(7\mid u_r\) iff \(3\mid r\).
For \(3\nmid r\), CRT gives order \(3r\) modulo \(L\). For
\(3\mid r\), powers that can be identity modulo \(L\) have exponent
\(rj\), and
\[
 S^{rj}=I+2ju_rP^r\pmod{7u_r}
\]
since \(7u_r\mid u_r^2\). This is identity iff \(7\mid j\),
so the order is \(7r\). For the odd-dimensional modular Weyl
representation this order equals the exact *projective* order of the cat:
if \(S^m=I\bmod L\), covariance and shift-clock irreducibility force
\(M_L^m\) scalar; if scalar, covariance and distinctness of modular
Weyl operators force \(S^m=I\bmod L\). This reasoning also works for
these composite dimensions.

## Quantitative void bound

At any real cover coupling \(t\), set
\(\beta=(1151/1000)L|t|\). The analytic estimate only uses
\(\|A_L(g_B)\|\le\sum |c_{lk}|<1151/1000\), proved by
rounding each Gaussian-rational Fourier modulus upward using integer
square roots: the sum of the explicit upper bounds is
\(92079801/80000000\). Injection of \(v\mapsto Bv\) and signs
preserves Fourier mass, even if reduction modulo \(L\) aliases
some operators.

The spectrum of \(M_L\) lies on a rotated \(T\)-root grid. If
\(\beta\le\pi\), the spectral theorem gives
\(\|e^{itLA_L(g_B)}-I\|\le 2\sin(\beta/2)\). For a normalized
eigenvector of the kicked unitary with eigenvalue \(z\), its residual
under \(M_L-z\) is at most this bound. Diagonalizing \(M_L\)
therefore places \(z\) within \(\beta/(2\pi)\) turns of some
grid point. At a uniform origin a window of unfolded length \(b\)
can be occupied only in the union of those grid arcs extended by the
window length on one side. Its void probability is at least
\[
 \max\{0,\ 1-T\beta/\pi-Tb/L\}.
\]
When \(\beta>\pi\), the right side is zero and the same formula is
trivial. In particular the claim holds without any matching of
eigenvalues or supposition about which bare grid points are occupied.

At \(b=1,t=10^{-80}/7\), for \(r=199,201,203\) the orders
are \(597,1407,609\), and the void lower bounds strictly exceed
\(0.9837,0.7765,0.4363\) respectively. The finite Haar CUE
benchmark is less than \(0.182\) by the constant-vector Rayleigh
bound already proved for the even Pell return certificate (its benchmark
holds in every dimension, including odd). Moreover at the same three
sizes this strict separation holds throughout
\(|t|\le m\,10^{-80}/7\) with respective \(m=50,3.6,1.45\).
The arithmetic replay validates these strict comparisons using
\(\pi>6283/2000\) (Machin's identity and alternating Taylor bounds).
It also checks order against all proper divisors for every odd
\(3\le r\le999\). These are finite-size spectral bounds on the
whole unpowered cover; the root-grid bound becomes vacuous at \(r=205\)
for the stated fixed coupling. No one-origin asymptotic claim follows.

## A robust three-origin occupancy test (separate from the finite return)

At arbitrary coupling the exact cover has \(N\) singleton labels and
\(2N\) triplets of labels invariant under rotation by a third of a turn.
Count whether some but not all of the three separated length-\(b\)
windows are occupied, at \(b=2/5\). The rotating labels alone hit all or
none. The mixed event therefore requires a singleton anywhere, which
has probability at most \(3Nb/L=6/35\). For size-matched Haar CUE,
its probability is at least \(1-e^{-3b}-b^3>0.634\). This follows
from the determinant upper bound for the void of the union and from
bounding the probability of all three hits by the expected product of
the three counts. The three-point factorial density is at most one
in unfolded units by Hadamard's inequality. The windows are disjoint
even at \(L=7\).

Let \(U_0\) be an exact such cover and \(U\) another unitary of the
same dimension. Put \(\varepsilon=\|U-U_0\|_{\rm HS}/\sqrt L\),
\(\Gamma=L\varepsilon\le1/2\). If the two eigenbases have squared
overlaps \(p_{jk}\), the doubly stochastic matrix \(p\) gives cost
\(\sum_{jk}p_{jk}|z_j-w_k|^2=\|U-U_0\|_{\rm HS}^2\).
A permutation in its Birkhoff decomposition is no more costly.
Each matched chord \(c\) is at most \(1/(2\sqrt L)\). The
absolute shortest displacement in turns is \(\arcsin(c/2)/\pi\),
bounded by \(c/(2\pi\sqrt{1-1/112})<(4/25)c\) for \(L\ge7\).
Hence the Euclidean norm of the signed displacements is at most
\(R=(4/25)\sqrt L\varepsilon\).

For a specified directed comparison of adjacent windows, one triplet
can hit the first but not the next only in a set of measure at most
twice the range of its three displacements: compare the three
corresponding origin intervals after translating the next window
back by a third of a turn. For equal-length shifted intervals on
the circle, a one-sided difference is no longer than the shift.
The cyclic sum of the three absolute displacement differences is
twice their range. Across all triplets the ranges sum to at most
\(2\sqrt N R\) by Cauchy–Schwarz and the bound of a range by
\(\sqrt2\) times the triple's Euclidean norm. Adding the three
directed comparisons and the singleton contribution gives
\[
 \Pr_U(\text{mixed})\le 6/35+48\Gamma/(25\sqrt7).
\]
At \(\Gamma\le1/2\) the gap below the Haar benchmark is strictly
greater than \(1/10\). The arithmetic uses the fifth Taylor partial
sum for \(e^{6/5}\) and \(\sqrt7>26457/10000\). This stable
separated-origin comparison does not exclude the usual one-origin
Sine₂ limit.

For the same argument one may obtain \(U_0\) by polar unitary
completions of the allowed blocks \(P_{\pi(x)}UP_x\), where
the permutation has cycle type \((1,3,3)\) and each sector dimension
is \(N\). If
\(\lambda^2=L^{-1}\sum_x\|(I-P_{\pi(x)})UP_x\|_{\rm HS}^2\)
is the normalized forbidden-block mass, then
\(\varepsilon\le\sqrt2\lambda\). The forbidden mass contributes
one summand, and the allowed-block replacement contributes at most
the same summand by \(\sum_j(1-\sigma_j)^2\le\sum_j(1-\sigma_j^2)\).
Thus \(L\lambda\le1/(2\sqrt2)\) is a sufficient leakage budget.

## Signed return extends finite separation to r = 205

For \(L=7u_{205}\), the zero-order grid bound is vacuous, but the
\(T=615\) harmonic remains coherent. Let \(t=L t_{\rm cover}\);
at \(t_{\rm cover}=\pm10^{-80}/7\) one has \(|t|<0.01473\).
Write \(A_j=M_L^j A_L(g_B)M_L^{-j}\) and \(H=\sum_{0\le j<T}A_j\).
If \(V\) is the \(T\)-return after division by its bare scalar,
unitary Duhamel with successive prefix sums gives
\[
 \|V-I\|_2\le |t|\|H\|_2+
 \frac{t^2}{2}\sum_{d=1}^{T-1}(T-d)\|[A_0,A_d]\|_2,
\]
where the norm is normalized Hilbert–Schmidt. The time weights
follow from unitary conjugation, which removes the earlier index
of each time pair. This uses the same two-factor estimate as the
[even grouped certificate](even_pell_r205_grouped_return_20261129.md).

In the ordinary Weyl commutator each sine argument for labels
\(Bv,Bw\) is \(\pi\det(v,S^d w)/u_r\), because \(B\) commutes
with \(S\) and has determinant seven. The identity
\(S^r-I=2u_rP^r\) means the sine can be bounded using the centered
representative \(h\) of \(d\) modulo \(r\). For \(|h|\le92\)
the discarded contribution is less than
\(\binom{615}2\,2000(583/100)^{92}/u_r<7.1\): use the
same support length, mass and operator bound as in the even proof,
but with denominator \(u_r\). Retain all other lags and compute
signed coefficients modulo the *actual* dimension \(L\), using
\(W_L(a+Lx,b+Ly)=(-1)^{ay+bx+Lxy}W_L(a,b)\). The [exact lag replay](../../computations/verification/index_seven_r205_lag_replay.cjs)
sums the absolute-remainder-certified sine values by output Weyl
label at each lag. It quantizes \(2\sin\) with error \(<4/10^{10}\)
by the same range folding and fixed-point degree-19 Taylor bounds as
the even proof. The total error is less than \(0.001\). The exact
upward weighted norm sum for the retained rounded lags is
\(503150164233816852585/(10^{10}\cdot4000^2)<3145\). The
generator's norm squared is exactly \(12031360620/4000^2\), giving
\(\|H\|_2<27.43\). In particular \(\delta=\|V-I\|_2<0.747\).

Finally the \(T\)-th Fourier coefficient of the random-origin
unit-window count has modulus
\(|\operatorname{tr}_L V|\operatorname{sinc}(\pi T/L)\).
Here \(\Re\operatorname{tr}_L V=1-\delta^2/2\), and the sinc
exceeds \(0.999\). For a nonnegative integer count of mean one,
the mean absolute displacement from one is exactly twice the void
probability. The Fourier coefficient is bounded by that displacement,
and the resulting void probability is **greater than 0.36**, versus
size-matched Haar **less than 0.182**. No asymptotic limit is inferred.

The same capsule can be strengthened to void **greater than 0.47**.
In the balanced time tree each of seven active nodes is divided
into groups of at most 12 earlier times. First sum actual signed
coefficients over the retained pairs within one such group, then
take its upward norm; the triangle inequality across groups bounds
the node without keeping all its labels in memory at once. Inactive
nodes have all lag distances at most 92. The [tiled grouped replay](../../computations/verification/index_seven_r205_grouped_replay.cjs)
gives a sum \(54139202929297845362/(10^{10}\cdot4000^2)<338.371\).
The same total omitted and rounding allowances show that the
balanced node bound is below 346 and \(\delta<0.442\).

Divide the folded phases into those within radius \(a=0.17\) of
zero and those outside. The former lie in \(T\) small unfolded arcs
in the original spectrum whose total length in turns is \(2a\).
Adding the unit window padding makes their incidence at most
\(2a+T/L\). The latter labels have fraction at most
\(\delta^2/[2(1-\cos(2\pi a))]\) by the identity for
\(\Re\operatorname{tr}_L V\), and their total incidence is no more
than that fraction. The alternating cosine polynomial at
\(x=2\pi a\) gives \(1-\cos x>0.516\); use that
\(x^2/2-x^4/24\) is increasing between the rational lower estimate
for \(x\) and \(2\cdot(22/7)a\). Since \(T/L<10^{-4}\), the
void bound is strictly greater than
\[
 1-0.34-10^{-4}-0.442^2/(2\cdot0.516)>0.47.
\]
