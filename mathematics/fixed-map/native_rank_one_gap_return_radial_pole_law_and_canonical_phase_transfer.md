# Exact native rank-one detected gap return: classical outer radial pole law and canonical determinant-phase transfer

**Registry:** BGS-TRACE-1289.

**Theorem.** For the literal fixed-map 41-power tower, let \(Q_1=\operatorname{Ad}U_N\) on matrices with normalized Hilbert–Schmidt metric, and take a single fixed physical Weyl vector \(w=W_u\), \(u=(1,-2)\), in the ordinary state convention \(F=C_\tau L\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), where Ad U has bare label relabel \(L^{-T}\). In the inverse convention use the corresponding sign-reflected label. Let P project onto w, and restrict Q_1 to the actual cyclic space \(\mathcal H_c=\mathrm{span}\{Q_1^j w:j\in\mathbb Z\}\). Write its exterior compression (the detected complement within this cyclic space) as \(F_N\), with eigenvalues \(\eta_{Nj}\) including multiplicity. This is a rank-one deletion directly in the **full actual gap operator**, not the two-copy total-only monitored microscopic compression.

The dimension of \(\mathcal H_c\) is \(N(N-1)+b_N\), \(b_N\in\{0,1\}\). All \(0<|\eta_{Nj}|<1\). With \(a_{Nj}=\overline{\eta_{Nj}}\), the finite positive measures
\[
           \sigma_N=\sum_j(-\log|a_{Nj}|)\,\delta_{a_{Nj}}
\]
on the closed disk converge weakly to an explicit finite positive measure. Its interior part consists of the finitely many zeros of
\[
 f_\infty(z)=\frac{1-1/g_\infty(z)}{z},\qquad
 g_\infty(z)=\sum_{m\ge0}z^m
        \langle e(u\cdot x),\, e(u\cdot F^{-m}x)\rangle_{L^2(dx)}
\]
with multiplicity and mass \(-\log|a|\). Its boundary part is the absolutely continuous measure
\[
          -\log |f_\infty(e^{i\theta})|\frac{d\theta}{2\pi}.              \tag{A}
\]
Here \(e(s)=e^{2\pi i s}\), the inner product is conjugate-linear first, \(f_\infty\) extends holomorphically past the closed disk, \(f_\infty(0)\ne0\), and the density is integrable even at its finitely many possible boundary zeros.

In particular the total logarithmic radial deficit of the **actual exterior poles** is uniformly O(1); the winding of the detected return on the unit circle is \(\sim N^2\), but its winding at radius \(r=e^{-c/N}\), whenever the circle has no zero, is O_c(N). For any \(c>0\), any shrinking sequence of angular arcs \(I_N\) anywhere on the circle, uniformly in their centers,
\[
      \#\{j:|\eta_{Nj}|\le e^{-c/N},\ \arg\eta_{Nj}\in I_N\}=o(N).     \tag{B}
\]
Finite interior zeros may be kept in this count. Thus the radial delay poles that enter the Heisenberg interior disk cannot carry an order-N cluster in a shrinking angular arc.

For every fixed compactly supported Lipschitz weight w_0 on a positive clock band \([\alpha,\beta]\), \(\alpha>0\), put \(K_N(z)=\sum_{m\ge1}w_0(m/N)z^m\). Then the full literal signed canonical quantity admits the actual rank-one exterior **angular** transfer
\[
 \frac1{N^2}\sum_{m\ge1}w_0(m/N)|\operatorname{Tr}U_N^m|^2
    =\frac{N-b_N}{N^2}\,K_N(1)
        +\frac1{N^2}\sum_j K_N(\eta_{Nj}/|\eta_{Nj}|)+o(1).           \tag{C}
\]
The first term tends \(\int w_0\), in particular 8/3 for the canonical weight. The complex sum in (C) is retained with its full signed/phase value (its limiting imaginary part is automatically zero by the equality). The analytic trace difference before radial projection is \(O(\log N/N)\). No boundedness of the full statistic is assumed. Formula (C) **does not evaluate the remaining angular exterior sum**; (A)–(B) give quantitative radial pole information but not their unweighted microscopic angular law. This is a direct result about the true poles of an actual gap-operator deletion, rather than an arbitrary zero-set comparison.

## 1. Actual nonzero fixed-clock coefficient and cyclic dimension

Take the physical Weyl convention of TRACE659 G1–G2, \([k,v]=k_pv_q-k_qv_p\), \(W_kW_v=e([k,v]/(2N))W_{k+v}\). The actual smooth-symbol convention \(U^{-1}\operatorname{Op}(a)U\) pulls back by \(F=C_\tau L\) (FM001, and TRACE709 J8–J12); thus for the bare Ad U the integer Weyl label is \(L^{-T}u=v=(-1,-2)\). The exact bare metaplectic covariance in this convention has no variable scalar on these fixed ordinary labels (a fixed unit scalar, if a raw Weyl relabel is used, is immaterial for the magnitude bound below; fixed smooth Egorov identifies the physical correlation limit). The label difference is \(k=u-v=(2,0)\), and \([k,v]=4\).

The actual finite g in TRACE659 has Fourier coefficient \(g_{(2,0)}=-i/400\). Indeed solely the product \(r(q)\sin(2\pi q)/100\) contributes at frequency 2 with p-frequency zero: \(\cos(2\pi q)\sin(2\pi q)=\sin(4\pi q)/2\), all terms involving \(\cos(14\pi q)\) have frequency at least 5 there, and the last mixed term has nonzero p-frequency. For \(N\ge41\) no aliases occur from the finite support at this first step.

