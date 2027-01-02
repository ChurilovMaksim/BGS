# Exact sharp second moment of actual opposite mesoscopic compression at the resonance scale

**Native companion; independent review required.** Keep the actual generic-center physical aperture \(C=\operatorname{AW}(g_N)\), \(0\le C\le I\), trace fraction \(a=\operatorname{tr}_N C\to0\), inverse-iterated-log scale and \(\tau=\lim\operatorname{tr}_N C^2/a>0\) of fb578bf1, or its actual hard thin-margin aperture \(P\) (then \(\tau=1\)). Take fixed nonnegative smooth compactly supported spectral profiles \(f,g\) with \(I_f=\int f>0\), \(\int g^2>0\). Use one common uniform origin \(\Theta\), \(M_\Theta=E_{\Theta,f}^{(1/N)}\), and
\[
 B_\Theta=E_{\Theta+\omega,g}^{(s)}-\frac{s I_g}{2\pi}I,\qquad
 I_g=\int g,\qquad c_1 a\le s\le c_2 a
\]
for fixed \(0<c_1\le c_2<\infty\), arbitrary fixed separated \(\omega\) (in particular \(\pi\)). All traces below ordinary unless marked \(\operatorname{tr}_N\). For soft aperture define
\[
 H_N=\mathbb E_\Theta\operatorname{Tr}(M_\Theta C B_\Theta C B_\Theta C);
\]
for hard aperture replace each \(C\) by \(P\). Then
\[
 \boxed{\quad
       H_N=\frac{\tau I_f\int_{\mathbb R} g(x)^2dx}{4\pi^2} \, a^2 s
                    +o(a^2s).\quad}                                         \tag{1}
\]
In particular at the actual original resonance width \(s=a\) the positive second moment is of strict order \(a^3\); it does NOT obey the \(o(a s^2)\) estimate of the broader strip \(s/a\to\infty\). This exact leading term is obtained by retaining the signed Fourier phase in the complete separated baseline rather than applying the absolute-value bound of fb578bf1. It is the repeated-date cluster, not a long signed root coherence phenomenon.

The same calculation for \(\omega=sb\), with fixed real \(b\), adds the term \(a^3 I_f g(-b)^2/(2\pi)\) to the right of (1). The source uses only the actual all-odd short Egorov, positive recurrence, relative Gibbs separation and exact common-origin net-clock cancellation of fb578bf1 in their just-established scope. It does NOT prove a lower bound for the trace norm of the **doubly microscopic-restricted** matrix, since \(H_N\) counts the whole output of \(C^{1/2}B_\Theta C M_\Theta^{1/2}\) (or \(P B_\Theta P M_\Theta^{1/2}\)); it does not evaluate the nonlinear optical F-weighted generator or give native Sine2/J2.

## 1. Exact signed expansion, constants and timing of hard-aperture approximation

Write
\[
 \alpha_q=\frac{\widehat f(q/N)}{2\pi N},\qquad \beta_d=\frac{s\widehat g(sd)}{2\pi}.
\]
The centered mesoscopic multiplier contains only \(d\ne0\). The common-origin average exactly imposes \(q=-d-e\), including for truly microscopic \(M\), so
\[
 H_N=\sum_{d,e\ne0}\alpha_{-d-e}\beta_d\beta_e
 e^{-i\omega(d+e)}
 \operatorname{Tr}(U^{-d-e} C U^d C U^e C).                                 \tag{2}
\]
For hard \(P\) the identical expression holds with \(P\) in all three places. Choose \(D=\lceil a^{-A}\rceil=\log^{o(1)}N\) with fixed \(A>1\) sufficiently large. Since \(s\asymp a\), the \(\ell^1\) tails of \(\beta\) outside \(D\) beat any prescribed power of \(a\); \(\sup|\alpha|\le C/N\), \(\sum|\beta|\le C\) and trace bound \(N\) show the omitted terms in (2) are \(o(a^2s)\). If starting with hard \(P\), replace its three factors by the actual smooth AO/Weyl aperture \(C\) of the thin margin **after** exact origin orthogonality. Each ordinary trace replacement costs at most \(C\|P-C\|_1=C N\eta_N\); multiplying \(\alpha\) and the bounded coefficient sums costs \(O(\eta_N)=o(a^2s)\), with \(\eta_N\) smaller than the chosen fixed power. The hard trace fraction differs from the soft one by this same negligible scale and the soft profile has \(\tau\to1\).

On these short dates,
\[
 U^{-d-e} C U^d C U^e C
    =(U^{-d-e} C U^{d+e})(U^{-e} C U^e)C.
\]
Actual short Egorov and AW/Weyl product calculus of fb578bf1 give ordinary trace \(N\,T(d,e)+N^{o(1)}\), with
\[
 T(d,e)=\int g_N(x) g_N(F^e x) g_N(F^{d+e}x)\,dx
\]
in a consistent map orientation; using inverse simultaneously is immaterial for the following recurrence and separated clusters. Since \(\sup|\alpha|\le C/N\), the summed calculus error is \(N^{-1+o(1)}=o(a^2s)\). Moreover \(|\alpha_{-d-e}-\alpha_0|\le C D/N^2\) on this range, by the bounded first derivative of \(\widehat f\); the ordinary trace bound \(N\) and bounded absolute sum of \(\beta_d\beta_e\) yield \(O(D/N)=o(a^2s)\). **Keep the complex signs** after this replacement. Area means \(\bar g_N=\int g_N\) and \(\int g_N^2\) equal \(a+N^{-1+o(1)}\) and \(\operatorname{tr}_N C^2+N^{-1+o(1)}\), respectively, by the actual AW product law. In the rest of the proof replacing \(\bar g_N\) by \(a\) at finitely many powers makes \(o(a^2s)\) error. We have reduced (2) to \(I_f/(2\pi)\) times the signed classical cluster sum.

