# Actual critical-width spectral-neighborhood majority probe on the restricted opposite resonance generator

**Native candidate; independent review required.** Keep the actual inverse-iterated-log hard physical aperture P, rank r=Na, relative QE and macro interval discrepancy D_N=O(1/log N) of 77f805ca and 758071db. Select actual eigenbasis label J uniformly independently of the common uniform origin Θ. For fixed nonnegative smooth compactly supported profile g with c_g=(2π)^−1 ∫g>0, use the actual spectral-neighborhood Gaussian probe at the ORIGINAL critical width a:
\[
 B_J=P E_{\theta_J,g}^{(a)}P,\qquad
 \Pi_J=P-|q_J\rangle\langle q_J|,\quad q_J=P e_J/\|P e_J\|
\]
when Pe_J≠0, and Π_J=P otherwise. Draw a genuine centered complex Gaussian \(\xi_J\) with trace-one covariance \(\Sigma_J=\Pi_J B_J\Pi_J/\operatorname{Tr}(\Pi_J B_J\Pi_J)\), and let \(h_J=\xi_J/\|\xi_J\|\) (where the covariance denominator will be nonzero uniformly for large N). Put \(v_J=\sqrt{1-a}e_J+\sqrt a\,h_J\). The field construction is root-independent conditional J, exactly the type in b345edf7 but now at original width a, where the global covariance is not trace-norm flat (cf. fcd58348 and 44c46057).
For fixed \(R>0\) let \(A_R=\{|\cot((\Theta-\theta_J)/2)|\le R a\}\). For every fixed maintained smooth positive determinant-ratio product \(F_N\), with exact one-level π flip \(U_e=R_{e_J}U\),
\[
 \frac1a\,E\,{\bf1}_{A_R}
       [F_N(R_{v_J}U,\Theta)-F_N(U_e,\Theta)]
   = \frac1\pi\int_{-R}^{R}
       E_{\Theta,Haar h_*}[F_N(R_z(h_*)U,\Theta)-F_N(U,\Theta)]\,dz
         +o_R(1).                                                         \tag{1}
\]
Here \(R_z\) is the same cot-level reflection convention as b42418fb. This is a **restricted first-order generator comparison at the actual critical structured probe**, not a full structured-probe stationarity result. It uses the new doubly microscopic covariance f65dfa (also independently 175fbe96), a quantitative growing-window extension there, and a conditional mean gauge estimate proved below. No independence of actual eigenvectors or external full-Haar physical probe is assumed. The local law of the *structured* Gaussian marks becomes Haar on the opposite rare resonance through actual native estimates, although its global covariance has a different critical spectral law. The complementary selected labels for this structured probe are NOT evaluated; what (1) alone gives is a structured restricted strip whose vanishing for all large R would imply \(J_N(F;U)\to0\) by the existing unshifted cutoff theorem b42418fb. We prove neither that vanishing nor Sine2/J2.

We use only the all-odd scope of the maintained actual relative QE, macro discrepancy, positive Gibbs recurrence and short Egorov sources. The double-micro proof uses no nonzero-net short supertrace 1540.

## 1. Uniform trace normalization and quantitative local block covariance

Write \(p_i=\langle e_i,P e_i\rangle\). The actual relative QE gives
\[
  \frac1N\sum_i(p_i/a-1)^2\le \sigma_N^2,\quad
  \sigma_N^2\le\frac{(\log\log N)^C}{a\log N}+o((\log N)^{-D})
\]
with a suitable fixed D. In particular \(\sigma_N\) is smaller than every prescribed fixed positive power of a. For any θ the spectral support of \(E_{\theta,g}^{(a)}\) has at most \(CNa\) labels by deterministic \(D_N=o(a)\). Cauchy--Schwarz gives
\[
 \left|\operatorname{Tr}(P E_{\theta,g}^{(a)})-
                   a\operatorname{Tr} E_{\theta,g}^{(a)}\right|
       \le C N a^{3/2}\sigma_N.
\]
Also the deterministic empirical interval discrepancy and the bounded variation of the periodized smooth profile give uniformly \(\operatorname{Tr} E_{\theta,g}^{(a)}=Na c_g+O(ND_N)\). Compressing off q_J changes the ordinary trace by at most O(1) since the spectral multiplier is bounded. Hence uniformly in J,
\[
 \operatorname{Tr}(\Pi_J B_J\Pi_J)=Na^2c_g(1+o(a^K))
          \quad\text{for every fixed }K>0,\qquad
 \|\Sigma_J\|_{\rm op}\le C/(Na^2).                                        \tag{2}
\]
All relative errors here use \(a^{-K}=\log^{o(1)}N\) and actual QE/discrepancy rates; there is no assumption of global trace-norm flattening. The Gaussian norm satisfies \(E\|\xi_J\|^2=1\), \(\operatorname{Var}(\|\xi_J\|^2)=\operatorname{Tr}\Sigma_J^2\le C/(Na^2)\).

