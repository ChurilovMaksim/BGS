# Balanced scalar renewal and the first negative spectral lobe

**Claim:** BGS-TRACE-1016.

This note concerns the original fixed zero-character map \(U_N\) at \(\tau=10^{-80}\), \(N=41^n\). It uses the literal eigenphase gaps and the original squared tent, not a surrogate or a coupling that changes with \(N\). The balanced scalar renewal below gives the same raw \(V_N\) as the physical crossed-position detector, but does not give the same selected nonlinear sums.

## Normalization and theorem

Write the actual eigenvalues as \(e^{i\theta_a}\), put \(V=\operatorname{Ad}_{U_N}\), and compress \(V\) to the rank-one unit vector \(N^{-1}\sum_{a,b}E_{ab}\) in an actual Hilbert–Schmidt orthonormal eigenoperator basis. Its spectral measure and moments are
\[
  \nu_N=N^{-2}\sum_{a,b}\delta_{\theta_a-\theta_b},\qquad
  \int e^{im\theta}\,d\nu_N=|\operatorname{tr}_N U_N^m|^2.
\]
It is even. Simplicity gives \(\nu_N(\{0\})=1/N\) and is not used as a rate or a spacing law. Throughout, \(w(t)=(4-16|t-3/2|)_+^2\), and the raw normalized trace band is \(V_N=\sum_m w(m/N)\int e^{im\theta}\,d\nu_N\).

Use \(L_N=\lfloor\log N/(4\log 200)\rfloor\), \(K_N\to\infty\), \(K_N=o(L_N)\), \(\Delta_N=o(L_N^{-1})\), and \(N L_N\Delta_N^2\to\infty\), with angles in radians. For each fixed \(A\ge0\), retain every actual contact at circular angle \(|\theta|\le A/N\) and every actual far contact \(|\theta|\ge\Delta_N\). Set
\[
 C_A(z)=1+\sum_{r>K_N}z^r\int_{\{|\theta|\le A/N\}\cup\{|\theta|\ge\Delta_N\}}
                                      e^{ir\theta}\,d\nu_N,
 \qquad H_A=1-C_A^{-1}.
\]
The selected band \(R_A(N)=\sum_m w(m/N)[z^m](C_A-1-H_A)\) includes all multiple-return degrees at this contact selection; the constant term of \(H_A\) vanishes. Define \(d_A(N)=N\nu_N(0<|\theta|\le A/N)\). Then:
\[
\begin{split}
 \lim R_0 &= \tfrac83-256e^{-3}\big(2\sinh(1/2)-1\big)
             =2.12892667723528\ldots,\\
 \liminf \big(R_{2\pi/7}-.59\,d_{2\pi/7}\big)
  &\ge\tfrac83-256e^{-3}\big(2\sinh(1/2)-1\big),\\
 \liminf \big(R_{11/10}-.87\,d_{7/10}\big)&>.16.
\end{split}
\]
The last selection enters the first negative interval of the original tent profile, which starts at \(|N\theta|=\pi/3\). These distinct choices do not establish monotonicity in \(A\), the sign of any remaining contact class, or the full canonical limit.

## Reduction with the actual retained phases left in place

By the native simultaneous short-power entry estimate, \(\sum_{1\le r\le L_N}|\operatorname{tr}_N U_N^r|^2=O(N^{-1/2})\). The Fejér argument of TRACE-1012 applies to the positive scalar measure \(\nu_N\), giving mass \(O(L_N^{-1})\) on any arc of length \(1/(L_N+1)\), and a far inverse-square estimate \(O((L_N\Delta_N^2)^{-1}+L_N)\). The deleted prefix has disk-uniform norm \(O(N^{-1/2}+K_N/L_N)\), since the omitted middle spectrum is in the short arc about zero. The uncut contact is accretive with real part at least \(1/2\); the resolvent identity therefore pays \(o(1)\) for deleting the prefix. Its direct band is unchanged because \(m\ge5N/4\). Exact reflection cancels the cotangent term of the static far resolvent. Put \(a_N=1-\nu_N({\rm far})/2\to1/2\). For the selected core, let \((b_j,u_j)\) be its actual masses and scaled angular labels \(u_j=N\theta_j\), \(B_N=N\sum b_j\ge1\). With \(v_j=\sqrt{b_j}\) and \(\Lambda=\operatorname{diag}(e^{iu_j/N})\),
\[
 C_{\rm eff}(z)=a_N+zv^*\Lambda(I-z\Lambda)^{-1}v,\qquad
 2a_N-\|v\|^2=1+\nu_N({\rm middle}).
\]
Replacing only the far resolvent costs \(o(1)\) in the original tent band, uniformly in \(B_N\): at radius \(e^{-1/N}\) restrict to \(|N\arg z|\le\eta_N^{-1/2}\), \(\eta_N=(N L_N\Delta_N^2)^{-1}+L_N/N\). Inside this arc the inverse difference is \(O(\sqrt{\eta_N})\) by the inverse-square estimate and accretivity. Outside the arc the twice-differenced, radius-corrected tent has \(L^1\) mass \(O(\sqrt{\eta_N})\) and inverse norms are bounded. The raw far band is \(o(1)\) by the same tent tail. This comparison is uniform even when \(B_N\) grows.

