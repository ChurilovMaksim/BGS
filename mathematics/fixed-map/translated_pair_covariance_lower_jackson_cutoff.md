# Lower super-Heisenberg cutoffs for translated mixed covariances and a common self-window defect

**Claim:** BGS-TRACE-1155.

**Scope.** Literal fixed physical \(U_N\), zero characteristic, \(N=41^n\), unchanged \(\tau=10^{-80}\). This strengthens the fixed-window signed high-clock pair increment (TRACE-1153) in \(L^1\) of *covariance expectations* over a bounded relative interval shift, **not** expectation of the absolute pointwise count-product difference. With \(H\asymp\log N\) the exact native Fejér arc cap, the lower cutoff is
\[
 N^{3/2}/\sqrt H\ll K_0<K_1\ll N^2 .
\]
Then the complete mixed covariance increment is \(o(1)\) in shift \(L^1\), as is the entire signed distinct-geometric increment. This holds separately in exact original W6 and the forward corrected primitive expansion, including audited selected-library deletion. Coincidence shifts may be exceptional; convergence in measure follows, a.e. only along summable subsequences. A separate exact W6 self-window statement localizes any possible lower-cutoff failure to a nonnegative ultra-short pair defect independent of window length up to \(o_{L^1}(1)\). No fixed self-variance or \(m\asymp N\) conclusion.

## 1. Exact endpoint kernel for physical covariance

Let \(x_j\) be reflected physical eigenangles in unfolded turns on \(\mathbb R/N\mathbb Z\), including multiplicities, and \(\nu_N=N^{-1}\sum_{a,b}\delta_{x_a-x_b}\). It has mass \(N\) and Fourier coefficients \(|p_m|^2/N\), where \(p_m=\operatorname{Tr}U_N^m\); simultaneous reflection is harmless. By the short-trace Fejér cap TRACE-113/1130 every unit-length unfolded arc has \(\nu_N\)-mass at most \(C N/H\): each of the \(N\) reference indices has at most \(C N/H\) other indices in that translated arc. The projected corrected angles have the same cap (TRACE-1130).

For fixed intervals \(I_i,I_j\), incidence \(s_i(A_i)=-1,s_i(B_i)=1\) (zero for degenerate intervals), translate \(I_j\) by \(s\). Write \(T_{K,ij}(s)\) for expectation over the common uniform root \(x\) of the product of two centered real count polynomials with exact finite Jackson coefficients \(c_{K,m}\) (TRACE-1153); \(T_{\infty,ij}(s)\) uses sharp counts. Parseval is justified by \(\sum m^{-2}|p_m|^2<\infty\) at each finite \(N\). Exact endpoint conversion gives
\[
 T_{K,ij}(s)=\frac1{2\pi^2}\sum_{v,w}s_i(v)s_j(w)
 \sum_{a,b}\sum_{m\ge1}\frac{c_{K,m}^2}{m^2}
 \cos\frac{2\pi m(x_a-x_b+v-w-s)}N. \tag{1}
\]
The sharp formula uses \(c=1\). The factor \(1/(2\pi^2)\) comes from \(2N^{-2}\widehat f_{i,+}\overline{\widehat f_{j,+}}\).

