# Exact logarithmic coherent escape from every moving broad total-label mask at algebraic physical coupling

**Registry:** BGS-TRACE-1801. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate, exact finite-rank theorem; not a quantitative broad spectral gap.** Use the actual literal \(N=41^n\) 32-mode mixed generator, bare map and fixed \(r\ge1\). Take the broad adapted radius \(R=1024r\tau N\), \(\tau=10^{-80}\), of the finite moving-mask interface of `native-large-beta-layer-cake-escape.md` (historical source SHA a28686e893371d19d9b045d476487e454df237ca34a3cb808f4c15d81492b986), or any fixed positive radius \(R/N\) satisfying the no-wrap margin specified below. For sufficiently large tower levels and the logarithmic choice of H specified below, we show genuine strict coherent norm loss after \(O(\log N)\) steps in every offset, on the full complement of the exact Haar invariants. This excludes exact lossless states and exact unit-circle eigenvectors in the entire broad monitored compression, at the actual nonzero algebraic coupling \(s=N\tau\), and at every other nonzero real algebraic exponent parameter \(s\) with these masks held fixed. **No positive lower bound on the loss uniform in N, power norm at most 1/2, inverse-polynomial lower bound, or useful uniform mixing time is proved.** This does not meet the quantitative hypothesis of the layer-cake readout and gives no pinned BGS law.

The new mechanism is first-order escape on a finite *space-time* characteristic from a uniquely isolated native Weyl carrier orbit, followed by collective Lie generation and algebraic-time rank transfer. It is not iterative multiplication of dephased transition squares. It is compatible with the existing approximate logarithmic survival/quasimodes of TRACE1259 and TRACE1286, whose losses need not vanish exactly.

## 1. Finite extended system and literal arithmetic inputs

Use modulation-first raw Weyls \(D_v\) as in the final all-clock Weyl escape source `native-all-clock-weyl-algebraic-escape.md` (historical source SHA e7e8e6899e4ee80e6943e3eaeec7025db1982a0816438151216985c409805ca8, TRACE1792):
\[
 D_{(a,b)}f(x)=e_N(a(x+2^{-1}b))f(x+b),\qquad
 C=\begin{pmatrix}3&2\\4&3\end{pmatrix},
 \qquad M_ND_vM_N^*=D_{Cv}.
\]
All Weyls, the actual Hermitian A (native algebraic Fourier coefficients) and a scalar representative for M have algebraic entries. For shorthand \(A=\sum_v c_vD_v\) is the original literal generator, not another symbol. Denote by \(\mathcal K_r=(\mathrm{End}(\mathbb C^N))^{\otimes r}\) the ordinary finite normalized Hilbert--Schmidt tensor space, with orthonormal basis \(D_{w_1}\otimes\cdots\otimes D_{w_r}\). Let \(t=\sum_a w_a\bmod N\) be its total label. The unitary
\[
 Q(s)=(\operatorname{Ad}_{e^{isA}M_N})^{\otimes r}
     =e^{is\mathcal A}D,\qquad
 \mathcal A=\sum_v c_v\mathcal C_v,\quad
 \mathcal C_v=\sum_{a=1}^r\operatorname{ad}_{D_v}^{[a]},\quad
 D=(\operatorname{Ad}_{M_N})^{\otimes r}
\]
is the actual physical collective action. Here \(\operatorname{ad}_{B}(Y)=[B,Y]\). The collective generator \(\mathcal A\) is self-adjoint because \(A\) is Hermitian, so \(e^{is\mathcal A}\) and \(Q(s)\) are unitary for real s; each summand \(\mathcal C_v\) shifts total label by v when it contributes. Bare D sends total label \(t\) to \(Ct\) exactly and satisfies \(D\mathcal C_vD^{-1}=\mathcal C_{Cv}\).

