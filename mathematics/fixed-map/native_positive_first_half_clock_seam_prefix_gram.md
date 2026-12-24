# Positive first half-clock seam coefficient in the literal two-single feedback and raw prefix Gram

**Stable claim:** BGS-TRACE-1222

**Independently audited scoped theorem.** Use the independently audited W6 primitive Fredholm factorization, matched light/heavy decomposition and full two-single macroscopic feedback, together with the exact raw unmatched prefix Gram formula. On literal \(U_N\) at \(N=41^n\) and fixed \(\tau=10^{-80}\), define \(d_*=(N-1)/2\), \(u_N=|\operatorname{Tr}U_N^{d_*}|^2/d_*\). The exact analytic light factor of the matched ratio, in the construction with finite small-period factors unlogged and \(d_0\ge2\), is \(L_N(x,T,T')\). Let
\[
 A_{1,N}=\sum_{p,r+s=1}[x^pT^rT'^s]L_N
        =\left.\frac{d}{dt}L_N(1,t,t)\right|_{t=0}.
\]
Then **there exist fixed \(c,C>0\) such that \(c\le A_{1,N}\le C\) for all sufficiently large native \(N\).** In fact the normalized logarithmic slope \(A_{1,N}/L_N(1,0,0)>0.069\). Thus the actual most central immediately-below-half-clock seam coefficient in the resummed two-single sector is positive of order \(N^2\). The selected two-single canonical contribution at this *one period*, with every common primitive repetition retained, satisfies
\[
 V_{2,\{d_*\}}=\frac43 A_{1,N}(u_N-1)+O((1+u_N)/N).
 \tag{A}
\]
It is not a generic seam sign assertion; all other periods and all other imbalance vectors remain unrestricted. The sole native mid-half-clock energy \(u_N\) is not evaluated here; no full canonical sign or limit is inferred. We also identify this selected sector as an almost semidefinite raw prefix Gram, described below, which links the seam amplification to the exact secular-prefix observable rather than a purely numerical coefficient.

## 1. Fixed-point input and reduction to one Fredholm derivative

Let \(\lambda=3+2\sqrt2,\ q=\lambda^{-1}=3-2\sqrt2,\ r=\lambda^{-1/2}=\sqrt q\). The original structural conjugacy with the bare hyperbolic matrix \(L\) identifies the period-one primitive orbits with its four torus fixed points, since \(|\det(L-I)|=4\). The actual Gaussian cocycle source
\(\texttt{mathematics/spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md}\)
§4.2–4.4, equations (4.3)–(4.8), proves uniform trace-norm convergence \(K_h(x)\to K_0(x)\) as \(h\to0\), with \(\|K_0(x)-K_G\|_1<10^{-60}\) at the literal coupling and Mehler eigenvalues \(1,q,q^2,\ldots\) for \(K_G\). The exact primitive W6 factorization at period one therefore has, after removing its unit-modulus winding/critical-action scalar, monodromy
\[
 X_{\gamma,N}=rK_h(x_\gamma),\qquad X_G=rK_G,
\quad\|X_{\gamma,N}-X_G\|_1\le 10^{-12}
\]
for all sufficiently large \(N\), uniformly over the four fixed points (use the actual uniform convergence, not a claim of an explicit finite \(N\) threshold). In particular their ordinary norm is at most .42 and trace norm at most .51, as \(\|X_G\|=r<.415,\ \|X_G\|_1=r/(1-q)<.501\). The removed unit scalar does not change the matched local function \(G_\gamma\): each coefficient \(P_k\) is homogeneous of degree k in the monodromy, hence a unit scalar cancels with its conjugate.

For period one define
\[
 G_X(t)=\sum_{k\ge0}P_{X,k}(t)\overline P_{X,k}(t),\quad
 P_{X,k}(t)=[\xi^k]\frac{\det(I-t\xi X)}{\det(I-\xi X)} ,
\]
with bar conjugating coefficients (real \(t\) for the derivative). This is \(G_\gamma(1,t,t)\). The prior light construction has all factors of period \(d\) depending on \(T^d,T'^d\), and the subtracted universal log term for each \(d<d_0\) is \(-x^d(1-T^d)(1-T'^d)/d\). All factors of period \(d\ge2\), including summed log errors and the light weighted ramp correction, have zero first derivative at \(T=T'=t=0\). The period-one subtracted log term contributes exactly +2 to the common t derivative at x=1. Thus
\[
 A_{1,N}=L_N(1,0,0)\left(2+\sum_{\gamma:d=1}\frac{G'_{X_{\gamma,N}}(0)}{G_{X_{\gamma,N}}(0)}\right). \tag{1}
\]
Here \(L_N(1,0,0)\) is bounded above and **below away from zero**: the finite unlogged matched factors there are real \(G_\gamma(1,0,0)=\sum_k|P_{\gamma,k}(0)|^2\ge1\), uniformly bounded for the finite small-period set; the bounded summed large-d log errors, finite subtracted universal logs and light ε coefficients exponentiate bounded real numbers there. Reality follows from the positive matched factors and their near-1 real analytic log on the real ray, and real physical weights in the light/heavy split. This uses analyticity of \(L_N\) on a fixed tridisk, not of the full matched product at x=1.

## 2. Explicit Fredholm Lipschitz control and rigorous bare sign

For \(\|X\|,\|X_G\|\le .42,\ \|X\|_1,\|X_G\|_1\le .51\) and trace-norm distance \(\delta\), use \(|\xi|=1.5,\ |t|\le .5\). The Fredholm log ratio
\(\ell_X=\sum_{k\ge1}(1-t^k)\xi^k\operatorname{Tr}X^k/k\)
has \(|\ell_X|\le 2(1.5)(.51)/(1-.63)<5\).
Telescoping powers in trace norm gives
\(|\operatorname{Tr}(X^k-X_G^k)|\le k\delta(.42)^{k-1}\), so
\(|\ell_X-\ell_{X_G}|\le 2(1.5)\delta/(1-.63)<9\delta\).
Exponentiating via the linear segment between log values shows
\(|e^{\ell_X}-e^{\ell_{X_G}}|\le9e^5\delta<1400\delta\).
Cauchy in \(\xi,t\) therefore gives
\[
 |P_{X,k}(0)|<150(2/3)^k,\quad |P'_{X,k}(0)|<300(2/3)^k,
\quad |P_{X,k}(0)-P_{G,k}(0)|\le1400\delta(2/3)^k,
\quad |P'_{X,k}(0)-P'_{G,k}(0)|\le2800\delta(2/3)^k .
\]
Consequently \(|G_X(0)-G_G(0)|<10^6\delta\),
\(|G_X'(0)-G_G'(0)|<4\cdot10^6\delta\), by geometric summation with ratio \(4/9\) (sup constants can be checked directly: 1400·300·9/5<10^6 and \(2(2800·150+300·1400)9/5<4\cdot10^6\)). Both G values are at least1 by the k=0 term. The explicit bare derivative below has modulus less1. Hence
\[
 \left|G'_X(0)/G_X(0)-G'_G(0)/G_G(0)\right|<5\cdot10^6\delta .
 \tag{2}
\]
At \(\delta\le10^{-12}\) the four logarithmic derivatives in (1) differ from their bare values by less \(2\cdot10^{-5}\).

For \(X_G\) use the exact Gaussian ladder \(r q^j\). With \(z=r\xi\), the local Fredholm ratio is
\(\prod_{j\ge0}(1-tq^j z)/(1-q^j z)\).
The identity \(f(z)=(1-tz)f(qz)/(1-z)\) gives the coefficient recursion \((1-q^k)c_k=(1-tq^{k-1})c_{k-1}\), \(c_0=1\); thus
\[
 P_{G,k}(t)=r^k\frac{\prod_{j=0}^{k-1}(1-tq^j)}
                         {\prod_{j=1}^{k}(1-q^j)}.
\]
Write
\[
 G_0=\sum_{k\ge0}\frac{q^k}{\prod_{j=1}^k(1-q^j)^2},\qquad
 S=\sum_{k\ge1}\frac{q^k}{\prod_{j=1}^k(1-q^j)^2}
                         \frac{1-q^k}{1-q};
 \quad G'_G(0)=-2S.
\]
Both positive term functions are increasing in \(q\) (the final factor is \(1+q+\cdots+q^{k-1}\)). To certify explicit bounds, use rational endpoints \(1715728752/10^{10}<q<1715728753/10^{10}\), by squaring the corresponding bounds for \(\sqrt2=(3-q)/2\), and truncate at k=10. Exact rational recursion \(p_k=p_{k-1}q,\ Q_k=Q_{k-1}(1-p_k)\), \(p_0=Q_0=1\), yields for both endpoints the floors of \(10^9\) times each partial sum:
\[
 \lfloor10^9 G_0^{(10)}\rfloor=1305064010,\qquad
 \lfloor10^9 S^{(10)}\rfloor=314800542 .
\]
These can be checked by integer multiplication and rational cross-comparison, no approximate quadrature. For the tails, \(q<.172\) and \(\prod_{j=1}^k(1-q^j)\ge1-\sum_{j=1}^\infty q^j>.79\), so the G tail costs at most \(2(.172)^{11}/(1-.172)<10^{-8}\); S tail at most \(3(.172)^{11}/(1-.172)<1.5\cdot10^{-8}\). In particular \(G_0>1.30506,\ S<.31481,\ |G_G'(0)|<1\). The exact bare bracket in (1) is
\[
 2-8S/G_0>2-8(.31481)/1.30506>.07
\]
(the last follows from \(8(.31481)<1.93(1.30506)\)). Combining (1)–(2) proves \(A_{1,N}/L_N(1,0,0)>.069\), and the uniform positive lower and upper bounds follow. No sign is inferred merely from plotting or truncating a few k without error.

## 3. Positive half-clock seam and single-period feedback

In the full two-single macroscopic feedback notation, \(A_{j,N}\) is the total light coefficient shell \(r+s=j\) and \(B_{j,N}=\sum_{p,r+s=j}rs\,l_{p,r,s}\). Since \(d_*=(N-1)/2\) and N odd, \(N-2d_*=1\), \(B_{1,N}=0\). The exact seam of that verified theorem is
\[
 J_N(d_*)=d_*(N-d_*) A_{1,N}
    -[2B_{N-d_*,N}+d_*(N-d_*)A_{N-d_*,N}]
   =d_*(N-d_*)A_{1,N}+O(N^2e^{-cN}).
\]
The exponentially small correction uses the analytic light tail \(N-d_*=(N+1)/2\). This is strictly positive and of order \(N^2\).

For this one period the independently audited signed local aggregation and per-period shifted response give
\[
 K_{2,d_*}(m)=(|S_{d_*}|^2-W_{d_*})
    [F_N(m,d_*)+C_N(m-d_*)J_N(d_*)+O(1)]+O(e^{-cN}),
\]
uniformly canonical m, not just after summing periods. Here \(S_d=\sum_{\gamma:d}\beta_\gamma=p_d/d+O(e^{-cN})\), \(W_d=\sum|\beta_\gamma|^2=1/d+O(N^{-2})\) by W17 and the same-geometric ramp, \(F_N=O(N)\), and \(C_N(m-d_*)=1+O(N^{-1})\) uniformly. Writing \(u_N=|p_{d_*}|^2/d_*\), the coefficient is \((u_N-1)/d_*+O(N^{-2})\), since \(u_N\le N^2/d_*=O(N)\). On normalized canonical summation, the ordinary hinge term costs \(O((1+u_N)/N)\), and the coefficient error times the seam costs \(O(1/N)\). Exact Riemann sum \((1/N)\sum w(m/N)=8/3+O(1/N)\) gives
\[
 N^{-2}\sum_m w(m/N)\,C_N(m-d_*)J_N(d_*)
   =\frac{1}{N}\left(\frac83+O(N^{-1})\right)
                   d_*(N-d_*)A_{1,N}+O(e^{-c'N}).
\]
Since \((N-d_*)/N=1/2+O(1/N)\), multiplication yields (A). In particular a fixed departure of this early trace energy from the ramp value1 appears at order one in this particular signed high-band sector, with coefficient bounded positively away from zero. If \(u_N\) diverges on a subsequence the sector diverges positively; the error is relatively \(O(N^{-1})\). If \(u_N\) is bounded, the error tends to zero. Other unmatched parts could compensate either behavior.

## 4. Link to raw secular prefix Gram

For any macroscopic fixed period \(d\asymp N\), the same two-single signed aggregation before projection is
\[
 F_d=x^d(1-T^d)(1-T'^d) Z_{\rm match}
             (|S_d|^2-W_d)+\mathcal E_d ,
\]
with the coefficient absolute norm of \(\mathcal E_d\) through \(x\)-degree \(BN\) exponentially small, as audited in the two-single feedback. Both actual and main terms vanish at either source=1, so their difference does too. Divide by \((1-T)(1-T')\), the exact raw prefix Gram operation. This gives the selected raw Gram germ
\[
 \sum_p x^p M_p^{(2,d)}
 =x^d D_d(T)D_d(T') Z_{\rm match}
                      (|S_d|^2-W_d)+\widetilde{\mathcal E}_d,
 \qquad D_d(T)=\sum_{j=0}^{d-1}T^j .
\]
The divided error remains exponentially small in total coefficient \(\ell^1\) through \(p\le BN\): the division on each degree is cumulative sums in row and column, at most \(O_B(N^2)\) amplification in absolute coefficient norm, and output prefix support finite. To see the sign structure of the main term, every \(x^k\) coefficient matrix of \(Z_{\rm match}\) is PSD (sum of local matched positive marker polynomials times their conjugates, including the constant k=0). Multiplication by \(D_d(T)D_d(T')\) is the same real finite convolution embedding on both sides of each such Gram matrix, so it preserves PSD. Thus, for the distinguished two-single period block, each \(M_p^{(2,d)}\) is within exponentially small operator norm of a PSD matrix times the literal scalar \(|S_d|^2-W_d\). It is approximately of the sign of this early energy difference, even though the complete raw Gram covariance is rank-one-minus-PSD with no fixed sign. The triangular completion-excess test of that raw Gram is indefinite; at \(d=d_*\) the positive amplified seam established above explicitly evaluates one such pairing. This connects (A) to the actual prefix Gram invariant, not a sign estimate on arbitrary primitive phases.
