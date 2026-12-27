# Fixed-physical-coupling calibrated score inversion by two Weyl probes, uniform in dimension

**Companion to BGS-TRACE-1770.** Uniform bounded-support physical-time metric and sharp full-adjoint precision; no duplicate row.

**New quantitative one-step inverse theorem.** This removes the small-\(\beta=N\tau\) logarithm restriction of native-one-step-calibrated-inverse.md in a fixed finite-support, uniformly bounded score class when the **physical** \(|\tau|\) is small (in particular the original \(10^{-80}\) at every \(N=41^n\)). The proof is direct quantum Weyl calculus, with no asymptotic Egorov error and no algebraic noncollision estimate. It is an inverse from complete compatible **one-step** laws, not an inference from conditional Heisenberg moments.

Let \(S\subset\mathbb Z^2\setminus\{0\}\) be a fixed finite support of size s, with \(\|v\|_1\le L\), \(L\ge1\). Take odd \(N\ge2L\) with all \(v\in S\) distinct and nonzero modulo N. Let
\[
 A(x)=\sum_{v\in S} g_v e(v\cdot x)W_v,\qquad
 A'(x)=\sum_{v\in S} g'_v e(v\cdot x)W_v
\]
be Hermitian centered scores with \(\max(1,\sum_v|g_v|,\sum_v|g'_v|)\le M\). Neither score nor coupling needs to be algebraic in this metric theorem. The original bare step \(M_N\) is the same in both families, and \(B(x)=e^{iN\tau A(x)}M_N\), \(B'(x)\) similarly. Set \(C=7L^2\), and assume
\[
                 0<|\tau|,\qquad 4(s+1) C^2 M|\tau|\le1.
\tag{1}
\]
For the actual native support \(s=32,L=10\) and, for example, the bounded alternative class with \(M\le10\), condition (1) holds by an enormous margin at the literal \(10^{-80}\).

**Theorem A (uniform physical-time inverse).** At any two fixed positions, compare their respective score coefficients \(g,\widetilde g\) (absorbing the position phases). Put
\[
 \delta=\|\operatorname{Ad}(e^{iN\tau \widetilde A})-
                  \operatorname{Ad}(e^{iN\tau A})\|_{2\to2},
 \qquad d_v=\widetilde g_v-g_v.
\]
Then
\[
                 \|d\|_{\ell^2(S)}
                   \le\frac{\delta}{\sqrt2\,|\tau|}.
\tag{2}
\]
In fact just the two physical Weyl probes \(W_{e_1},W_{e_2}\) suffice: the squared sum of the two normalized-HS response differences is at least \(4\tau^2\|d\|_{\ell^2}^2\). No small-\(N|\tau|\) condition occurs; the score-class smallness is in physical time, independent of dimension.

**Theorem B (fixed-coupling calibrated moment inversion).** Let \(H=(\tfrac12\mathbb Z/\mathbb Z)^2=\operatorname{Fix}R\) be the actual one-step h=0 fibre. If the differences of the four normalized operator-valued moments \(\frac14\sum_{y\in H}\operatorname{Ad}(B(y))^{\otimes j}\), \(1\le j\le4\), for the two scores are all \(\le\varepsilon\) in op norm, then for some \(y_0\in H\),
\[
 \left(\sum_{v\in S}|g'_v-g_v e(v\cdot y_0)|^2\right)^{1/2}
       \le\frac{32(147\varepsilon)^{1/4}}{\sqrt2\,|\tau|}.
\tag{3}
\]
If two exact calibrated complex coefficients have nonzero magnitudes and independent parity characters of H, and the bound in (3) is below twice their minimum magnitude, then \(y_0=0\). At the literal fixed \(\tau\), if the native score and calibration amplitudes are fixed, this criterion holds for every sequence \(\varepsilon_N\to0\), independently of the diverging \(\beta=N\tau\).

For a calibrated comparison with \(\varepsilon_N=o(N^{-6})\), the two entire actual pin squared-tent energies have square roots differing by \(o(1)\). In particular a bounded canonical limit for one transfers to the other. The stronger \(\varepsilon_N=o(N^{-8})\) suffices for unconditional additive \(o(1)\) of the energies, without assuming boundedness. These are polynomial precision sufficient conditions on the full one-step tensor data; they are not proved estimates for the actual pin from long-time information.

## 1. Exact iterated Weyl commutator estimates

Use ordinary integer Weyls \(W_v\) with normalized HS norm one and exact Weyl product; the magnitude of the commutator coefficient is
\[
 [W_v,W_w]=c_N(v,w) W_{v+w},\qquad
 |c_N(v,w)|=2|\sin(\pi\,\sigma(v,w)/N)| .
\tag{4}
\]
Here \(\sigma\) is the integer skew determinant; the ordinary versus modular-half phase convention only changes unit scalars and not the identity for magnitudes. Indeed the commutator is the difference of the two cocycle phases. This holds for arbitrary integer labels including when later sums wrap modulo N.

Write \(D_A(X)=iN[A,X]\); its exponential \(e^{\tau D_A}\) is conjugation by \(e^{iN\tau A}\) for real τ. For an input \(W_{e_j}\), \(\|e_j\|_1=1\). At step r of an iterated commutator word from support S, the incoming integer label w has \(\|w\|_1\le1+(r-1)L\). By \(|\sin x|\le|x|\) and (4), the absolute scaled commutator coefficient is at most
\[
           2\pi L(1+(r-1)L)\le C r .
\tag{5}
\]
All resulting integer Weyls have norm one even if labels alias. Thus by triangle inequality and the coefficient mass bound,
\[
 \|D_A^r W_{e_j}\|_2\le C^r r! M^r .
\]
For the difference of r-fold products of the two scaled derivations, telescope their r coefficient slots. Each term contains one coefficient difference and r−1 bounded coefficient lists; all intermediate label length bounds remain the same. Hence
\[
 \|(D_{\widetilde A}^{\,r}-D_A^r)W_{e_j}\|_2
             \le r C^r r! M^{r-1}\|d\|_1,\qquad r\ge1 .
\tag{6}
\]
This is an exact finite-N bound on the ordinary iterated operators, with no commutative replacement of the true chronology. It does not assert dimension-free norm of the scaled derivation on the entire operator space, where it may grow with N.

For any finite N the usual exponential series is valid; on the two fixed probes the displayed termwise bounds also give absolute convergence uniformly in N when \(x=C M|\tau|<1\). Condition (1) implies \(x\le1/2\). By (6), the difference of all terms of degree r≥2 in the two evolved probes is bounded by
\[
 M^{-1}\|d\|_1\sum_{r\ge2} r x^r
 = M^{-1}\|d\|_1\frac{x^2(2-x)}{(1-x)^2}
 \le 8 C^2 M\tau^2\|d\|_1 .
\tag{7}
\]
All estimates concern the difference of the two actual series, so there is no additive semiclassical error and the remainder is proportional to the coefficient difference even at arbitrarily small \(\|d\|\).

## 2. Nonalias and the first-order lower singular bound

For each j, the leading term \( (D_{\widetilde A}-D_A)W_{e_j}\) has coefficients \(iN d_v c_N(v,e_j)\) on the carriers \(W_{v+e_j}\), which are exactly HS orthogonal since S is injective modulo N. Here \(|\sigma(v,e_j)|\le L\le N/2\), so
\(|\sin(\pi \sigma/N)|\ge 2|\sigma|/N\). Therefore
\[
 \sum_{j=1}^2\|(D_{\widetilde A}-D_A)W_{e_j}\|_2^2
       \ge16\sum_{v\in S}|d_v|^2
                 \big(|\sigma(v,e_1)|^2+|\sigma(v,e_2)|^2\big)
       \ge16\|d\|_{\ell^2}^2 .
\tag{8}
\]
The final inequality uses that every support vector is a nonzero integer vector. This is the reason a constant scalar score must be removed. It also shows why the two coordinate Weyls, rather than a single arbitrary probe, see every nonconstant carrier.

Take the Hilbert direct-sum norm of the two physical response differences. Its leading term is at least \(4|\tau|\|d\|_2\), while by (7) and \(\|d\|_1\le\sqrt{s}\|d\|_2\) the aggregate remainder is at most \(8\sqrt{2s}\,C^2 M\tau^2\|d\|_2\). Since \(\sqrt{2s}\le s+1\), condition (1) bounds the latter by \(2|\tau|\|d\|_2\). Hence the direct-sum response is at least \(2|\tau|\|d\|_2\). Its upper bound is \(\sqrt2\,\delta\), because the two initial Weyls have norm one. This proves (2). Note that the proof does not need the eigenvectors or spectra of the two kicked unitaries, and remains valid for \(\beta=N\tau\) arbitrarily large.

## 3. Calibrated reconstruction from the complete one-step laws

By the dimension-free four-atom Hausdorff comparison in [native-one-step-calibrated-inverse.md], the candidate pin's adjoint matrix \(\operatorname{Ad}(B'(0))\) is within
\(\delta=32(147\varepsilon)^{1/4}\) of some original \(\operatorname{Ad}(B(y_0))\) with \(y_0\in H\). Cancel the common unitary \(\operatorname{Ad}(M_N)\) on the right, and apply (2) to the translated original coefficients \(g_v e(v\cdot y_0)\) and candidate g′. Translation preserves support and coefficient mass. This proves (3). Its proof does not use a matrix logarithm or spectral phase unwrapping. If the calibration coefficients at v,w are fixed, a nonzero y₀ flips at least one sign because their parity characters are jointly faithful on H; its corresponding coefficient difference would be \(2|g_v|\) or \(2|g_w|\). The small-radius criterion therefore selects \(y_0=0\), including for the exact actual native coefficients \(1/20-i/200\), \((-3-4i)/1000\) on the two parity axes. For approximation errors in the calibration, use their sum with the radius and the same triangle inequality.