We use an extended finite space \(\mathscr K=\bigoplus_{d\in(\mathbb Z/N\mathbb Z)^2}\mathcal K_r^{(d)}\), where d is the full-cover offset. The full extended unitary \(\mathscr Q(s)\) takes the vector in offset d to \(Q(s)\) times that vector in offset Cd. In this block the base label is \(k=t+d\) modulo N. Let \(\mathscr D=\mathscr Q(0)\), \(\mathscr A=\bigoplus_d\mathcal A\), and \(\mathscr C_v=\bigoplus_d\mathcal C_v\). Then
\[
 \mathscr Q(s)=e^{is\mathscr A}\mathscr D,\qquad
 \mathscr D\mathscr C_v\mathscr D^{-1}=\mathscr C_{Cv}.
 \tag{1}
\]
Bare \(\mathscr D\) permutes base fibres \(\mathscr K_k\mapsto\mathscr K_{Ck}\) unitarily; \(\mathscr C_v\) shifts base label by v, within its offset. Different k fibres are exactly orthogonal.

Use adapted coordinates \(u(k)=k_1+k_2/\sqrt2,\ v_s(k)=k_1-k_2/\sqrt2,\ \lambda=3+2\sqrt2\) on integer representatives. Let
\[
 G=\{k:\max(|u(k)|,|v_s(k)|)\le R\}
\]
and its reduction modulo N, with the latter injective and identified with the former. Assume \(R\ge9\), \(8\sqrt2 R<N\) (the stated physical radius for fixed r satisfies these eventually), so between two consecutive retained base labels no wrap can occur in either bare direction. Indeed a label in G has \(\|k\|_\infty\le\sqrt2R\), \(\|C^{\pm1}\|_\infty\le7\), and two such lifts differing from a bare image by a multiple of N have difference norm at most \(8\sqrt2R<N\). Let \(P\) be the orthogonal projection onto \(\bigoplus_{k\in G}\mathscr K_k\). At offset d this is exactly the physical total-label mask \(P_{G-d}\), as in the finite full-cover interface of the layer-cake source. Successive offset maps d→Cd mean that the exact central power \((P\mathscr Q(s)P)^q\) restricted to offset d is the actual chronological physical product
\[
 P_{G-C^q d}Q(s)P_{G-C^{q-1}d}\cdots Q(s)P_{G-d}
 \tag{2}
\]
in offset \(C^q d\). All projections and identifications here are finite and exact. No approximation by the uncut continuous Fourier cover is needed in this theorem.

Let \(\mathcal I_r\) be the collective unitary invariant space in \(\mathcal K_r\), i.e. vectors fixed by \( (\operatorname{Ad}_V)^{\otimes r}\) for all \(V\in U(N)\). Every such vector is supported at total label zero: simultaneous conjugation by \(D_w\) acts on a tensor Weyl basis vector by the phase with determinant \(\det(w,t)\); triviality of all these characters forces \(t=0\). Put \(\Pi\) equal to the copy of \(\mathcal I_r\) in offset d=0 (thus base k=0), and its orthogonal projection. It is fixed and reducing for every \(\mathscr Q(s)\) with real s, and \(P\) fixes it. Its complement in \(\operatorname{ran}P\) has an algebraic-entry basis, because \(\mathcal I_r\) is the common kernel of the algebraic collective \(\mathcal C_v\) for **all** nonzero modular Weyl labels v (not merely the original Fourier support; their Hermitian and skew-Hermitian combinations span Lie differentials) and coordinate subspace projections are algebraic. One can choose an algebraic orthonormal basis by algebraic Gram--Schmidt. No reduction by Haar directions is made on other offsets.

We use two previously explicitly verified native arithmetic facts:

