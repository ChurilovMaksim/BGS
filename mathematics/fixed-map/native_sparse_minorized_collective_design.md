# Native sparse minorized one-coordinate phase design: polylogarithmic random clocks suffice

**Registry:** BGS-TRACE-1940. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Use the precise literal odd-dimensional native \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), and actual elementary phase Weyl Z. The balanced all-fixed-order logarithmic gap (TRACE1932) and the unbalanced fixed-order uniform gap (TRACE1933) are the native inputs. Their original archival snapshots have SHA-256 `521dd3c639272bc88105f23838234dab16a042ed190fe9eb662a03766e4d24ff` and `a8210660fd98169a4134571303d95aa6f1863b4ce792e510da7c75c88f510c4f`, respectively; these are historical provenance, not hashes of the subsequently integrated primary sources. Full phase twirling at every clock is not necessary. A vanishing uniform component in each independent marking law can give the same complex Gaussian trace limit under the total minorization budget below, with only slightly more than log³ N expected fully randomized clock choices at Heisenberg length. Arbitrary independent nonuniform background phase distributions, including deterministic phase patterns, are allowed. The unmarked deterministic trace at the literal no-mark pin remains unresolved.

## 1. Exact mixed-tensor channels and input gaps

For fixed nonnegative integers a,b with a+b≥1, use the actual representation \(\mathcal R(Y)=Y^{\otimes a}\otimes\bar Y^{\otimes b}\) on dimension \(D_N=N^{a+b}\). Put W=\(\mathcal R(U_N)\), D=\(\mathcal R(Z)\) and P=N^-1 Σ_{m=0}^{N−1}D^m. The order of the actual phase Weyl divides N in this state representation, so P is the exact orthogonal projection onto D-fixed vectors; all powers D^m act as identity on ran P. Let A=PWP on ran P. These are precisely the mixed state projector of the unbalanced theorem and, for a=b=r, the vectorized balanced total-hop adjoint monitor. No averaging of the original kick or change of coupling occurs.

For balanced a=b=r write Π for the orthogonal projection onto the r! actual tensor permutation invariant vectors under vectorization (for sufficiently large odd N≥r); this is the Haar balanced projector by the preceding gap theorem. For unbalanced a≠b put Π=0, which is the Haar mixed projector since scalar phases of a Haar physical unitary integrate its nonzero total charge to zero. Write E=ran(I−Π). Every W, W*, D^m, P and their convex combinations fixes the invariant span and reduces E (unbalanced has no exceptional span); the balanced permutation invariance is exact. The two native gap inputs, with g_{a,b,N}∈(0,1] and constants depending on the fixed pair of degrees, give
\[
 \| A^2|_{\operatorname{ran}P\cap E}\|\le 1-g_{a,b,N},\qquad
 g_{a,b,N}=\begin{cases}c_{a,b}/(\log N)^2,&a=b,\\ c_{a,b},&a\ne b.\end{cases}       \tag{1}
\]
Take constants smaller if necessary. Since PW first maps a vector into ran P with norm at most one, the corresponding full-space hard three-step contraction is
\[
                  \|(PW)^3|_E\|\le1-g_{a,b,N}.               \tag{2}
\]
No fixed-time higher-copy gap is assumed beyond these two proved exact monitor inputs.

## 2. A soft projection loss theorem, linear in the minorization

