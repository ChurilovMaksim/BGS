# One short native closed echo reads the full moving local pair profile

**Registry:** BGS-TRACE-2006. Scoped readout theorem, not a proof of the BGS law. No claim of priority for classical Haar moment or maximal inequalities is made.

## Statement

Let \(U=U_N\) be the original literal zero-characteristic propagator, \(N=41^n\), \(\tau=10^{-80}\). Write \(U v_i=e^{i\theta_i}v_i\) in any fixed orthonormal eigenbasis and use angular arcs in radians. Put \(L=\lfloor c\log N\rfloor\) with the fixed \(c>0\) in the native short trace prefix of TRACE-433 (equivalently the short-arc bound in TRACE-1914). Fix \(1/2<\gamma<1\), \(K=41^{\lceil(\log N)^\gamma/\log 41\rceil}\), \(h=N/K\),
\[
 d=\lceil K^{10}(\log N)^2\rceil=N^{o(1)}.
\]
Use independent uniform marks \(u_t\in\mathbb Z/K\) and \(b_t=h u_t\), conditioned on the exact native closing constraint \(s_d=0\) for the modular Weyl gauge \(s_0=0,\ s_{t+1}=C s_t+b_t v_0\). Denote by \(Y\) its actual translated literal-kick product (TRACE-1967/2003); it agrees up to a scalar with the marked product on closure. One draw of \(Y\), reused for all frequencies and windows at a given \(N\), defines two mass-\(N\) gap measures on \(\mathbb T=\mathbb R/2\pi\mathbb Z\):
\[
 \widehat\eta_N=\sum_{i,j}|\langle v_i,Yv_j\rangle|^2\,\delta_{\theta_i-\theta_j},
 \qquad
 \eta_N=N^{-1}\sum_{i,j}\delta_{\theta_i-\theta_j}.
\]
The entire measures, including coincident phases, are independent of the choice within eigenspaces: the weight between two eigenspaces is the squared Hilbert-Schmidt norm of the compressed block. Their Fourier coefficients with the positive sign convention are respectively
\[
 \widehat\eta_N[m]=\operatorname{Tr}(U^mY U^{-m}Y^*),
 \qquad \eta_N[m]=|\operatorname{Tr}U^m|^2/N.                     \tag{1}
\]
In particular this is a conjugation echo of the **original** \(U\), not the single marked trace \(\operatorname{Tr}Y\).

For every fixed even \(p>2\), the absolute moving-interval discrepancy satisfies
\[
 \left\|\sup_{\substack{I\text{ circular arc}\\ |I|\le L^{-1}}}
        |\widehat\eta_N(I)-\eta_N(I)|\right\|_{L^p}
       \le C_p L^{-1/2+1/p}.                                      \tag{2}
\]
Open, closed and half-open arcs are all allowed. The same proof works when the same fixed mask of index pairs is removed from both measures (in particular \(i=j\), if a specified eigenbasis is desired). For the basis-independent factorial gap version subtract the deterministic self mass \(\delta_0\) from both sides; the target is the nonnegative factorial gap measure, but the estimator so obtained can be signed. This is not the same as deleting the random diagonal entries of a chosen eigenbasis. No simple-spectrum premise is necessary. For \(p\ge6\), (2) implies almost-sure **simultaneous** absolute agreement on all these arcs as \(n\to\infty\), under any coupling of the marginal bridge draws across dimensions. It includes Planck and logarithmic-mesoscopic windows, arbitrary centers and diverging true pair masses; no microscopic pair-count tightness is postulated.

For the literal \(w(t)=16(1-4|t-3/2|)_+^2\), there is also unconditional absolute readout of the canonical form factor from one common pulse:
\[
 D_N(Y)=N^{-1}\sum_m w(m/N)\operatorname{ReTr}(U^mYU^{-m}Y^*),\qquad
 V_N=N^{-2}\sum_m w(m/N)|\operatorname{Tr}U^m|^2.
\]
Then \(\mathbb E|D_N(Y)-V_N|^2\le C/\log N\), with no factor depending on \(V_N\). Moreover \(D_N(Y)-V_N\to0\) almost surely on the 41-power tower. This remains true if \(V_N\) diverges. No value or boundedness of \(V_N\) is inferred.

## 1. Quantitative native twirl on a subpower closed bridge