1. There is an isolated carrier \(a_0=(9,0)\) with \(c_{a_0}=i/800\), \(c_{-a_0}=-i/800\). The invariant \(2a^2-b^2\equiv39\bmod41\) occurs only at \(\pm a_0\) in the entire original support rectangle \(|a|\le9,|b|\le1\). (The equation with \(b=0\) gives roots \(\pm9\), and \(b=\pm1\) requires \(a^2\equiv20\) with roots \(\pm15\) outside the rectangle.)
2. The exact C-orbit of \(a_0\) modulo N has length \(T_N=5\cdot41^{n-1}\), odd, proved by the given \(C^5-I=41\bigl(\begin{smallmatrix}82&58\\116&82\end{smallmatrix}\bigr)\) and primitive binomial lift. Its negative orbit is disjoint. Thus each of the two orbits has exactly **one** original support point, respectively \(a_0,-a_0\). The determinant \(\det(a_0,Ca_0)=324\) is a unit modulo N; it remains a unit for any shift of this carrier pair or its reversed orientation.

These facts hold for every level of the unchanged literal tower and raw covariance. They are not genericity or digit-normality hypotheses.

## 2. Bare exterior exits in logarithmic time

Choose any integer
\[
 H>\log_\lambda(2R^2),\qquad H\ge1,\qquad 2H+1<T_N
 \tag{3}
\]
(for the logarithmic-time conclusion, take the least integer strictly exceeding \(\log_\lambda(2R^2)\); the last inequality holds at all sufficiently large tower levels because R is O(N)). Any nonzero base label \(k\in G\) has a forward exterior exit in at most H steps, and also a backward exterior exit in at most H steps. For a direct proof, the product \(u(k)v_s(k)=k_1^2-k_2^2/2\) is a nonzero half-integer for nonzero integer k, so both magnitudes are at least \(1/(2R)\) when the other is bounded by R. As long as successive labels stay in G, the bare iterates are exact integer lifts by the no-wrap margin. In forward time u multiplies by \(\lambda\), so H retained steps would give \(|u(C^Hk)|\ge\lambda^H/(2R)>R\). In backward time \(v_s\) multiplies by \(\lambda\). This proves both exit bounds, with no counting of points near an irrational line and no assumption on modular full cycles beyond the retained segment.

For a vector f supported in P, decompose \(f=f^{(0)}+f^{(\ne0)}\) by base k=0 versus the other labels. The finite stack of outside observations
\[
 F_H(0) f=\big((I-P)\mathscr D^j f\big)_{j=1}^H
\]
satisfies
\[
 \|F_H(0)f\|^2\ge\|f^{(\ne0)}\|^2.
 \tag{4}
\]
Indeed each nonzero input base fibre exits at some j≤H; for each fixed j its bare image has the same norm and distinct input fibres have distinct base labels. Summing orthogonal norms and then j counts each nonzero input norm at least once. The k=0 fibre has no bare exterior component; there is no cancellation between input fibre contributions to (4).

## 3. Small-real-s rank witness from isolated space-time paths

**Proposition.** With \(q=2H+1\), for each fixed N, r satisfying the above hypotheses, every sufficiently small nonzero real \(s\) obeys
\[
 \|(P\mathscr Q(s)P)^q|_{\operatorname{ran}P\ominus\Pi}\|<1 .
 \tag{5}
\]
The neighborhood is permitted to depend arbitrarily on N,r. This is a finite-dimensional witness for algebraic rank; it is not the physical-strength estimate.

*Proof by contradiction.* If not, there are real \(s_i\ne0\) tending to zero and unit vectors \(f_i\in\operatorname{ran}P\ominus\Pi\) surviving the q-step compression with norm exactly one. Norm equality in a product of orthogonal projections and unitaries implies that **each** uncompressed state
\[
 f_{i,j}=\mathscr Q(s_i)^j f_i,\qquad 0\le j\le q
\]
lies in \(\operatorname{ran}P\ominus\Pi\): every intervening projection must have removed zero norm. Define \(F_H(s)f=((I-P)\mathscr Q(s)^j f)_{1\le j\le H}\). At these s_i, \(F_H(s_i)f_i=0\). The finite analytic dependence gives \(\|F_H(s)-F_H(0)\|\le C_{N,r,H}|s|\) near zero. Equation (4) then gives
\[
         \|f_i^{(\ne0)}\|\le C_{N,r,H}|s_i|.
 \tag{6}
\]
Similarly each \(\|f_{i,j}^{(\ne0)}\|=O_{N,r,q}(|s_i|)\) since \(\mathscr Q(s)^j=\mathscr D^j+O_{N,r,q}(|s|)\) and \(\mathscr D^j\) preserves the k=0 fibre. This linear bound is important: simply taking norms of a small perturbation of a compression power would only give a square-root bound, insufficient for the following first-order limit.

