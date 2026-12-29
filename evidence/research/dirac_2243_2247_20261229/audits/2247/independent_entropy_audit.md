# Independent audit of the native tensor mixed-entropy theorem

**PASS at the asserted analytical scope.** Reviewed frozen source
native_mixed_quantum_entropy_and_level_two_scar_count.md, SHA256
25eaf079d144f85d0da7fc1446e4ddd8467d59a989086071d5da87844a7f008f.
This is not approval of any changed source without a new comparison.

**1. Genuine operator class and per-column input.** Primary source:
S. Nonnenmacher, [Entropy of chaotic eigenstates](https://arxiv.org/pdf/1004.4964),
arXiv:1004.4964v1. Printed p.39, §5.2 example (3), eq. (5.5) gives the
smooth Hamiltonian exponential followed by the checkerboard linear
quantization; its logarithmic-time Egorov is Prop.40 (5.6).
The native checkerboard and fixed raw-to-ordinary torus Fourier signs
are covered as in TRACE1109 §1 (and the entropy application of TRACE1096
§2); no varying symbol or projective averaging is inserted. Prop.41
(5.8), printed p.40, controls arbitrary prescribed fixed logarithmic
time constants. The claimed Hilbert-Schmidt estimate does *not* follow
from its final operator norm by summing \(N\) trivial columns. However,
the actual proof supplies the required stronger input. Printed p.41,
between Lemmas 42–43, describes the full ONB \(f_j=U_N(\tilde\kappa)e_j\)
and a single chart cutoff \(L\) dominating the first letter. Lemma 43 and
the display before the final Cauchy–Schwarz argument on printed p.42
bound each propagated **localized** \(Lf_j\) by \(C J_\alpha^{-1/2}\).
Uniformity in the basis index is needed (and used) in the source's final
sum. Thus by Parseval it is \(TL\) that has Hilbert-Schmidt norm-squared
at most \(CN/J_\alpha\), since the columns are those of \(TL\) acting
on an actual full ONB; the vectors \(Lf_j\) themselves need not and
usually do not form an ONB. If the word convention strips the first
localizer, \(TP_{\alpha_0}=TLP_{\alpha_0}+O(N^{-\infty})\), and the
right factor costs bounded operator norm. If it is not stripped,
\(W=WL+O(N^{-\infty})\) follows directly from its first rightmost
localized letter. Omitting one initial coarse unstable factor costs a
fixed constant only. Microlocal residuals can be made superpolynomial,
which remains so after taking Hilbert-Schmidt norm and along these
logarithmic words (the eigenvalue bound on the coarse Jacobian is
polynomial here). Time-shift unitarity, product of fixed-order tensors and
complex conjugation with conjugated observables preserve all required norms.

**2. No chronology or measurement-sign defect.** Write the negative-history
product explicitly as \(B=P(-n)\cdots P(-1)\), positive half
\(A=P(n-1)\cdots P(0)\), with the corresponding labels and corrected
letters understood. Then \(AB^*=P(n-1)\cdots P(0)P^*(-1)\cdots P^*(-n)\).
All \(2n\) stages are one forward chronological history, including the
single time step through the center. Reversal of the *measurement order*
for the negative half is essential and is imposed in the source, not a
second independent forward word. Corrected adjoints can be replaced
by the original self-adjoint microlocal letters by telescoping
\(O(N^{-\infty})\), with bounded norms. Both short Kraus decompositions
are separately complete. The unnormalized trace overlap is exactly
\(\|AB^*\|_{\rm HS}^2\), with no division by \(N^k\).

**3. Weighted mixed entropy and semiclassical limits.** For
\(p_i=\operatorname{Tr}\rho E_i\), log compression gives a lower
bound on \(\log\sum_i p_i a_i E_i\), hence on its negative expectation
an upper bound by \(H(p)-\sum p_i\log a_i\). Gibbs and
Golden–Thompson then imply the proposed sum bound since the trace of
the product of the two positive mixtures is bounded by the maximum
weighted trace-overlap. This agrees with the trace (not operator norm)
mechanism of [Frank and Lieb](https://arxiv.org/pdf/1204.0825), proof
of the 2-space theorem pp.2–3. The single-outcome identity measurement
excludes simply putting \(+S(\rho)\) into the operator-norm EUP.
Regularizing the probability weights is harmless and does not change
the limit of the weighted product trace. Applying the genuine bounds
gives \(S(\rho)-k\log N-O(1)\). Dividing by \(2n\), with
\(n\sim(1-\epsilon)\log N/\Lambda\), gives the exact stated factor
\(\Lambda/2\) after \(\epsilon\downarrow0\).
The interior fixed block commutator uses the mid-date, so neither of
its two symbols exceeds the *single-sided half Ehrenfest* corridor;
fixed-order tensor products cost only constants. Removing a measured
letter uses the unital contractive channel; at each step the sum of
commutator errors costs the fixed number of letter types, not the
number of full histories. Approximate trace invariance permits the
uniform \(o(1)\) shift for the fixed block. Limits in \(N\), then
smoothing, then word length, then mesh are legitimate at fixed
partition, with null boundaries selected for the particular limit;
compact regularity of the unstable Jacobian and the generator property
give the integral and KS entropy. The limsup is taken along the
subsequence with the same Husimi limit.

**4. Level-two and graph consequences.** For a nonconvex closed bad set,
one cannot average an unrestricted bank and retain membership. Finite
covers by convex weak balls of radii tending to zero, with subpolynomial
cover size via diagonal subsequencing, preserve the exponent and give a
single limiting center in the closed set. An orthogonal subbank's
equal density matrix has entropy \(\log r\); the invariance defect is
at most twice the uniform vector residual, independent of phase, not
that residual times \(r\). This validates (3), including eventually empty
sets. Unique equilibrium area for \(-\log J^u\) is the standard
Bowen–Ruelle fact for the mixing, smooth area-preserving Anosov map and
its mixing product. For an invariant finite-fiber joining on the graph
part, the conditional entropy over the full base orbit has zero rate:
a uniformly finite initial-coordinate choice generates the full fiber
orbit. The marginals of this component and any positive-mass complement
are area by ergodicity and domination; affineness of invariant entropy
and subadditivity over marginals give (6). None of this counts
microscopic pairs without a phase-space constraint, nor proves local
Sine or a canonical plateau.

A numerical companion independently checks chronological trace/HS
identities for noncommuting, nonselfadjoint Kraus instruments, the
weighted finite entropy inequality for random unital effects and pure/
mixed input states, the genuine localized-column ONB factorization,
and a one-outcome counterexample to the false operator-norm version.
Those controls do not establish the analytic propagation or limits.