Let \(J_K\) be the ordinary-turn probability Jackson kernel with coefficients \(c_{K,m}\); \(Q_K=J_K*J_K\) has coefficients \(c_{K,m}^2\). The exact periodic function
\[
 G(t)=\sum_{m\ge1}\cos(2\pi mt)/m^2=\pi^2(t^2-|t|+1/6)\quad(|t|\le1/2)
\]
has distributional second derivative \(2\pi^2(1-\sum_{n\in\mathbb Z}\delta_n)\). The integrated symmetric second difference is therefore, for \(0\le u\le1/2\),
\[
 G(t)-\tfrac12(G(t+u)+G(t-u))
 =\pi^2\big[(u-\operatorname{dist}(t,\mathbb Z))_+-u^2\big].
\]
The seam ties only at distance \(1/2\) where the tent is zero. Symmetrizing against \(Q_K\), let \(U\) be its centered random turn and define
\[
 B_K(d)=\mathbb E[(N|U|-d)_+],\quad
 M_K(s)=\int B_K(d_N(y+s))\,d\nu_N(y),\quad
 d_N(y)=\operatorname{dist}(y,N\mathbb Z).
\]
The constant \(\mathbb EU^2\) cancels since each incidence list sums to zero; the factor \(N\) in \(B_K\) compensates \(1/N\) in \(\nu_N\). Hence
\[
 \boxed{T_{\infty,ij}(s)-T_{K,ij}(s)=\tfrac12\sum_{v,w}s_i(v)s_j(w)M_K(v-w-s).} \tag{2}
\]
For a single length \(L\), symmetry gives \(T_\infty(L)-T_K(L)=M_K(0)-M_K(L)\). This includes spectral same-label pairs, with no geometric orbit diagonal yet subtracted.

## 2. Improved actual translation-average estimate

Put \(h=N/K\le1\). The squared-normalized-Fejér kernel satisfies \(J_K(u)\le C K(1+K d_1(u))^{-4}\), by the sine quotient and the squared integral of order \(K\). Its circular convolution satisfies the same envelope: at least one of \(d_1(v),d_1(u-v)\) is \(\ge d_1(u)/2\), and the other density integrates to one. Integrating the envelope,
\[
 B_K(d)\le C h(1+d/h)^{-2},\qquad
 \int_{-N/2}^{N/2}B_K(d_N(y))dy=\mathbb E[(N|U|)^2]\le C h^2. \tag{3}
\]
Conversely \(B_K(d)\ge c h\) for \(0\le d\le c_0 h\): \(J_K\ge c_1K\) on \(|u|\le1/(4(K+1))\) by the sine lower bound, so \(Q_K\ge c_2K\) there by the overlapping intervals of length at least \(1/(4(K+1))\); integrate a fixed subinterval with \(N|u|\gtrsim h\). Only the upper estimates are needed for (4).

For any fixed shift range \([-D,D]\), uniformly with endpoint shifts \(s_0\) in bounded sets,
\[
 \int_{-D}^D M_K(s+s_0)\,ds\le C_D h^2 N/H. \tag{4}
\]
Translate gap bins by \(s_0\). Gaps at circular distance at most \(D+2\) from zero have total \(\nu_N\)-mass \(O_D(N/H)\); their \(s\) integral is bounded by the full-circle integral in (3). For distant unit shells at distance \(\ge D+2+j\), triangle inequality and (3) bound the integral by \(C_Dh^3/(1+j)^2\); shell mass is at most \(C N/H\). Sum. Hence (2)
\[
 \|T_{\infty,ij}-T_{K,ij}\|_{L^1([-D,D],ds)}
 \le C_{i,j,D} N^3/(H K^2)=o(1)\quad(K\gg N^{3/2}/\sqrt H). \tag{5}
\]
This is \(\int|\mathbb E_x(X_iX_j-Y_iY_j)|ds\), not \(\int\mathbb E_x|X_iX_j-Y_iY_j|ds\). Finite complex linear combinations of interval tests follow by bilinearity or Hermitian sesquilinearity (conjugate the second factor). No rootwise product-probability result follows.

## 3. Entire signed distinct-geometric increment for translated windows

Use the audited TRACE-1153 exact W6 same-geometric-orbit-power diagonal with repetitions
\[
 m+O(m\theta^m)+O(m^2N^{-2}e^{Cm/N^2}+N^{-1}m^3b^m),\quad\theta,b<1.
\]
The corrected primitive diagonal is \(m+O(m\theta^m)\); its selected library deletion has exponentially small diagonal weight as shown there. With the BV endpoint coefficients, summing W6 error through \(2K_1\) is \(O(K_1/N^2+N^{-2})=o(1)\), uniformly in shifts. The main diagonal increment uses (1) with \(m\) substituted for \(|p_m|^2\):
\[
 S_{K_1}(\delta)-S_{K_0}(\delta),\quad S_K(\delta)=\sum_{m\ge1}c_{K,m}^2\cos(2\pi m\delta/N)/m,\quad\delta=v-w-s \tag{6}
\]
times \(1/(2\pi^2)\) and incidence weights.