Pass to a subsequence in the finite-dimensional space so \(f_i\to f_*\) of norm one supported at k=0, orthogonal to \(\Pi\). Then \(f_{i,j}\to f_j^0=\mathscr D^j f_*\) for every finite date. By (6), pass to a further joint subsequence so the scaled nonzero-base parts \(s_i^{-1} f_{i,j}^{(\ne0)}\) converge to vectors \(f_j^1\), all supported in \(G\setminus\{0\}\). We do **not** differentiate or assume a differentiable family of initial survivor vectors; their k=0 first differences are unnecessary. For each k≠0, expand one exact step and divide only its k component by \(s_i\):
\[
 (f_{j+1}^1)_k=(\mathscr D f_j^1)_k+
      i c_k(\mathscr C_k f_{j+1}^0)_k,\quad 0\le j<q.
 \tag{7}
\]
The source term is interpreted as zero if k is not in the original support. Indeed expansion of \(e^{is_i\mathscr A}\mathscr D f_{i,j}\) has first order \(is_i\mathscr A\mathscr D f_{i,j}\), with limit sourced entirely from its base-zero component; all other source terms vanish in the limit, because every \(\mathscr C_v\) is a fixed finite operator. In the first term the k≠0 fibre comes only from the nonzero-base previous vector. Here \(c_k \mathscr C_k f_{j+1}^0\) is wholly in base k by the exact total shift. Equation (7) holds in every outside base as well, where the corresponding scaled survivors are zero, because each genuine \(f_{i,j}\) remains in P.

Consider the full space-time characteristic through base \(a_0\) at a source date \(j+1=H\) or \(H+1\). Backward and forward bare exits for \(a_0\in G\) occur at distances \(b,f\) with \(1\le b,f\le H\), by §2. Along the characteristic at dates \(j+1+\ell\), \(-b\le\ell\le f\), the base labels are \(C^\ell a_0\). Its two endpoint dates lie in [0,q], and \(f^1\) there is zero because those labels are outside G. Since \(T_N>2H+1\), this segment contains no repeated visit to \(a_0\); since the **entire** orbit has only one native support point \(a_0\), its only source term from (7) is at the central date. In particular no contribution can arrive from another supported orbit, even if its base label is congruent in an adapted coordinate. Propagate (7) forward along this characteristic: all values from the backward exterior endpoint to just before the central date vanish, by homogeneous bare evolution. At the central date the value equals \(i c_{a_0}\mathscr C_{a_0} f_{j+1}^0\). Subsequent steps have no source and are unitary bare fibre maps, ending at the zero-valued forward exterior endpoint. Hence this central value is zero. As \(c_{a_0}\ne0\),
\[
 \mathscr C_{a_0}\mathscr D^H f_*=\mathscr C_{a_0}\mathscr D^{H+1}f_*=0 .
\]
Apply the same argument to the disjoint negative carrier orbit, whose unique source is \(-a_0\). Conjugating these four equations by the corresponding inverse bare powers yields
\[
 \mathscr C_{\pm C^{-H}a_0} f_*=
 \mathscr C_{\pm C^{-(H+1)}a_0} f_*=0 .
 \tag{8}
\]
There is no use of approximate cancellation between two orbit responses; each space-time segment was forced to have zero sole source by its own exterior endpoints.

