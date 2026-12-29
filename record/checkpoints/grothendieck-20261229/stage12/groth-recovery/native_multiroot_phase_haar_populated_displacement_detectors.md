# Native joint orbit phases under arbitrary populated correlated multiroot displacement detectors

Use the all-odd original W6 coefficients at N<m<2N, b_X=|β_X|, z_X=β_X/b_X, D_m=Σ b_X², and G=Fix L^m. A nonnegative detector s on G^{k-1} defines the actual positive law
\[
  \mathbb P_s(X,\mathbf v)=s(\mathbf v)\prod_{i=0}^{k-1} b_{X+v_i}/Z_s,
 \qquad v_0=0,\qquad Z_s=\sum_{X,\mathbf v}s(\mathbf v)\prod_i b_{X+v_i}>0.
\]
The phases measured are exactly z_{X+v_i}, not newly drawn. Suppose
\[
              N D_m^{(k-1)/2}\|s\|_2/Z_s\to0                           \tag{1}
\]
in counting norm. The number k may grow; only finitely many phases at a time are tested. In particular for log(1+k)=o(m), D_m=1+O(e^-cm) implies D_m^{(k-1)/2}=1+o(1).

**Theorem.** Under (1), the phases of any selected fixed number of distinct root indices converge jointly to independent Haar variables, uniformly over the selected indices and jointly with arbitrary bounded tests of the **entire** displacement record. Equivalently for fixed d, the mean (under the displacement marginal of the actual positive law) discrepancy of the conditional d-angle law, against products of arbitrary circular arcs, tends to zero, uniformly in the chosen d indices. The arcs may be chosen separately for every displacement tuple; no density or regularity of s and no independence of actual roots is assumed. The condition (1) is a sufficient high-entropy/foreground criterion, not valid for all detector laws; e.g. exactly equal root labels have identical phases. The theorem covers phase differences too, by the torus character identities. This is weak/angular phase replacement, not total variation from an atomic law to a continuous torus measure and not a spectral-level conclusion.

**Proof.** Verify the hypothesis (1) of the general Fourier criterion 7a829a43074037dbaf23b4b42438ae7b67f0046ba2b756cd979af854c0b4dc29 with f_h(X)=b_X z_X^h and B_N=N. This step uses the actual integer plane-sector identity, not an unverified odd-dimension extrapolation. For any fixed h>0, TRACE1227 eqs. (2),(3),(4) supply an exact sector β_X^[h] of the *same* plane map at integer Q=hN, with
\[
 f_h(X)=c_{N,m,h}\,\beta_X^{[h]}\,
    \exp[i(h-h^{-1})h_N S_m b_{\rm sub}(X)](1+O_h(1/N)),
 \qquad |c_{N,m,h}|=1,\quad h_N=(2\pi N)^{-1},
\]
where b_sub is the genuine real continuous subprincipal potential, and the full auxiliary character cap is ≤Q for every integer Q. These exact even/odd comb and relative formula steps are also spelled out and independently reviewed in 68a6dd1aeb51cc60bb82ce6434d4d9f294035db2308816f7f6c8074ccf950e7c, §1–2. The ∼m/N² uniform error and true common leading positive modulus imply |β_X^[h]|/b_X=1+O_h(1/N).

Given δ>0 choose a fixed real trigonometric polynomial P approximating b_sub uniformly accurately enough (at each finitely many fixed h). Put g_h(X)=c β_X^[h] exp[i(h-h^-1)h_N S_m P(X)]. The uniform pointwise difference is ≤δ b_X for large N, since h_N m=O(1). The extra exponential has Wiener norm bounded by exp(C_h ||P||_A), uniform in N,m, as toral pullback along the integral map only relabels frequencies and restriction to G only merges them. Convolution against the true auxiliary full-character sup cap gives ||hat g_h||∞≤C_{h,δ}N. Negative h follows by conjugation, which also preserves character cap. Thus the abstract hypothesis is satisfied uniformly on every finite charge list; all harmonics, including even, are present. No assumption that the *single-orbit* subprincipal accumulated phase is o(1) has been made.

Apply the preceding abstract multiroot criterion. It gives integrated absolute value of each nontrivial selected phase Fourier coefficient conditional on the full displacement tuple: optimize the bounded displacement test by its complex sign in (2). All bounded data-dependent product arcs can be approximated uniformly by a fixed finite grid of product arcs followed by upper/lower trigonometric ramps in each coordinate, with Haar gap O_d(η). Finite sums of conditional harmonic absolute values tend to zero; then η↓0, exactly as for one relative phase in 68a6dd1a. This proves the claimed mean conditional d-dimensional arc discrepancy, which in turn gives joint substitution against fixed uniformly continuous angle tests and arbitrary discrete data. No absolute phase equidistribution conditional on *individual* sparse directions is inferred from this many-direction criterion. The carry theorem independently handles relative phases individually on sparse pairs, where (1) may fail.

**Interpretation.** The proof is a joint multi-displacement Parseval argument; in each nonzero character test one arbitrary nonzero harmonic can be selected as the base root, while all other factors enter exactly via their squared moduli. Thus neither the number of untested roots nor the size of the correlated displacement alphabet creates a group-cardinality penalty. It proves an actual phase-statistical universality of sufficiently populated orbit term distributions, not CUE for spectra or a trace-scale estimate of the full unmarked signed sum. No inference of the missing native −4/3 value follows.