Here is uniform overlap control even at coincident endpoints. Write \(h_i=N/K_i\). TRACE-1153 gives \(S_K(0)=\log K+C_J+o(1)\), and for \(h\le|\delta|\le C_D\), \(S_K(\delta)=-\log|1-e^{2\pi i\delta/N}|+O(h/|\delta|)\) uniformly, by the \(O(K^{-1})\) total variation plus first coefficient of \((1-c^2)/m\). At \(|\delta|\le h\), \(|S_K(\delta)-S_K(0)|\le C(\delta/h)^2\) from \(1-\cos t\le t^2/2\) and support \(2K\). On \(|\delta|\le h_1\), bound the difference by \(\log(K_1/K_0)+C\), with integral \(O(h_1(1+\log(K_1/K_0)))=O(h_0)\). On \(h_1\le|\delta|\le h_0\), bound by \(C+\log(h_0/|\delta|)\), integral \(O(h_0)\), by the small-argument estimate for \(K_0\) and cosine-log for \(K_1\). On \(|\delta|\ge h_0\), shared log cancels, giving \(O(h_0/|\delta|)\), integral \(O_D(h_0(1+|\log h_0|))\). Thus the diagonal increment is \(o(1)\) in shift \(L^1\), with no hiding of any coincident-endpoint divergence. Subtract from (5) to obtain \(o(1)\) for the **complete signed distinct-geometric W6 increment** in shift \(L^1\). The independently audited all-clock exceptional-force direction deletion also preserves this increment, because its absolute W6 contribution is exponentially small uniformly in shifts with weight \(\min(N^{-2},m^{-2})\).

## 4. Forward corrected radial difference

In (1) for corrected band \(B_N\), eigenvalues \(r_a e^{i\vartheta_a}\), projected angles and \(a_a=-N\log r_a=O(N^{-1})\) (TRACE-1130), add factor \(e^{-(a_a+a_b)m/N}\) to each ordered pair multiplier; this is exact for any nonnormal matrix by traces with algebraic multiplicities. Put \(\eta=a_a+a_b\) and integrate from zero to its value. The derivative of the \(K_1-K_0\) radial difference is exactly
\[
 -N^{-1}{\cal H}_{12,\eta}(\delta),\quad
 {\cal H}_{12,\eta}(\delta)=\sum_{m\ge1}b_m\cos(2\pi m\delta/N),\quad
 b_m=(c_1^2-c_0^2)e^{-\eta m/N}/m . \tag{7}
\]
Thus the pair correction has \(C/N^2\) times a bound on \({\cal H}\), retaining the endpoint factor \(1/(2\pi^2)\). Uniformly \(|\eta|=O(N^{-1})\), \(K_1\le N^2\), and the radial exponential is bounded. Set \(d_m=c_1^2-c_0^2\). For \(m\le2K_0+1\), \(|d_m|\le C m^2/K_0^2,\ |\Delta d_m|\le C(m+1)/K_0^2\) by evenness and the tent convolution second differences, including the zero-extended support edge. Hence variation of \(d_m/m\) is \(O(K_0^{-1})\) there, and first coefficient \(O(K_0^{-2})\). For \(m>2K_0\), use \(|d_m|\le1,|\Delta d_m|\le C/K_1\), giving variation \(O(\log(K_1/K_0)/K_1+K_0^{-1})=O(K_0^{-1})\). The radial product adds \(O(N^{-2}(1+\log(K_1/K_0)))=O(K_0^{-1})\), using \(K_1/K_0\ge1\), \(K_1\le N^2\). Also \(\sum_m|b_m|\le C(1+\log(K_1/K_0))\). One summation by parts proves
\[
 |{\cal H}_{12,\eta}(\delta)|\le C\min(1+\log(K_1/K_0),\ h_0/d_N(\delta)). \tag{8}
\]
For projected gap pairs within distance \(D+2\) from the shifted origin, the \(s\)-integral is \(O_D(h_0\log(2N))\), split at \(h_0\) and use \(h_0\ge1/N\). For other unit shells \(j\ge1\) it is \(O_D(h_0/(1+j))\). The projected ordered pair count per unit shell is \(\le C N^2/H\). Multiply \(C/N^2\) and sum harmonic shells; the whole radial **increment** correction is \(O_D(h_0\log(2N)/H)=O_D(h_0)=o(1)\) when \(K_0\gg N\). The projected angular process obeys (5) by its own cap. This proves the former full forward-radial mixed expectation increment is \(o(1)\) in shift \(L^1\), with no individual forward sharp-pair conclusion.

