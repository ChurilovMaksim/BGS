# Actual repeated-mark trace-power Gaussian law and collective-calendar Fourier energy orthogonality

**Registry:** BGS-TRACE-1949. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Keep the literal odd-dimensional native \(U_N\) and elementary phase \(Z=W_{(0,1)}\). Fix any finite set \(J\subset\mathbb N_{>0}\) of trace powers, independent of N, and a clock d=d_N on a fixed positive Heisenberg band \(0<a\le d/N\le b<\infty\). Write \(e_N(t)=e^{2\pi it/N}\), \(b=(b_0,\ldots,b_{d-1})\in G=(\mathbb Z/N)^d\), and use the exact same marked product
\[
 Y(b)=(Z^{b_{d-1}}U_N)\cdots(Z^{b_0}U_N),\qquad T_j(b)=\operatorname{Tr}(Y(b)^j).
\]
All marks are uniform independent when sampling b. In particular these are powers of the **same** Y, and not j independent marked products. At the physical pin b=0 they become the original literal traces at different clocks jd.

**Main result.** The joint marked trace-power vector \((T_j)_{j\in J}\) converges in all fixed mixed moments and weakly to mutually independent circular complex Gaussians \(G_j\) with \(\mathbb E|G_j|^2=j\). Moreover the actual raw traceless collective-total-calendar coefficients
\[
 F_j(b)=|T_j(b)|^2-1=\sum_{c\in G} C_j(c)e_N(b\cdot c),\qquad
 C_j(c)=|G|^{-1}\sum_b F_j(b)e_N(-b\cdot c)                         \tag{1}
\]
satisfy, simultaneously for fixed j,k,
\[
 C_j(0)=j-1+o(1),\qquad
 \sum_{c\ne0} C_j(c)\overline{C_k(c)}=\mathbf1_{j=k}j^2+o(1).        \tag{2}
\]
Every individual nonzero c has \(|C_j(c)|\le N^{2j-1}\exp[-\gamma_j\lfloor(d-1)/2\rfloor/(\log N)^2]\). Thus the collective calendars excluding zero carry finite nonvanishing energy j², distributed over exponentially many actual records; the vectors for distinct original clocks jd and kd (same underlying d) are asymptotically orthogonal. All errors are uniform in the indicated band. These are positive energy and marked joint-law statements, not bounds on the coherent sum at the unmarked pin.

## 1. Exact balanced and unbalanced moment transfer with permutation boundary

Use the previously independently reviewed all-fixed-order balanced and unbalanced collective moment gaps, and the extension to all prescribed affine calendars. For integers \(p,q\ge0\), p+q≥1 fixed, let
\[
 R_{p,q}(Y)=Y^{\otimes p}\otimes\bar Y^{\otimes q},\quad W=R_{p,q}(U_N),\quad
 P_c=N^{-1}\sum_{m\bmod N}e_N(-cm)R_{p,q}(Z)^m.
\]
These P_c are exact spectral projections, rank \(N^{p+q-1}\). Finite Fourier orthogonality and independent chronological marks give the exact vector-moment Fourier coefficient
\[
 M_{p,q}(c)=|G|^{-1}\sum_b R_{p,q}(Y(b))e_N(-b\cdot c)
       =P_{c_{d-1}}W\cdots P_{c_0}W.                          \tag{3}
\]
For p=q=n, identify the physical representation with conjugation on End((C^N)^⊗n) via normalized vectorization. The permutation matrices \(R_\pi\), π∈S_n, span the full invariant space with orthogonal projector Π_n, dimension n! for N≥n (apply the maps to one standard tensor with n distinct labels). On this space every W and P_0 fixes, and P_c for c≠0 annihilates; their adjoints do so too. The actual all-affine triple gap from the maintained proof gives, uniformly over c,
\[
 \|M_{n,n}(c)-\mathbf1_{c=0}\Pi_n\|\le E_n(d,N)
      :=\exp[-\gamma_n\lfloor(d-1)/2\rfloor/(\log N)^2].         \tag{4}
\]
Here group the d−1 internal edges into adjacent pairs, as in the previously proved affine calendar bound. For p≠q the full norm is bounded by \(\rho_{p,q}^{\lfloor(d-1)/2\rfloor}\), \(\rho_{p,q}<1\), independent of c. All differences in (4), and all unbalanced M(c), have rank at most \(N^{p+q-1}\): their range is in the last affine projection, including the zero-calendar subtraction because Π_n lies in ran P_0. The statements remain true for d/(log N)^3→∞, with the displayed errors; the positive Heisenberg band is sufficient here.