Use only weight one and balanced degree \(j\) in TRACE-2003, for each fixed \(1\le j\le p\). Its exact affine three-projection gap on the full permutation complement is \(1-K^{-10}\), uniformly in the affine residues. On the permutation invariant span all zero-frequency observations act as identity, nonzero observations as zero. For the two scalar closing conditions on the high marks, the last two columns \(v_0,Cv_0\) form a basis modulo \(K\) since their determinant is a unit on the 41-power tower. The conditional vector-moment expansion has \(K^2\) frequency calendars, each weighted with unit modulus (the fibre probability \(K^{-2}\) cancels the Fourier prefactor). Exactly the zero dual constraint produces the all-zero calendar. The affine projection product obtained from independent marks therefore differs from the Haar permutation projector in ordinary operator norm by at most
\[
 \epsilon_{N,j}=K^2(1-K^{-10})^{\lfloor(d-1)/2\rfloor}
               \le \exp(-c_1(\log N)^2) .                         \tag{3}
\]
The order of clocks is arbitrary in the algebraic product estimate: the Heisenberg-band choice in TRACE-2003 is a sufficient asymptotic specialization, not needed in grouping its \(d-1\) successive edges into disjoint pairs. The floor contributes a negligible constant here. The gauge phase cancels exactly in \(Y^{\otimes j}\otimes\bar Y^{\otimes j}\), so (3) holds for the actual closed translated kicks. It is also invariant under changing both endpoint bases by deterministic unitaries.

Any fixed-degree polynomial in the \(Y_{ij}\), their conjugates and deterministic coefficients whose coefficient \(\ell^1\) sum is polynomial in \(N\), with equal actual/conjugate degree termwise (at most \(p\)), has expectation equal to its Haar value up to \(O_{p,A}(N^{-A})\) for every fixed \(A\). Indeed, each monomial is a matrix entry of a balanced tensor in an orthonormal product basis; bound it by (3), then sum. In particular this applies uniformly to each even centered moment of sums of at most \(N^2\) entry squares, and to their fixed polynomially bounded coefficients. This is stronger than **only** knowing the scalar Gaussian law of \(\operatorname{Tr}Y\).

## 2. A self-contained Haar increment estimate

For a deterministic subset \(A\subset\{1,\ldots,N\}^2\) of size \(s\), put \(H_A(Y)=\sum_{(i,j)\in A}|Y_{ij}|^2\), \(Z_A=H_A-s/N\). For Haar \(Y\) and even \(p\ge2\),
\[
       \|Z_A\|_p\le 2p\,\sqrt{s}/N.                               \tag{4}
\]
The \(s=0\) bound is exact. Here is an elementary derivative proof avoiding external concentration inputs. Use left derivatives \(D_H f(Y)=(d/dt)_{t=0}f(e^{tH}Y)\) for an orthonormal real Hilbert-Schmidt basis of skew-Hermitian matrices \(H\); \(\Delta=\sum_H D_H^2\). The basis \(iE_{aa},(E_{ab}-E_{ba})/\sqrt2,i(E_{ab}+E_{ba})/\sqrt2\) for \(a<b\) gives \(\sum H^2=-NI\) and \(\sum H vv^*H^*=\|v\|^2I\). Thus \(\Delta |Y_{ij}|^2=2-2N|Y_{ij}|^2\) by applying the ordinary product rule to its unit-norm column, and \(\Delta Z_A=-2NZ_A\). The derivative of the ambient squared entry norm has squared tangent gradient at most \(4H_A\) by orthogonal projection (equivalently by the dual norm formula and \(H\mapsto HY\) an isometry). Haar invariance gives \(\mathbb E f D_H g=-\mathbb E g D_H f\) for smooth functions. Hence
\[
  2N \mathbb E Z_A^p=(p-1)\mathbb E[Z_A^{p-2}|\nabla H_A|^2]
              \le4(p-1)\mathbb E[|Z_A|^{p-2}H_A].
\]
Put \(X=NZ_A/\sqrt{s}\), \(M=\|X\|_p\), \(s\ge1\). Normalizing and applying monotonicity of \(L^q\)-norms gives
\(M^p\le2(p-1)(M^{p-2}+s^{-1/2}M^{p-1})\). Thus \(M\le2p\), proving (4). In particular (3) transfers \(\mathbb E|Z_A|^p\le (2p)^p s^{p/2}/N^p+O_{p,A_0}(N^{-A_0})\) to the closed native bridge uniformly over the mask; choose \(A_0>p\) once, absorbing the error in the first term for \(s\ge1\). This estimate uses Haar invariance for the comparator only, not for the actual word.

