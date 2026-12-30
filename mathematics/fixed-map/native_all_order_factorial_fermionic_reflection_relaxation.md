# Complete all-order factorial observables occupy finitely many fermionic excitation depths: uniform polynomial relaxation and the hard spectral gap

Maintain the auxiliary exact tilted reflection kernel T from the companion post-Heisenberg pair result, with fixed c>0 and odd N=2h+1. It is not the literal physical time evolution. For fixed k≥2, any bounded Borel weight ψ on [-B,B]^k, define the common-origin balanced Fourier factorial observable
\[
A_N(U)=N^{-k}\sum_{m\in\mathbb Z^k:\sum m_i=0}\psi(m/N)D_U(m_1,\ldots,m_k),\qquad
D_U(m)=\sum_{j_1,\ldots,j_k\ {\rm distinct}}\prod_{i=1}^k e^{im_i\theta_{j_i}}.
\]
Here ψ=0 off the cube, and complex ψ is permitted. The tests of the exact all-order BGS criterion are of this form with ψ=∏ b̂(m_i/N)/k!. Let \(a_N=E_{\rm Haar}A_N\), its exact finite CUE benchmark, and \(F_N=A_N-a_N\).

**Theorem.** For all N≥k, F_N belongs to the orthogonal sum of character sectors with exactly l holes and l exterior particles in the centered filled Fermi interval S={-h,...,h}, with 2≤l≤k and total momentum zero. Every such character coefficient is bounded by C_{k,B,ψ}N^{-l}. For every integer t≥0,
\[
 \|T^t F_N\|_2^2 \le \frac{C_{k,B,c,ψ}}{N(1+t)^3}\quad(0\le t\le N),\qquad
 \|T^t F_N\|_2^2 \le C_{k,B,c,ψ}N^{-4}e^{-c_{B,c}t/N}\quad(t\ge N). \tag{1}
\]
More precisely each l sector separately has bound C/[N(1+t)^{2l-1}] in the first range and C N^{-2l}e^{-c_{B,c} l t/N} in the second. For weights with support where every nonzero m_i/N is outside [-(1+δ),1+δ] (zeros may occur), every nonconstant contributing sector instead has the uniform hard gap \(|r_M|\le\kappa_{c,δ}^{l/2}\), with κ from the companion. This includes the post-Heisenberg exact pair sector but is not limited to two shores or to product weights. We make no assertion that the literal deterministic native eigenvalue array is stationary under T or has any bounded reflection defect. The estimates are Haar Hilbert-space relaxation of the *whole exact Fourier factorial observable*, not a trace moment statement for the physical map.

## Proof
Multiply D_U by the sea alternant Δ_S. Expand Δ_S by its determinant permutations. For each choice of k distinct eigenvalue labels in D_U there is an exactly corresponding ordered choice of k distinct **rows** in that permutation: row assigned to the label. Summing over the same determinant permutations gives exactly the sum of determinants with those k distinct rows shifted by m_1,...,m_k respectively. This is the direct all-order analogue of the single-row shift identity, but the distinct-label condition here is essential: it rules out shifting a row more than once in this expansion. No separate partition Möbius expansion or randomization is used. Determinants with repeated final row momenta vanish. Reorder the others into increasing sets M; reordering signs are retained. The character quotient extends to repeated eigenangles by the polynomial identity and continuity.

Any such M loses l old sea momenta and gains the same number of exterior momenta, l≤k, and its total momentum equals that of S because the input frequencies sum to zero. If l=1 the unique exterior shift would have to equal the unique hole to balance this sum, impossible. The l=0 state is the trivial character, removed exactly by subtraction of the Haar mean. All exterior momenta remain in [-h-BN,h+BN]. To estimate the coefficient for a fixed M of depth l, all l holes must be among the k selected rows, since unselected rows remain unchanged. The other k-l rows can be chosen in at most N^{k-l} ways, ordered in at most k! ways. Once selected, the final momenta distributed among them are precisely the k elements of M minus the unselected sea, with at most k! assignments. The chosen frequency tuple is uniquely determined by that assignment. Each contributes weight ≤||ψ||∞, divided by N^k. Thus the exact coefficient is at most (k!)²||ψ||∞ N^{-l}, including any internal permutations and zero clocks, with no count of frequency tuples lost. This bound does not require ψ to be smooth.