Write \(\mathcal G=iN[\operatorname{Op}(g),\,\cdot\,]\), a skew-adjoint generator in normalized Hilbert–Schmidt space. Its exact one-step Weyl coefficient at shift k has magnitude \(2N|\sin(\pi[k,v]/N)||g_k|\). For the displayed k,v this is at least \(16/400=.04\), since \(4\pi/N<\pi/2\) and \(\sin x\ge2x/\pi\) on that interval. The generator shifts at most 10 in integer \(\ell^1\) norm, with each coefficient bounded by \(2\pi|k|_1|v|_1|g_k|\). Applying this twice to the initial fixed label \(|v|_1=3\) uses intermediate labels of size at most 13, and \(\sum|g_k|<2\), so \(\|\mathcal G^2W_v\|_{HS,\mathrm{norm}}\le (40\pi\cdot3)(40\pi\cdot13)<10^6\). The exact unitary Taylor remainder bound
\[
   \|e^{\tau\mathcal G}W_v-W_v-\tau\mathcal G W_v\|
               \le\tfrac12\tau^2\|\mathcal G^2W_v\|
\]
follows by integrating the second derivative, using unitarity; it requires no estimate of \(\|\mathcal G\|\) itself. Since \(u\ne v\), the zeroth coefficient is zero. Consequently the actual first return coefficient \(C_N=\langle w,Q_1w\rangle\) satisfies
\[
                 .03\tau<|C_N|<.1\tau,\quad \tau=10^{-80}.             \tag{1}
\]
The upper uses \(2N|\sin(4\pi/N)|/400\le8\pi/400<.063\) and the same remainder. This proves in particular that W_u does not commute with U at any of these sizes (if it commuted then C_N=1).

By the independently audited native_two_transitive_floquet_monodromy_far_return_memory_barrier §§1–2, every offdiagonal matrix element of this algebraic noncommuting W_u in the true Floquet eigenbasis is nonzero. By TRACE1005 the \(N(N-1)\) directed nonstationary phases \(\lambda_i/\lambda_j\), i≠j, are distinct, simple as eigenvalues of Q_1, and none equals 1. Each is visible to w, hence included in its cyclic space. The stationary phase 1 has full Q_1 multiplicity N (the Floquet spectrum is simple), and rank at most one in the cyclic space from the single generator w. This proves \(\dim\mathcal H_c=N(N-1)+b_N\) with \(b_N\in\{0,1\}\). On the orthogonal complement of this cyclic space, Q_1 is exactly the identity of dimension \(N-b_N\). No approximate charge multiplicity is invoked.

Restrict Q_1 to \(\mathcal H_c\), and decompose it as the unitary block matrix \(\left(\begin{smallmatrix}C_N&B_N\\ A_N&F_N\end{smallmatrix}\right)\) with first block rank one. The spectral radius of F_N is strictly below one: a unit-modulus exterior eigenvector would have equality in contraction, hence zero coupling into w and be a Q_1 eigenvector orthogonal to the cyclic span, a contradiction. We use no rate for this stability.

## 2. Exact scalar inner determinant and classical interior limit

The true detected first-return transfer to w is
\[
 R_N(z)=z C_N+z^2 B_N(I-z F_N)^{-1}A_N,\qquad
 g_N(z)=\langle w,(I-zQ_1)^{-1}w\rangle=(1-R_N(z))^{-1}.              \tag{2}
\]
These are exact Schur identities on the disk. As in the prior native far-memory/scattering theorem, \(R_N\) is scalar inner (unit modulus on the circle), and putting \(D_N=\dim\mathcal H_c\), its determinant formula is
\[
 R_N(z)=(-1)^{D_N-1}\det(Q_1|_{\mathcal H_c})\,
                z\frac{\det(zI-F_N^*)}{\det(I-zF_N)} .
\]
One may obtain this directly by applying the two Schur determinant expansions to \(Q_1|_{\mathcal H_c}-z^{-1}P_{\rm out}\), exactly as in the audited prior note. Thus
\[
   f_N(z):=R_N(z)/z=\zeta_N\prod_j\frac{z-a_{Nj}}{1-\bar a_{Nj}z},
       \quad |\zeta_N|=1,\quad a_{Nj}=\bar\eta_{Nj}.
\]
Its value at zero is C_N. In particular all \(a_{Nj}\ne0\), each \(|a_{Nj}|\ge .03\tau\) since their product is at least .03τ and each is at most one, and
\[
                 \sum_j-\log|a_{Nj}|=-\log|C_N|\le C_\tau.            \tag{3}
\]
This is a true radial bound for exterior poles, not an inference from nonnormal singular values.

For every fixed m, fixed smooth-symbol exact finite Weyl Egorov (FM001; explicit H³ comparison in prior [TRACE1285, Part II](native_micro_elimination_exact_wide_scattering_dwell_budget.md), with fixed-step telescoping) gives
\[
 \langle w,Q_1^m w\rangle\longrightarrow
   c_m=\langle e(u\cdot x),e(u\cdot F^{-m}x)\rangle.
\]
The inverse orientation follows by unitarity, so the stated classical phase sign is retained. The symbol has mean zero. Exponential classical mixing for this literal smooth area-preserving topologically mixing Anosov F is the already registered FM001/FM006/FM018 O11 input, explicitly used for the true map in physical_native_two_end_dirichlet_clock_mixing.md (its “Summable classical correlations” paragraph cites frozen_operator_transfer_coercivity.md §4, O11). Thus \(|c_m|\le C e^{-c m}\) for m≥1. No uniform semiclassical approximation at growing m is used.

For every compact subset of |z|<1 the geometric tail bound \(|\langle w,Q_1^mw\rangle|\le1\) yields local uniform convergence \(g_N(z)\to g_\infty(z)=\sum c_m z^m\). Each g_N has real part at least 1/2 throughout the disk, since it is the integral of \(1/(1-z\lambda)\) over the unit spectral probability of w. Hence \(\Re g_\infty\ge1/2\); the exponential mixing series extends holomorphically beyond the closed disk, with the same real part lower bound on the circle by continuity. Thus on a slightly larger disk \(g_\infty\) is nonzero. It follows from (2) that \(R_N\to R_\infty=1-1/g_\infty\) locally uniformly, hence \(f_N\to f_\infty=R_\infty/z\) locally uniformly, including at the removable zero by analytic convergence. This limit extends beyond the closed disk; its value at zero is \(C_\infty=\lim C_N\ne0\) by (1). The finite inner bound gives \(|f_\infty|\le1\) on the disk and circle. These facts give finitely many zeros on the closed disk including any on the boundary (nonzero analytic function extending past it).

## 3. Full logarithmically weighted radial zero law

Define \(\sigma_N\) as in the theorem. By (3) the measures have uniformly bounded mass, on the compact annulus \(.03\tau\le|a|\le1\). For any subsequential weak limit σ, Rouché's theorem on small circles around the finitely many interior zeros of f_\infty and uniform convergence on compacta give its exact interior portion: each zero a of multiplicity h contributes only \(h(-\log|a|)\delta_a\). Away from those zeros in each compact part of the disk f_N eventually has no zeros. Exhausting these compacts gives this assertion on the whole open disk.

