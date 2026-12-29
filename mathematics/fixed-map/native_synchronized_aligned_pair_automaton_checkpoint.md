# All-cyclic synchronization in one fixed relative alignment, through the actual doubled safe-run Fredholm determinant

Use the unchanged actual corrected TRACE765 operator \(E_N\), actual marked operators \(T_a\) of the complete fixed smooth categorical partition in the collective word collision theorem, and its actual lifted collective column estimate. Work at equal rooted clock \(m\) on the two independently rooted copies of the original periodic set. Fix a relative time alignment once and for all; cyclically rotate one root to call it zero. No union over different relative alignments is being taken.

At each aligned date independently conditional on the two periodic coordinate sequences, draw their two categorical labels from the respective actual smooth probabilities. Let \(R_{m,r}(x,y)\) be the probability that the resulting binary equality pattern of the two sequences contains **some cyclic run of at least \(r\) consecutive matches**. This is a fixed deterministic event polynomial in the actual coordinate sequences, not randomization of the map or weight. The complete alphabet is used. There is no distinguished marker, pattern entropy budget, or second occurrence requirement.

**Theorem.** For every \(A>0\), for all \(5N/4\le m\le7N/4\) (the canonical corrected graph trace band) and \(C_A\log N\le r\le m\), the actual full signed rooted pair sum
\[
  \sum_{F^m x=x,F^m y=y}\beta_{m,x}(N)\overline{\beta_{m,y}(N)}
                                  R_{m,r}(x,y)=O_A(N^{-A})       \tag{1}
\]
and its distinct-geometric restriction satisfy the same bound. Moreover the doubled trace-class safe-run automaton has an actual global Planck-disk Fredholm determinant ratio estimate (3) below, for a fixed sufficiently long logarithmic \(r=r_N\). This removes the whole union of cyclic start dates at one fixed relative alignment, not the union of all relative alignments or the full canonical unmatched scalar.

## 1. Doubled full alphabet match step and collective trace-class tails

On the doubled adapted Hilbert space put
\[
 D=E_N\otimes\overline E_N,\qquad
 M=\sum_{a\in\mathcal A}T_a\otimes\overline T_a,\qquad F=D-M .
\]
Tensor conjugation is that of the conjugate Hilbert space, and the complete cutoff partition implies \(E_N=\sum_a T_a\) exactly. Thus \(F=\sum_{a\ne b}T_a\otimes\overline T_b\) is the complementary mismatch step. Both are actual bounded trace-class operators. In particular \(\|M\|_1+\|F\|_1+\|D\|_1=O(N^2)\), using the fixed finite alphabet and the actual one-step trace-norm bounds. Their operator norms are \(O(1)\). Also \(\sup_{j\le CN}\|D^j\|=O(1)\) by the original unmarked power bound.

Let \(W_{\mathbf a}=T_{a_{s-1}}\cdots T_{a_0}\). Exactly \(M^s=\sum_{\mathbf a}W_{\mathbf a}\otimes\overline W_{\mathbf a}\). The collective column estimate of the preceding full-entropy theorem, denoted \(f_{N,\mathrm{col}}(s)\), gives for \(s\ge1\)
\[
 \begin{split}
 \|M^s\|
 &\le\sum_{\mathbf a}\|W_{\mathbf a}\|^2
 \le\sum_{\mathbf a}\|W_{\mathbf a}\|_{\rm HS}^2\\
 &=\sum_a\sum_{\mathbf b}\|W_{\mathbf b}T_a\|_{\rm HS}^2
 \le f_{N,\mathrm{col}}(s-1)^2\sum_a\|T_a\|_{\rm HS}^2
 \le C_\sigma N^{1+\sigma/\gamma}e^{-2\sigma(s-1)} .
 \end{split}                                                     \tag{2}
\]
The HS sum of the initial marks is \(O(N)\), since \(\|T_a\|_{\rm HS}^2\le\|T_a\|\|T_a\|_1\). The collective inequality is applied to each column of the initial mark in an orthonormal basis; the sum is finite or converges monotonically in the separable adapted Hilbert space. One further trace-class step \(M\) bounds \(\|M^s\|_1\) by \(C_\sigma N^{3+\sigma/\gamma}e^{-2\sigma(s-2)}\) for \(s\ge2\). Both tails are smaller than any prescribed inverse power for \(s\ge C_A\log N\). This sum uses all matched words; multiplying an individual bound by the entropy of the language would not give (2).

