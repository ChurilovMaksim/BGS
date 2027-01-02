# Polynomial approximate physical Bloch tomography of the complete native macroscopic flight sector

At the literal fixed coupling, the complete critical Half and, more generally, the original **once-counted** macroscopic mutual-flight sector with any fixed positive duration fraction can be estimated to any prescribed inverse-power absolute accuracy by only polynomially many complex physical Bloch-return observations. This contrasts with exact algebraic reconstruction across the exponentially large full periodic character group. It is an approximate observation theorem, not an estimate of the target signed value. The randomness samples **measurement characters** and calendar labels; no original orbit phase or native quantum input is randomized. Exponents are deliberately crude. The result uses the actual signed macroscopic overbooking theorem, not a probability bound or an absolute mass deletion.

## 1. Physical Fourier readout and bounded importance sampling

Take \(N=41^n\), \(m\in[5N/4,7N/4]\), \(L=S^{-1}\), \(G_m=\operatorname{Fix}L^m\) and its actual native W6 coefficients \(\beta_x\) at the literal coupling. Write
\[
 P_\chi=\sum_{x\in G_m}\beta_x\chi(x),\qquad \chi\in\widehat G_m .
\]
These are the calibrated complex all-character physical return traces (TRACE625/W1/W6, with the original deck phases retained). In the actual finite all-twist representation they are read from the true \(m\)-step Bloch-return matrix; the known common phase normalization is part of this readout. The all-character cap is \(|P_\chi|\le C N\). No moment/design replacement or assumption on their relative phases is made, and the proof is not an efficient algorithm if only the single untwisted matrix or absolute Bloch intensities are accessible.

For a complex function \(H\) on \(G_m^2\), suppose one can sample a pair of characters \((\chi,\eta)\) and a complex weight \(Z\), with
\[
         H(x,y)=\mathbb E[Z\chi(x)\overline{\eta(y)}],
                           \qquad |Z|\le K .
\tag{1}
\]
Then the exact signed weighted pair sum
\[
         S(H)=\sum_{x,y}\beta_x\overline{\beta_y} H(x,y)
                =\mathbb E[Z P_\chi\overline{P_\eta}]
\tag{2}
\]
has a sample bounded by \(C^2K N^2\). Independently sampling (1) and averaging (2) estimates the complex \(S(H)\) to absolute error \(e>0\) with probability at least \(1-\eta_0\) using \(O(K^2N^4 e^{-2}\log(2/\eta_0))\) observations, by applying real bounded-variable Hoeffding separately to both coordinates. This is purely a finite signed identity. If \(|P_\chi|\), \(|P_\eta|\) are measured with uniform error \(\delta\le1\) (including phase), their sample-product error is at most \(C K N\delta\); an additional error \(\delta_Z\) in the weight costs at most \(C N^2\delta_Z\). Thus polynomially small absolute observation errors suffice for polynomial accuracy whenever \(K\) is polynomial.

## 2. Efficient pre-alias sampler for a true maximal hard flag

The polynomial normalized Wiener bound for one clean cylinder is already proved in maintained physical_logarithmic_blank_winding_suppression_2026-12-04.md (blob 114abfe8, §5–6, exact clean-cylinder Fourier expansion), and the maximal-flag use in Neumann 31188025 §2. We give an explicit sampler for that expansion rather than simply asserting access to all its exponentially many Fourier coefficients.

For \(D=|\det(L^m-I)|\), every group point has centered coordinates \(n_i/D\) with integers \(n_i\in[-D/2,D/2)\). The binary length of \(D\) and of entries of \(L^j\) for \(|j|\le m+1\) is \(O(m)\). An unreduced row test \(a\cdot n\in[-D/2,D/2)\), \(a\) an actual integer row of \(L^j\), is exactly a modular interval test on an auxiliary cyclic group of modulus integer \(Q>4D(1+|a_1|+|a_2|)\). No row-score alias or lost winding occurs. Its normalized interval Fourier coefficients \(c_t=Q^{-1}\sum_{s\in I}\exp(-2\pi i ts/Q)\) are explicit finite geometric sums. They obey
\[
             |c_t|\le C/(1+\operatorname{dist}(t,Q\mathbb Z)).
\tag{3}
\]
Use a proposal formed by choosing uniformly among the nonempty dyadic distance shells about zero (including the singleton zero), then uniformly among integers in that shell. Its per-index probability \(p(t)\) dominates \(c/[(1+\log Q)(1+\operatorname{dist}(t,Q\mathbb Z))]\). Thus \(|c_t/p(t)|\le C(1+\log Q)\). Both the shell and integer can be sampled by random bits and rejection with expected polynomial-in-\(\log Q\) cost.