We need the following quantitative version of f65dfa, valid for a growing microscopic-scale window of unfolded length \(L\), \(1\le L\le a^{-K_0}\) for any specified fixed \(K_0\). Let \(M_{\Theta,L}=E_{\Theta,f}^{(L/N)}\) with fixed smooth compactly supported \(f\ge0\), and set
\[
 X_{\Theta,v,L}=M_{\Theta,L}^{1/2}
   (P E_{\Theta+\omega_0+av,g}^{(a)}P-a c_g P)M_{\Theta,L}^{1/2}
\]
for separated \(\omega_0\) and \(|v|\le V\) with V fixed. Then for some fixed \(\eta>0\) from positive recurrence,
\[
 E_\Theta\sup_{|v|\le V}\|X_{\Theta,v,L}\|_{\rm HS}^2
       \le C_V L a^{4+2\eta},\qquad
 E_\Theta\sup_{|v|\le V}\|X_{\Theta,v,L}\|_1
       \le C_V L a^{2+\eta}.                                               \tag{3}
\]
This follows with the stated power directly from the signed two-micro proof f65dfa. Here microscopic coefficients are \(u\widehat f(uq)/(2\pi)\), \(u=L/N\), so their \(\ell^2\) square and two-coefficient absolute convolution bound become O(u); the coefficient envelope for the long centered Fourier sum is \(C_M u^2(1+u|q|)^{-M}\). The translated Fejér long-calendar proof there applies on windows of length \(\lfloor1/u\rfloor\gg H=c\log N\), with the same arc bound \(O(J/H)\). After restoring the ordinary trace, the centered error is \(O(L\sqrt{J/H})\), smaller than L times every fixed power of a. Hard-to-soft trace-norm replacement after exact common-origin integration costs \(O(L\eta_N)\), negligible with the stipulated fixed thin-margin exponent. The scalar Fourier convolution becomes \(u\widehat{f^2}(u(-d-e))/(2\pi)\), replaced by \(u\int f^2/(2\pi)\) with error \(O(u^2 D)\), negligible after ordinary trace because \(L,D=\log^{o(1)}N\). The opposite scalar sum in f65dfa (9) is explicitly \(O(a^{2+\eta})\) after decreasing \(\eta\le1\); its square multiplied by L gives the first assertion at each v. The argument applies to the real signed derivative \(-g'\) with its centered mean zero; the uniform constant in bounded scaled shifts is unchanged. The fundamental theorem of calculus and Cauchy in v then bound the expected supremum of the squared HS norm by \(C_V L a^{4+2\eta}\). Exact root intensity gives \(E\operatorname{rank} M_{\Theta,L}\le C_f L\); matrix Cauchy and expectation Cauchy prove the second bound. For sharp microscopic interval projections of unfolded length O(L), take a fixed positive smooth upper comparison \(M_+\) and use positivity in each factor of \(\operatorname{Tr}(M D M D)\) for Hermitian D. The derivative estimate and sup are retained by making this comparison for every v and for the derivative. This justifies (3) also for those sharp windows. All constants are uniform on each fixed separated angular set.

## 2. Condition on the actual rare opposite strip, not independent eigenweights

Let \(E_c\) denote expectation conditional on \(A_R\) for the actual pair (Θ,J), with R fixed positive. Its probability is \(p_N=2\arctan(Ra)/\pi\asymp_R a\) exactly: conditional on every J the angle difference is uniform. Thus J remains uniform on labels under conditioning; conditional on J, Θ is uniform in the same angular-width O_R(a) antipodal band about θ_J+π. Conditional on Θ, the fraction of labels in this band is \(O_R(a)\) by deterministic macro discrepancy, so the Θ marginal of \(E_c\) has density bounded by a fixed constant relative to uniform Θ. The same statements hold with a fixed unfolded offset x/N inserted in the microscopic window (uniform on compact x).

For J satisfying \(A_R\), write θ_J=Θ+π+av with |v|≤C_R, circularly. By the conditional fraction bound and (3), for the hard micro window projector \(M_I\) of width O(L/N) around Θ plus a fixed unfolded offset,
\[
 E_c\|M_I(B_J-a c_g P)M_I\|_{\rm HS}^2\le C_R L a^{4+2\eta}.
\]
Projection-off-e_J changes the compressed covariance by rank terms whose HS norm squared is at most \(C\|M_I q_J\|^2\), from \(Q_J B_J+B_J Q_J-Q_J B_J Q_J\), Q_J=|q_J><q_J|, bounded \(\|B_J\|\) and \(\|M_I\|\le1\). Before conditioning on \(A_R\), \(E_\Theta\|M_I q_J\|^2=O(L/N)\) for every fixed J by exact common-origin average. Dividing by \(p_N\) therefore bounds the conditioned projection correction by O(L/(aN)), negligible compared with \(L a^{4+2\eta}\). Using uniform (2) to normalize, and the actual local relative QE input of 77f805ca on windows of length L=\(\log^{o(1)}N\), gives
\[
 E_c\|N M_I\Sigma_J M_I-M_I\|_{\rm HS}^2
    \le C_R L(a^{2\eta}+\sigma_N^2)+o(L a^K),\qquad
 E_c\|M_I\Sigma_J M_I\|_{\rm HS}^2\le C_R L/N^2.                             \tag{4}
\]
For clarity, the local QE estimate is \(E_\Theta\|a^{-1}M_I P M_I-M_I\|^2_{\rm HS}\le C L\sigma_N^2\) (the same spectral stripe estimate used at \(L=(\log N)^{1/4}\) in 77f805ca), and conditioning on A_R preserves it up to a constant by the Θ marginal bound. Exact intensity gives \(E_c\operatorname{Tr}M_I\le C_R L\); this controls the corresponding second-moment norm of \(a^{-1}M_I P M_I\), used in the negligible normalization correction from (2). The bound holds uniformly on fixed offset compact sets. For fixed L the expected trace-norm difference of the scaled covariance on the micro window from its identity tends to zero by rank Cauchy--Schwarz.

We shall also use the one-window intensity
\[
 E_c \operatorname{Tr}(\Sigma_J M_x)\le C_R/N                                \tag{5}
\]
for hard microscopic window \(M_x\) of any fixed unfolded length centered at Θ+x/N, uniformly for |x|/N≤c_0 with a fixed \(c_0<\pi/2\). This uses the same fixed-window trace-norm comparison (3) with base origin shifted to Θ+x/N and separation \(\omega_0=\pi-x/N\), still uniformly separated. The conditional J fraction and bounded scaled shifts are unchanged. The normalization (2) and projection correction (or the same trace-norm estimate) give (5). No assumption that J and local original spectrum are independently distributed conditional A_R is made.

## 3. Deterministic conjugate-field gauge comparison

The centered Gaussian covariance itself depends on J but is independent of Θ conditional J. We prove that its **mean absolute cot field** differs from the full Haar mean by \(o(1)\) in probability under \(E_c\), not merely after subtracting its value at one reference probe. This is necessary because the restricted cot-level interval in (1) is unshifted.

Consider first the signed measure
\[
 \mu_J=\sum_i\left[\frac{\langle e_i,B_J e_i\rangle}{Na^2 c_g}
                       -\frac{p_i}{Na}\right]\delta_{\theta_i}.
\]
It has total absolute mass O(1) uniformly in J by (2). Its difference from the measure with weights \(\langle e_i,\Sigma_J e_i\rangle-p_i/(Na)\) has total variation \(o(a^K)\) for every fixed K, using normalization (2) and the bounded rank-two projection trace norm \(O(1)/(Na^2)\). The weighted cot weak-\(L^1\) law for signed real weights (split into two positive finite measures and use the exact finite Cot/Cauchy law) shows that the cot transform of this error is \(o(1)\) in conditional probability: for each J, uniform Θ on its band costs at most inverse band fraction \(O(1/a)\) compared to the full circle. Shifting Θ by x/N leaves the same estimate.

For every fixed-width scaled relation strip \(I_{\omega_0}=\{\theta:\operatorname{dist}(\theta,\omega_0+[-V a,V a])=0\}\) separated from zero, the following averaged total variation estimate holds:
\[
       E_J |\mu_J|(\theta_J+I_{\omega_0})
                    \le C_{\omega_0,V}\, a^{1+\eta}.                       \tag{6}
\]
The constants are uniform on a fixed separated angular set and fixed V. Proof: enlarge the fixed scaled strip by a bounded amount and put a sharp microscopic window around an auxiliary uniform root Θ'. For each pair (i,J) with \(\theta_i-\theta_J\in I_{\omega_0}\), all Θ' within a fixed angular distance O(1/N) from θ_i then have J in that enlarged relative strip about Θ', with i in the micro window. Diagonal pinching yields
\[
 \frac{c}{N^2}\sum_{\theta_i-\theta_J\in I_{\omega_0}}
             |(B_J)_{ii}-a c_g p_i|
 \le E_{\Theta'}\frac1N\sum_{J\ {\rm in\ enlarged\ relation\ strip}}
        \|M^{1/2}(B_J-a c_g P)M^{1/2}\|_1 .
\]
The fraction of selected labels on the right is \(O(a)\) for every Θ' by macro discrepancy; (3) at L fixed and uniform bounded center shifts makes the expected sup norm \(O(a^{2+\eta})\). Dividing by \(a^2 c_g\) gives (6) exactly. No randomness of individual eigenstate weights is used.

Now for \(\Theta\) in the antipodal band of J, split the circle as follows. A fixed sufficiently wide antipodal neighborhood \(W_J\) of width \(O_R(a)\), containing the shifted origin \(\vartheta=\Theta+x/N\) with fixed offset, has \(E_J|\mu_J|(W_J)\le C_R a^{1+\eta}\) by (6). Conditional on J, the signed weighted cot weak-\(L^1\) estimate on the full circle for \(\mu_J|_{W_J}\) can be divided by the band fraction \(\asymp_R a\); (6) shows that its cot transform tends to zero in conditional probability. Outside this neighborhood, but excluding a fixed c-neighborhood of θ_J for arbitrarily small fixed c>0, use dyadic angular shells of radii \(d\ge C_R a\) about θ_J+π. Each shell of length O(d) is covered by O(d/a) separated relation strips as in (6) (constants can depend on fixed c). The cot multiplier at \(\vartheta\) is bounded by C/d there. Thus its expected absolute contribution is \(O_c(a^\eta)\) per shell, and the sum of O(log(1/a)) shells tends to zero. On the excluded c-neighborhood of θ_J the cot multiplier is \(O(c+a)\), because the origin is antipodal; the total variation mass is O(1). First send N→∞ and then c→0. This proves conditional gauge comparison of the structured covariance with the physical Haar mean. Finally \(\sum_i|p_i/(Na)-1/N|\le \sigma_N\), and this measure is fixed independently of J and Θ. Exact global cot weak-\(L^1\), together with the bounded Θ marginal density under \(E_c\), bounds its contribution by \(o(1)\) in probability. We conclude, uniformly for each fixed compact of offsets,
\[
    \operatorname{Tr}\left(\Sigma_J\,\operatorname{cot}_\vartheta\right)
           -\frac1N\sum_i\cot((\vartheta-\theta_i)/2)
          \longrightarrow0
                    \quad\text{in conditional probability},               \tag{7}
\]
where \(\operatorname{cot}_\vartheta\) is the diagonal matrix of those real cot values (finite off the original poles, a.s.). This estimate controls the mean gauge of the **actual selected spectral-neighborhood covariance**; no condition on the native unweighted conjugate field itself is imposed.

## 4. Conditional Gaussian coupling and fluctuating far cot tails

Let \(\zeta\) be a full centered complex Gaussian of covariance \(I/N\), so that its normalized direction \(h_*\) is full Haar. We couple \(\xi_J,\zeta\) conditionally on Θ,J on a fixed finite micro window of radius \(L_0/N\) containing any fixed finite list of offsets. By (4) and rank Cauchy--Schwarz, the expected trace-norm difference of \(N M_I\Sigma_J M_I\) from \(M_I\) tends to zero for fixed L_0. Couple their scaled local Gaussian coordinates by the same standard Gaussian, using \(\|\sqrt A-I\|_{\rm HS}^2\le\|A-I\|_1\) for positive A against the scalar identity. Extend the coupling to the full vectors by conditional Gaussian disintegration; the full marginal law of \(\zeta\) is exactly iid conditional on Θ,J. The structured marginal law is exactly its original covariance conditional on J, not a root-selected probe.

Off a pole neighborhood of radius \(\delta/N\) at each fixed offset (conditional probability O_R(δ) by exact unit intensity and bounded Θ density), normalized local cot multipliers are bounded by C/δ. Cauchy--Schwarz in the local vectors, the above Gaussian coupling, and bounded expected local scaled mark mass from (4) therefore couple their local unnormalized quadratic cot fields in probability, for any fixed L_0, by letting N→∞ then δ→0.

For the centered random *far* cot field, no unsigned absolute cot tail argument is adequate. We use its Gaussian variance exactly. For a real diagonal multiplier D, the centered complex Gaussian quadratic form of \(\xi_J\) has variance \(\operatorname{Tr}(\Sigma_J D\Sigma_J D)\). Restrict D to a dyadic unfolded shell \(L\le N\operatorname{dist}(\vartheta,\theta_i)<2L\), L≥L_0; then \(\|D\|\le C N/L\) up to fixed circular constants. For \(L\le a^{-K_0}\) with a fixed \(K_0>2\), the shell is contained in the micro window of width O(L/N), so by (4)
\[
 E_c\,\operatorname{Var}(\xi_J^*D\xi_J\mid\Theta,J)
      \le (CN/L)^2\,E_c\|M_I\Sigma_J M_I\|_{\rm HS}^2
      \le C_R/L .
\]
This remains valid for signed D because the Hilbert--Schmidt norm bound takes absolute values of the matrix-element products. Summing the \(L^2\) norms of the centered fluctuations shell by shell by Minkowski gives O_R(\(L_0^{-1/2}\)) on this range. Haar covariance \(I/N\) has the same (or smaller) bound using only conditional mean local count.

For \(a^{-K_0}<L\le c_0 N/2\), cover the shell by O(L) fixed-length unfolded windows separated from θ_J; (5) gives \(E_c\operatorname{Tr}(\Sigma_J M_{\rm shell})\le C_R L/N\). With the uniform op bound (2),
\[
 E_c\,\operatorname{Var}(\xi_J^*D\xi_J\mid\Theta,J)
       \le (CN/L)^2\,\sup_J\|\Sigma_J\|_{\rm op}\,
                      E_c\operatorname{Tr}(\Sigma_J M_{\rm shell})
       \le C_R/(a^2 L).
\]
Its dyadic square-root sum is \(O_R(a^{K_0/2-1})=o(1)\); the remaining region at fixed angular distance ≥c_0/2 has bounded cot multiplier and variance \(O(1/(Na^2))\). Thus the absolute **centered fluctuations** of the whole far field can be discarded in \(L^2\) after \(L_0\to\infty\), uniformly in N at fixed R. This argument uses the sharp local HS compression control on growing windows, not the global operator bound alone at small L.

The deterministic mean difference of the entire cot field tends to zero by (7). Its local restriction difference also tends to zero in probability, by (4) and the same pole cutoff on fixed L_0. Hence subtracting it leaves the far deterministic mean difference negligible as well. Combining the coupled local fields, negligible centered far fluctuations, and deterministic means shows
\[
       \xi_J^*\operatorname{cot}_\vartheta\xi_J
          -\zeta^*\operatorname{cot}_\vartheta\zeta
                 \ \longrightarrow 0
                    \quad\text{in conditional probability}.               \tag{8}
\]
One can first take N large, then the local radius \(L_0\to\infty\), and the pole cutoff small. The full Gaussian field on the right is tight under \(E_c\): its normalized direction has exactly the finite Cauchy cot marginal when origin is globally uniform, its independent norm is concentrated, and the conditioned Θ density is bounded. Thus both unnormalized fields in (8) are tight. Since the uniform norm concentration from (2) and full Gaussian covariance implies both norms squared tend to one, normalizing the vectors preserves (8). This is a conditional comparison of **absolute** cot fields; an escaped common Hilbert gauge has not been silently omitted. All estimates are uniform on each fixed compact of unfolded offsets (even though only one fixed endpoint at a time is needed below).

## 5. Restricted majority flip and independent cot quantile

Take the actual selection J by its uniform empirical angular quantile at Θ, coupled with a fresh uniform T as in 83b521e9. Conditional on Θ and that quantile, perform the Gaussian coupling of §4 with full Haar marginal exact; because the full Gaussian marginal is constant conditional on Θ,J, the full Haar vector is independent of Θ,T. Let \(u_J=-(1-a)\cot((\Theta-\theta_J)/2)/a\). The coupled independent target \(u\) is Cauchy of scale \((1-a)/a\), with empirical CDF discrepancy \(O(D_N)=o(a)\) and quantile threshold comparisons as in 77f805ca. The event \(A_R\) is \(|u_J|\le R(1-a)\); its disagreement with \(|u|\le R(1-a)\) has probability \(O(D_N)\). At fixed unfolded endpoint, the selected cot level displacement from Θ to \(\vartheta\) is \(O(1/(Na))\), since \(A_R\) keeps the selected eigenangle antipodal and uniformly far from the original angular pole.

The structured and Haar absolute cot fields differ by \(o_p(1)\) conditional on A_R by (8), hence the exceptional event exceeding any slowly vanishing threshold \(\delta_N\) has **unconditional intersected probability** \(o(a)\). On the remaining event, endpoint sign disagreement requires the comparison Haar cot field to lie within \(\delta_N+O(1/(Na))\) of the scaled selected level \(u_J\). Conditional on Θ and the full Haar vector, the fresh target Cauchy level has density at most \(C a\), and the empirical quantile CDF changes an interval probability by \(O(D_N)\). Thus the sign discrepancy on \(A_R\) has probability \(o(a)\), after also replacing \(u_J\) by \(u\) (another \(O(D_N)\) threshold error). This conditioning is legitimate despite the structured field coupling to J: its exceptional error was removed by the unconditional intersected probability, and the remaining enlarged interval depends only on the independent Haar field. Exact rank-one interlacing transfers these signs to count differences for fixed endpoints.

For the maintained smooth positive determinant-ratio tests, integrate the exact endpoint sign representation against the uniformly integrable profile derivative, as in 77f805ca. On each fixed compact of unfolded offsets the \(o(a)\) estimate just proved is uniform. The remaining derivative tail, restricted to \(A_R\) or its coupled comparison event, has cost \(O_R(a)\) times its \(O(L_0^{-2})\) tail (and the event-disagreement \(o(a)\)); after division by a send the compact radius \(L_0\to\infty\). Consequently the restricted structured reflection expectation differs from the restricted full-Haar Cauchy mixture by \(o_R(a)\). The diagonal eigenstate π flip changes the positive local profile expectation by \(O(1/N)=o(a)\) even after restriction. Finally the Cauchy density divided by a converges uniformly to \(1/\pi\) on the bounded level interval \([-R,R]\), and the cutoff endpoint shift \(R(1-a)\to R\) is negligible for bounded tests. This proves (1).

This theorem deliberately does not assert the full first-order response of this critical-width structured probe without the restriction to \(A_R\): the complementary selected-label signed tail is still unknown for it. If the restricted left side of (1) were proved to vanish on the actual frozen dynamics for every arbitrarily large fixed R and the complete smooth ratio hierarchy, b42418fb's uniform unshifted PV cutoff bound would give native generator stationarity. That is the remaining genuine signed problem.