For any fixed |z|<1 with \(f_\infty(z)\ne0\), the finite Blaschke formula gives
\[
 \log|f_N(z)|=\int
 \frac{\log|(z-a)/(1-\bar a z)|}{-\log|a|}\,d\sigma_N(a).
\]
The kernel is continuous in a away from a=z, including at the unit circle when continuously extended there by \(-P_z(a)=-(1-|z|^2)/|a-z|^2\). To verify the boundary limit put \(a=r\xi\) with \(|\xi|=1\): the square modulus of the fraction is \(1-(1-|z|^2)(1-r^2)/|1-r\bar\xi z|^2\). Taking log and using \((1-r^2)/(-\log r)\to2\) gives exactly \(-P_z(\xi)\); the convergence is uniform in ξ at fixed z. Since f_N is eventually zero-free on a neighborhood of this z and the limiting measure likewise has no mass there, fill in the kernel continuously on a smaller excluded neighborhood if necessary. Weak convergence and local f_N convergence then yield
\[
 \log|f_\infty(z)|=
 \sum_{a\in\mathbb D:f_\infty(a)=0}h_a\log\left|\frac{z-a}{1-\bar a z}\right|
                      -\int_{\partial\mathbb D}P_z(\xi)d\sigma_\partial(\xi).   \tag{4}
\]
Divide f_\infty by the finite interior Blaschke product; the quotient is holomorphic and zero-free in the open disk, extends past the closed disk, and has only its finitely many possible boundary zeros there. Its logarithmic modulus is the Poisson integral of its integrable boundary logarithm: remove the finite factors \((z-\xi)^h\) for boundary zeros, then the remaining nonvanishing analytic function has continuous harmonic log modulus on the closed disk. Each removed boundary factor separately has Poisson log modulus equal to \(\log|z-\xi|\), by the elementary analytic log power series for \(1-\bar\xi z\) (the boundary logarithm has the usual integrable log singularity, or obtain it by the radial L¹ limit). This supplies a direct proof, without assuming any external factorization theorem or ruling out a singular inner factor for a general Schur limit. On the circle the divided interior Blaschke factors have modulus one. Thus (4), and uniqueness of Poisson integrals of finite signed measures (compare Fourier coefficients), identify
\[
                  d\sigma_\partial(\xi)=-\log|f_\infty(\xi)|\,d\theta/(2\pi).
\]
This measure is finite and nonnegative, with no atoms. Every subsequential limit is the same, proving full weak convergence (A).

For clarity choose a fixed \(r_*<1\) strictly larger than all interior zero moduli of f_\infty. There are uniformly finitely many actual \(a_{Nj}\) with \(|a_{Nj}|\le r_*\), by compact zero counting; their total mass need not vanish. The measures restricted to \(|a|>r_*\) converge weakly to the boundary measure in (A): the separating circle carries no limiting measure. Therefore the total weighted radial defect on \(|a|>r_*\) in any shrinking angular arc tends to zero uniformly over its center. Indeed otherwise take a subsequence of arc centers converging to ξ; every sufficiently small fixed closed neighborhood of ξ eventually contains the selected arcs, contradicting the zero limiting mass of the singleton by the portmanteau bound. This argument does not assert vanishing projected mass from the finite interior zeros; those are counted separately.

Every \(|a_{Nj}|\le e^{-c/N}\) has weight \(-\log|a_{Nj}|\ge c/N\). Hence (3) gives the O_c(N) count of all such zeros, and the preceding nonatomic assertion improves it to o(N) in any shrinking angular arc, allowing the O(1) deep zeros. Reflecting angles gives (B) for the actual η. The additional zero z=0 of R_N contributes one to winding inside every positive radius. Its boundary winding is \(D_N=\dim\mathcal H_c\sim N^2\); its interior winding for \(|z|=e^{-c/N}\) avoiding zeros is at most \(1+C_\tau N/c\) by the argument principle. At a radius with zeros on the contour, the number in the closed disk has the same bound; no winding on a singular contour is asserted.

## 4. Actual canonical determinant-phase and angular-pole transfer

On the cyclic space the exact Schur determinant identity is
\[
 \det(I-zQ_1|_{\mathcal H_c})=\det(I-zF_N)(1-R_N(z)).
\]
Define the analytic log \(L_N(z)=-\log(1-R_N(z))\) in the disk, with L_N(0)=0. Since |R_N(z)|≤|z|<1, \(1-R_N(z)\) has positive real part, hence \(|\Im L_N(z)|<\pi/2\). The identity yields the exact power series
\[
 L_N(z)=\sum_{m\ge1}\frac{\operatorname{Tr}(Q_1^m|_{\mathcal H_c})
                                      -\operatorname{Tr}F_N^m}{m}z^m . \tag{5}
\]
This is a genuine signed trace identity, not a singular-value estimate.

Let the coefficient in (5) be \(\ell_{Nm}\). For any r<1 and positive m,
\[
 \ell_{Nm}r^m=2i\int_0^{2\pi}\Im L_N(re^{i\theta})e^{-im\theta}\,
                                                \frac{d\theta}{2\pi},
\]
because the analytic log has only positive Fourier modes, and its conjugate only negative ones. For the fixed compact Lipschitz w_0, the finite sampled sequence \(a_m=m w_0(m/N)\) has \(\sum|a_m|\le C N^2\) and total absolute first difference at most \(C N\) (include its zero endpoints). Thus the corresponding Fourier kernel obeys \(|\sum_m a_m e^{-im\theta}|\le C\min(N^2,N/|1-e^{i\theta}|)\), by one exact summation by parts. Its normalized circle L¹ norm is \(O(N\log N)\). Insert the last Fourier identity, the uniform imaginary-log bound and this L¹ kernel, then let r→1 for the finite weighted coefficient sum. We obtain
\[
 \left|N^{-2}\sum_m w_0(m/N)
 \big(\operatorname{Tr}(Q_1^m|_{\mathcal H_c})-\operatorname{Tr}F_N^m\big)\right|
                         \le C\log N/N.                              \tag{6}
\]
No assumption on \(|\operatorname{Tr}U^m|^2\), on F_N normality, or on the size of real log near its boundary zeros is used. Add the exact dark stationary contribution \(N-b_N\) to each power, and \(\operatorname{Tr}Q_1^m=|\operatorname{Tr}U_N^m|^2\). This gives the formula (C) first with \(K_N(\eta_{Nj})\) rather than its angular projection; algebraic multiplicities retain \(\operatorname{Tr}F_N^m=\sum_j\eta_{Nj}^m\) even for a nonnormal F_N.

