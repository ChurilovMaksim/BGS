# Uncorrected physical orbit sum: a unitary realization and its spectral response

**BGS-TRACE-847. Analytic comparison; no CUE limit or asymptotic sign is claimed.** Literal odd \(N\) (in particular \(N=41^n\)), \(\tau=10^{-80}\), zero character, the same \(F=C_\tau L\), physical \(U_N\), deck phases and clock weight \(w=16(1-4|t-3/2|)^2_+\). Let \(P_{N,s}(m)=\sum_{F^m x=x} a_{m,x}e(NA_x)\exp(sB_{m,x}/N)\) with \(a_{m,x}=|\det(I-DF_x^m)|^{-1/2}\) and the TRACE-765 phase convention. \(s=0\) is the pure principal orbit sum, \(s=1\) is the physically corrected sum. The following realizes \(s=0\) by a true unitary comparison, not by identifying the FT reference spectrum with the physical spectrum. The comparison quantization is changed; the sign/value of the original residual is not obtained.

## 1. Scalar variation, with a fixed vacuum gauge

Use the [TRACE-765 §§C–G](physical_native_corrected_prequantum_bridge.md) transverse bookkeeping variable \(\varepsilon\) with the guiding matrices frozen at their physical \(N\); \(h=\varepsilon^2=1/N\) when the expression is evaluated. Let \(E_s\) have the same polynomial fields, bare step and real packet weight as TRACE-765, changing only the scalar coefficient of \(b\) from \(h\) to \(sh\). Its exact compact transfer, rank-\(N\) annular Riesz projection \(\Pi_s\), and fixed gap for all bounded real \(s\) at large \(N\) follow from the same Duhamel, small gap and graph-trace construction ([TRACE-778 §1](physical_native_global_odd_level_shift_action_localization.md)). For every fixed \(s\)-bound, §§D–F of TRACE-765 applied to this generator give the finite transverse hierarchy
\[
E_s=E_0^{\rm mod}+\varepsilon E_1+\varepsilon^2(E_2+(s-1)K)
   +\varepsilon^3(E_3+(s-1)K_1)+O(\varepsilon^4).
\]
Here \(E_0^{\rm mod}\) is the common **order-zero model**, not the zero-scalar physical-level transfer. The matrix \(K\) is the order-zero kick evolution with one ordered insertion of \(\sum_d K_t^{-1}W_d K_t\otimes\widehat b_d\) (transverse exponential set to identity), including the exact bare step and guiding factors. There is no \(N\) in this insertion. The same polynomial fixed-gap bounds give the displayed uniform remainder: all new terms at degrees 2 or 3 have a single feedback insertion; two such insertions first contribute at degree 4.

Put \(\Pi=\Pi_0^{\rm mod}\), \(R=\Pi J\), \(L_*=C\Pi\), where \(C,J\) are the vacuum readout and embedding. The degree-zero contour identities give \(L_*R=I\), \(E_0^{\rm mod}R=RU\), \(L_*E_0^{\rm mod}=UL_*\), and the complementary powers are \(O(\rho^T)\), say \(\rho=1/2\). Use
\[
\mathsf F_s=(L_* E_s\Pi_sJ)(L_*\Pi_sJ)^{-1}
           =U+L_*(E_s-E_0^{\rm mod})\Pi_sJ(L_*\Pi_sJ)^{-1}.
\]
Transverse reflection \(z\mapsto-z\) gives the symmetry \(E_{-\varepsilon,s}=\mathfrak p E_{\varepsilon,s}\mathfrak p\), including the shifted displacement \(e^{\varepsilon S_d}\). It fixes \(C,J,L_*\); hence odd degrees of every compressed coefficient vanish. The first Riesz coefficient is independent of \(s\), so direct expansion above gives
\[
\mathsf F_s-\mathsf F_1=h(s-1)L_* K R+O(h^2).
\]
The two conditioned readouts on the corrected (\(s=1\)) band differ by \(S_1=L_*\Pi_1J(C\Pi_1J)^{-1}=I+O(h)\), again by parity. Conjugate \(\mathsf F_s\) by the **same fixed** \(S_1^{-1}\) for all \(s\). The resulting \(\mathsf B_s\) is similar to the exact band, satisfies \(\mathsf B_1=U+O(h^2)\) by TRACE-765, and
\[
\mathsf B_s=U+h(s-1)L_* K R+O(h^2).                       \tag{A}
\]
In particular no derivative of a variable similarity can secretly contribute an order-\(h\) commutator to (A).