The paired labels \(b_1=C^{-H}a_0, b_2=C^{-(H+1)}a_0\) have unit determinant modulo N. Their four ± Weyls generate the complex Lie algebra of all traceless matrices via commutators. To verify directly even for composite odd N: write any label as \(x b_1+y b_2\). Commuting with \(D_{\pm b_1}\) takes that label to \((x\pm1,y)\) with nonzero coefficient precisely if \(y\ne0\bmod N\), and commuting with \(D_{\pm b_2}\) takes it to \((x,y\pm1)\) with nonzero coefficient precisely if \(x\ne0\bmod N\). This follows from the raw Weyl commutation phase and unit determinant. The nonzero-label graph is connected: from any nonzero (x,y) with y≠0 first make x=1 by cyclic unit steps, then make y=1; if y=0 first make y=1 (x≠0). Steps are reversible and never touch (0,0). From the supplied generators reach (1,1) and then all nonzero labels. Each produced coefficient is nonzero and can be divided out in the complex Lie algebra. The nonidentity Weyls span traceless matrices exactly.

Collective \(\mathscr C_v\) under brackets represents these same matrix Lie brackets (operators on distinct tensor slots commute). Thus (8) implies every collective traceless matrix Lie differential annihilates each offset component of \(f_*\). In particular all collective Hermitian traceless Lie differentials annihilate it. Their exponentials generate simultaneous conjugations by arbitrary \(U(N)\) (the trace scalar acts trivially), so each offset component is in \(\mathcal I_r\). Such invariants have total label zero. Since \(f_*\) is supported at base k=0, only offset d=0 is possible. Thus \(f_*\in\Pi\), contradicting its unit norm and orthogonality to \(\Pi\). This proves (5). \(\square\)

## 4. Algebraic-time transfer to actual fixed physical strength

**Theorem.** Under the same masks and (3), for every nonzero real algebraic \(s_0\),
\[
 \boxed{\quad
   \big\|(P\mathscr Q(s_0)P)^{2H+1}
                   |_{\operatorname{ran}P\ominus\Pi}\big\|<1 .
 \quad}
 \tag{9}
\]
Consequently the finite extended compression has spectral radius strictly less than one away from \(\Pi\), and every physical chronological product (2) of length \(2H+1\) on the stated complement has norm strictly less than one, uniformly in the finite set of offsets for that N. This is at the literal \(s_0=N10^{-80}\), although this parameter is arbitrarily large as \(N\to\infty\). No perturbative-smallness assumption is applied at that value.

*Proof.* Let \(F(s)\) be the finite rectangular stacked leakage operator from \(E=\operatorname{ran}P\ominus\Pi\) into copies of \(\operatorname{ran}(I-P)\), with rows \((I-P)\mathscr Q(s)^j|_E,\ 1\le j\le q\). For real s, \(F(s)\) is injective iff no nonzero vector in E survives all q steps. This is equivalent to strict norm loss of the q-step contraction on E, by compactness of the unit sphere in finite dimension and the norm equality characterization used above.

In algebraic orthonormal bases all entries of \(\mathscr Q(s)\) are finite exponential polynomials with algebraic coefficients and real algebraic frequencies. Indeed the collective \(\mathscr A\) is a finite Hermitian algebraic-entry matrix with algebraic spectral projectors (finite product formula). Taking products, matrix powers, algebraic projections and the conjugate transpose at real s preserves this class; the conjugated expression is defined analytically by conjugating coefficients and changing the real frequency signs. Thus
\[
          D_F(s)=\det(F(s)^*F(s)|_E)
\]
for real s extends to a finite exponential polynomial in s with algebraic coefficients. By the small-real-s Proposition it has a strictly positive value at some \(s\ne0\), hence is not identically zero. Grouping identical frequencies and applying Lindemann--Weierstrass at any nonzero real algebraic \(s_0\) shows it cannot vanish there. At such s the Gram matrix is positive semidefinite by construction, so nonzero determinant means positive definite, i.e. F is injective. This proves (9). The decomposition into offset starting blocks is unitary orthogonal, and each target offset \(C^q d\) distinct, so the full norm is the maximum of the physical chronological block norms. The Haar copy in offset zero reduces each appropriate projection; no Haar exclusion is made on other offsets. \(\square\)