It remains to justify replacing all radii by one. Each of the uniformly finitely many deep eigenvalues \(|\eta|\le r_*\) contributes at most \(2\sum_m|w_0(m/N)|=O(N)\) error, hence total \(O(1/N)\) after normalization. For the remaining eigenvalues, near an angular arc of radius δ about zero, the elementary derivative bound \(\sup_{r\in[0,1]}|\partial_r K_N(re^{i\theta})|\le C N^2\) gives normalized error at most C times their summed radial deficits \(1-|\eta|\le-\log|\eta|\). By (A) and the restriction argument in §3 the limsup of this sum over any fixed closed near-zero arc is bounded by its mass under the absolutely continuous limiting boundary measure (reflected angles). This tends to zero as δ↓0.

Away from that arc a stronger bound holds uniformly in r∈[0,1]:
\[
             |\partial_r K_N(re^{i\theta})|\le
                                      C N/|1-e^{i\theta}|.
\]
Indeed its sequence is \(a_m r^{m-1}\) with the extra e^{iθ} phase absorbed in absolute value; the variation is bounded by variation \(O(N)\) of a_m plus \(\max|a_m|\,\sum|r^{m-1}-r^{m-2}|\le O(N)\), since the powers are monotone and bounded by one on the positive support. One summation by parts gives the stated bound. Hence the normalized error away from δ is at most \(C_\tau/(N|1-e^{i\delta}|)\) from (3), tending to zero at fixed δ. First let N→∞ and then δ↓0; the full radial replacement error is o(1). Together with (6) this proves (C), for the actual signed angular-pole sum.

**Scientific scope.** This supplies an actual radial law in terms of the classical correlations of one fixed physical Fourier mode, resolves the previously missing radial mass behavior for this rank-one gap detector, and shows why its enormous boundary winding does not force an analogous Heisenberg-interior obstruction. It is not a statement that the unweighted angles of the \(\sim N^2\) exterior poles are uniform on the microscopic scale \(1/N\); their signed band trace remains the original unresolved issue in a new actual determinant representation. No change of coupling, random marked return, or exact zeros from a comparison model is used.


## 5. Quantitative Heisenberg radial count and angular transfer

The preceding nonatomic law can be strengthened to an explicit logarithmic range, from the already proved actual centered H³ Egorov comparison and logarithmic-time derivative growth. Put
\[
                 \varepsilon_N=A\frac{\log\log N}{\log N},
\]
with a sufficiently large fixed map-dependent A below. Then uniformly in the angle θ,
\[
\begin{aligned}
 &\sum_{\substack{|a_{Nj}|\ge1-\varepsilon_N/2\\
             \operatorname{dist}_{\rm ang}(\arg a_{Nj},\theta)\le\varepsilon_N}}
                         -\log|a_{Nj}|
       \le C\,\varepsilon_N(1+\log(1/\varepsilon_N)),                   \tag{7}\\
 &\#\{|\eta_{Nj}|\le e^{-c/N},\quad
                 \operatorname{dist}_{\rm ang}(\arg\eta_{Nj},\theta)
                                                   \le\varepsilon_N\}
       =O_c\left(N\frac{(\log\log N)^2}{\log N}\right),                \tag{8}
\end{aligned}
\]
for each fixed c>0. The error o(1) in (C) is
\[
                         O\left(\frac{(\log\log N)^2}{\log N}\right).   \tag{9}
\]
These rates concern **radial loss and incoming interior poles**, not all the unweighted exterior angular poles.

To see this, take \(L_N=\lfloor c_0\log N\rfloor\) with sufficiently small fixed \(c_0>0\), and use the true single-copy version of the centered H³ comparison used in §2. In normalized HS norm the difference of propagating the centered quantization of f through one actual adjoint step and quantizing its classical pullback is at most \(C N^{-2}\|f\|_{H^3}\). This follows from the finite Weyl sine-limit and exact bare relabel, with centered truncation tails, as in [TRACE1285, Part II](native_micro_elimination_exact_wide_scattering_dwell_budget.md). The single-copy comparison is the identical proof without the second coordinate. For the fixed smooth Fourier harmonic \(f=e(u\cdot x)\), the first three derivatives of \(f\circ F^{-m}\) are \(O(\Lambda^{3m})\) for a fixed \(\Lambda>\max(\|DF\|,\|DF^{-1}\|,1)\); higher composition derivative recursion gives this usual bound (also explicitly used in TRACE709 J11). Telescoping with unitary finite propagation, ordinary Fourier truncation contraction, and the geometric sum proves for \(0\le m\le L_N\)
\[
                     |\langle w,Q_1^m w\rangle-c_m|
                      \le C N^{-2}\sum_{j<m}\Lambda^{3j}
                      \le C N^{-\delta_0}
\]
with fixed \(\delta_0>0\) after choosing c_0 small (e.g. \(c_0<(8\log\Lambda)^{-1}\)). This is only a sub-Ehrenfest comparison. For later clocks use solely the trivial uniform bound of one on both correlation sequences. On \(|z|=1-\varepsilon_N\) the resulting geometric sum gives
\[
 |g_N(z)-g_\infty(z)|
     \le C\left(\frac{N^{-\delta_0}}{\varepsilon_N}
                     +\frac{e^{-\varepsilon_N L_N}}{\varepsilon_N}\right).  \tag{10}
\]
By §2 the analytic \(f_\infty\) has finitely many boundary zeros, let h be the sum of their multiplicities (zero if none). On every circle \(|z|=1-\varepsilon\) with ε sufficiently small, \(|f_\infty(z)|\ge c\,\varepsilon^h\): factor these boundary zeros, whose distances from this circle are at least ε, and note that the remaining analytic factor is bounded below on a fixed thin closed annular neighborhood of the circle, since its interior zeros all lie strictly inside that neighborhood's inner circle. Choose A so large that \(c_0A>h+4\). Then (10) is \(o(\varepsilon_N^h)\). As both \(g_N,g_\infty\) have real part at least 1/2, and \(|z|>1/2\), their reciprocals differ by at most four times the difference in (10), so the same o bound holds for \(f_N-f_\infty\) on this circle. In particular
\[
      |f_N((1-\varepsilon_N)e^{i\theta})|\ge c'\varepsilon_N^h,\qquad
      -\log |f_N((1-\varepsilon_N)e^{i\theta})|
                             \le C+h\log(1/\varepsilon_N)             \tag{11}
\]
uniformly in θ. No estimate of the individual nearby phases of Q_1 was used here.