## 2. Global doubled safe-run determinant and Planck-disk bound

Let \(\mathsf A\) be the exact finite-state one-color safe-run operator with neutral state 0 and positive run lengths \(1,\ldots,r-1\); each mismatch resets to 0 with operator \(F\), each match increments length with \(M\) unless it would reach \(r\), and that last transition is forbidden. This is the previously proved one-color automaton, now on the genuine doubled adapted space. Its determinant identity is
\[
   \det(I-z\mathsf A)\det(I-zM)
       =\det(I-zD+z^{r+1}F M^r).
\]
The order of \(F M^r\) is the order in the noncommuting Schur elimination, not an assumption that the two operators commute.

For any fixed \(a>0\), the original \(E_N\) outer band is similar with fixed condition number to \(U_N+O(N^{-2})\); its complementary band has uniform contracting powers with fixed exponential rate. Consequently the doubled operator has outer restriction \(E_o\otimes\overline E_o\) of dimension \(N^2\), similar with fixed condition number to \(U_N\otimes\overline U_N+O(N^{-2})\). The other three tensor sector restrictions have uniformly contracting powers, as the possible outer factor grows at most \((1+C/N^2)^j\) in norm times a fixed condition constant and the inner factor decays geometrically. On \(|z|\le e^{-a/N}\), the outer resolvent of the true doubled restriction is \(O_a(N)\) by the unitary resolvent bound and a Neumann perturbation of size \(O(N^{-2})\); the complementary resolvent is \(O(1)\). Hence \(\|(I-zD)^{-1}\|\le C_a N\) throughout the actual Planck disk.

Take \(r=\lceil C_A\log N\rceil\) with sufficiently large fixed \(C_A\). The second determinant relative to \(\det(I-zD)\) is
\[
 \det\!\left(I+(I-zD)^{-1}z^{r+1}F M^r\right).
\]
Its perturbation has nuclear norm \(O_A(N^{-A})\) uniformly on the disk by (2), after enlarging \(C_A\). Thus it is nonvanishing and has the unique analytic logarithm normalized to zero at \(z=0\), bounded by the same \(O_A(N^{-A})\). We obtain the actual doubled Planck-disk theorem
\[
 \sup_{|z|\le e^{-a/N}}
 \left|\log\frac{\det(I-z\mathsf A)\det(I-zM)}
                      {\det(I-zD)}\right|=O_{a,A}(N^{-A}).       \tag{3}
\]
The factors individually have no zeros there: \(D\) by the resolvent bound, \(M\) by (2) and the spectral-radius formula, and \(\mathsf A\) by the relative identity. This justifies the normalized logarithmic branch and its trace-series germ. Cauchy's coefficient bound at \(e^{-a/N}\), increasing \(A\) if necessary, gives
\[
 \operatorname{Tr}\mathsf A^m+\operatorname{Tr}M^m
                     -\operatorname{Tr}D^m=O_A(N^{-A})
\]
uniformly at all \(1\le m\le 2N\). At \(m\ge r\) the all-match correction \(\operatorname{Tr}M^m\) is also \(O_A(N^{-A})\) by the trace-class tail estimate. For the shorter \(m<r\) this correction is necessary, because the safe automaton excludes the constant all-match cyclic word at every length.

## 3. Exact whole-event graph identity and variable duration

At any pair of aligned rooted periodic paths, the probability of a match at date \(j\) is \(p_j=\sum_a\chi_a(F^jx)\chi_a(F^jy)\). Conditional draws at separate dates are independent, so the binary equality pattern has independent Bernoulli coordinates with these parameters. The exact predecessor-failure cyclic-start identity of the earlier all-cyclic union theorem applies to these \(p_j\), including the separate all-match word. For each compatible start set, the corresponding doubled word factors consist of one mismatch step \(F\) followed by \(r\) match steps \(M\) for each start, with unmarked gaps of \(D\). Summing trace identities on the two factors gives the exact doubled graph amplitude \(\mathcal G_{m,x}\overline{\mathcal G_{m,y}}\) times the complete event polynomial built from cutoff mark probabilities. Equivalently, the complement is exactly the safe automaton trace for \(m\ge r\), because a cyclic allowed nonconstant match or mismatch word lifts once to compatible run-state histories. Thus (3) already proves the desired graph-weight assertion for logarithmic \(r\).