Equivalently, at each fixed \(N,r\) and algebraic \(s_0\ne0\), there is a strictly positive leakage singular value
\[
 \sigma_{N,r,s_0}=\inf_{\|f\|=1,f\in E}
 \left(\sum_{j=1}^{2H+1}\|(I-P)\mathscr Q(s_0)^j f\|^2\right)^{1/2}>0 .
\]
We do **not** give any useful lower bound for \(\sigma_{N,r,s_0}\), or for \(1-\|(P\mathscr Q(s_0)P)^{2H+1}|_E\|\). The determinant method is qualitative at the algebraic pin. In particular its natural rank witness is dimension-sized: the leakage Gram has dimension \(D_E=|G|N^{2r}-\dim\mathcal I_r\) (each base fibre has all possible internal total labels, one corresponding offset per total). If the A-eigenvalues are \(a_1,\ldots,a_N\), frequencies of the collective generator are integral charges in these eigenvalues with \(\ell^1\) size at most \(2r\). Entries of the j-step leakage matrix have charge norm at most \(2rj\); Gram entries have at most \(4rq\), and its determinant has at most \(4rqD_E\). Even crude counting permits \((8rqD_E+1)^N\) formal charge vectors before collection. This is not a fixed-size exponential polynomial, and we supply no effective pin bound from its coefficients or heights. The proof does not identify a uniform small minor or a constructive inverse-power metric at the physical pin. In particular nothing here gives the \(o(N/\log N)\)-clock half-contraction required for the conditional large-beta layer-cake power/trace readout. Tiling a block with its unknown strictly positive loss provides finite-N eventual contraction but without a usable uniform rate. The statement concerns coherent products, not dephased probabilities or individual nonzero Weyl columns; the proof uses the actual linearized survivor *subspace* and collective Lie algebra, then a full-rank Gram test.

## 5. Boundaries, earlier results and verification

- The isolated native \(Q=39\) support orbit and raw arithmetic are inherited from the exact all-clock Weyl escape source e7e8e689..., including its explicit prior-credit TRACE659 (actual uniform one-step dephased Weyl singular gap) and TRACE1281 (alternative total-zero one-step spectral gap). Here the observable is the full **coherent** chronological monitored product on tensor vectors, not the squared-modulus transition. The rank transfer uses the same standard qualitative algebraic exponential-polynomial mechanism as TRACE1164/FM010; no priority claimed for LW, spectral projectors, or elementary Weyl Lie generation.
- TRACE1317 gives a quantitative one-copy zero-centered broad monitored half-loss. We do not improve that one-copy quantitative result. The new scope is any fixed tensor degree and **all** translated moving offsets, showing exact strict loss at \(O(\log N)\) at each algebraic pin. TRACE1259 and TRACE1286 give native broad trapped packets/logarithmic near-unit survival and pseudospectral lower bounds, compatible with qualitative strict loss without a supplied quantitative lower bound. This proof neither contradicts these lower bounds nor reduces them to microscopic sector mixing.
- TRACE1603 and the layer-cake draft provide the exact finite physical interface and no-return cut geometry. Our finite masks are held fixed while varying auxiliary s solely for a rank witness; no weak-coupling asymptotic is transferred in norm to fixed physical \(\tau\).
- New candidate statement excludes exact unit-modulus coherent monitored eigenvectors and exact lossless finite blocks, not all near-unit resonances or broad eigenvalue crowding. Does not furnish uniform Heisenberg-time mixing, per-deck sector trace, determinant renewal estimate, original unmarked BGS, or new external mathematics beyond the inherited/grouped Lindemann--Weierstrass input.

**Finite replay targets:** exact no-wrap margin and forward/backward bare exits over representative finite boxes; isolated native carrier and opposite orbit, both consecutive space-time dates and exterior endpoint/no-repeat arithmetic; exact modular unit-pair Lie connectivity including composite moduli; finite linear-response recurrence controls. These check arithmetic and linear kernel constituents, not the full rank-transfer theorem or effective metric at the physical pin.