For z on this circle and any zero a in the range of (7), the exact Blaschke identity
\[
     1-\left|\frac{z-a}{1-\bar a z}\right|^2
                  =\frac{(1-|z|^2)(1-|a|^2)}{|1-\bar a z|^2}
\]
has numerator at least \(\varepsilon_N(1-|a|)\) and denominator at most \(C\varepsilon_N^2\), using the angular separation bound in (7) and \(1-|a|\le\varepsilon_N/2\). The elementary inequality \(-\log t\ge(1-t^2)/2\) for 0<t≤1, and \(1-|a|\ge c(-\log|a|)\) in this near-boundary range, show that each such factor contributes at least \(c(-\log|a|)/\varepsilon_N\) to \(-\log|f_N(z)|\). All other factors contribute nonnegative amounts; no cancellation is invoked. Combining with (11) proves (7).

The zeros with \(|a|<1-\varepsilon_N/2\) have count at most \(2C_\tau/\varepsilon_N\) by (3). Every remaining zero with \(|a|\le e^{-c/N}\) weighs at least c/N, so (7) bounds their count in the angular window by \(C_c N\varepsilon_N(1+\log(1/\varepsilon_N))\). The deeper count is smaller than this for large N, yielding (8) including their contribution. Reflection gives the same statement for η. This quantitatively controls microscopic angular arcs since a 1/N arc is strictly contained in the stated ε_N window.

Finally repeat the radial-projection proof of §4 with a shrinking cutoff. The zeros with \(|\eta|<1-\varepsilon_N/2\) have count \(O(1/\varepsilon_N)\) and contribute normalized difference \(O(1/(N\varepsilon_N))\) by the trivial \(O(N)\) bound on K_N along the radius. For the near-boundary zeros with angular radius at most ε_N about zero, the derivative bound \(CN^2\) makes their normalized error at most C times the sum in (7). The rest have angular distance at least ε_N, so the other derivative bound of §4 gives normalized error \(O(C_\tau/(N\varepsilon_N))\) by (3). Thus the entire radial replacement has error \(O(\varepsilon_N\log(1/\varepsilon_N)+(N\varepsilon_N)^{-1})\), which is (9) after adding the signed determinant-phase error \(O(\log N/N)\) in (6). This quantitative result does not require the weak measure identification of §3; it follows directly from the actual logarithmic-time symbol comparison and the uniform nonzero analytic classical limit. Independent audit requested for this strengthening as well.


## 6. Exact positive angular phase count and microscopic hard-interval transport

Use angular radians modulo \(2\pi\), and in this paragraph reflect the true Q_1 cyclic eigenphases (the roots in the z variable of \(\det(I-zQ_1)\)); likewise use the zero angles of a_j rather than η_j. Reflecting both collections gives the identical result in the original gap convention. Write \(\nu_N\) for the raw counting measure of these true cyclic eigenphases, and \(\widetilde\nu_N=\sum_j\delta_{\arg a_{Nj}}\) for the raw counting measure of the projected exterior zeros. The stationary dark space of dimension \(N-b_N\) is not included in \(\nu_N\); when using the full gap measure add \((N-b_N)\delta_0\) exactly.

