# Exact microscopic gap and close-pair plateau at a physical Pell dimension

**Claim ID:** `BGS-TRACE-376`

**Finite, original coupling.** Use the [literal symbol and quantization](fixed_map_resolvent_frontier.md), \(\tau_*=10^{-80}\), and \((1+\sqrt2)^r=h_r+v_r\sqrt2\). At \(r=105\),
\[
 N=h_{105}=7769927470067109254612252866121474934193.
\]
Order all eigenangles of \(U_N(\tau_*)\) cyclically with multiplicities; unfold the circumference to \(N\), so the mean gap is one. **Exactly 105** forward nearest-neighbor gaps lie in \((N/105-0.322,N/105+0.322)\). All other \(N-105\) are smaller than \(0.322\). More generally choose any integer \(1\le b\le 10^{37}\). Of the \(N\) forward distances to the \(b\)-th successor, **exactly \(105 b\)** lie in that same long-gap interval and all \(N-105 b\) others are smaller than \(0.322\). The assertion does not identify any individual eigenangle or assume simplicity.

At every radius \(0.322\le R\le N/105-0.322\), the number of ordered pairs of *distinct labels* at shortest circular unfolded distance at most \(R\) is the same integer,
\[
 574969265620033037922004182268395934075941192986320925646683998848949386546960.
\]
This includes the microscopic radius \(R=1\) and excludes each label's own diagonal, not every zero-distance coincidence. It is an exact count for one extremely large but **finite** dimension, not an asymptotic fixed-coupling obstruction. Earlier work [already proves the covering mechanism](pell_microscopic_window.md) and stronger finite failures for other observables at larger Pell dimensions; the specific gap hierarchy and close-pair count here are consequences of that mechanism.