## 2. Finite-history classical symbol and quantitative norm comparison

Use that the common order-zero return has the physical central evolution on its outer band. Its complementary power estimate gives the uniformly norm-convergent sandwich
\[
L_* K R\,U^{-1}
=U^{-T} C (E_0^{\rm mod})^T K(E_0^{\rm mod})^T J U^{-T-1}
       +O(\rho^T).                                      \tag{B}
\]
The principal symbol of this sandwich is \(i a_T(x)\), defined with no stable/unstable smooth-section assumption. Start the vertical fibre at 0 before the \(T\) whole physical \(F\) steps preceding the central kick. If \(x\) is the output of the central step, its predecessor is \(F^{-1}x\), and its predecessor at the beginning of the history is \(F^{-T-1}x\). Follow the same bare vertical step and real polynomial vertical control fields as in TRACE-765, and let \(a_T(x)=-i\int_0^\tau b(C_t L F^{-1}x,\beta_{T,t})\,dt\) on the central kick. This is a fixed finite history function, real by the formal real slice of TRACE-765 §J, which is invariant starting at 0, not just for cyclic initial data.

Justification, including the rate as \(T\) grows proportionally to \(\log N\):

* In the \(2T+1\) step sandwich there is a single \(b\) insertion. Apply the absolute polynomial Fock/moment hierarchy of TRACE-765 §E, all other orders zero. On monomial degree \(d=k+|m|\), the ordinary Fock norm for the normalized \(z^k\) vector and weighted \(\ell^1\) moment coefficients make each order-zero label raise degree by at most a fixed number, with absolute column sum at most \(C(1+d)\). The \(b\)-multiplication is a bounded finite set of vertical shifts; one such insertion also fits that bound. The bare step contributes \(\lambda^{-d}\) or smaller. At total \(\ell\) labels in one kick the simplex factorial gives the bound \((C\tau)^\ell\prod_{u=1}^{\ell}(d+C'u)/\ell!\), with the one designated insertion costing a fixed factor and a polynomial in \(\ell\). Summing over the finite Fourier labels and also weighting by \(2^\ell\) leaves a bounded absolute column sum after the bare step: use the same rising-factorial/geometric radius bound as TRACE-765 §E, with enormous room at the literal \(\tau\). Consequently the whole word expansion, when multiplied by any fixed power of its total label count, costs only \(O(e^{cT})\), not \(e^{cT^2}\). The Gaussian-test uniqueness argument in §E still applies with one bounded polynomial moment insertion, so this is the real packet-space sandwich, not an asserted convergence of the full shifted transfer on the Fock space.
* Move all exact guiding powers \(U\) to the left of each chronological word. Its label factors become conjugates of \(A_{N,d,t}=M_N^{-1}K_t^{-1}W_dK_t M_N\) by \(U^j\), \(0\le j\le 2T\). They are unitary. Finite Weyl composition and fixed-time Egorov give \(U^{-j} A_{N,d,t} U^j=Q_N(e(d\cdot C_t L F^j(\cdot)))+O(h^2 e^{cT})\) uniformly in the finite label set and \(t\in[0,\tau]\). Iterate one-step Egorov, using that composition by \(F^{\pm1}\) in each fixed \(C^r\) norm is bounded. \(Q_N\) is the ordinary-half physical Weyl quantization. Its product bound \(\|Q_N(u)Q_N(v)-Q_N(uv)\|\le C h\|u\|_{C^r}\|v\|_{C^r}\) for fixed sufficiently large \(r\) follows directly from \(|e^{i\pi h\sigma(k,\ell)}-1|\le \pi h |k||\ell|\) and absolutely summing Fourier modes.
* Each scalar label symbol has unit pointwise modulus. Leibniz on a product of \(\ell\) of them costs \((1+\ell)^r e^{c_rT}\) in \(C^r\), because at most \(r\) factors are differentiated. Telescope the product comparison using that every actual matrix factor has norm 1, the Weyl product bound and the Egorov errors. The resulting total single-word error is \(O(h(1+\ell)^{r+2} e^{c_rT})\). Sum with the preceding absolute Dyson bound. It is essential not to multiply a \(C^r\) cost for each undifferentiated label.
* After replacing the letters by scalar controls, the order-zero normalized vacuum law in TRACE-765 §C remains \(R_y\delta_{(y,P)}\) and has total vacuum 1. The middle insertion multiplies this solution by \(b\) evaluated on the current real fibre, so subsequent zero-order propagation carries that factor unchanged to readout. The factor \(U^{2T+1}\) had been moved to the left; conjugating by \(U^{T+1}\) in (B) places the scalar symbol at the central output, as in the definition of \(a_T\). One final Egorov comparison costs \(O(h^2 e^{cT})\), since the ordinary fixed-order derivatives of the explicit finite history are \(O_r(e^{c_rT})\). Thus (B) yields
\[
\|L_* K R U^{-1}-iQ_N(a_T)\|\le C(\rho^T+h e^{cT}).        \tag{C}
\]

The central-kick b integral is imaginary and phase invariant. From the contraction, \(a_{T+1}(x)-a_T(x)=O(.2^T)\) uniformly (the last \(T\) forcing steps and the central kick agree). Interpolating this sup bound with exponential \(C^1\) growth shows that for some fixed \(0<\alpha<1\), the \(a_T\)'s are uniformly bounded in \(C^\alpha\) and converge there to \(a_\infty\) (choose \(\alpha\) strictly small). On a periodic orbit \(\sum a_\infty=-i B_{m,x}\), because the cyclic fibre is its infinite past fixed fibre. Uniformity here requires no analyticity of the limiting symbol. As a sign check, \(a_T=-\tau b_1+O(\tau^2)\) uniformly in \(T\) by TRACE-765 §I and the small fibre displacement.

Take \(T=\lfloor\kappa\log N\rfloor\) with fixed \(\kappa>0\) sufficiently small. Some \(\delta>0\) gives the RHS of (C) \(O(N^{-\delta})\). Also \(\|Q_N(a_T)\|=O(1)\) by (C). With the Hermitian real Weyl symbol \(a_T\),
\[
\boxed{~V_{N,s}=\exp(i(s-1)Q_N(a_T)/N)U_N\ \text{is unitary},\quad
 \|\mathsf B_s-V_{N,s}\|=O(N^{-1-\delta}).~}               \tag{D}
\]
This handles the actual first correction (not a hypothesized smooth fixed coboundary). It leaves \(\delta\) small and does not assert an \(O(N^{-2})\) match to the zero-scalar band.

## 3. Exact whole-band estimate from the genuine unitary path

Write \(\mathcal V_N(A)=\sum_m w(m/N)|\operatorname{tr}_N A^m|^2\) and \(R_U=R_U(1)=N^{-2}\sum_{a,b}P_{e^{-1/N}}(\theta_a-\theta_b)\) including equal indices, in circular radians. \(R_U=O(N/\log N)\) by TRACE-115. The unitary path in (D) has eigenangle matching to \(U\) with maximum displacement \(C/N\) and phase velocities \(N\theta_j'(s)=\langle \psi_j(s),Q_N(a_T)\psi_j(s)\rangle\) a.e. (finite analytic Rellich charts; handle crossings by continuous matching). The Poisson weights of matched phase differences are comparable, so \(R_{V_{N,s}}\ll R_U\). Apply the doubled-resolvent comparison of TRACE-765 §K to (D) at \(r=e^{-1/N}\); \(N\|\mathsf B_s-V_{N,s}\|\ll1\), and the canonical real weights have the required two differences. This gives
\[
|\mathcal V_N(\mathsf B_s)-\mathcal V_N(V_{N,s})|
   \le C N^{-\delta}R_U.                                   \tag{E}
\]
The graph-to-band error in normalized \(P_{N,s}\) is exponentially small for \(m\asymp N\), uniformly in \(s\) bounded; the periodic coefficients have modulus one, and neither the stable vertical determinant nor the bands move out of their fixed gaps. Thus \(\mathcal V_N(\mathsf B_s)\) in (E) can be replaced by \(N^{-2}\sum_m w|P_{N,s}(m)|^2\).

Let \(J=\lfloor c\log N\rfloor\) with another small fixed \(c>0\) and put \(\bar a_T=\int_{\mathbb T^2}a_T\). In the \(V_{N,s}\) eigenbasis put \(\upsilon_j(s)=\langle\psi_j,Q_N(a_T-\bar a_T)\psi_j\rangle\). Use the \(J\)-step conjugation average of this same operator under \(V_{N,s}\). The diagonal is unchanged, and the averaged operator is Weyl quantization of \(J^{-1}\sum_{r<J}(a_T-\bar a_T)\circ F^r\) up to \(O(J/N+N^{-2} e^{C(T+J)})\) in norm, by replacing the \(V_{N,s}^r\)'s by \(U^r\) and then Egorov. Normalized trace products have error \(O(N^{-1}e^{C(T+J)})\) by the Weyl product estimate and Fourier aliases. The real area-preserving map is topologically mixing Anosov, with the same Gibbs measure and exponential correlation bound in a fixed Hölder norm as TRACE-416; the uniformly \(C^\alpha\) centered observable therefore has classical averaged \(L^2\) norm \(O(J^{-1/2})\). Choosing \(T,J\) constants small simultaneously proves the *path-uniform* bound
\[
\frac1N\sum_j|\upsilon_j(s)|^2\le C/\log N.                 \tag{F}
\]
The scalar mean velocity cancels **exactly** from the pair derivative below.

For the exact tent kernel \(k_N(t)=N^{-1}\sum_m w(m/N)\cos(mt/N)\), let \(d_N(t)\) be distance mod \(2\pi N\). Two discrete differences of \((m/N)w(m/N)\) give \(|k_N'(t)|\le C/(1+d_N(t)^2)\). The full canonical energy is \(N^{-1}\sum_{j,k} k_N(N(\theta_j-\theta_k))\). Differentiating gives a signed pair commutator \(\upsilon_j-\upsilon_k\), with no scalar velocity and no contribution of the equal-index plateau. Thus, writing \(\theta^0\) for the matched phases of the original \(U_N\) and \(W_j=\sum_k (1+d_N(N(\theta_j^0-\theta_k^0))^2)^{-1}\), uniform bounded microscopic displacement gives
\[
|\partial_s\mathcal V_N(V_{N,s})|
  \le \frac C N\sum_j |\upsilon_j(s)|W_j.                   \tag{G}
\]
The actual short-log trace bound + positive Fejér gives original empirical phase arcs \(\mu(I)\le C(|I|+1/\log N)\); in dyadic annuli this gives \(W_j\le C N/\log N\) for every \(j\). (F), (G), and (E) prove the unconditional **full signed removal** bound
\[
\left|N^{-2}\sum_m w(m/N)|P_{N,0}(m)|^2-\mathcal V_N(U_N)\right|
     = O\big(N/(\log N)^{3/2}\big).                        \tag{H}
\]
This improves the previous absolute order \(N/\log N\) for the *difference*, not the size of either full energy and not \(o(1)\).

## 4. A precise additive criterion weaker than a third moment

Use the \(N\) half-open original unfolded bins of width one in turns, with occupancies \(v_i\). \(W_j\le C(K*v)_{i(j)}\) for \(K(r)=(1+\operatorname{dist}(r,N\mathbb Z)^2)^{-1}\), of bounded \(\ell^1\) norm. Put \(v^{>D}_i=v_i1_{\{v_i>D\}}\). Splitting the convolution at \(D\) in (G), applying (F) to the bounded part and \(\sup|\upsilon_j|\le C\), then using Cauchy and Young on bin coordinates for the tail, gives
\[
\begin{split}
|\Delta\mathcal V_N|\le C\bigg(&D/\sqrt{\log N}
+\Big(N^{-1}\sum_i v_i^2\Big)^{1/2}
 \Big(N^{-1}\sum_{v_i>D}v_i^2\Big)^{1/2}\\
&+N^{-\delta}\big(1+N^{-1}\sum_i v_i^2\big)\bigg).         \tag{I}
\end{split}
\]
Here \(R_U\le C N^{-1}\sum_i v_i^2\) by the same convolution. In particular uniform integrability of \(v_i^2\) under uniform bin sampling makes the **actual complete signed** correction \(o(1)\), without a bound on a third point correlation. Uniform integrability is a genuine missing statement for the physical spectra; it does not follow from the Abel cap or from global QE. Statement (I) is not implied by retaining only individual coherent sectors.

Optional quantitative variant: TRACE-416's Gaussian pressure proof can use this uniformly Hölder finite-history family instead of the fixed kick. For the centered sums, the Ruelle tilt uniform in \(T\) follows from the uniform Hölder ball (choose the fixed tilt disk small using its operator norm), and the fixed-order derivatives of \(\exp(z\sum_{r<J}(a_T-\bar a_T)\circ F^r)\) grow at most \(e^{C(T+J)}\) for bounded \(z\). Weyl multiplication, Duhamel and trace give uniform \(\frac1N\sum_j e^{c J\upsilon_j(s)^2}\le C\) exactly as TRACE-416, uniformly in \(s\). The physical upper bound in (G) then also gives \(C R_U J^{-1/2}\sqrt{\log(2+C N/(JR_U))}\) for the path part by integrating the tail \(\min(CR_U,C(N/J)e^{-cJt^2})\). This still does not force unweighted \(o(1)\). A bounded \(N^{-1}\sum v_i^2\sqrt{\log(2+v_i)}\) yields rate \(O((\log N)^{-1/2})\) in (I)'s conclusion by Gaussian Young: \(t W\le C e^{c t^2}+C W\sqrt{\log(2+W)}\). Sum over bins, use \(v_i W_i\sqrt{\log(2+W_i)}\le \varphi(v_i)+\varphi(W_i)\) for \(\varphi(t)=t^2\sqrt{\log(2+t)}\); Jensen with the positive bounded-\(\ell^1\) convolution gives the claimed bin bound (or use the equivalent convex integral of \(2t\sqrt{\log(2+t)}\)).

## 5. Weak local and coherent trace comparison without occupation control

The exact zero-scalar band need not be normal. Let \(B=\mathsf B_0\),
\(V=V_{N,0}\) from (D), \(\epsilon=\|B-V\|\), let \(\sigma_j\) be
the singular values of \(B\), and let \(r_j=|\lambda_j(B)|\). Both
\(\sigma_j,r_j\in[1-\epsilon,1+\epsilon]\), by the norm and inverse
norm bounds. Schur triangularization has diagonal \(\lambda_j\) and
strict upper triangular part \(R\). Since
\[
  \|R\|_F^2=\sum_j\sigma_j^2-\sum_jr_j^2,\qquad
  \sum_j\log\sigma_j^2=\sum_j\log r_j^2,
\]
Taylor expansion of \(\log x\) at \(1\) gives \(\|R\|_F^2\le C N\epsilon^2\).
The unitary obtained by replacing that Schur form with the diagonal
\(\lambda_j/r_j\) is therefore within \(C\sqrt N\epsilon\) of \(V\)
in Frobenius norm. Apply Hoffman–Wielandt only between these two
unitaries. The resulting matched phases have RMS shortest angular
distance \(O(\epsilon)\).

Equation (F), integrated over the path, gives an unfolded RMS phase
difference \(O((\log N)^{-1/2})\) between \(V_{N,0}\) and \(U_N\) after
removing the common angle rotation \(-\bar a_T/N\) on \(V_{N,0}\).
Combining the two pairings and using (D) preserves that bound for the
eigenphases of \(\mathsf B_0\) read by radial projection. For a test
\(f\in C_c^1(\mathbb R)\), couple the uniformly chosen origins by the
common rotation. The expected absolute difference of its local linear
statistics is at most \(\|f'\|_1\) times the mean absolute matched
unfolded displacement: integrate each shifted test over one period,
then sum. For an interval use its two translated endpoints, giving
the same estimate with constant \(2\). Consequently the physical and
radially read b-free spectra have the same possible weak point-process
limits and the same asymptotic bounded count and void tests.

For the complex normalized matrix traces, remove the same known
scalar rotation. The elementary bounds
\(\left|e^{im\theta}-e^{im\phi}\right|\le |m|d(\theta,\phi)\)
and \(\sup_j|r_j^m-1|\le C |m|\epsilon\) for \(|m|\le C_0N\)
give, uniformly in that range,
\[
 \left|\operatorname{tr}_N U_N^m
       -e^{im\bar a_T/N}\operatorname{tr}_N\mathsf B_0^m\right|
 \le C_{C_0}\big((\log N)^{-1/2}+N^{-\delta}\big)=o(1).
\]
Here \(\mathsf B_0\) is invertible at large \(N\); the orbit formula
for its trace is used for positive \(m\asymp N\) with the previously
calibrated common phase and exponential error. This gives
unconditional transfer of an order-one normalized coherent single
trace signal. It does not sum \(O(N)\) such errors in the squared
canonical band; that comparison uses (H)–(I).

Dependencies: TRACE-765 §§C–K (real packet hierarchy, exact physical band, norm/graph and parity), TRACE-778 §1, TRACE-115 short-log/Abel, finite Weyl/Egorov and classical mixing as in TRACE-416. The [earlier ergodic spectral transfer](../../supplement/fixed_map/ergodic-transfer/ergodic_spectral_transfer.md) handled prescribed smooth unitary perturbations; this argument realizes the actual zero-scalar band first and then uses the path. No native numerical run is used here. No value or sign is claimed for the canonical residual or the CUE comparison.


## 6. Sharp scope check for the signed canonical kernel (not a physical counterexample)

Even \(R_U=O(1)\), exact short-clock bounds \(O(N^{-1/2})\), bounded microscopic motions and Gaussian kinetic tails at scale \(J^{-1/2}\) cannot alone replace the bin-square UI in (I). Here is a simple-spectrum control for the **canonical tent**, not just a compact auxiliary test. Set \(b=2\lfloor\sqrt N/2\rfloor\), replace the \(b\) contiguous middle sites of the \(N\)-clock by \(b\) distinct unfolded radian points in a width-\(N^{-2}\) interval about zero, leaving a gap down to the next background sites at circular distance \(\asymp b\). Each background point stays fixed. Move one half of the new cloud by \(+a\) and its other half by \(-a\) in unfolded radians, for any fixed sufficiently small \(a>0\). The rank-\(b\) perturbation changes every normalized clock trace by at most \(2b/N\) (the original undisturbed clock has zero traces at \(1,\ldots,N-1\)). The bin-square moment is \(O(1)\), hence \(R_U=O(1)\). The centered velocity RMS is \(a\sqrt{b/N}\), and its global Gaussian pressure has \(\frac1N\sum e^{c J\upsilon_j^2}\le1+(b/N)e^{cJa^2}=O(1)\) for any fixed \(J/\log N\) if \(a\) is small enough.

The background-background pairs cancel in the comparison. The cross terms with the cloud have \(O(N^{-1})\) total magnitude by \(|k_N(t)|\le C/(1+d_N(t)^2)\) and \(\sum_{j\ge c b}j^{-2}=O(1/b)\). Half the ordered cloud pairs are opposite movers, from distance \(o(1)\) to distance \(2a+o(1)\), and there are no other changes. The signed canonical energy difference tends to
\[
  \frac12\int w(t)\,[\cos(2a t)-1]\,dt<0 .
\]
This deliberately non-native diagonal control does not have the physical semiclassical dynamics; it isolates why merely globally small velocities with bounded \(R_U\) do not imply a small additive change of the complete signed energy.


An alternative additive criterion from the same layer-cake bound: use \(M_N=C\max_i v_i\) as the uniform upper bound for \(W_j\), rather than \(CN/J\). Then the path comparison costs \(O(R_U\sqrt{\log(2+M_N/R_U)/J})\). In particular **bounded \(R_U\) and subpolynomial maximal unit-bin occupancy** (\(\log M_N=o(\log N)\)) already suffice, even when bin-square uniform integrability has not been shown. This uses the genuinely uniform Gaussian tilted-pressure bound of §4, whereas (I) uses only quantum-ergodic variance. Neither extra occupancy control is currently available for the native tower.