For fixed nonnegative multiindices a=(a_j), h=(h_j) on J, let \(p=\sum j a_j\), \(q=\sum j h_j\). Choose a permutation σ of p slots with a_j cycles of length j, and τ of q slots with h_j such cycles. An empty tensor is one-dimensional, with its identity permutation. The elementary identity
\[
 \operatorname{Tr}(R_\sigma Y^{\otimes p})=\prod_{j\in J} (\operatorname{Tr}Y^j)^{a_j}
\]
holds because summing indices around each cycle contracts exactly one ordinary trace of its power; likewise on the conjugate side. Thus the Fourier coefficient of the entire mixed monomial \(H(b)=\prod_j T_j(b)^{a_j}\overline{T_j(b)}^{h_j}\) is
\[
 \widehat H(c)=\operatorname{Tr}[(R_\sigma\otimes\bar R_\tau)M_{p,q}(c)].    \tag{5}
\]
The terminal permutation is unitary, so the trace error after insertion is at most the above rank times operator norm bounds; no independence of Y's powers is being assumed. When p=q=n≥1 the inserted unitary acts on vectorized operators as \(X\mapsto R_\sigma X R_\tau^*\). It preserves the permutation span and on its independent basis sends \(R_\pi\) to \(R_{\sigma\pi\tau^{-1}}\). Its trace there is the **integer number** of π such that σπ=πτ, even though the permutation basis is not orthonormal. This number is zero if the cycle types differ, because conjugation preserves all cycle counts. If they agree it equals the size of the centralizer of either permutation: each of the a_j cycles of length j can be bijected to its target cycle in a_j! ways, independently rotated in j ways, and the resulting mapping of all labels is uniquely determined and conjugates the permutations. Consequently
\[
 \operatorname{Tr}[(R_\sigma\otimes\bar R_\tau)\Pi_n]
      =\mathbf1_{a=h}\prod_j j^{a_j}a_j!.                   \tag{6}
\]
For p≠q the limiting coefficient is zero, which is also the right side (a=h implies p=q). The p=q=0 monomial is identically 1 and has the usual delta Fourier coefficients. Combining (3)–(6), the **zero coefficient** of every monomial equals the Gaussian mixed moment in (6) with error at most \(N^{p+q-1} E_{p}(d,N)\) if p=q≥1, or \(N^{p+q-1}\rho_{p,q}^{\lfloor(d-1)/2\rfloor}\) if p≠q. Every **nonzero coefficient** obeys the corresponding error bound with zero main term. For fixed linear combinations (polynomials in T_j and their conjugates), the same conclusion follows by finite triangle inequality with constants depending on the polynomial. These explicit moment formulas derive from the actual permutation-span identities, not from an assumed Haar trace-power approximation or new external random-matrix result.

The target Gaussian variables with densities \((\pi j)^{-1}\exp(-|z|^2/j)\) have exactly (6) by elementary polar integration and independence. Tightness of the joint marked vector follows from its bounded second moments. Uniform bounds on higher mixed or total even moments ensure uniform integrability of each fixed polynomial through every subsequential weak limit. For any real linear combination of real and imaginary parts, the limiting moments equal the corresponding real centered normal moments. Taylor expansion of its characteristic function through order 2k−1 has absolute expected remainder bounded by \(|t|^{2k}\mathbb E|X|^{2k}/(2k)!=(t^2\sigma^2/2)^k/k!\to0\), with σ² its target variance. Hence all real linear projections have the target normal characteristic functions, which identifies the multivariate law. This proves joint weak convergence along every clock sequence in the band.