For every longer integer \(r\le m\), the same bound follows directly from the compatible-start expansion, using (2) at that duration. With \(k\) compatible starts, take one mismatch step in nuclear norm \(O(N^2)\), all remaining factors in norm, obtaining \(CN^2(C' N^{-B})^k\) for any prescribed \(B\) if \(r\ge C_B\log N\). There are at most \(m^k/k!\) such start sets. Summing yields \(CN^2(e^{m C'N^{-B}}-1)\), and the all-match term is negligible by (2). This handles the full equal-clock union over *cyclic start dates* without any low-order truncation. The same proof also gives (3) for such longer choices of \(r\), since the determinant tail estimates apply to all \(r\) in that range.

Cutoff removal is done only after the whole-event identity, via the categorical product total-variation telescope on both sets of \(m\) coordinates, whose error is at most \(C m\epsilon_N(1+\epsilon_N)^{2m}\) with \(\epsilon_N=O(e^{-cN^{9/5}})\). Multiplication by the double exponential unsigned graph amplitude mass is therefore harmless. No use of absolute orbit masses with only the exponentially small per-side graph correction is made here.

## 4. Corrected pair weight: conditional signed comparison, and distinct-geometric sector

Let \(\delta_{m,x}=\beta_{m,x}-\mathcal G_{m,x}\). The established TRACE765 one-side graph simplification gives \(\sum_x|\delta_{m,x}|=O(.54^m)\). To transfer to the simplified *pair* polynomial, multiplying this estimate by the other unsigned periodic mass would be unjustified. Instead, conditioned on an entire categorical sequence of the first orbit, the second orbit's match probability at date \(j\) is just \(\chi_{a_j}(F^jy)\), for a predetermined sequence \(a_j\) of alphabet labels. The one-side all-cyclic run theorem with moving apertures and the original uniform long marked-word norm decay applies to **any** this deterministic sequence: the same compatible predecessor failure starts give disjoint marked blocks of length \(r\) with prescribed per-date letters, and each is uniformly suppressed by the moving chronology bound. The all-match correction uses that same prescribed word. The whole one-side polynomial is in \([0,1]\), so its graph simplification costs only \(O(.54^m)\) by the original one-side argument, and its cutoff error is superpolynomial by the product telescope. In particular the conditional signed sum, with either \(\beta\) or \(\mathcal G\) weights on the second orbit, is \(O_B(N^{-B})\) uniformly over all predetermined sequences for arbitrarily fixed \(B\), after choosing the common logarithmic duration multiple large enough. This reasoning does not enumerate those first-side sequences in an absolute signed bound: they are a genuine probability mixture under the first orbit's fixed smooth mark values.

Now expand the difference between the simplified and graph pair sums as
\[
 \sum_x\delta_{m,x}\sum_y\overline{\beta_{m,y}} R_{m,r}(x,y)
 +\sum_y\overline{\delta_{m,y}}\sum_x\mathcal G_{m,x}R_{m,r}(x,y).
\]
The two conditional sums are uniformly bounded by the just-established moving one-side result (using symmetry for the second). The outer difference weights have exponentially small absolute sum. Consequently the actual simplified pair sum is superpolynomially close to its actual graph counterpart. This proves (1) without an unchecked multiplication of one-sided error by the other unsigned periodic amplitude mass.

Finally \(R_{m,r}(x,y)\) is pointwise bounded by the sum over the \(m\) potential anchored match intervals of their match probabilities. Cauchy in the categorical alphabet bounds each by the product of \(S^{1/2}\) along the first orbit interval, and also along the second. The one-side exponential positive periodic Gibbs estimate of the preceding anchored synchronized theorem therefore applies after summing the \(m\) intervals. On same-geometric pairs each rooted point has at most \(m\) partners. Applying \(|ab|\le(|a|^2+|b|^2)/2\) with the two one-side majorants bounds the entire same-geometric correction by \(C m^2(e^{-cr}+e^{-c'm})\), hence arbitrary-power small for sufficiently long fixed logarithmic \(r\). Subtracting proves the distinct-geometric statement.

The conclusion deletes one complete cyclic aligned synchronization union from the literal corrected pair sum. A union across all \(m\) relative alignments would impose matching constraints in multiple incompatible pair-date graphs; the present automaton tracks only one binary equality history and does not evaluate that larger union. Neither the full canonical form factor nor the Sine2 law is asserted.
