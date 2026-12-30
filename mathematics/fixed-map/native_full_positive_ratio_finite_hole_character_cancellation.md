# Exact unmeasured finite-hole cancellation of the full positive determinant-ratio hierarchy

**Scope.** The following finite character identities are for the original common-origin **unmeasured** determinant-ratio observables, with no phase or spectral ensemble substitution. They apply in particular to the literal physical unitary at every odd N. The full one-ratio signed residual is exactly an antisymmetric two-clock weighted sum of the same two-hole characters as the pair statistic, and any fixed product of positive ratios has bounded excitation depth, independently of total Schur degree. This cancels every higher character sector globally before estimating amplitudes. The remaining native character sum is not evaluated, so neither the original unmatched estimate nor J2 is established. This is not a new unmeasured universality criterion.

## 1. Complete character expansion, exact finite depth at arbitrary Schur degree

Fix p positive interior ratios, with parameters 0<a_j<b_j, shifts s_j fixed, integer multiplicities represented by repeating factors. Let A_j=exp(-(b_j+a_j)/N), C_j=exp(-(b_j-a_j)/N), u_j=exp(2π i s_j/N). Define on |t|=1 the strictly positive Laurent rational symbol
\[
 \phi(t)=\prod_{j=1}^p
 \frac{(1-C_ju_jt)(1-C_j\bar u_j/t)}
      {(1-A_ju_jt)(1-A_j\bar u_j/t)}.
\]
The actual normalized common-origin product expectation is
\[
 Z(U)=e^{-2\sum a_j}\int_{|z|=1}\prod_{\alpha=1}^N\phi(z\lambda_\alpha)\,dz,
\]
where dz denotes normalized circle measure and lambda_alpha are the actual eigenvalues. Put S={0,...,N−1}; for any sorted N-set M of integers define the Weyl alternant quotient chi_M=Delta_M/Delta_S, extending by its symmetric Laurent character to all spectra including repetitions. The coefficient notation is phi(t)=sum_{r∈Z} phi_hat(r)t^r. Then the exact expansion is
\[
 Z(U)=e^{-2\sum a_j}
 \sum_{\substack{M\,\mathrm{sorted},\ |M|=N\\\sum M=\sum S}}
          \det[\widehat\phi(m_i-s_j)]_{i,j=1}^N\,\chi_M(U).\tag{1}
\]
Here s_j in the matrix denotes the integer sea exponent (not the probe shift). This is an elementary infinite Cauchy-Binet expansion: multiply the product of symbols by the sea alternant, expand each row lambda^s phi(lambda), and sort exponent lists, discarding repeats exactly. The sign of each sorting permutation is precisely included in the determinant of Fourier coefficients. Common origin multiplies chi_M by z^(sum M−sum S), so only the displayed balanced terms survive. All Laurent coefficient series at fixed N converge absolutely geometrically. The argument first applies when the eigenangles are distinct; the absolute character series justification below extends (1) by continuity. Equivalently (1) is the standard Toeplitz character minor identity, here derived directly.

The positive Fourier tail (r>=1) is in a recurrence space of dimension at most p: the symbol's poles outside the unit circle are at (A_j u_j)^-1, with repetitions producing r^q (A_j u_j)^r, 0<=q<multiplicity. To see the precise tail assertion use partial fractions of the rational symbol in t; it is bounded at 0 and infinity (all A_j,C_j>0). Terms with poles strictly inside the circle contribute only negative powers on its annulus, outside poles expand by derivatives of a geometric series, and the remaining constant contributes only r=0. Multiplication by a denominator can cancel poles but cannot increase the dimension. The negative tail has the analogous p-dimensional space from inside poles. For an exterior row m>=N, all arguments m−s are strictly positive; as s ranges across the fixed sea, a positive-tail term (m−s)^q alpha^(m−s) is in the span of s^j alpha^(−s), j≤q. Thus all upper exterior rows belong to one p-dimensional row space (regardless of exterior date); likewise lower rows m<0 lie in a space of dimension at most p. Consequently a nonzero minor in (1) has at most p exterior rows above the sea and at most p below it. A single exterior particle cannot be balanced (the unique hole has a different integer momentum), and nontrivial balanced eigencharacters therefore have
\[
              2\le l=|M\setminus S|=|S\setminus M|\le2p.\tag{2}
\]
This is **exact** for every N, no fixed-total-degree restriction, and not a statement only about a truncated Fourier factorial test. All higher excitation-depth characters of the full ratio hierarchy cancel before taking absolute values. The identity character coefficient is precisely the Haar expectation because nontrivial alternants are orthogonal to the sea (Haar Weyl density gives elementary Fourier orthogonality). For the actual native map this finite Haar reference is independently the limiting full projected primitive match of TRACE2464; that comparison does not imply the remaining character sum is small at U_N.