At each deterministic clock t independently choose the integer phase m_t with law
\[
       \mu_t=(1-\epsilon_t)\nu_t+\epsilon_t\,\mathrm{Unif}(\mathbb Z/N),
              \quad 0\le\epsilon_t\le1,                      \tag{3}
\]
where ν_t is an arbitrary probability on the integer phases, permitted to vary with t and N. It may be a point mass. Define C_t=Σ_m ν_t(m)D^m and M_t=Σ_m μ_t(m)D^m. Every C_t is a contraction fixing ran P and preserving its orthogonal complement (each D^m does). Exactly
\[
           M_t=P+(1-\epsilon_t)C_t(I-P).                       \tag{4}
\]
For any unit x∈E, in three consecutive clocks (relabeled 1,2,3) let z_0=x, z_j=M_jWz_{j−1}, y_j=(PW)^j x, and
\[
    d_j=\|(I-P)Wz_{j-1}\|,\qquad e_j=\|(I-P)Wy_{j-1}\|.
\]
The orthogonal decomposition (4) and W unitary show
\[
 \|z_{j-1}\|^2-\|z_j\|^2
       \ge \epsilon_j(2-\epsilon_j)d_j^2.                    \tag{5}
\]
No phase-coherent cross term between P and its complement occurs. On the other hand subtract the hard and soft recursions:
\[
 z_j-y_j=PW(z_{j-1}-y_{j-1})+(1-\epsilon_j)C_j(I-P)W z_{j-1}.
\]
Consequently \(\|z_j-y_j\|\le\sum_{k≤j}d_k\) and \(e_j\le\sum_{k≤j}d_k\). The hard squared loss telescopes exactly to Σ e_j². From Cauchy and (2),
\[
 g_{a,b,N}\le1-(1-g_{a,b,N})^2
          \le\sum_{j=1}^3 e_j^2
          \le6\sum_{j=1}^3 d_j^2.                            \tag{6}
\]
For the last inequality each weight j on a prefix sum of d_k² costs at most 1+2+3=6. Combining (5),(6), if ε_* = min(ε_1,ε_2,ε_3), then
\[
    1-\|z_3\|^2\ge\epsilon_* g_{a,b,N}/6,\qquad
    \|M_3W M_2W M_1W|_E\|\le1-\epsilon_*g_{a,b,N}/12.          \tag{7}
\]
Use ε(2−ε)≥ε and sqrt(1−u)≤1−u/2. This is linear rather than cubic in the minorization, despite the input requiring two hard internal projected steps. It follows directly from loss observation, not counting the rare event that all three clocks happened to draw uniform phases. It applies to arbitrary background distributions ν_j. The assertion includes ε_*=0, for which it is simply contractivity.

## 3. Sparse native product and time-dependent windows

For length d define the actual phase-marked chronological product
\[
                Y_{N,d}=Z^{m_d}U_N\cdots Z^{m_1}U_N,
\]
with independent laws (3); all other physical data are unchanged. Exact representation multiplicativity and independence give
\[
       \mathbb E \mathcal R(Y_{N,d})=(M_dW)\cdots(M_1W).        \tag{8}
\]
Take any predetermined collection \(\mathcal B\) of disjoint consecutive triples of clock indices, and set \(S(\mathcal B)=\sum_{B\in\mathcal B}\min_{t\in B}\epsilon_t\). The unselected factors are contractions on E and all factors are identity on the balanced invariant span. Thus multiplying (7) gives the mixed moment channel estimate
\[
 \boxed{\left\|\mathbb E\mathcal R(Y_{N,d})-\Pi\right\|
            \le \exp[-g_{a,b,N}S(\mathcal B)/12].}             \tag{9}
\]
This is uniform in all background laws, positions of the disjoint triples, and every d. The same proof allows optimizing over all such predetermined triple collections. For homogeneous ε_t=ε_N one can use all floor(d/3) consecutive triples, obtaining rate proportional to d ε_N, not d ε_N³. If instead some ε_t are one and the others zero, any chosen fully randomized consecutive windows each contribute their number of disjoint triples (arbitrary deterministic backgrounds elsewhere); a single contiguous randomized burst of length much larger than log³ N already suffices for all fixed trace moments. For ε_N>0 at all clocks, (9) does not require the realized randomized clock locations to be contiguous. The hypothesis is independence of the marks with the indicated deterministic sampling laws; adaptive laws depending on prior realized marks are not inferred from the product formula (8).

The full mixed trace moment is exactly the trace of (8) since Tr R(Y)=(Tr Y)^a(overline{Tr Y})^b. Under sparse twirling this product need not have range in P, so use the full dimension D_N, not the hard monitor rank N^{a+b−1}. The projection rank is r! for a=b=r≥1 and zero otherwise. Therefore
\[
 \boxed{\left|\mathbb E (\operatorname{Tr}Y_{N,d})^a
           (\overline{\operatorname{Tr}Y_{N,d}})^b-\mathbf1_{a=b}\,a!\right|
       \le N^{a+b}\exp[-g_{a,b,N}S(\mathcal B)/12].}          \tag{10}
\]
For a=b=0 the corresponding moment is exactly one. For homogeneous ε_N and d→∞, condition d ε_N/(log N)^2→∞ ensures all fixed mixed channel norms converge to Haar; the unbalanced channels alone require d ε_N→∞. For trace moments of all fixed pairs a,b, the sufficient condition is d ε_N/(log N)^3→∞ (unbalanced trace moments alone need d ε_N/log N→∞). More generally take \(S(\mathcal B)/(\log N)^3\to\infty\). These conditions are quantitative sufficient conditions, not claimed necessary for any given native trace.