## 2. Extract the unique duplicate-time diagonal with a quantitative error

Let \(L=C_L\log(1/a)\) large enough for an arbitrarily large fixed Gibbs error exponent. As in fb578bf1 §1, the actual generic-center positive recurrence, strengthened by the authenticated Chazottes--Collet arXiv:1007.0171v2 Proposition 4.1 (printed p15), gives
\[
 \sum_{1\le |k|\le 2L} R(k)\le C a^{1+\eta},\qquad
 R(k)=\int g_N(x)g_N(F^k x)\,dx,\quad \eta>0.                               \tag{3}
\]
Relative Gibbs separated-cluster estimates at gaps \(\ge L\), with radial layer-cake local cylinder approximation, give errors \(O(a^M)\) for any designated fixed \(M\), increasing \(C_L\). They apply to the bounded profile \(g_N^2\) as well, since it is uniformly approximated by a radial nonincreasing layer-cake profile with the same support and approximation argument.

Put
\[
 T_0=a^3,\qquad T_{\rm dup}=a\int g_N^2 dx .
\]
We claim the weighted absolute error after these deterministic baselines satisfies
\[
 \sum_{d,e\ne0}^{|d|,|e|\le D}|\beta_d\beta_e|
   \left|T(d,e)-T_0-(T_{\rm dup}-T_0){\bf1}_{d+e=0}\right|
                =o(a^2s).                                                 \tag{4}
\]
Indeed \(d,e\ne0\), so the only coincident pair among \(0,e,d+e\) is \(d+e=0\). First consider noncoincident triples. If both consecutive sorted gaps are \(\ge L\), the separated estimate is \(T_0+O(a^M)\). If exactly one gap is \(<L\), the nonzero close-pair difference \(k\) is \(d,e\) or \(d+e\) up to sign, and the distant third visit factors, so the error from \(T_0\) is at most \(C a R(k)+O(a^3+a^M)\). For fixed \(k\), on each of \(d=k,e=k,d+e=k\), the sum of absolute product coefficients is \(O(s)\) from \(\sup|\beta|\le C s\) and its bounded \(\ell^1\) norm. Summing over \(0<|k|<L\) gives total
\[
     O(s a^{2+\eta}+s L a^3+a^M)=o(a^2s)
\]
by (3). If both successive gaps are \(<L\), all differences have magnitude \(\le2L\), and the triple is at most the nonzero pair \(R(e)\); for each \(e\) there are \(O(L)\) choices of \(d\) with \(|\beta_d\beta_e|\le C s^2\). The total error from \(T_0\) is then at most
\[
       O(s^2 L a^{1+\eta}+s^2 L^2 a^3)=o(a^2s)
\]
because \(s\asymp a\).

For the duplicate \(d+e=0\), the actual triple is \(\int g_N(x)^2 g_N(F^e x)dx\), which is \(T_{\rm dup}+O(a^M)\) for \(|e|\ge L\) by separated mixing of the two profiles. For \(0<|e|<L\) use the positive upper bound \(R(e)\) and subtract \(T_{\rm dup}=O(a^2)\). The weighted error is at most \(C s^2(a^{1+\eta}+L a^2)+O(a^M)=o(a^2s)\). This proves (4). In particular all nonzero short-recurrence terms are genuinely negligible at the equal-width scale; the repeated-date term must be retained, rather than discarded with them.

## 3. Complete Fourier baseline and the nonzero actual variance constant

By (4), restoring Schwartz tails only for the explicit baselines, the exact signed expansion is
\[
 H_N=\frac{I_f}{2\pi}
 \left[
       a^3\left(\sum_{d\ne0}\beta_d e^{-i\omega d}\right)^2
      +\left(a\int g_N^2 dx-a^3\right)\sum_{d\ne0}\beta_d\beta_{-d}
 \right]+o(a^2s).                                                         \tag{5}
\]
For real spectral \(g\), \(\beta_{-d}=\overline{\beta_d}\) and the first sum is real, equal to \(g_s(-\omega)-\beta_0\), with \(g_s\) the exact periodization of the mesoscopic profile. This is the **signed** complete separated baseline, not its absolute sum. At fixed separation away from zero the first term is exactly \(a^3\beta_0^2=O(a^3s^2)=o(a^2s)\) for all sufficiently small \(s\) by compact spectral support. At \(\omega=sb\) it gives \(a^3 g(-b)^2+o(a^2s)\), since \(\beta_0=O(s)\) and \(a^3\asymp a^2s\). The second sum is the exact Parseval value
\[
 \sum_{d\ne0}|\beta_d|^2
       =\frac{s}{2\pi}\int_{\mathbb R} g(x)^2dx
                 -\left(\frac{s I_g}{2\pi}\right)^2.
\]
The coefficient \(a\int g_N^2-a^3=\tau a^2+o(a^2)\) gives precisely (1) and the stated same-scale displacement addition. No moment of a signed full long orbit library is assumed.

For hard aperture the equality \(H_N=\mathbb E\|P B_\Theta P M_\Theta^{1/2}\|_{HS}^2\) is exact; soft likewise \(H_N=\mathbb E\|C^{1/2}B_\Theta C M_\Theta^{1/2}\|_{HS}^2\). At \(s=a\) the right-hand side divided by \(a s^2\) has strictly positive limit (1). This shows that the positive whole-output second moment underlying the broader-strip conditional trace-norm flattening cannot be extrapolated to equal widths with a vanishing bound. It neither implies failure of doubly-restricted microscopic trace-norm flattening nor determines the signed generator even if that matrix flattening could be proved by another mechanism.