On \(|z|=1\) the true scalar inner \(R_N\) has a continuously lifted argument \(\phi_N(\theta)\) with strictly positive derivative
\[
                \phi_N'(\theta)=1+\sum_j P_{a_{Nj}}(\theta),
           \qquad P_a(\theta)=\frac{1-|a|^2}{|e^{i\theta}-a|^2}.        \tag{12}
\]
This follows by differentiating the finite Blaschke factors and the initial factor z; each derivative is positive as \(|a|<1\). The exact Schur determinant identity has a nonvanishing exterior factor on the circle, so its true cyclic roots are precisely the solutions \(R_N(e^{i\theta})=1\), i.e. crossings \(\phi_N(\theta)\in2\pi\mathbb Z\). They are simple by the strict derivative (also by the cyclic spectral resolution). For every half-open oriented angular interval I, the number of crossings differs from the argument increment divided by \(2\pi\) by at most one (closed/open endpoint alternatives cost at most two). Consequently, with the exact positive measure
\[
            d\mu_N(\theta)=\frac{1+\sum_j P_{a_{Nj}}(\theta)}{2\pi}\,d\theta ,
\]
\[
                 |\nu_N(I)-\mu_N(I)|\le2                                  \tag{13}
\]
for every arc, with endpoint conventions safely included. This is an exact phase counting identity independent of any estimate of spacings. In particular, since the two measures have the same total mass \(D_N\), their integrals against any periodic C¹ test ψ differ by at most \(2\int|\psi'(\theta)|\,d\theta\), by Stieltjes integration by parts of the signed cumulative count (pick a common base endpoint). It also holds for absolutely continuous smooth bump tests as below.

For every fixed \(\Psi\in C_c^\infty(\mathbb R)\), any center \(\theta_0\), and the periodized microscopic test \(\psi_{N,\theta_0}(\theta)=\sum_{k\in\mathbb Z}\Psi(N(\theta-\theta_0+2\pi k))\), one therefore has the quantitative **uniform microscale positive count transfer**
\[
 \left|\int\psi_{N,\theta_0}\,d(\nu_N-\widetilde\nu_N)\right|
               =O_\Psi\left(N\frac{(\log\log N)^2}{\log N}\right).      \tag{14}
\]
Here no upper count assumption enters. To verify it, first apply (13) to cost \(O_\Psi(1)\) since the bump variation is bounded by \(\|\Psi'\|_1\). Then
\(\int\psi\,d\mu_N=(2\pi)^{-1}\int\psi+\sum_j(\mathcal P\psi)(a_{Nj})\), using the positive Poisson extension of the test. The first term is \(O_\Psi(1/N)\). Its Fourier series on the unit disk has coefficients
\[
      \widehat\psi_m=(2\pi N)^{-1} e^{-im\theta_0}\widehat\Psi(m/N),
             \qquad \widehat\Psi(s)=\int_{\mathbb R}\Psi(x)e^{-isx}dx.
\]
For every \(0\le r\le1\), absolute coefficient summation gives
\(|\partial_r\mathcal P\psi(re^{i\theta})|\le C_\Psi N\), with the derivative at r=0 interpreted through the smooth series. Away from \(\theta_0\), one summation by parts of the positive and negative Fourier parts gives
\[
       |\partial_r\mathcal P\psi(re^{i\theta})|
                                 \le C_\Psi/|1-e^{i(\theta-\theta_0)}|.
\]
Indeed the sampled positive derivative coefficients without r are \(m(2\pi N)^{-1}\widehat\Psi(m/N)\), with sup norm and total absolute first difference bounded by constants from the fixed Schwartz function \(s\widehat\Psi(s)\); multiplying by monotone \(r^{m-1}\) changes the variation by at most its sup norm. The same holds for negative m. Absolute summation and first difference are justified by Schwartz decay. Integrate the radial derivative from \(|a_{Nj}|\) to one. Zeros with \(|a|<1-\varepsilon_N/2\) contribute \(O_\Psi(\varepsilon_N^{-1})\) by the uniform Poisson boundedness and (3). The remaining ones in the arc of radius ε_N about θ_0 contribute at most \(C_\Psi N\) times the radial defect bound (7), and the outside ones at most \(C_\Psi C_\tau/\varepsilon_N\) by the other derivative bound. This proves (14) with the same rate as §5, uniformly in center.

There is also a hard-interval statement with vanishing relative microscopic endpoint slack, **without assuming bounded O(N) counts or endpoint regularity**. Fix any C>0 and an angular arc \(I_N\) of length at most \(C/N\), anywhere on the circle. Put \(e_N=(\log\log N)^2/\log N\), \(\delta_N=e_N^{1/4}\) for large N, and denote by \(I_N^{+s}\) and \(I_N^{-s}\) its symmetric enlargement and erosion by angular distance s at both ends (empty erosion is allowed). Uniformly over such arcs,
\[
 \begin{split}
   \nu_N(I_N^{-2\delta_N/N})-O(N\sqrt{e_N})
       &\le\widetilde\nu_N(I_N)
       \le \nu_N(I_N^{+2\delta_N/N})+O(N\sqrt{e_N}),\\
   \widetilde\nu_N(I_N^{-2\delta_N/N})-O(N\sqrt{e_N})
       &\le\nu_N(I_N)
       \le \widetilde\nu_N(I_N^{+2\delta_N/N})+O(N\sqrt{e_N}).           \tag{15}
 \end{split}
\]
Use positive smooth lower/upper tests obtained on the scaled real coordinate by convolving the indicator of the interval eroded/enlarged by δ_N with a fixed nonnegative unit-mass \(C_c^\infty\) mollifier scaled to support radius δ_N/2. When the eroded interval is empty take the lower test zero. Then the lower test lies between the indicator eroded by \(2δ_N\) and the original indicator, and the upper lies between the original and the indicator enlarged by \(2δ_N\); these inequalities include endpoints by the margin of the support. Variations are uniformly bounded (at most two for each convolution). The constants \(C_\Psi\) in the derivative estimates above for these tests are \(O_C(δ_N^{-2})\): the Fourier transform is \(\widehat{\mathbf 1_J}(s)\widehat\chi(δ_N s/2)\), with \(\widehat{\mathbf 1_J}\) and its first derivative bounded uniformly for intervals J of bounded length in centered coordinates. Hence the sup norm and integral absolute derivative of \(s\widehat\Psi(s)\) are \(O_C(δ_N^{-2})\) by the fixed Schwartz decay, and its integral absolute value is \(O_C(δ_N^{-2})\). Exact sampling variation is at most the integral absolute derivative, and summation of sampled absolute values is bounded by N times that integral absolute value plus the same variation bound. Thus the estimates proving (14) apply to these varying tests with error \(O_C(N δ_N^{-2} e_N)\) (the smaller \(δ_N^{-2}/\varepsilon_N\) term is already dominated), equal to \(O_C(N\sqrt{e_N})\). Applying the test inequalities on both measures gives (15).

These are genuine positive microscopic count comparisons between the actual cyclic gap angles and actual angular projected poles, with explicit shrinking interval slack and sub-N additive error. They intentionally do not assert that endpoint counts vanish, nor an exact equality of hard counts at fixed endpoints, nor an asymptotic angular law for either measure. The signed canonical transfer in (C) is stronger for its specified smooth signed kernel, and the full unweighted angular remainder is still unevaluated.


## 7. Zero-free classical Schur limit gives \(1/\log N\) radial and angular rates

The direct classical argument in the following appendix proves for this exact detector \(f_\infty(z)=c_1+O(10^{58}\tau^2)\) uniformly \(|z|\le1.5\), \(|c_1|\ge .03\tau\), by the actual all-clock weighted second-order classical expansion and explicit first-order frequency exclusion. Thus \(f_\infty\) is zero-free there, and the limiting measure (A) is entirely on the unit circle, with real-analytic density uniformly within \(10^{-20}\) of the constant \(-\log|c_1|\). In addition, local uniform convergence now means no actual poles in any fixed compact subdisk for all sufficiently large N. The following elementary Schur-function estimate sharpens the shrinking radius to
\[
                     \epsilon_N=\frac{A_1}{\log N}
\]
with a sufficiently large fixed \(A_1>0\) depending on the literal map.

Retain the microscopic H³ comparison through \(L_N=c_0\log N\) from §5. On a fixed circle \(|z|=\rho\), say \(\rho=1/2\), summing the first L_N correlation coefficient errors and trivially bounding the tail gives
\[
          \sup_{|z|=\rho}|g_N-g_\infty|
                 \le C(N^{-\delta_0}+\rho^{L_N})=O(N^{-d_0})
\]
for some \(d_0>0\). Equation (2) and the same nonzero reciprocal bounds transfer this to \(\sup_{|z|=\rho}|f_N-f_\infty|\le C N^{-d_0}\). By Cauchy's formula the Taylor coefficients of \(f_N-f_\infty\) of orders \(0\le j\le J_N=\lfloor c_1'\log N\rfloor\) are \(O(N^{-d_0}\rho^{-j})=O(N^{-d_0/2})\) for sufficiently small fixed \(c_1'>0\). Call their finite Taylor polynomial \(p_N\); its sup norm on the entire unit disk is \(O(J_N N^{-d_0/2})=o(1)\). Both f_N and f_\infty are Schur functions (bounded in modulus by one in the disk), hence \(H_N=f_N-f_\infty-p_N\) has sup norm at most \(2+o(1)\) there and vanishes to order at least \(J_N+1\). Applying the maximum modulus principle to \(H_N(z)/z^{J_N+1}\) on circles tending to one gives
\[
             |f_N(z)-f_\infty(z)|\le o(1)+(2+o(1))|z|^{J_N+1}.
\]
Choose \(A_1\) so large that \(3e^{-c_1'A_1/2}<|c_1|/4\), where \(c_1\) is the nonzero actual first classical correlation (distinct from the small positive clock constant \(c_1'\)). On \(|z|\le1-\epsilon_N\), this estimate and the uniform lower bound of the explicit zero-free classical limit give, for all sufficiently large N,
\[
                |f_N(z)|\ge |c_1|/4>0 .
\]
In particular every actual exterior zero has modulus strictly larger than \(1-\epsilon_N\). The same uniform lower bound holds on the circle \(|z|=1-\epsilon_N\), so its negative logarithm is bounded by a constant independent of N. Repeat the exact Blaschke lower bound in §5, now with this radius and no \(\log(1/\epsilon_N)\) loss. Uniformly in θ,
\[
 \sum_{\substack{|a|\ge1-\epsilon_N/2\\
                  \operatorname{dist}_{\rm ang}(\arg a,\theta)\le\epsilon_N}}
                           -\log|a|\le C\epsilon_N=O(1/\log N).
\]
Deeper poles have total count \(O(1/\epsilon_N)=O(\log N)\) by (3), and the same incoming count argument as (8) gives \(O_c(N/\log N)\) incoming poles in every arc of width \(2\epsilon_N\), in particular every true 1/N arc. The radial-projection step of (C) consequently has additive error \(O(1/\log N)\). The positive smooth count transfer (14) improves to \(O_\Psi(N/\log N)\), and the hard enclosure (15) to additive \(O(N/\sqrt{\log N})\) with \(\delta_N=(\log N)^{-1/4}\), by inserting the same local radial defect bound into those proofs. The constants may be very large because the literal fixed perturbation is very small, but they are independent of N. These results concern the actual radial layer and actual angular count comparison, not the unweighted microscopic distribution or the remaining signed canonical angular sum.


## 8. Unconditional order-N far-pole population at microscopic zero angle and thinner-than-Heisenberg radial depth

For every fixed \(L>2\pi\) (radians), the actual exterior eigenvalues satisfy
\[
 \#\left\{j:\operatorname{dist}_{\rm ang}(\arg\eta_{Nj},0)\le L/N,\quad
             |\eta_{Nj}|>\exp\!\left(-\frac{1}{N\sqrt{\log N}}\right)\right\}
          \ge \left(\frac{L}{2\pi}-1-o(1)\right)N.                    \tag{16}
\]
This is a genuinely positive angular-plus-radial localization assertion for the actual nonnormal exterior compression, with a radial layer thinner than the usual Heisenberg layer. It requires no assumption on the microscopic gap law.

To prove it, take any fixed \(L'\in(2\pi,L)\). Partition the eigenangle circle of \(U_N\) into \(M_N=\lceil 2\pi N/L'\rceil\) disjoint equal half-open bins. Their width is at most \(L'/N\). If b_j are their occupancy numbers, \(\sum b_j=N\); hence \(\sum b_j(b_j-1)\ge N^2/M_N-N=(L'/(2\pi)-1-o(1))N\) by Cauchy–Schwarz. Every ordered distinct pair in a common bin yields a directed gap with short angle of modulus at most \(L'/N\). All these distinct directed-gap labels occur in the actual cyclic spectrum of the detector by §1 (they even have distinct phases by TRACE1005). This gives the displayed lower count in \(\nu_N\). The exact hard comparison of §6, sharpened in §7, transports it to the exterior projected zero angles in \(|\theta|\le L/N\), with error \(O(N/\sqrt{\log N})\) and endpoint slack \(o(1/N)\) smaller than the fixed margin \((L-L')/N\).