The positive-time coefficients for \(H_{\rm eff}=1-C_{\rm eff}^{-1}\), by the rank-one resolvent identity, are
\[
 [z^m]H_{\rm eff}=a_N^{-2}v^*W^{m-1}\Lambda v,\qquad W=\Lambda(I-a_N^{-1}vv^*).
\]
For \(A=0\) the only retained core mass is \(1/N\), so \(N[z^m]H_{\rm eff}\to4e^{-2m/N}\) uniformly on the fixed tent. Thus \(R_0\to8/3-4\int w(t)e^{-2t}\,dt\). Direct integration evaluates the subtracted term as \(256e^{-3}(2\sinh(1/2)-1)\).

## Uniform upper bound for the balanced first return

Use retained actual D_N=diag(u), normalized e from its positive retained weights, P=ee*, Q=I−P, Λ_N=e^{iD_N/N}. Exact coefficient:
\[
 N h_m= B_N a_N^{-2}\langle e,W_N^{m-1}\Lambda_N e\rangle,\qquad
 W_N=\Lambda_N(I-(B_N/(Na_N))P).
\]
Along a subsequence with bounded \(B=B_N\), a contractive step telescope between \(W_N\) and \(\exp((iD_N-(B_N/a_N)P)/N)\) gives uniformly for m in the band
\[
 N h_m=4B x(t)+o(1),\quad t=m/N,\quad x(t)=\langle e,e^{t(iD_N-2BP)}e\rangle .
\]
This uses actual finite angle lists and does not presume they converge. Symmetry gives \(\langle e,D_N e\rangle=0\). Put γ=2B, η=QD_Ne and \(K(t)=\langle\eta,e^{it QD_NQ}\eta\rangle\) with \(|K(t)|≤\|\eta\|²\); K may change sign here. Duhamel gives \(x=g-g*K*x\), \(g=e^{-\gamma t}\). The dissipative energy identity gives \(2\gamma\int_0^t |x(s)|²ds≤1\) from the exact norm loss of the state \(e^{t(iD_N-\gamma P)}e\). Hence Cauchy–Schwarz and \(\int_0^t e^{-\gamma s}ds≤1/\gamma\) yield
\[
 \Re x(t)\le g(t)+\|\eta\|²\,\gamma^{-1}\sqrt{t/(2\gamma)}.
\]
The stationary retained atom has scaled mass 1, so \(\|\eta\|²=E[u²]\le A²(1-1/B)\). Consequently \(4B\Re x(t)\le4B e^{-2Bt}+A²(1-1/B)\sqrt{t/B}\). For t≥5/4 the first term decreases in B≥1. The factor \((1-1/B)/\sqrt B\) has global maximum \(2/(3\sqrt3)\) at B=3. Jensen in the symmetric canonical tent gives \(\int w \sqrt t\le(8/3)\sqrt{3/2}\). For the choice \(A=11/10\), the effective first-return band thus has the uniform bounded-\(B\) upper
\[
 4\int w(t)e^{-2t}dt + \frac{16 A²}{9\sqrt2}<2.06.
\]

For divergent B_N no Euler approximation with growing mass is used. Since \(s=1-B_N/(N a_N)\in(0,1)\) eventually and W_N=Λ_N(sP+Q), let \(\sigma=\max(\|P\Lambda_N Q\|,\|Q\Lambda_N P\|)\le A/N\). Left multiplication recurrence gives \(\|P W_N^k Q\|\le\sigma/(1-s)\). Right multiplication recurrence then gives \(\|P W_N^kP\|\le s^k+\sigma²/(1-s)^2\). This only uses the contraction and \(P W_N P=sP\Lambda_N P\), \(QW_NP=sQ\Lambda_N P\). Since \(\|\Lambda_N-I\|\le A/N\), the exact displayed coefficient obeys \(N|h_m|\ll B_N e^{-B_N}+A²/B_N+B_N/N\to0\) uniformly on the tent, as m−1≥N eventually. All subsequences therefore give limsup effective signed first-return band ≤2.06. The far/prefix error is still a separate o(1), no scaling by B_N.

## The balanced Volterra comparison through \(2\pi/7\)