With the correct calibrated pin, we retain the **full physical adjoint** comparison from the moment theorem, \(\|\operatorname{Ad}B'-\operatorname{Ad}B\|\le\delta\). Consequently its projective physical norm comparison (native-one-step-calibrated-inverse.md §4) already supplies a scalar \(c\), \(|c|=1\), with
\[
                       \|B'(0)-c B(0)\|_{\rm op}\le\delta .
\tag{9}
\]
No dimension-dependent Hamiltonian Duhamel factor is necessary for the phase-invariant canonical statistic. For the original nonnegative squared tent \(w\), unitary telescoping and weighted Hilbert-norm triangle give
\[
 \left|\sqrt{{\cal V}_N(B')}-\sqrt{{\cal V}_N(B)}\right|
 \le \|B'-cB\|_{\rm op}
         \left(\sum_m m^2 w(m/N)\right)^{1/2}
 \le C_w N^{3/2}\varepsilon^{1/4},
\tag{10}
\]
where \({\cal V}_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}B^m|^2\), and the sum of \(m^2w(m/N)\) is \(O_w(N^3)\) by the compact fixed-ratio support. The trivial bound \({\cal V}_N\le\sum w=O(N)\) gives absolute energy difference \(O_w(N^2\varepsilon^{1/4})\). Thus the sufficient precision scales are \(o(N^{-6})\) for the square-root transfer and \(o(N^{-8})\) for unconditional additive transfer. The direct full-adjoint estimate, identified in independent review, is genuinely sharper than first converting the score error to a matrix exponential error. In the separate finite projected-probe version only coefficient control is available, so the latter loses an additional factor N.

There is also weak random-origin local point-process transfer if \(\varepsilon=o(N^{-4})\). In (9), \(cB\) differs from \(B'\) by \(o(1/N)\) in op norm. The unitary relative logarithm has norm \(O(\delta)\); interpolating by its unitary path and ordering eigenangles continuously gives a circular matching with each shortest angular displacement \(O(\delta)\) (eigenangle speeds bounded by the generator norm). In unfolded units all matched displacements are then \(o(1)\). A common uniform origin absorbs the global phase c, and unit intensity bounds the expected number of labels in every fixed enlarged test support. Therefore for compact nonnegative Lipschitz \(\phi\), the difference of the two averaged Laplace tests is at most the Lipschitz constant times the maximal unfolded displacement times a fixed expected count, hence tends to zero; approximation by Lipschitz functions extends this to continuous compact tests. This is a deterministic transfer, not proof of any limit for the original spectrum.


## 4. Scope and source comparison

- The exact ordinary Weyl carriers and common-cover one-step fibre are the physical ones from TRACE-522, the fixed raw symbol of TRACE-826 §1, and the parity/calibration theorem independently audited in native-one-step-calibrated-inverse.md. In particular this is a comparison of actual unitary exponentials of fixed bounded finite-support scores with the same bare step.
- The previous exact calibrated inverse works at arbitrary nonzero algebraic \(\beta\), and its approximate score estimate used the principal logarithm requiring \(2|\beta|C_A\le1/4\). The present proof replaces that quantitative restriction with (1), a small physical-time condition independent of N, by using two finite Weyl probes and a direct, difference-controlled commutator expansion. Classical small-time flow intuition is not needed in the proof, and no leading semiclassical symbol approximation or derivative loses accuracy at large N.
- The earlier spectral-power comparator can change canonical values at \(O(\log N/N)\) op distance while retaining the entire actual spectral field, but its bare/chronological family is not the fixed-support algebraic kick comparison here. This dimension-free calibrated score inverse shows precisely an additional piece of *metric one-step information* that rules out such uncontrolled alternatives.
- We do not obtain (3) from long-time compatible deck energy or tensor moments; those controls are for \(m\asymp N\), a different family of observables. A proof of actual calibrated one-step closeness to a comparison with known limit would need to respect the same bare and finite-support score class and the quantitative precision (10), or improve the canonical stability bound. The literal original limiting spectral law remains open.

The analytic proof is elementary exact Weyl commutator algebra, exponential series and the earlier independently verified four-atom Hausdorff theorem. No external transcendence theorem is needed for this metric inverse. The companion native-fixed-physical-coupling-inverse-replay.py reproduces the exact scalar guards and independent synthetic Weyl-probe checks (including diagonal examples with Nτ>1); NativeFixedPhysicalCouplingInverseFinite.lean compiles the scalar arithmetic gates. They do not claim a formalization of the full operator-valued series.
