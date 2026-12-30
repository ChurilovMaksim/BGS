# Prescribed synchronization and positive-frame barrier at the literal canonical band (working, unnumbered)

**Scope.** The actual plane bound (P), positive unrestricted square quotients, and composite support deletion of source SHA af044057061bfbc83d7c0e1ebf632f06b0704fe96cc282d6956919172038ac61 are accepted. I found no further signed estimate of the giant sector. The following exact obstruction explains why universal positive frame domination, permutation averaging, or linear reconstruction from the unrestricted coarse-constraint estimates alone does not close it. It is not a counterexample to the literal kicked unitary, nor a new equivalent criterion.

## 1. Exact feature occupancy obstruction, including almost-discrete prescribed constraints

For a fixed clock m in the canonical band 5N/4<=m<=7N/4 let X=[N]^m be rooted date words and P_x their equality partitions. Put
\[
 A_x=\prod_{t=0}^{m-1} U_{x_t,x_{t+1}},\quad x_m=x_0,
 \qquad f_\pi(x)=1\{\pi\preceq P_x\}.
\]
Thus p_m=sum_x A_x, and S_\pi=sum_x f_\pi(x)A_x is exactly the unrestricted quotient-cycle graph sum. Its known bound is
\[
 |S_\pi|\le D^m N^{-e(\pi)/2},\qquad e(\pi)=m-|\pi|.\tag{P}
\]
Prescribing a different synchronization permutation replaces f_\pi by f_{\sigma\pi}; this has the same deficit e. An arbitrary fixed two-shore alignment gives the exact unrestricted product S_{\sigma\pi}\overline{S_{\tau\pi}}. In particular S_\pi\overline{S_\pi} is nonnegative, represented by the rank-one positive kernel f_\pi f_\pi^*.

Choose q=m-N, s=2N-m and a uniform test distribution of date words with precisely q doubleton equality classes and s singleton classes. These use all N distinct labels; all such equality partitions (matchings of q disjoint date pairs) have the same number N! of actual label assignments. Denote the probability vector by b_x, not a physical trace amplitude. Then sum b_x=1.

For any fixed partition pi, if it has a block of size at least 3, or deficit e>q, its inclusion probability under b is zero. Otherwise it consists of e disjoint pairs and singleton dates, and exactly
\[
 a_\pi=\sum_x b_x f_\pi(x)
 = {\binom qe\over m!/[2^e e!(m-2e)!]}
 ={2^e(q)_e\over (m)_{2e}}
 =\prod_{t=q-e+1}^q {2t\over(s+2t)(s+2t-1)}.\tag{8}
\]
Here (d)_r means a falling factorial. The first equality follows by counting the e-pair submatchings of a uniform q-matching, and symmetry between all prescribed e-matchings. The test distribution is exactly invariant under all permutations of dates, including different fixed alignment permutations for the two shores.

For N>=8, s>=N/4>=2 and q<=3s. Since (s+2t)^2>=8st, each factor in (8) is at most [N(1−1/s)]^-1. Also
\[
 (1-1/s)^{-e}\le \exp[e/(s-1)]\le e^{6}.
\]
Consequently for every pi, every canonical m, all N>=8, and every prescribed alignment,
\[
 0\le a_{\sigma\pi}\le C N^{-e(\pi)},\qquad C=\exp(6).\tag{9}
\]
The zero-deficit identity constraint is included in (9). Every constraint with fewer than N blocks is identically zero under b, so the very coarse regime k<=lambda N<N has no information on this vector. Importantly (9) also applies to the near-top regime e<=m−N, where coarse constraints no longer have this elementary support obstruction.

### Positive kernels and exact coefficient reconstruction

Suppose one seeks a universal quadratic domination of the unmeasured coherent square using the known unrestricted positive constraints, for example
\[
 \mathbf1\mathbf1^*\preceq \sum_i w_i
 f_{\sigma_i\pi_i}f_{\sigma_i\pi_i}^*,
 \qquad w_i\ge0,\quad e_i=e(\pi_i)\ge e_0.
\tag{10}
\]
Test (10) on b. By (9), 1<=C² sum_i w_i N^{-2e_i}, hence the bound obtained by inserting (P) has coefficient cost at least
\[
 \sum_i w_i N^{-e_i}\ge C^{-2} N^{e_0}.\tag{11}
\]
In particular the direct upper estimate D^{2m} sum_i w_i N^{-e_i} obtained this way cannot yield even a polynomial bound, much less the canonical Haar value. This applies to sums or averages with any number of prescribed permutations and any positive weights. If an external constant multiplies the right hand side of (10), absorb it into w_i.