Replacing \(\operatorname{Tr} B^m\) by primitive forward corrected coefficients costs \(O_f(N^{-\delta})\) in sup norm of each polynomial uniformly for \(K\le N^2\), by the audited short/long split and repeat removal. The angular projected smoothed field has bounded \(L^1(dx/N)\) by positivity and intensity, the radial correction \(L^2\le C(\sqrt{K/(N^2 H)}+H^{-1})\) by the TRACE-1130 local/tail argument, and the primitive replacement is sup-small; hence the covariance change is \(o(1)\) uniformly in shifts. The broad-clock primitive selected deletion has \(L^2=O_f(W_R N^{-5/8})\) by TRACE-1148 with \(W_R=O(N^\kappa),\ \kappa=\log3/16<1/8\), and full field norm \(O(\sqrt{N/H})\), so all cross terms are \(o(1)\), uniformly in shifts. Subtract §3's diagonal estimate. The complete signed distinct increment is therefore also \(o(1)\) in shift \(L^1\) for the explicit **forward corrected remaining primitive** expansion, no reciprocal shore or W6 termwise equality.

## 5. Self-window lengths and the common defect

Return only to exact original W6. For lengths in any fixed compact \([L_-,L_+]\subset(0,\infty)\), (2) gives \(T_\infty(L)-T_K(L)=M_K(0)-M_K(L)\), \(M_K\ge0\). At \(K_0\gg N^{3/2}/\sqrt H\), (4) gives \(\|M_{K_0}(L)\|_{L^1([L_-,L_+])}=o(1)\). Choose \(N^2/H\ll K_1\ll N^2\); the cap and (3) give \(M_{K_1}(s)\le C h_1 N/H=o(1)\) uniformly (nearest unit shell costs \(O(h_1)\), others summable \(O(h_1^3/j^2)\)). Thus \(T_{K_1}(L)-T_{K_0}(L)=M_{K_0}(0)+o_{L^1_L}(1)\). To subtract the entire W6 geometric diagonal, the equal-endpoint incidence weight is \(1/\pi^2\); unequal endpoints are \(\pm L\) uniformly separated from zero. Therefore
\[
 \boxed{D^\ne_{K_1}(L)-D^\ne_{K_0}(L)
  =-\pi^{-2}\log(K_1/K_0)+M_{K_0}(0)+o_{L^1([L_-,L_+])}(1).} \tag{10}
\]
Here \(D^\ne\) is the full exact W6 distinct-geometric covariance expectation at each cutoff and the geometric diagonal includes repeated-orbit root multiplicities. The all-clock exceptional-template deletion preserves (10) by its absolute bound. The defect \(M_{K_0}(0)\) is independently of \(L\) a nonnegative ultra-short pair functional. Differences of self-window increments for two lengths cancel it and the common signed logarithm in \(L^1\) over their fixed positive product ranges, and the full correction beyond the negative log in (10) is nonnegative up to an \(o_{L^1}\) error. The cap only gives \(M_{K_0}(0)\le C h_0 N/H\); no estimate making it vanish at the improved cutoff is asserted. Thus (10) does not claim the lower-cutoff pointwise self-variance law or an estimate at Heisenberg time.

## 6. Positive secular-annulus metric and actual corrected transfer