The auxiliary character pulled to centered \(n\) gives two one-dimensional fractional waves; for one coordinate it is \(\exp(2\pi i \theta n/D)\) with rational \(\theta=t a_i D/Q\) (modulo \(D\) allowed). Its **ordinary** finite \(D\)-grid Fourier coefficient at index \(u\) is the explicit finite geometric sum of \(\exp(2\pi i(\theta-u)n/D)\) over the centered \(D\) residues. Its modulus is bounded by
\[
      C/(1+\operatorname{dist}(u-u_0,D\mathbb Z)),
\]
where \(u_0\) is an integer nearest to \(\theta\) modulo \(D\): this follows from the geometric denominator \(\sin(\pi(\theta-u)/D)\), using the trivial one bound near the closest integer. The same dyadic proposal centered at \(u_0\) gives importance weight bounded by \(C(1+\log D)\). Sample these two indices independently conditional on \(t\), and multiply the three importance weights. This is exactly an identity of the form (1) for the row test, using an ordinary character of the ambient \(D\)-grid; its weight bound is
\[
                C(1+\log Q)(1+\log D)^2=O(m^3).
\]
Restrict it to \(G_m\); ordinary characters restrict to ordinary group characters, without evaluating any aggregate Fourier coefficients after aliasing. In particular there is no need to enumerate an exponential-sized list.

For a clean \(\ell\)-edge interval the lift at its starting point is centered. Its physical endpoint \(L^\ell v\) must lie in the same half-open square. This alone is sufficient by the true hyperbolic sine interpolation of the intermediate real lifts, which writes each strict intermediate point as positive weights of the endpoints with sum strictly less than one. This includes the hard face convention. Thus the clean guard is a product of two row tests; its sampled weight is \(O(m^6)\). To read a genuine maximal flag also insist that the preceding and the following edge are unclean, by the two original adjacent failure tests on the same unreduced lift, at dates \(-1\) and \(\ell+1\). These are complements of conjunctions of two row tests. A complement \(1-H_0\) is sampled by a fair coin choosing weight \(2\) at the trivial character or weight \(-2Z_0\) at the sampled character of \(H_0\). Products of masks use independent samples and their character products. This gives one actual maximal-flag weight \(O(m^{18})\), including the exact half-open boundary and entering/exiting failures. An identically zero displacement does not pass those failures. For a prescribed relative offset \(a\) and start \(i\), pull back the sampled group character along the exact homomorphism
\[
              (x,y)\longmapsto L^i(x-L^a y);
\]
it becomes \(\chi(x)\overline{\eta(y)}\) with explicitly computable characters. No nonlinear physical phase is approximated by a bare action in this mask sampling step.

All shell endpoints, nearest integer centers and matrix powers have polynomial bit length in \(m\). The proposal is rational and nonzero; its complex weights are ratios of explicit geometric sums and probabilities, not a hidden oracle for modified sorted Fourier coefficients. They may be evaluated to any polynomially small absolute tolerance with a polynomial number of bit operations in \(m,\log(1/\delta_Z)\) using rational arguments and high-precision elementary roots of unity: the smallest nonzero geometric denominators in these expressions have inverse at most \(\exp(O(m))\) (rational denominator at most a fixed product of the above moduli); handle exact zero denominators by the finite-sum limiting value. Thus extra \(O(m)\) guard bits suffice per fixed product. This last assertion concerns the classical mask sampler, not the physical cost or conditioning of measuring the actual complex Bloch traces.

## 3. The full once-counted sector for any fixed macroscopic detection scale

Fix any \(0<\rho<1\). Let \(C(x,y)\) be the number of original genuine maximal flags with duration at least \(\lceil\rho m\rceil\), counting all relative offsets and starts. There are at most \(m^3\) candidate labels. The actual once-counted sector uses the mask \({\bf1}_{C>0}\), with **both primitive and distinct-geometry restrictions** on the two roots. They can be included exactly in our estimator: the primitive indicator is the divisor-Möbius sum of subgroup indicators \(1_{G_a}\) on \(G_m\), \(a\mid m\). Each subgroup indicator is a uniform character average over its annihilator. On a pair of primitive roots, the same-geometry indicator is the sum of the \(m\) disjoint graph indicators \(1_{x=L^j y}\), each again a uniform character average over its annihilator on the product group. The graphs are disjoint on the primitive pair support because least period is \(m\). Muliplying two primitive masks by one minus this graph sum imposes exactly the distinct-geometry restriction. Their samplers cost only polynomial extra factors; Smith normal form of the explicitly given lattice subgroup/graph on the ambient grid supplies its annihilator and permits uniform characters with polynomial bit length. Alternatively the published near-half proper/same-geometric smallness can replace these exact indicators where its specific scope is satisfied; it is not needed for this arbitrary fixed-\(\rho\) identity. No radical exclusion is imposed below (the optional prunings in the overbooking source are separate).