## 3. Uniform control of translations, scales and endpoints

From the short-time native Fejér bound in TRACE-1914 §3, any arc of length \(C/L\) contains \(\le C' N/L\) of the native eigenangles, counting multiplicity. Indeed the native short normalized power traces are \(O(N^{-\eta})\) through \(c\log N\); convolve with the positive \(L^{-2}|\sum_{j=0}^{L-1}e^{ijt}|^2\), which is bounded below on any centered \(1/L\) arc and whose normalized convolution is \(O(1/L)\). Therefore any angular difference bin of length \(O(1/L)\) contains at most \(C N^2/L\) labelled pairs, by centering at each \(\theta_j\) in turn. No finer counting is used.

Partition the full circle into \(\lceil2\pi L\rceil\) consecutive half-open bins of equal length \(\asymp1/L\). Sort the pair labels inside each bin by angle difference, breaking ties arbitrarily. For any prefix of this list its error is exactly \(Z_A(Y)\) for the corresponding mask. Pad a list of \(s\ge1\) labels to \(2^J\in[s,2s)\) by zero placeholders (take \(2^J=1\) for \(s=1\)). At level \(r\) there are \(2^r\) disjoint dyadic intervals with \(\le2^{J-r}\) actual labels; every prefix is a disjoint union of at most one node per level, including the root. By the maximum-to-sum inequality for pth powers and (4) transferred as above,
\[
 \left\|\max_{\text{all prefixes}}|Z_A|\right\|_p
 \le C_p\frac{\sqrt{s}}N
        \sum_{r=0}^{J} 2^{r(1/p-1/2)}
 \le C'_p\frac{\sqrt{s}}N .
\]
This handles tied atoms because the true cuts select complete equal-angle groups, a subset of the tested prefixes. Differences of two prefixes handle every subarc inside a bin. Any circular arc of length \(\le1/L\) meets at most three such bins for large \(N\) (split at the origin if needed). Taking the maximum over the \(O(L)\) bins costs at most \(O_p(L^{1/p})\). This proves (2). For any \(\delta>0\), the probability the left random supremum exceeds \(\delta\) is \(O_{p,\delta}(L^{1-p/2})\); this is summable for every fixed even \(p>4\) on the 41-power tower. First Borel-Cantelli and countably many \(\delta\downarrow0\) give the asserted almost-sure statement without cross-dimension independence. The proof is uniform over deterministic masks; it does not permit choosing an arbitrary entrywise subset *after* observing \(Y\).

## 4. Canonical and positive statistics

Let \(f_N(t)=N^{-1}\sum_m w(m/N)\cos(mt)\). Then \(D_N=\int f_N\,d\widehat\eta_N\) and \(V_N=\int f_N\,d\eta_N\) by (1). For the literal tent-square weight, both \(w\) and \(t w(t)\), extended by zero, have continuous values and piecewise \(C^1\) derivative of bounded variation (the one-sided derivatives need not agree at the tent's center). Two discrete summations by parts give uniformly, with \(|t|_{\mathbb T}\le\pi\),
\[
 |f_N(t)|\le C(1+N^2|t|_{\mathbb T}^2)^{-1},\qquad
 |f'_N(t)|\le CN(1+N^2|t|_{\mathbb T}^2)^{-1}.                    \tag{5}
\]
For the derivative, use \(m w(m/N)=N[(m/N)w(m/N)]\). In detail the sampled coefficients of a compact piecewise-smooth \(g\) with BV derivative have summed absolute second differences at most \(C_g/N\); the trivial absolute sum is \(O_g(N)\). These prove (5) with \(|1-e^{it}|^{-2}\). Consequently total variation \(\int |f_N'|\le C\) and the sum of \(|f_N|\) over all right endpoints of the coarse bins in §3 is \(O(1)\), using \(\sum_{q\ge1}(1+cN^2q^2/L^2)^{-1}=O((L/N)^2)\) away from zero. Integrate by parts inside each bin against the signed discrepancy, whose every prefix has absolute mass at most the supremum in (2). The bound by the sum of right-endpoint magnitudes and total variation times this supremum proves almost-sure canonical agreement and the analogous almost-sure readout of every normalized positive Poisson statistic with \(r=e^{-a/N}\), \(a>0\) fixed (its kernel \(N^{-1} P_r\) is positive, monotone on each half-circle, and satisfies the same height and endpoint summability).

There is an exact variance check with a sharper \(L^2\) rate. For a fixed Haar \(Y\), let \(B_{ij}=|Y_{ij}|^2,\ P=I-\mathbf1\mathbf1^\mathsf T/N\). Then for all index choices, \(N\ge2\),
\[
   \operatorname{Cov}(B_{ij},B_{kl})=P_{ik}P_{jl}/(N^2-1).          \tag{6}
\]
Indeed a Haar column is a uniform complex unit vector (normalization of independent standard complex Gaussians) and its squared coordinates have constant density on the probability simplex, giving \(\mathbb E B_{11}^2=2/[N(N+1)]\). Row/column sums are exactly one, and their permutation symmetries propagate this diagonal variance to the other three index patterns. For an arbitrary real matrix \(F\), (6) gives \(\operatorname{Var}(\sum F_{ij} B_{ij})=\|P F P\|_{\rm HS}^2/(N^2-1)\). Here take \(F_{ij}=f_N(\theta_i-\theta_j)\); the Haar expectation is \(V_N\). In the central difference bin of width \(O(1/L)\) there are at most \(C N^2/L\) pairs; the same bound holds in each displaced bin. By the squared height estimate (5) this gives \(\|F\|_{\rm HS}^2\le C N^2/L\). Transfer the first two moments of \(\sum F_{ij}B_{ij}-V_N\) by (3), including the centering term of size at most \(CN\), to obtain the claimed absolute mean-square bound \(C/L\). No assumption \(V_N=o(\log N)\) or prior microscopic-count/positive-Abel cap is required.

## Boundaries and adverse controls

* Haar moments are auxiliary and the bridge itself has an explicitly finitely supported non-Haar law. Only the balanced tensor comparison, at a fixed degree and finite conditioning cost, is used. Convergence of one marked scalar trace to a Gaussian alone would not prove the result.
* This full moving-window statement is stronger than fixed-test concentration. It is not total-variation convergence over arbitrary data-selected masks: for fixed Haar \(Y\), \(\sum_{ij}|B_{ij}-1/N|\) is of order \(N\) in mean (one simplex coordinate suffices). The dyadic ordering of difference labels is essential.
* Some noncrowding at the chosen coarse scale is needed. Take even \(N\) and a spectral comparator with half the angles 0 and half \(\pi\). For the singleton zero-gap mask, its indicator matrix equals \((\mathbf1\mathbf1^\mathsf T+ss^\mathsf T)/2\), with matched centered sign vector \(s\) of norm \(\sqrt N\). Formula (6) gives variance \(N^2/[4(N^2-1)]\), not tending to zero. This does not satisfy the native short trace premise. The odd-dimensional version with groups \(\lfloor N/2\rfloor,\lceil N/2\rceil\) gives the same positive limit after centering.
* At no point is a fixed pin evaluated from \(\operatorname{Tr}Y\) alone. The origin of the information is the paired, reused pulse in the exact observable \(U^m Y U^{-m}Y^*\). Its weighted measure retains the native eigenangle differences. The full fixed-\(\tau\) BGS, signed canonical value, finite-size true pair counts and higher factorial hierarchy remain open.

**Dependency and novelty boundary.** TRACE-433/1914 supplies a one-body coarse arc bound, not a microscopic pair estimate. TRACE-1967 gives the exact closed gauge; TRACE-2003 supplies the uniform affine complement operator norm for fixed mixed degrees. The count transfer instead uses a doubly stochastic single-pulse estimator, simultaneous dyadic control of an ordered full gap profile, and a native closed bridge of subpower length. The earlier two independent coordinate probes have a variance linear term involving the unknown canonical mean. The one-pulse Haar covariance projection removes that term. Finite tests and a narrow Lean kernel can certify only the displayed finite algebra and adverse controls, never the asymptotic native twirl or BGS itself.