The same proof also gives the joint moment and weak law for the uniform linearly conditioned mark ensemble (TRACE1939): for a surjective linear map Λ:G→(Z/N)^k and target t, the normalized fiber indicator expands over N^k distinct characters. Only the trivial character has zero calendar since Λ^T is injective (surjectivity argument valid over composite N). Inserting (5) for each character bounds every fixed monomial's error by N^k times the previous bound. Therefore k=o(d/(log N)^3), d/(log N)^3→∞ still suffices for all joint trace-power moments and their weak law. For the nonuniform sparse minorized ensemble use instead the operator estimates of TRACE1940 and TRACE1941, with the same terminal permutation as in (5). In the unconditioned sparse case the fixed monomial error is at most \(N^{p+q}\exp(-g_{p,q,N}S/12)\); after an attainable affine conditioning event with true probability \(p_t>0\), it is at most \(N^{p+q}p_t^{-1}\exp(-g_{p,q,N}S/12)\). Here \(S\) is the sum of minimum minorization probabilities over the disjoint deterministic triples in those theorems, and \(g_{p,q,N}\) has their balanced or unbalanced rate. Full dimension is used; there is no hard-projector rank reduction and no assumption of uniform sparse fiber probability. Their stated budget conditions therefore also give every fixed joint trace-power moment and the same weak law. For the energy theorem below we use uniform unconditioned marks only.

## 2. Identification with the exact native folded raw calendar

Let K be the traceless physical operator Hilbert space, and \(Q=\operatorname{Ad}(U_N)|_K\). The actual one-coordinate offset projector \(P_h^{(1)}|_K\) selects the adjoint character e_N(bh) under conjugation by Z^b. For r aligned equal-length d blocks, the pure affine total projector on K^⊗r is exactly
\[
 P_{r,c_t}^{\rm tot}|_{K^{\otimes r}}
       =\sum_{h_1+\cdots+h_r=c_t}\bigotimes_{i=1}^r P_{h_i}^{(1)}|_K .
\]
This is the orthogonal spectral decomposition of the tensor phase operator, not a reconstruction from squared moduli. Define the r-cycle replica permutation S_r on K^⊗r. The exact trace-power/replica trace identity gives
\[
 \operatorname{Tr}_K[((\operatorname{Ad}Y)|_K)^r]
   =\operatorname{Tr}_{K^{\otimes r}}[S_r((\operatorname{Ad}Y)|_K)^{\otimes r}]
   = |\operatorname{Tr}Y^r|^2-1 .                          \tag{7}
\]
The first equality uses the ordinary trace of the r-th operator power on the left. The second uses adjoint multiplicativity and the full adjoint trace \(|\operatorname{Tr}Y^r|^2\), subtracting its exact scalar line which is fixed by all adjoints. Expanding the r-copy marked factors in their affine projectors, or applying (3) with the invariant K^⊗r restriction and replica trace boundary, shows that C_r(c) from (1) is precisely
\[
 C_r(c)=\operatorname{Tr}_{K^{\otimes r}}\!\left[
   S_r\,P_{r,c_{d-1}}^{\rm tot}Q^{\otimes r}\cdots P_{r,c_0}^{\rm tot}Q^{\otimes r}
 \right].                                                  \tag{8}
\]
Chronologically unfold the replica cycle as r consecutive blocks of length d: each terminal index of one block is identified with the initial index of the next, precisely the one-copy cyclic trace. The product of column phase characters is e_N(b_t∑_i h_{i,t}), giving (8). This is the actual raw single-copy chronological traceless score at clock rd with the prescribed aligned total calendar c and no free seams. Either consistent choice of replica-cycle orientation just orders the identical block factors cyclically and gives the same trace; if a raw convention uses the opposite offset sign, both c and the Fourier convention are reversed simultaneously. The full End score adds only 1 at c=0. In particular \(F_r(0)=|\operatorname{Tr}U_N^{rd}|^2-1=\sum_c C_r(c)\) is the true unmarked coherent sum.

The zero and nonzero estimates can now be read from (5) with a_r=h_r=1 and other degrees zero, subtracting delta_{c=0}; the main term in (6) is r, not r!. It is the centralizer of a single r-cycle (or equivalently the r−1 nonidentity rotations on the traceless folded permutation contribution plus scalar subtraction). Thus \(C_r(0)=r-1+O(N^{2r-1}E_r)\) and \(|C_r(c)|\le N^{2r-1}E_r\) for c≠0, with no error dependence on the location or frequency of nonzero residues.

## 3. Exact Parseval covariance and exponentially dispersed actual mass