Similarly, if one represents the constant kernel exactly by signed or complex coefficients on independently permuted unrestricted two-shore products,
\[
 \mathbf1\mathbf1^*=\sum_i c_i f_{\sigma_i\pi_i}f_{\tau_i\rho_i}^*,
 \quad e_i=e(\pi_i),\quad g_i=e(\rho_i),\quad e_i+g_i\ge L,
\]
the test on b and triangle inequality give
\[
 \sum_i |c_i|N^{-(e_i+g_i)/2}\ge C^{-2}N^{L/2}.\tag{12}
\]
This is the same cost as inserting (P) in each factor. For the one-shore linear reconstruction 1=sum_i c_i f_{\sigma_i\pi_i} with all e_i>=e_0, the corresponding cost is at least C^-1 N^{e_0/2}. This does not exclude using signs and further phase relations after reconstruction; it rules out closing such reconstruction by the individual (P) bounds.

There is an even more direct information obstruction allowing arbitrary positive Gram recombinations. The artificial amplitude vector
\[
 \widetilde A_x=(D^m/C)b_x
\]
satisfies every individual bound (P), even the e=0 identity bound, because (9) implies |sum f_pi \widetilde A|<=D^m N^{-e}<=D^m N^{-e/2}. It satisfies every (P)-based unrestricted product bound and exact Gram positivity, while its unmeasured square is D^{2m}/C². Thus no universal argument for arbitrary coherent word amplitudes based on these magnitudes and Gram positivity alone can yield a smaller bound. This vector is not claimed to come from a unitary; the proof only concerns a proposed operator/frame domination of diagonal equality constraints.

## 2. The test occupies the exact surviving giant, not a removed region

For any two independent b-sampled words x and y, with any prescribed relative alignment permutation, their synchronized composite equality is the intersection of two q-matchings. It has only singleton or doubleton classes. Since each physical shore uses all N labels, the composite support is always >=N. Thus the small composite support sector of af044 (lambda<1) is absent exactly.

Moreover let R=m-k_comp be the number of repeated composite dates. By summing over unordered date pairs and independence *of these artificial test words only*,
\[
 \mathbb E_b R={q^2\over\binom m2}=O(1).
\]
In particular any cutoff R>=h_N tending to infinity removes at most O(1/h_N) of this positive test mass. For r>=3 independent test shores the expectation of the simultaneous common repetition number is \(\binom m2(q/\binom m2)^r=O(N^{2-r})\). This calculation merely locates the test vector in the nearly-simple composite giant retained by the actual theorem; there is no corresponding independence assumption on native phases.

## 3. Actual unitary witness for insufficiency of the abstract inputs

There is also a unitary witness for the insufficiency of the abstract plane estimates and positivity: the *bare* (zero-kick) operator M_N on the same odd comb quotient, not the literal tau physical operator. The exact plane amplitude construction (exact_amplitude.md, SHA 491b18729aca4a2d36fd26463fe8c573d67883abcc515e70a3ddb057f7cd6db8) has G(0)=0, B_h(0)=1 and the same quadratic F0, prefactor and metaplectic comb. Thus the proof of (P) in source 951ab86fc4e115888e415f26a1316e928842f77f8477e5379415b395ca54b10f applies verbatim (the strip Hessian perturbation is zero), with some fixed D>1 and no larger constant needed in its displayed estimates. All prescribed synchronization products and exact composite support deletion then follow by the same algebra. Bare M_N is unitary, and all positive unrestricted squares hold exactly.

Nevertheless the prior bare revival calculation in coherent-global/direct-j2/checkpoint_exact_cancellation_attempt_20261230.md SHA e2be013e8c8c3a8cc7d9359386d2a93ddd19d483c54cc151c16bf39adf6a02cd gives N=41^n, L^5=[[3363,-4756],[-2378,3363]] congruent to I mod 41, hence L^(5*41^(n-1))=I mod N by binomial lifting. Exact metaplectic covariance plus finite Weyl irreducibility makes M_N^(5*41^(n-1)) scalar. Therefore at m_*=60N/41 in the canonical band, |Tr M_N^m_*|²=N², and
\[
 V_N^\mathrm{bare}\ge w(60/41)=19600/1681>8/3.
\]
The same bare note independently checks that the leading *selected matched* reference is 8/3 also at zero kick. This unitary witness does not disprove anything for literal nonzero tau, but shows that the new unrestricted constraints, their Gram positivity, unitarity, complete prescribed alignment averaging, and their abstract plane proof cannot alone force the canonical universality value. A successful new mechanism must use genuine nonzero-kick-specific phase information or a new estimate on the signed surviving giant. No such input was established in this attempt.