Finally the local radial bound of §7 gives \(O(N/\sqrt{\log N})\) poles with \(|\arg \eta|\le L/N\) and \(-\log|\eta|\ge1/(N\sqrt{\log N})\): each weighs at least that amount, the near-boundary defect sum on the larger \(A_1/\log N\) angular arc is \(O(1/\log N)\), and the total number of the deeper poles is \(O(\log N)\) as before. Removing these leaves the claimed lower count with L' in place of L. Since L' is arbitrary fixed below L, the liminf is at least \(L/(2\pi)-1\), equivalently (16). Reflection between η and a does not change this centered angular arc.

The use of bin packing here is only to obtain a universal lower bound at angles larger than one mean spacing; the actual radial layer statement relies on the native Schur/monodromy theory. This does not imply a positive contribution from these poles to the canonical signed kernel: the interval \(L/N\), L>2π, is wider than its positive central lobe and other angular lobes remain uncontrolled. In particular no claim on the complete signed statistic follows from (16).


### Tighter neighboring-gap version of (16)

Order the actual eigenangles cyclically and write their positive successive spacings \(d_i\), \(\sum_{i=1}^N d_i=2\pi\), subscripts modulo N. For \(k\ge1\) define the actual clockwise kth-neighbor distances \(s_{i,k}=\sum_{h=0}^{k-1}d_{i+h}\). For every fixed integer K and fixed \(\ell>0\), the exact hard comparison and radial incoming estimate give directly, for any fixed \(0<\ell'<\ell\),
\[
 \#\{j:|\arg\eta_{Nj}|\le\ell/N,\quad
                    |\eta_{Nj}|>e^{-1/(N\sqrt{\log N})}\}
 \ \ge\
       2\sum_{k=1}^K \#\{i:s_{i,k}\le\ell'/N\}
                     -O_{K,\ell,\ell'}(N/\sqrt{\log N}).              \tag{17}
\]
Indeed for large N, \(2K<N\). Each listed kth clockwise pair and its reverse give two distinct ordered gap labels; different i,k in this range cannot duplicate one of these ordered labels, since a duplicate reversed pair would require \(k+k'=N\). Their short signed angles lie in the centered \(\ell'/N\) arc. All occur in the true cyclic gap spectrum; apply (15) and the same thin radial loss argument as (16). This transfers any genuinely established native near-neighbor gap population, including one shorter than the positive central-lobe radius, without assuming such a population exists asymptotically.

As a universal fallback that is sharper than equal-bin packing, \(\sum_i s_{i,k}=2\pi k\), so the elementary counting Markov bound gives
\[
                  \#\{i:s_{i,k}\le\ell'/N\}
                           \ge N(1-2\pi k/\ell')_+ .
\]
For \(\ell>2\pi\), taking the finitely many k with \(2\pi k<\ell\), then letting fixed \(\ell'\uparrow\ell\), (17) yields
\[
 \liminf_N\frac1N
   \#\{j:|\arg\eta_{Nj}|\le\ell/N,\quad
                        |\eta_{Nj}|>e^{-1/(N\sqrt{\log N})}\}
       \ge 2\sum_{k\ge1}(1-2\pi k/\ell)_+.                           \tag{18}
\]
This equals \(\ell/(2\pi)-1\) when \(\ell/(2\pi)\) is an integer and is strictly larger between consecutive integers (expand the finite arithmetic sum). It still begins only at a mean spacing, not inside the canonical kernel's positive central lobe. Therefore neither (17) nor (18) by itself supplies the missing signed canonical excess, and no unproved small-gap population is substituted into (17).


## Appendix: explicit zero-free classical Schur limit for this detector

The weighted first-order exclusion below proves the classical estimate used in the logarithmic collar and angular-pole bounds.

Use the literal map \(F=\Phi_\tau L\), \(G=L\Phi_\tau=LFL^{-1}\), \(A=L^{\mathsf T}\), and let \(T f=f\circ G\). Write \(u=(1,-2)\), \(v=A^{-1}u=(-1,-2)\). The measure-preserving substitution \(y=Lx\) shows that \(c_m=\langle e(u\cdot x),e(u\cdot F^{-m}x)\rangle\) equals the complex conjugate of the \(v\)-th coefficient of \(T^m e(v\cdot y)\). The anisotropic weighted Fourier expansion in [TRACE1287, Part II §1](native_translated_outer_total_band_uniform_escape.md) gives
\[
 R_m=T^m-T_0^m-\tau\sum_{j=0}^{m-1}T_0^jT_1T_0^{m-1-j},
 \qquad \sum_{m\ge0}\lambda^m\|R_m\|<10^{55}\tau^2 .
\]
Here \(T_0 f=f\circ L\) and
\[
 T_1 e(n\cdot y)=e(An\cdot y)\,2\pi i\,n\cdot L B_0(y),
 \qquad B_0=-J\nabla g/(2\pi).
\]
The actual Fourier support of \(B_0\) is contained in \(|l_q|\le9,\ |l_p|\le1\). Extracting the coefficient with input and output both \(v\) cancels their anisotropic weights, costing at most \(\|R_m\|\).

No bare positive clock contributes, because \(A^mv\ne v\) for \(m\ge1\). The first-order term at position \(j\) has Fourier frequencies \(A^mv+A^jl\). It could return to \(v\) only if \(l=A^{-j}v-A^{m-j}v\). With \(k=m-j\ge1\), the sequences begin
\[
 A^{-j}v=(-1,-2),(-7,-10),(-41,-58),\ldots;
 \qquad A^kv=(1,-2),(7,-10),(41,-58),\ldots.
\]
After the indicated coordinate sign reflections, both sequences advance under the same strictly positive matrix
\(A^{-1}=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\).
Their first absolute coordinates strictly increase. Thus if \(j\ge2\) or \(k\ge3\), \(|l_q|>9\). At \(m\ge2\) the remaining pairs \((j,k)=(0,2),(1,1),(1,2)\) yield additions \((-8,8),(-8,-8),(-14,0)\), outside the actual support. Every first-order contribution therefore vanishes at every \(m\ge2\), establishing the all-clock estimate
\[
 \sum_{m\ge2}\lambda^m|c_m|<10^{55}\tau^2 .
\]
The first coefficient satisfies \(.03\tau\le|c_1|\le .1\tau\): use the strict finite bound (1) and fixed-clock convergence (a non-strict limit bound suffices). Alternatively, the first-order term at \(l=(-2,0)\) has magnitude \(8\pi|g_{(2,0)}|=\pi/50>.06\), and the above remainder is negligible at \(\tau=10^{-80}\).

Set \(g_\infty=1+c_1z+E(z)\). On \(|z|\le1.5<\lambda\), both \(|E(z)|\) and \(|E(z)/z|\) are bounded by \(10^{55}\tau^2\), extending the quotient at zero. In particular \(|g_\infty|>1/2\). Hence
\[
 f_\infty(z)=\frac{c_1+E(z)/z}{g_\infty(z)},
 \qquad |f_\infty(z)-c_1|
 \le 2\left(10^{55}\tau^2+.1\tau(.15\tau+10^{55}\tau^2)\right)
 <3\cdot10^{55}\tau^2.
\]
Thus \(f_\infty\) is nonzero throughout this disk and \(|f_\infty/c_1-1|\le10^{57}\tau=10^{-23}\). Its boundary negative-log modulus differs from \(-\log|c_1|\) by at most \(2\cdot10^{-23}<10^{-20}\); it is real analytic by nonvanishing on a neighborhood of the circle. The limiting radial measure is supported on the boundary. The logarithmic collar proof in §7 now follows directly from this estimate, the fixed-clock \(H^3\) Egorov bound and the Schur boundedness. No unweighted angular law or full BGS limit follows.

This all-clock estimate directly supplies the classical premise of TRACE1292 and the uniform disk bound in TRACE1316. TRACE1322 uses the general deterministic-delay/angular interface, independent of the stronger rank-one collar.