Choose a fixed integer \(J\ge2/\rho\). Truncate the **exact Boolean inclusion-exclusion** at order \(J\):
\[
       B_J(C)=\sum_{j=1}^J(-1)^{j+1}\binom Cj.
\tag{4}
\]
This equals \({\bf1}_{C>0}\) whenever \(C\le J\), and the absolute remainder is bounded by \(C_\rho m^{3J}\) otherwise. Its support is a bounded-function mark of the entire actual \(\rho\)-register with at least \(J+1\) flags, hence total flag duration at least \((1+\gamma)m\) for some fixed \(\gamma>0\), since \((J+1)\rho>1\). Apply Neumann's full macroscopic signed overbooking theorem d2cb7525 (exact source native_all_scale_macroscopic_overbooking_by_joint_template_arrangements.md, § theorem, on distinct primitive roots). It gives an exponentially small **signed** error after this polynomial mask normalization. Thus the actual once-counted native overlap subtotal equals the signed pair sum of (4) and the exact primitive/distinct masks to arbitrarily small inverse-power accuracy. This includes the genuine critical half even where different offsets or maximal runs coexist; unlike a two-offset replacement at a general macroscopic threshold, (4) counts flag labels with the exact union identity and uses the proven high-load support deletion.

There are at most \(m^{3J}\) products in (4), each consisting of at most the fixed \(J\) original maximal guards. Obtain an importance sample of their sum by choosing a term order uniformly (one may also weight by the term count), choosing that many distinct candidate labels uniformly, and multiplying by their known number, the inclusion-exclusion sign and the product of the independent flag weights. The multiplicative primitive/distinct samplers add only polynomial costs. Hence \(K=m^{O_\rho(1)}\) in (1). From (2), for every fixed \(M_0\) and failure tolerance \(\eta_0\), polynomially many true complex Bloch return observations \(N^{O_{\rho,M_0}(1)}\log(2/\eta_0)\) suffice to estimate the full overlap subtotal to error \(N^{-M_0}\). This holds uniformly over the physical clocks in the canonical band; union-bound a separate run over its \(O(N)\) clocks, or directly sample the clock weighted sum with its polynomial normalization. In particular, relative to the exactly specified root-pair convention, the canonical signed overlap contribution and its signed complement are observable with polynomial approximate query cost: the latter is simply the pair sum of the primitive/distinct mask alone minus the overlap estimate, using the same sampler for that mask. If desired the established positive full nonzero-radical deletion at every reroot changes the prescribed subtotals by a superpolynomially small error on this canonical band (TRACE1958(5), at its literal coupling scope); this is not obtained by Fourier estimation of an exponentially long conjunction. The critical Half-specific rank-one seam formula offers an alternative simplification but is not assumed to evaluate its true magnitude.

The output is a polynomial-cost **approximate diagnostic** with possibly very large fixed exponents, not a claim that the literal dimensions are practically accessible or that polynomially many exact scalar traces determine the hidden sector algebraically. It is compatible with the exact closed-observatory/conductor obstructions and exact finite Fourier recovery of the companion signed work. It uses additional true twisted Bloch probes, not the original closed eigenvalues alone. Neither accurate observation in a finite dimension nor the possibility of such an estimator proves the asymptotic unheated Sine₂ or the canonical signed compensation.


## 4. The entire original complementary signed sector, including nonprimitive data

In the previously used convention \(R_m=P_m-D_m-B_m\), \(P_m=|\operatorname{Tr}U_N^m|^2\) is the original full intensity, \(D_m\) is the entire same-geometric pair contribution, and \(B_m\) is the indicated once-counted distinctly primitive macroscopic overlap contribution. The theorem estimates \(B_m\) at any fixed detection fraction. The same \(R_m\), without absorbing any imprimitive distinct pairs into an unspecified error, is also approximable to polynomial accuracy. In fact \(P_m=|P_0|^2\) is one exact untwisted complex return in the W6 convention. For the entire same-geometric mask on full roots use
\[
  H_D(x,y)=\sum_{e\mid m}
       {\bf1}_{\operatorname{per}_L(x)=e}
           \sum_{j=0}^{e-1}{\bf1}_{y=L^j x}.
\]
The inner graph events are disjoint at an \(x\) of least period \(e\), and every orbit mate appears exactly once. The period selector is \(\sum_{a\mid e}\mu(e/a){\bf1}_{G_a}(x)\), each term a uniform annihilator-character average as before. Thus this full same-geometric mask has an elementary polynomial-weight sampler on the same physical character group, and (2) estimates \(D_m\). Combine these three estimates with their exact signs and allocate their error budgets separately. This covers the actual full complementary signed sector used in the smooth quadratic-null clock diagnosis, not merely the complement inside a chosen primitive subset. It does not impose a target \(-4/3\), prove the actual sign, or overcome the remaining asymptotic quantitative issue.