Let \(h=N/K\le1\), \(hN\to\infty\) (in particular the lower cutoff of §5), \(r=e^{-h/N},r'=e^{-2h/N}\). The exact unitary logarithmic determinant covariance is
\[
 E_U(r)=\sum_{m\ge1}r^m|p_m|^2/m=-\sum_{a,b}\log|1-r\lambda_a\bar\lambda_b|.
\]
Set \(u=2\sinh(h/(2N)),u'=2\sinh(h/N)\). The identity \(|1-r e^{it}|^2=r(u^2+|1-e^{it}|^2)\) gives
\[
 \mathcal A_h(U)=\frac hN[E_U(r)-E_U(r')+Nh/2]
  =\int\Phi_h(y)d\nu_N(y),\qquad
 \Phi_h(y)=\frac h2\log\frac{u'^2+4\sin^2(\pi y/N)}
                            {u^2+4\sin^2(\pi y/N)} . \tag{11}
\]
The positive kernel is comparable uniformly to \(h(1+(d_N(y)/h)^2)^{-1}\) by sine distance comparability and \(u,u'\asymp h/N,\ u'^2-u^2\asymp h^2/N^2\). Thus \(M_K(0)\le C\mathcal A_h\) by (3). Conversely partition the circle into \(M=\lceil N/\delta\rceil\) equally spaced bins of width between \(\delta/2,\delta\), \(\delta=c_0h/4\) small for (3)'s lower bump. For any interval of gaps of length \(\delta\), the allowed bin index offsets are among at most five integers; each has count \(\sum n_i n_{i+d}\le\sum n_i^2\) by Cauchy. Same-bin pairs have gap \(\le\delta\), so each such interval has \(\nu_N\)-mass at most \(5\nu_N(\{d_N(y)\le\delta\})\). Sum shells with the kernel envelope; \(\mathcal A_h\le C h\nu_N(\{d_N(y)\le\delta\})\le C'M_K(0)\). This includes diagonal spectral terms and assumes no minimum gap. The cap gives only \(\mathcal A_h\le C hN/H\).

There is absolute stability under actual corrected-band angular matching even at these \(h\to0\). Use the TRACE-1130 unfolded RMS matching with displacement \(O(1/N)\); it need not be the matching of smallest maximum displacement. Differentiating (11),
\[
 |\Phi_h'(y)|\le C h^3 d_N(y)/(h^2+d_N(y)^2)^2\le C,
\]
and \(O(h^3/d_N(y)^3)\) at distances \(\ge1\). First telescope the first coordinate of each ordered pair, moving each physical angle to its matched projected angle on a shortest circular arc, while all second-coordinate partners remain fixed physical angles. Then telescope the second coordinate, with all first-coordinate partners fixed projected angles. At every location of each path the sum of absolute derivatives against these fixed partners is bounded by \(C N/H\): the unit-shell occupancy bound applies to either process, and the derivative envelope is summable uniformly in \(h\le1\). Integrating each path yields total normalized error at most \(C(N/H)\mathbb E_j e_j=O(1/H)\), by the mean displacement bounded by RMS. This proves the projected-angle metric differs by \(O(1/H)\) without requiring both angular matching estimates simultaneously.

Use actual corrected band \(B_N\) with eigenvalue radial depths \(a_j=O(N^{-1})\) as before. \(E_B(r)=\sum r^m|\operatorname{Tr}B_N^m|^2/m\) converges for \(r,r'\) since \(hN\to\infty\). Its pair difference before scaling \(h/N\) is
\[
 -\log|1-e^{-(h+\eta)/N+i\theta}|+\log|1-e^{-(2h+\eta)/N+i\theta}|,
 \quad \eta=a_a+a_b.
\]
Derivative in \(\eta\) equals \([P_{e^{-(2h+\eta)/N}}(\theta)-P_{e^{-(h+\eta)/N}}(\theta)]/(2N)\), by \(2s\partial_s\log|1-se^{i\theta}|=1-P_s(\theta)\). For \(|\eta|=O(1/N)=o(h)\) its absolute value is at most \(C h/(h^2+d_N(y)^2)\). Integrating on a path of length \(O(1/N)\) and scaling \(h/N\) gives each ordered pair error \(\le C h^2/[N^2(h^2+d_N(y)^2)]\). Projected ordered pair count \(\le C N^2/H\) per unit shell and summable tails prove total \(O(1/H)\), hence
\[
 \mathcal A_h(U)=\frac hN[E_B(e^{-h/N})-E_B(e^{-2h/N})+Nh/2]+O(1/H). \tag{12}
\]
No nonnormal trace-to-eigenvalue approximation: traces of powers sum algebraic eigenvalues exactly.

The scaled secular annulus of corrected traces is a positive squared norm of \(q_m^B=\operatorname{Tr}B_N^m/N\) with multiplier
\[
 \mathfrak a_h(t)=\sqrt{(h/t)(e^{-ht}-e^{-2ht})},\quad t=m/N.
\]
For \(0<t\le1\) it is \(\le Ch\), and for \(t\ge1\), \(\mathfrak a_h(t)t=\sqrt{ht e^{-ht}(1-e^{-ht})}\le C\). Thus the multiplier envelope \(\min(1,1/t)\) is exactly the one in audited TRACE-1148. The preselected norm is \(O(\sqrt{hN/H}+H^{-1/2})\) by (11)–(12). The original corrected band can be truncated after \(2N^2\) at scaled annulus cost \(O(e^{-c hN})\), since \(|q_m^B|\le e^{Cm/N^2}\) and \(\mathfrak a_h(m/N)^2\le (hN/m)e^{-hm/N}\); use \(1/m\le(2N^2)^{-1}\) and the geometric sum.

Primitive forward replacement on this range preserves the scaled annulus by \(o(1)\). For the graph error \(|\operatorname{Tr}B^m-p_N(m)|\le C N\beta^m\) above \(m>c\log N\) from TRACE-765/1130, sum cross terms directly against \(|q_m^B|\le e^{Cm/N^2}\), not against a possibly growing norm; the high-clock sum is \(O(N^{-\delta})\) uniformly since \(\mathfrak a_h\le C\). Below \(c\log N\), both trace magnitudes are \(\le C a^m+O(m/N)\) for a fixed \(a\) by TRACE-113 and absolute orbit bound; after normalization both squared and cross errors sum to \(O(N^{-2+2c\log a}\log N)=o(1)\) for small fixed c. The repeat deletion has norm \(O(\sqrt{\log N}/N)\) from TRACE-1132/1148, producing only \(o(1)\) cross terms against the preselected \(O(\sqrt{N/H})\) norm. Then the TRACE-1148 selected-library change has multiplier-weighted norm \(O(W_R N^{-5/8})\) over its precise verified clocks, and cross cost \(O(W_R N^{-1/8}\sqrt{h/H}+W_RN^{-5/8}/\sqrt H)=o(1)\), \(\kappa<1/8\). Consequently if \(h\to0\) the vanishing of common \(M_K(0)\) is equivalent to the vanishing of the reduced forward corrected primitive annulus
\[
 \sum_{m=1}^{2N^2}\mathfrak a_h(m/N)^2|p_N^{\rm rem}(m)/N|^2. \tag{13}
\]
This uses absolute transfers despite possibly diverging second moments; no actual estimate making (13) vanish is known. In either exact W6 or corrected primitive model the same-geometric diagonal alone would contribute asymptotically \(1/2\), because
\[
 \frac hN\sum_{m\ge1}(e^{-hm/N}-e^{-2hm/N})
 =\frac hN[(e^{h/N}-1)^{-1}-(e^{2h/N}-1)^{-1}]\longrightarrow\tfrac12 .
\]
The W6 diagonal correction in this weighted sum is \(O(1/(Nh))=o(1)\) by its all-clock error from TRACE-1153 (integrate \(m e^{-hm/N}\) with factor \(h/N^3\)). Thus (13) is a true missing signed cancellation of the leading high-clock diagonal, not generic UI; existing arc cap only resolves \(h\ll H/N\). No Heisenberg or canonical form-factor estimate follows without substantial new control.