For unconditioned uniform marks, finite Parseval gives
\[
 \sum_{c\ne0}C_r(c)\overline{C_s(c)}
   = \mathbb E[F_r(b)F_s(b)]-\mathbb E F_r(b)\mathbb E F_s(b).  \tag{9}
\]
F_r,F_s are real; also C_r(−c)=overline(C_r(c)) exactly. The mixed-moment formula applied to the two power intensities gives \(\mathbb E|T_r|^2|T_s|^2\to rs\) if r≠s (cycle type with two distinct lengths, centralizer size rs), and \(\mathbb E|T_r|^4\to2r^2\) if r=s (centralizer of two r-cycles). Subtracting product means proves (2). In particular full mass \(\sum_c |C_r(c)|^2=2r^2-2r+1+o(1)\). For r=s the underlying two-replica fourth moment uses the **same** mark vector again, not a product of expectations from independent marks. The error in (9) is bounded by a fixed polynomial in N times exp(−c_{r,s}d/(log N)^2), using the explicit fixed-order bounds and bounded means. For any fixed complex coefficients u_r, the nonzero-calendar energy of \(\sum_{r\in J}u_r C_r\) tends to \(\sum_r|u_r|^2 r^2\). Therefore the normalized nonzero-calendar vectors for different r become orthogonal despite using the same physical marks and same base block d. More generally, replacing F_r and F_s in (9) by any two fixed polynomials in the trace powers yields their covariance under the explicit independent Gaussian vector, with conjugation on the second polynomial. These are genuine Fourier energy inner products; no assertion about the complex-square sum without conjugation is being made.

Normalize the nonzero-calendar energy of one r by \(\mu_r(c)=|C_r(c)|^2/\sum_{a\ne0}|C_r(a)|^2\). For all sufficiently large N its denominator is at least r²/2. Uniformly in c≠0,
\[
 \max\mu_r(c)\le (2/r^2)N^{4r-2} E_r(d,N)^2 .              \tag{10}
\]
Consequently its min-entropy \(-\log\max\mu_r\), and hence its Shannon entropy (natural logs), are at least \(2\gamma_r\lfloor(d-1)/2\rfloor/(\log N)^2-(4r-2)\log N-\log(2/r^2)\). This is \(\Omega_r(d/(\log N)^2)\) in the indicated band. In particular any family S of nonzero total calendars, even chosen to maximize actual energy, of cardinality at most \(\exp(\gamma'_r d/(\log N)^2)\) for sufficiently small fixed γ'_r, carries exponentially vanishing normalized energy. At least exp(Ω_r(d/(log N)^2)) such calendars are required to carry any fixed positive portion of the total nonzero mass. The same conclusion holds for any fixed nontrivial linear combination above, using its strictly positive limiting energy and the minimum of the finitely many gap constants. For a fixed polynomial with nonconstant Gaussian limiting value the identical diffuse-energy argument uses its nonzero Gaussian variance and the individual coefficient bounds of §1.

**Scope.** The estimates evaluate actual phase-labelled raw energies and joint marked spectral trace powers at clocks rd for any fixed finite power list. They also show that calendar diffusion extends beyond one trace and remains orthogonal between distinct clock multiples. They do not prove cancellation upon summing all actual c, which has an exponentially larger label carrier of size N^d. The deterministic full original no-mark canonical V and full BGS/Sine₂ theorem remain open; the Gaussian law here is for the specified periodically repeated one-coordinate mark experiment only. No N-growing power list, arbitrary seam family, arbitrary marked product correlations, or unmarked limit is asserted.

Dependencies: exact chronological native TRACE1911, balanced and unbalanced collective monitor gaps TRACE1932/1933, uniform affine calendar gap TRACE1939 and sparse/conditioned extensions TRACE1940/1941. The original archival snapshots of TRACE1932, TRACE1933 and TRACE1939 have SHA-256 `521dd3c639272bc88105f23838234dab16a042ed190fe9eb662a03766e4d24ff`, `a8210660fd98169a4134571303d95aa6f1863b4ce792e510da7c75c88f510c4f`, and `a2eca0ca3462e5f00306853f370435ec3b8d19b6ed386ed2fb3dbc43b58f91aa`, respectively; these historical digests do not denote the subsequently integrated primary-source bytes. Elementary finite permutation, trace, Fourier, covariance and moment-determinacy identities only. Numerical and finite Lean kernels verify those constituent identities and normalization, not native semiclassical gap estimates or an unmarked theorem.