The new step takes \(\eta=QD_Ne=D_Ne\) by evenness, \(k=\|\eta\|²\), and \(\Omega=QD_NQ\) on Q. If k=0 the scalar Duhamel solution is pure g. Otherwise note the exact second moment
\[
 \|\Omega\eta\|² = \langle e,D_N^4 e\rangle-k²\le k(A²-k).
\]
Indeed \(\Omega\eta=QD_N²e\) and its deleted e coefficient equals k. Reflection makes \(K(t)=\langle\eta,e^{it\Omega}\eta\rangle\) real. On [0,T], T=7/4, one has \(TA=\pi/2\), so
\[
 K(t)\ge k\,E_\eta[\cos(T\sqrt{\Omega²})]
 \ge k\cos(T\sqrt{A²-k})
 \ge k²\,T/(2A).
\]
The first inequality is spectral pointwise monotonicity on [0,π/2], the second is Jensen for the convex decreasing function \(y\mapsto\cos(T\sqrt y)\) on [0,A²] (convexity from sin z−z cos z≥0), and the last is its tangent lower bound at A² with cos(TA)=0. Also \(K(t)≤k\) by unitarity. With \(\gamma=2B\ge2,\ g=e^{-\gamma t}\), this yields on [0,T]
\[
 (K*g*K)(t)/K(t)
 \le (2A/T)\int_0^T e^{-2s}(T-s)ds
 = (16\pi/49)(5/8+e^{-7/2}/4)<.66 .
\]
Thus the same nonnegative Volterra terms \(x_n=g^{*(n+1)}*K^{*n}\) satisfy \(x_{n+1}≤.66x_n\) for n≥1; the convergent alternating series gives \(x≤g\). The effective first-return band in bounded B is at most \(4\int w e^{-2t}+o(1)\), as \(B e^{-2Bt}\) decreases for B≥1 and t≥5/4. The divergent B result above gives the same upper globally via subsequences.

The exact reflected tent raw profile on |u|≤A contracts from below to \((8/3)\cos(3A/2)(1-A²/320)\), strictly >.59. Keep the constant .59 directed before any limit so no o(1) multiplies the actual close-pair count. Stationary term is exactly the same raw W_N→8/3. Minus the first-return band and the uniform far/prefix error gives the displayed result. Exact far-only limit independently follows by zero core nonstationary weight in the separate far-only selection.

## Beyond the first negative onset: a shifted positive-definite triangle

Use scaled circular measure μ_N=Nν_N of period 2πN. Its Fourier coefficients are \(N|\operatorname{tr}_N U_N^j|²\ge0\). For a=7/10 put \(T_a(u)=(1-|u|/a)_+\) on the principal interval, periodically extended. Its circle Fourier coefficients are nonnegative, by writing it as normalized convolution of the half-width indicator with its reflection; absolutely summable coefficients make \(\int T_a(u-v)d\mu_N(u)\le\int T_a(u)d\mu_N(u)\le1+d_a\) exact for every shift v. Apply to the center of the actual positive negative strip [π/3,A] and its reflected strip. The triangle is ≥\(1-(A-\pi/3)/(2a)\) on that strip, so its ordered actual scaled mass \(d_-\) is bounded by
\[
    d_-\le \frac{2(1+d_a)}{1-(A-\pi/3)/(2a)} < 2.081(1+d_a).
\]
The protected stationary mass 1 is explicitly retained on the right. This is not a spacing assumption or arbitrary surrogate.

By exact reflection of the physical integer tent m↔3N−m, its raw real scaled profile is \((N^{-1}\sum w)\cos(3u/2)\,E_N[\cos(su)]\), s=m/N−3/2. For |u|≤11/10 the centered cosine average is between zero and one. Therefore the profile is nonnegative for |u|≤π/3 and is ≥−.214 on the actual negative strip for sufficiently large N (use \(\cos(3u/2)\ge-(3A/2-\pi/2)\) there). On |u|≤a, its eventual floor is 1.32 by the earlier exact tent-variance guard. These are DIRECT bounds on the true raw phase sum, not a phase-collapsed surrogate. Thus the raw stationary plus core band is at least
\[
  W_N^{tent}-.214\cdot2.081+(1.32-.214\cdot2.081)d_a .
\]
Other retained phases up to π/3 contribute nonnegatively; raw far is o(1). Subtract the uniform first-return upper ≤2.06 in limsup. Since \(8/3-.214\cdot2.081-2.06>.16133\) and \(1.32-.214\cdot2.081=.874666>.87\), the asserted liminf follows. Keep the coefficients of possibly growing d_a directed BEFORE taking limits; no o(1) times an uncontrolled count is hidden in the proof.