**Geometry.** Write \(t=N\tau_*\), and rotate \(M_N\) by a scalar to normalize its \(105\)-th power. Exact Weyl covariance puts the bare spectrum on the 105-clock. Along the path \(e^{iuA_N}M_N\), \(0\le u\le t\), each eigenphase lies within angular distance \(t\|A_N\|\) of a clock angle, as proved in the covering lemma linked above. Propagator continuity and disjointness of these fixed arcs preserve the number \(n_l\) of eigenvalues in each. Using the [maintained operator bound](pell_microscopic_window.md#1-the-covering-estimate) \(\|A_N\|<8/5\) and \(\pi>3\), their full diameter in mean-spacing units satisfies
\[
 D\le \frac{N}{2\pi}\,2t\|A_N\| < \frac{8N^2}{15\,10^{80}}<0.322 .
\]
Two points of one clock cluster are separated by an unfolded distance at most \(D\); two points of distinct clusters by more than \(N/105-0.322\). Between successive clusters the forward distance from any point in the first to any in the second differs from \(N/105\) by at most \(D\). The [bare rank estimate](pinned_abel_second_order.md) gives \(n_l\ge N/105-\max_{0<j<105}h_{\gcd(105,j)}=N/105-h_{35}>10^{37}\). Every cluster is therefore nonempty. For \(b\le\min_l n_l\), a run of \(b\) consecutive forward steps crosses at most one cluster boundary; each of the 105 boundaries occurs in exactly \(b\) such runs. This proves the gap count, including the wrap around the circle.

**Arithmetic for pairs.** At the stated radii, all and only within-cluster pairs contribute. Their count is \(\sum_l n_l^2-N\). Fourier orthogonality on the clock and the exact fixed Weyl kernel give
\[
 \sum_l n_l^2=\frac1{105}\sum_{j=0}^{104}|\operatorname{Tr}M_N^j|^2
  =\frac{N^2+\sum_{j=1}^{104}h_{\gcd(105,j)}^2}{105}.
\]
The finite sum is \(311363698976169246774959816\). Integer powering of the cat and direct Smith kernel counts provide an independent route; the accompanying Lean kernel checks the scalar input and integer output, not the spectral geometry. More generally the number of ordered \(k\)-tuples of distinct labels with *every* pair distance below one mean spacing is \(\sum_l(n_l)_k\), with falling factorials. The rank vector in the next section evaluates this count exactly, without a numerical eigensolve.

## The full rank vector and the entire finite Palm count law, without guessing Gauss phases

In fact every odd Pell modulus with \(r\ge3\) admits an exact permutation model for the *bare* clock. This is the split-coordinate idea already used for the transposed convention and prime odd indices in [the Pell Floquet normal form, §1](../pell/pell_floquet_normal_form.md); here no restriction on the odd index, modulus factorization, or coprimality with \(r\) is needed. Put \(c=2v_r\pmod N\); the negative-Pell equation gives \(c^2=2\pmod N\), so \(c,2c\) are units. The basis \((c,1),(-c,1)/(2c)\) has determinant one and diagonalizes the **literal** \(S\) as \(\operatorname{diag}(\lambda,\lambda^{-1})\), \(\lambda=3+2c\), \(\lambda^{-1}=3-2c\). For odd \(N\), the determinant-one basis change induces the unitary change of Weyl coordinates: linearly send the Weyl basis \(T(w)\) to \(T(Pw)\); this preserves products and star by the raw cocycle and hence is an inner star-automorphism of the full matrix algebra. Dilation \(Df(x)=f(\lambda^{-1}x)\) implements the displayed diagonal transport exactly. Irreducibility then makes the original \(M_N\) unitarily equivalent to \(\eta D\) for a single scalar \(\eta\), not one scalar per power.

The permutation \(D^j\) fixes \(\gcd(\lambda^j-1,N)\) residues. The two diagonal kernel factors of \(S^j-I\) have the same size, since \(\lambda^{-j}-1\) and \(\lambda^j-1\) are unit multiples. The Pell kernel formula therefore gives **positive traces** \(\mathrm{Tr}D^j=h_{\gcd(j,r)}\) including \(j=0\). In particular \(\eta=\mathrm{Tr}M_N\) since \(h_1=1\); the normalized level zero is thus fixed unambiguously, without any phase convention beyond the literal trace. The rank below belongs to the eigenvalue \((\mathrm{Tr}M_N)e^{2\pi i l/r}\). No phase evaluation is necessary for the gap or factorial counts. If the **raw angular origin** is wanted, the displayed kernel gives \(\eta=N^{-1/2}\sum_x e_N(-2^{-1}x^2)\). Since \(2^{-1}=c^{-2}\), substitution reduces this to the conjugate of the normalized ordinary quadratic Gauss sum. The odd-modulus formula [Demirci Akarsu and Marklof, eqs. (2.2)–(2.3), p. 5](https://arxiv.org/pdf/1207.1607#page=5) gives \(\eta=1\) for \(N\equiv1\pmod4\) and \(\eta=-i\) for \(N\equiv3\pmod4\). In particular \(h_{105}\equiv1\pmod8\), so the 105 raw clock levels here are exactly \(e^{2\pi i l/105}\).

For each \(d\mid r\) the number \(C_d\) of permutation cycles of least length \(d\) is uniquely determined by \(\sum_{e\mid d}e C_e=h_d\). A \(d\)-cycle contributes one copy of each \(d\)-th root; consequently
\[
 n_l=\sum_{d\mid r:\ (r/d)\mid l} C_d.
\]
At \(r=105\), this gives every rank and its multiplicity:

| \(g=\gcd(l,105)\) | Number of levels | Rank of each level |
|---:|---:|---:|
| 1 | 48 | 73999309238734373853450027177563493024 |
| 3 | 24 | 73999309238734373853450027534056443952 |
| 5 | 12 | 73999309238734373853450027177566093412 |
| 7 | 8 | 73999309238734373853450027177563511408 |
| 15 | 6 | 73999309238734373853450027534059044374 |
| 21 | 4 | 73999309238734373853450027534056462344 |
| 35 | 2 | 73999309238734373853450027177566111798 |
| 105 | 1 | 73999309238734373853450027534059062769 |

The geometrically protected 105 gap plateaus thus extend through the **exact** minimum rank in the first table row, not just \(10^{37}\). For a uniformly sampled actual eigenvalue label, the number of *other* labels within one mean spacing has an exact eight-atom size-biased distribution: the atom for each row has value \(n_g-1\) and probability \((\#\text{levels})n_g/N\). For any \(k\), the ordered distinct-label \(k\)-clique count is now a fully specified integer \(\sum_g (\#\text{levels})(n_g)_k\), zero when no cluster supports \(k\). For example the ordered triple count is
\[
42547328489384828976175684368571626094626265431458305892508782775530020955158669641310337133308902428994312063052976 .
\]
These multiplicities belong to the unperturbed clock; what is preserved at the specified positive coupling is the number of labels in each disjoint cluster and hence these neighbor and clique counts. The actual individual eigenvalues need not remain on the clock.

## A bounded microscopic discrepancy in the same dimension

For a common uniform rotation, a window of one mean interval can
intersect the spectrum only when its origin lies in one of 105 arcs
of length less than \(1+0.322\) in unfolded units. Thus the hit
probability is **strictly below \(139/N\)**. By the same first- and
second-moment argument as in the maintained covering estimate, the
unit-scale hit probability in Sine₂ and in finite Haar CUE is at least
\(1/2\) (mean count one and two-point density bounded by one). This
is a bounded finite statistic, not a claim about a fixed-strength
sequence tending to infinity. The covering mechanism is inherited;
the new exact data are the ranks and their consequences above.