### Uniform coefficient and tail bounds

For fixed probe data, Fourier coefficients of each single factor satisfy phi_hat(r)=δ_(r,0)+E_r, |E_r|≤C/N exp(-c|r|/N). This follows from geometric expansion of the two ratios; the nonzero r coefficients have (A−C)(1−AC)/(1−A²) times A^(|r|−1) and phase u^r, and r=0 correction (A−C)^2/(1−A²) = O(1/N). The product of p such factors has the same bound, with new constants: write each as δ+E and use a smaller fixed decay c so the weighted l^1 norm of each E is bounded and its weighted l^infinity norm is O(1/N); convolution preserves the two bounds for each nonempty subproduct.

The sea Toeplitz matrix Θ=(phi_hat(i−j)) has Θ=I+E and uniform inverse norm. Indeed it is the Gram of monomials with positive weight phi, whose minimum is uniformly above zero (each factor's minimum modulus ratio is (1−C_j)/(1−A_j), bounded below for fixed radii). Its determinant is bounded by Hadamard, since each diagonal entry is 1+O(1/N). If rho is the exterior Fourier row indexed by m at distance d_m>=1 from S, then ||rho||_2≤C N^-1/2 exp(-c d_m/N), every entry is ≤C N^-1 exp(-c d_m/N), and every column of E has norm ≤C N^-1/2. From rho Θ^-1=rho−rho Θ^-1 E it follows that every entry of rho Θ^-1 is bounded by C N^-1 exp(-c d_m/N). Row-replacement determinant relative to Θ and a fixed l×l Leibniz sum give
\[
 |\det[\widehat\phi(m_i-s_j)]|
 \le C_p N^{-l}\exp[-c\,\sum_{m\in M\setminus S}d_m/N].\tag{3}
\]
For fixed N, the ordinary unitary character bound |chi_M(U)|≤dim M=Delta(M)/Delta(S) grows only polynomially in the exterior integers (Weyl character/dimension formula), so (3) gives uniform absolute convergence on all U(N), validating the repeated-root extension in (1). For the Haar centered norm, choose l holes in O(N^l) ways, signs of exterior integers finitely many ways, and l−1 of the exterior distances; the last is determined by neutrality. Summing exponential squared tails costs O(N^(l−1)); this overcounts harmlessly. Squaring (3) and using character orthogonality gives a total O(1/N) Haar variance, uniformly for the fixed positive multi-probe data. This is only a Haar norm, not a pointwise native estimate.

## 2. Exact one-ratio two-clock wedge coefficients

Use p=1, drop the irrelevant single shift, set A=e^{-(b+a)/N}, C=e^{-(b-a)/N}, x=AC, y=A/C. For M>n>=1, d=M−n in [1,N−1], define the signed complete separation block
\[
 E_{M,n}(U)=\sum_{\substack{0\le i\le N-1-d\\i+M\ge N,\ i-n<0}}
 \epsilon_{i,i+d}\,
 \chi_{(S\setminus\{i,i+d\})\cup\{i+M,i-n\}}(U),
\]
where epsilon sorts the original row list after replacing i by i+M and i+d by i−n. Empty blocks are zero. This parametrizes all neutral two-hole exterior states of (1) exactly once, since the high exterior u and ordered holes i<j give M=u−i, n=u−j and the low exterior is i−n by neutrality. It is the same signed secant block as in the repository's pair alternant identities (post_heisenberg_signed_minor_reduction.md and native_high_clock_exact_two_particle_hole_heat_and_cross_covariance.md), here with the exterior constraints at all clocks, including below N.

The **exact normalized full ratio** is
\[
 \boxed{\quad Z(U)-Z_{\rm CUE,N}
  = k_N\sum_{M>n>=1,\ M-n<N}
       E_{M,n}(U)(x^M y^n-y^M x^n),\qquad
 k_N=\frac{(A-C)^2(1-AC)^2}{AC(1-A^2)(1-C^2)}.\quad}\tag{4}
\]
Here Z_CUE,N=e^{-2a}[1+(A−C)^2(1−C^{2N})/((1−A²)(1−C²))] is exactly the known finite projected matched reference's Haar term. In particular N² k_N tends to 4 a² b²/(b²−a²). The clock wedge is also
\[
 x^M y^n-y^M x^n=(A^{2M}-A^{2n})
 \frac{\sinh((b-a)(M-n)/N)}{\sinh((b+a)(M-n)/N)} .
\tag{5}
\]
Thus every all-degree bosonic/fermionic ratio contribution to a nonconstant character is a single explicit smooth modulation of the pair secant, not a new high-excitation sector.

**Proof of constants and signs.** Let T=C/A, v0=(A−C)(1−AC)/(A(1−A²)). Geometric series give exactly phi_hat(r)=T δ_(r,0)+v0 A^|r|. Thus Θ=T I+v0 K_A where K_A(i,j)=A^|i−j|. For N>=2, direct multiplication verifies K_A^-1 is the tridiagonal matrix with endpoints 1, interior 1+A² and offdiag −A, divided by (1−A²); det K_A=(1−A²)^(N−1) by eliminating each previous row. Consequently
\[
 T K_A^{-1}+v_0 I=(1-A^2)^{-1}B_C
\]
with B_C tridiagonal, interior diagonal 1+C², endpoints 1+C²−AC, offdiag −C.

Put ν=C(C−A)/(1−C²), α=1+ν=(1−AC)/(1−C²). The principal leading j-minor of B_C with only its first endpoint, j=0,...,N−1, is D_j=α−ν C^{2j}, by initial values D_0=1,D_1=1+C²−AC and the two-step tridiagonal recurrence. The full determinant is
\[
 D=(1+C^2-AC)D_{N-1}-C^2D_{N-2}
 =\frac{(1-AC)^2-(C-A)^2 C^{2N}}{1-C^2}.
\]
In particular det Θ=D/(1−A²), giving the stated Haar reference. Cofactor expansion of the two boundary rows of B_C^-1 gives (B_C^-1)_(0,j)=C^j D_{N−1−j}/D and (B_C^-1)_(N−1,j)=C^(N−1−j)D_j/D (the tridiagonal path product and remaining principal minor). All denominators are nonzero by positivity of Θ.

For exterior u=i+M, v=i−n, the new upper Fourier row is v0 A^(u−N+1) times e_(N−1)^T K_A and the lower row is v0 A^(−v) times e_0^T K_A. Multiplying right by Θ^-1 gives the respective boundary inverse rows of B_C multiplied by v0(1−A²) and those powers of A. The 2×2 boundary minor on holes i and j=i+d, with upper row first, is
\[
 \begin{split}
 &C^{N-1}D^{-2}[C^dD_iD_{N-1-j}-C^{-d}D_jD_{N-1-i}]\\
 &=C^{N-1}D^{-2}(C^d-C^{-d})(\alpha^2-\nu^2 C^{2(N-1)}).
 \end{split}
\]
The mixed α ν terms cancel exactly because both products have the same exponents. Also α²−ν² C^{2(N−1)}=D/(1−C²). The replacement determinant equals det Θ times this minor times v0²(1−A²)² A^(u−v−N+1), with the sorting sign epsilon. As u−v=M+n, and e^-2a (C/A)^(N−1)=A/C, this simplifies to coefficient epsilon k_N A^(M+n)(C^d−C^-d). This is precisely (4), and (5) follows from the real radial definitions. No coefficient from another exterior sector remains.

## 3. Global cross-supertrace and precise limitation

There is a complementary cohomological check of the reflected seam. In the equal total occupation sector m on both shores of the boson/fermion Fock realization of det(I-CzU)/det(I-AzU) and its opposite shore, denote positive boson/fermion modes by a,f and negative by b,g. Their U-actions are fundamental and conjugate. For clarity write daggers for creation. The odd invariant cross creation operators q1=sum a_i†g_i† and q2=sum b_i†f_i† anticommute, including mixed adjoints, and satisfy {q1,q1†}=N+n_a−n_g, {q2,q2†}=N+n_b−n_f. These follow from the exact canonical boson and fermion (anti)commutation relations. Balance makes these two nonnegative integer values equal, h=N+m−n_f−n_g. The supercharges raise both m and the combined fermion count by one, hence preserve h. At h=0 there is just the joint boson vacuum and both full exterior seas, whose U-character is det U det U*=1, parity even, weight C^{2N}. At each h>0 normalized cross charges obey two-mode CAR, so their representation splits into the joint annihilator kernel tensor the four-dimensional exterior of two modes (construct basis by successive application of the normalized creation operators; CAR gives the inverse orthogonal splitting). Each creation adds the scalar weight AC and reverses parity. This explains the exact global factor (1−AC)^2 for the remaining cross-supertrace, not additional smallness by itself. Each fixed h is finite dimensional: m ranges between max(0,h−N) and h+N. Similarly the usual intra-shore Koszul charges each preserve m, change h by one, and have anticommutator m; their only joint cohomology is the vacuum m=0. Finite reflection interchanges m,h (since complementing fermion exponents swaps the effective total clock with N+m−sum fermion counts), consistent with the previously proved triangular seam.

The intra-shore and cross charges are **not independent quartets**: e.g. {sum a_i† f_i, q2}=sum a_i† b_i†, a nonzero bosonic pair creator. One cannot infer four independently normalized small factors on every harmonic vector or insert equality-of-occupied-subsets monitors without changing the trace. The exact coefficient calculation above exhibits the four scalar numerator differences (A−C)^2(1−AC)^2 but compensating radial denominators (1−A²)(1−C²). At microscopic fixed a,b, the net factor is only order N^-2, multiplied by a Θ(N³) family of signed character coefficients before geometric decay. Thus global supertrace cancels all higher sectors but does not by itself control the surviving literal values. The full edge-graph resummation TRACE2466–69 does not identify their bounded depth with small support components of the original coordinate graphs; even one high-arm hook may contain macroscopically many bosons. Applying the measured exterior exclusion gap to the full character product would omit these bosonic arms and the unmeasured transitions.

For example, the exact heat rate of each surviving character in (4) is Mn/N, by the pair alternant calculation. The smooth positive modulation in (5) does not reduce its signed sum to the existing unmodulated pair expectation. Indeed the ratio sinh(αh)/sinh(βh) for 0<α<β is a positive mixture of exp(−t h²) (Euler's product for sinh gives factors (α/β)^2+(1−(α/β)^2)/(1+(βh/(π k))²); finite products and their limiting probability Laplace transform). Separating exp(−t(M−n)²) leaves exp(+2tMn), a backward, not forward, heat multiplier. This observation is not used as a heat estimate. Neither the finite Haar norm in (3), auxiliary heat on these characters, nor native FM021 measured-sector contraction evaluates their values at the literal U_N. No full residual contraction, actual first positive ratio upper, pair L_N(s), or J2 limit follows.

**Classical context and credit.** The shifted Toeplitz-minor and unitary-character relation is classical: Daniel Bump and Persi Diaconis, *Toeplitz Minors*, JCTA 97 (2002), 252–271, [DOI](https://doi.org/10.1006/jcta.2001.3214), §2 Theorem 2/Eq. (2.4), printed pp.259–260 ([primary PDF](https://sites.math.washington.edu/~billey/classes/symmetric.functions/bump.diaconis.pdf)); David García-García and Miguel Tierz, *Toeplitz minors and specializations of skew Schur polynomials*, JCTA 172 (2020), 105201, [arXiv:1706.02574v3](https://arxiv.org/abs/1706.02574v3), [DOI](https://doi.org/10.1016/j.jcta.2019.105201). Their general Toeplitz/symmetric-function relations are prior framework, not the native estimate. We supply the finite alternant proof and the specific rational-tail microscopic depth/coefficient calculation in full. No first-ever claim for the classical Toeplitz representation, Hodge pairing, or symmetric-function identities.