Put positive integer excitation-depth budget
\[
d(M)=\sum_{a\in S\setminus M}(h-|a|)+\sum_{u\in M\setminus S}(|u|-h)\ge l.
\]
The ratio formula of the companion, derived from Metcalfe–O'Connell–Warren, §5 Eq.(23) and p.1183 character calculation, cancels all unaffected momenta. Its squared modulus is the product of c²+(a/N)² over holes, divided by corresponding product over exterior momenta. For N≥3 there exists γ=γ_{c,B}>0 such that
\[
\log[(c^2+(h/N)^2)/(c^2+(a/N)^2)]\ge\gamma(h-|a|)/N,
\quad
\log[(c^2+(u/N)^2)/(c^2+(h/N)^2)]\ge\gamma(|u|-h)/N .
\]
For the outer term the derivative of log(c²+x²) is strictly positive uniformly on the fixed compact x∈[1/3,B+1]. For the inner term integrate only over the upper half of the segment [|a|/N,h/N], where x≥h/(2N)≥1/6 and derivative has a fixed positive minimum; the integration interval retains half the length. Hence \(|r_M|^2\le e^{-\gamma d(M)/N}\).

The number of possible states with exactly l holes and d(M)≤D is ≤C_l(D+1)^{2l-1}. Indeed order each of l holes and l exterior momenta, choose their signs (at most 2^{2l}), and represent their depths as nonnegative integers (outer depths ≥1). Each depth ≤D. Once any 2l-1 are fixed, exact total momentum determines the remaining signed momentum and hence its depth (sign fixed, coefficient ±1); inconsistent or duplicated possibilities are discarded. This is valid even for the central zero hole and may overcount it, harmlessly. For t≤N, use character orthogonality and the coefficient bound. At t=0 count all states with depth O_{k,B}(N) giving C N^{2l-1}; for t≥1 organize depth in dyadic or consecutive shells of width N/t≥1. Summing e^{-γ t D/N} times cumulative count gives ≤C_{l,c,B}(N/t)^{2l-1}; explicitly, for shell j N/t≤d<(j+1)N/t the count ≤C((j+1)N/t+1)^{2l-1}, and the geometric sum converges uniformly. Multiplying N^{-2l} and replacing t by 1+t gives first assertion. For t≥N, write e^{-γ td/N}≤e^{-γ lt/(2N)}e^{-γ d/2}, since d≥l and t/N≥1; the depth sum with the cumulative polynomial bound is a finite constant independent of N, giving second. Sum over 2≤l≤k.

If all nonzero frequency coordinates satisfy |m_i|≥(1+δ)N, each nonzero selected row leaves S and all zero-frequency rows remain there. No nonzero shifted row can fill an internal hole; surviving determinants have exactly l nonzero shifts and their outer momenta satisfy |u|≥(1/2+δ)N. Thus the uniform gap via (3) of the companion, now for l holes, gives the stated |r_M|≤κ^{l/2}. This proof neither discards cycles improperly nor assumes a random spectrum.

**Boundary.** The finite determinant expansion yields an all-order polynomially relaxing auxiliary operator norm on exact common-origin test coefficients with no loading of exponentially many word terms. It suggests seeking the physical stationarity residual in the gapped high-frequency subspaces and controlling only small excitation depths separately. Such a native estimate has not been established. The prior exact reflection kernel and standard Weyl character theory are credited. No microscopic Sine₂ or signed −4/3 closure, and no global Haar mixing claim.