In particular at d∼N choose ε_N=(log N)^3 log log N/N for all sufficiently large N (cap at one for small N) with ν_t identically the no-mark phase zero, or any deterministic sequence of integer phases. The sampling can be realized by independent Bernoulli selectors of probability ε_N and an independent uniform integer phase on selected clocks. The expected number of selected clocks is d ε_N=Θ((log N)^3 log log N), and its relative fluctuation vanishes because independent Bernoulli variance ≤mean. Its fraction of the full clock length tends to zero. All fixed mixed trace moments still converge to those of the standard circular complex Gaussian, uniformly throughout fixed positive Heisenberg bands. One can substitute log^3 N times any positive diverging factor tending slowly enough that ε_N≤1; alternatively take arbitrary sparse independently marked homogeneous probabilities satisfying the displayed condition. This is not a deterministic derandomization of the zero-mark trace: for the no-mark background the probability all selectors are zero is (1−ε_N)^d→0 in this regime.

One can additionally impose a deterministic upper budget on the number of selected clocks by conditioning this experiment after sampling (as in the independent sparse-mark note of the same wave). For arbitrary varying minorization probabilities let M=Σ_t ε_t and K be their independent Bernoulli selector count. Then E exp(K)≤exp((e−1)M), hence Pr(K>ceil(3M))≤exp(−(4−e)M). Under \(S(\mathcal B)\gg\log^3 N\) we have \(M\ge3S(\mathcal B)\gg\log^3 N\). Since every physical Y is unitary and |Tr Y|≤N, the difference between any fixed mixed moment before and after conditioning on K≤ceil(3M) is bounded by 2N^{a+b}Pr(K>ceil(3M))/(1−Pr(K>ceil(3M)))→0. Normalization tends to one and all trace conclusions survive. In particular with the zero-phase deterministic background, at most ceil(3d ε_N) actually selected factors (and therefore at most that many altered factors) suffice deterministically in the conditioned ensemble. This conditioning does not preserve independent phase laws but is justified by its exponentially small removed tail, not by reusing (8) under dependence.

## 4. Weak complex Gaussian law and scope

For any clock/law sequence satisfying the above trace-moment condition, (10) gives all fixed mixed moments of X_N=Tr Y_{N,d} converging to δ_{a=b}a!. In particular bounded E|X_N|² gives tightness on C. For each fixed mixed monomial |X_N^a bar X_N^b|≤|X_N|^{a+b}, a bounded higher even absolute moment gives uniform integrability. Along any weakly convergent subsequence, therefore all mixed moments of its limit equal the indicated moments. The circular normal density π^-1 exp(-|z|²) is determined by these moments: every real linear combination of real and imaginary parts has the normal moments with variance (u²+v²)/2; its characteristic-function expansion to order 2k−1 has absolute error bounded by |t|^{2k}E|L|^{2k}/(2k)! = [(t²(u²+v²)/4)^k]/k!, tending to zero. Thus every such combination has the normal characteristic function, identifying the joint law. This proves weak convergence to the standard circular complex Gaussian, uniformly in the sense of every sequence of admissible clock lengths and independent background laws obeying the rate conditions.

The random variables are the traces of the exact native products with the independently sampled one-coordinate phase marks, not the eigenvalues of U_N, not BGS local statistics, not the original deterministic U_N^d at ε_N=0, and not a claim of full Haar total variation in growing dimension. The sparse positive minorization, even when vanishing, is crucial to the proof; no silent extrapolation to zero is made. The gap constants depend on the fixed tensor degrees and literal map, not on the phase laws. No N-growing moment order or spectral local law is inferred. Dependencies are the two maintained actual mixed-state monitor gaps and elementary exact orthogonal loss telescoping, finite independence and standard characteristic-function expansion. Finite tests/Lean kernels verify constituent steps only.
