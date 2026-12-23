# Leading trace-norm profile of the actual vertical mark, and its non-Hermitian component

**BGS-TRACE-1039.**

Let \(K=e^{iN\tau A_N^{\rm gen}}\), \(U=KM\), \(\tau=10^{-80}\), and \(B=\sum_v|\kappa_v|^2\kappa_vW_vM\) on the literal \(N=41^n\) map. Put \(\mathscr A_N=BU^*\). The full vertical reduction gives \(\mathscr A_N=A_{\rm vert}+O_{\|\cdot\|_{1,N}}(N^{-2}\log^2 N)\) and, for \(d_0\ge N^{-1/2}\), the pure vertical radial tail upper bound
\[
 \big\|A_{\rm vert}^{\,d\gtrsim d_0}\big\|_{1,N}
 \ll_\tau N^{-2}d_0^{-1}\big(1+\log(2+Nd_0^2)\big).
\]
Here and throughout the trace and Schatten norms divide the ordinary trace by N. We prove full trace-norm, Hermitian-part and skew-Hermitian-part asymptotics at their natural \(N^{-3/2}\) scale. In particular
\[
 \liminf N^{3/2}\left\|\frac{\mathscr A_N-\mathscr A_N^*}{2i}\right\|_{1,N}>0,\qquad
 \liminf N^{3/2}\big(\|B\|_{1,N}-\gamma_N\big)>0,\qquad
 \gamma_N=\sum_v|\kappa_v|^4.                                  \tag{1}
\]
Thus the full mark really has a non-Hermitian leading component and is not approximable by a positive operator at this scale. This is a structure theorem about the mark itself, not about its diagonal in the \(U\)-eigenbasis or the signed c=4 pairing.

## 1. Fixed-window effective semiclassical trace theorem

Use smooth fixed Fresnel windows \(\chi((k-N\beta_i)/(R\sqrt N))\), with \(\chi\) compact, real and one near zero, coherently applied before cubic weighting within each carrier group. Here \(R\) is fixed first. The exact backward-kick normal form identifies the resulting mark up to \(O_{\|\cdot\|_{1,N},R}(N^{-2})\) with a sum of local matrices of the form
\[
 N^{-1}X_{i,N},
 \quad (X_{i,N}f)(q)=\sum_{r\in\mathbb Z}a_{i,R,\zeta_N,r}
           \big(\sqrt N(q-q_i)\big)\, f(q+r/N).                 \tag{2}
\]
There are harmless fixed real-space cutoffs on the chosen rail lifts. Here \(\zeta_N=e^{-2iN\tau}\) parametrizes the two coincident zero-slope carrier phases. The Fourier coefficients in p of each function \(a_{i,R,\zeta}(u,p)\) are jointly Schwartz in \(u,r\), uniformly for \(|\zeta|=1\). These functions are explicit in the fixed-window backward-kick theorem. The following limits hold uniformly in \(\zeta_N\):
\[
\begin{split}
 N^{3/2}\|N^{-1}\sum_i X_{i,N}\|_{1,N}
    &=\sum_i\int_{\mathbb R\times\mathbb T}|a_{i,R,\zeta_N}(u,p)|\,du\,dp+o_R(1),\\
 N^{3/2}\|\operatorname{Re}(N^{-1}\sum_i X_{i,N})\|_{1,N}
    &=\sum_i\int |\operatorname{Re}a_{i,R,\zeta_N}|+o_R(1),\\
 N^{3/2}\|\operatorname{Im}(N^{-1}\sum_i X_{i,N})\|_{1,N}
    &=\sum_i\int |\operatorname{Im}a_{i,R,\zeta_N}|+o_R(1).
\end{split}                                                    \tag{3}
\]
A direct finite proof is useful. On the local variable \(u=\sqrt N(q-q_i)\) the grid spacing is \(h_{\rm eff}=N^{-1/2}\) and shift r translates u by \(rh_{\rm eff}\). First cut off \(|u|\) and \(|r|\) at fixed bounds, smoothly in u if desired. The ordinary nuclear norm of each diagonal-times-shift error is its diagonal absolute sum. Multiplying by \(h_{\rm eff}\), the total nuclear tail tends uniformly to zero as the cutoffs grow, by the joint Schwartz bounds and uniform discrete Riemann sums in the shifted u mesh. After these cutoffs, the operator has rank \(O(h_{\rm eff}^{-1})\) and a fixed operator norm cap. Different rail terms have disjoint input and output blocks for sufficiently large N because their physical positions remain separated and the shift cutoff is fixed.

For a polynomial word in \(X,X^*\), with no constant term, its ordinary trace sums over finitely many shift paths with total shift zero. For each such path, replacing the amplitudes evaluated at shifted u by their values at the initial u costs \(O(h_{\rm eff})\) per starting site, uniformly. The \(h_{\rm eff}\)-weighted trace tends to the integral in u of the coefficient at total zero transverse shift, hence to the corresponding \(p\)-integral of the commutative word in \(a,\bar a\). This proves the continuous powers of \(X^*X,\operatorname{Re}X,\operatorname{Im}X\) needed here. Approximate the square-root function of \(X^*X\) and the absolute-value function of the two self-adjoint parts uniformly by polynomials vanishing at zero, on the fixed respective spectral intervals. The error in \(h_{\rm eff}\operatorname{Tr}\) is bounded by the uniform polynomial error times \(h_{\rm eff}\) times the cutoff rank. Removing the cutoffs by normalized nuclear triangle inequalities proves (3). Fractional shifts of the u mesh have uniform Riemann bounds. Finally \(h_{\rm eff}\operatorname{Tr}|X|=N^{3/2}\|N^{-1}X\|_{1,N}\), confirming normalization.

## 2. Passing to the full mark

The difference between two smooth windows of radii \(R'\ge R\) is a smooth coefficient multiplier supported in the tail \(d\gtrsim R/\sqrt N\) with the same dyadic cutoff derivative ledger. At the coincident q-carrier use the same cutoff on both rails before cubic weighting; because it is real, its cubic simply multiplies the coherent cubic by the cube of that cutoff. The normalized nuclear cost is at most \(C_\tau N^{-3/2}(1+\log(2+R))/(1+R)\), uniformly in \(R'\) and in unit relative phases. The latter uniformity follows since multiplying one of the two coincident rails by a constant unit scalar changes none of the anisotropic bounds. Taking (3) for the *difference*, meant at fixed R and \(R'\), proves that each \(a_{i,R,\zeta}\) is uniformly Cauchy in \(L^1(du\,dp)\) as \(R\to\infty\), uniformly for \(|\zeta|=1\). Denote its limit by \(a_{i,\zeta}\). This argument is also a proof that the full local symbol below is integrable; no global stationary-decay assertion in u is required. Passing to the full mark gives
\[
\begin{split}
 N^{3/2}\|\mathscr A_N\|_{1,N}&=\sum_i\int|a_{i,\zeta_N}|+o(1),\\
 N^{3/2}\|\operatorname{Re}\mathscr A_N\|_{1,N}&=\sum_i\int|\operatorname{Re}a_{i,\zeta_N}|+o(1),\\
 N^{3/2}\|\operatorname{Im}\mathscr A_N\|_{1,N}&=\sum_i\int|\operatorname{Im}a_{i,\zeta_N}|+o(1),\\
 N^{3/2}\operatorname{tr}_N \mathscr A_N&=\sum_i\int a_{i,\zeta_N}+o(1).
\end{split}                                                     \tag{4}
\]
The trace line follows already from the linear finite pitch trace and the same nuclear estimates. This is a profile asymptotic: without further analysis of the modulus of the zero-slope coherent sum it is not asserted that the first, second or third quantity in (4) has a constant limit.

## 3. Explicit leading symbol on a singleton carrier

Take a carrier with a single rail \(q_i\). Put \(H(p)=S_{qq}(q_i,p)\) for its **forward mixed** phase, of fixed real sign, and \(\beta_i=S_q(q_i,p)/(2\pi)\). The backward curvature at that rail is exactly \(H^-(p)=-H(p-\beta_i)\). The forward s-profile of the q stationary integral has p Fourier coefficients of
\[
 G_s(p)= e^{i\pi\,\mathrm{sgn}(H)/4}
               \sqrt{\frac{2\pi}{|H(p)|}}
                         \exp\left(-\frac{i\,2\pi^2s^2}{H(p)}\right).
\]
The equality uses the exact leading transport value 1 on the rail. The p Fourier sum of its cubic coefficients equals \(G_s*G_s*\widetilde G_s\) on the circle, where \(\widetilde G_s(x)=\overline{G_s(-x)}\). Thus put \(p_0=p-\beta_i\), \(p_3=p_1+p_2-p_0\bmod1\), and
\[
 Q=H(p_1)^{-1}+H(p_2)^{-1}-H(p_3)^{-1}.
\]
All actual rails have sufficiently small relative curvature variation that \(Q\) is bounded away from zero with the same sign as H (this follows, for example, from \(\max|H|/\min|H|<2\)). The full p- and normal-local symbol of this singleton is
\[
 a_i(u,p)=
     2\pi\int_{\mathbb T^2}
       \frac{\exp\left[\tfrac i2 u^2\,\big(Q^{-1}-H(p_0)\big)\right]}
            {\sqrt{|H(p_1)H(p_2)H(p_3)Q|}}\,dp_1\,dp_2 .          \tag{5}
\]
Indeed Gaussian-regularize the inverse s Fourier transform of the triple p convolution. Its phase is \(-2\pi^2Q s^2+2\pi us\); Fresnel integration contributes \((2\pi|Q|)^{-1/2}e^{-i\pi\,\mathrm{sgn}(Q)/4}\exp(iu^2/(2Q))\). This cancels the surviving forward Maslov factor and gives the displayed \(2\pi\) amplitude. Multiplication by the explicit backward curvature gives the phase \(-H(p_0)\) in (5).

For rigor, at fixed s the p convolution identity is absolute by smoothness and finite torus volume. Its p-space amplitude is bounded uniformly in s. Against a smooth Schwartz test in u and p the s transform is therefore absolutely integrable, even after absorbing the backward curvature multiplier into that test. Smooth cutoff removal and Gaussian removal consequently have the same distributional limit. The regularized Gaussian integral over \(p_1,p_2\) is uniformly bounded because Q has a fixed gap from zero, and converges locally uniformly in u to (5). By §2 this continuous representative is the \(L^1\) full symbol.

For completeness the zero-slope coherent group has the same formula as a finite sum of mixed triple integrals. For a triple \((i_1,i_2;i_3)\) drawn from \(\{0,\frac12\}\), its spatial carrier is the matching \(i=q_{i_1}+q_{i_2}-q_{i_3}\bmod1\); put \(Q=H_{i_1}(p_1)^{-1}+H_{i_2}(p_2)^{-1}-H_{i_3}(p_3)^{-1}\) and replace \(H(p_0)\) by \(H_i(p_0)\). Insert the Maslov scalar \(e^{i\pi(\mathrm{sgn}H_{i_1}+\mathrm{sgn}H_{i_2}-\mathrm{sgn}H_{i_3}-\mathrm{sgn}Q)/4}\) and the action scalar \(e^{iN(S_{i_1}+S_{i_2}-S_{i_3}-S_i)}\) to describe that contribution. All such Q have a gap: if two same-sign inverse curvatures subtract, their spread is much smaller than the absolute size of the remaining curvature inverse, as the angular curvatures are \(-39.2+.02\cos\) and \(49.2+.98\cos\). Thus the same Gaussian proof identifies these full profile limits as well. This mixed-zero-slope expression is not needed for the non-Hermiticity lower bound.

## 4. A genuinely non-Hermitian leading symbol

Now choose the noncoincident rail \(q_i=1/14\). Write \(H(p)=C(1+d\cos(2\pi p-\alpha_i))\). The actual curvature has \(|d|<.002\) and \(d\ne0\): the \(\theta\)-curvature base is at least \(49-11.08\) and the modulated curvature amplitude is less than \(49(1-\cos(\pi/7))/100<.05\), times the harmless sinc factor. Choose \(p_0\) at the cosine maximum. Set \(x_j=\cos(2\pi p_j-\alpha_i)\), \(j_\nu=1+d x_\nu\), \(q=j_1^{-1}+j_2^{-1}-j_3^{-1}\) and \(w=(j_1j_2j_3q)^{-1/2}\), so (5) becomes
\[
 a_i(u,p)=\frac{2\pi}{|C|}\int w\,
       e^{i C u^2(q^{-1}-j_0)/2}\,dp_1dp_2,\qquad j_0=1+d .
\]
Let \(X=x_1+x_2-x_3\). All three p positions are individually Haar under the constrained torus integral, hence \(\int X=0\). Expand \(q=1-dX+d^2R\), \(|R|\le3/(1-|d|)\). The exact reciprocal identity then gives
\[
 |q^{-1}-1-dX|\le12.2d^2,\qquad
 |w-1|\le3.1|d|,\qquad w\le1.007 \quad (|d|\le.002).
\]
For the last two bounds use \(\log w=-\tfrac12(\sum_{j=1}^3\log j_j+\log q)\), \(|q-1|\le(3+3.01|d|)|d|\) and \(|\log(1+x)|\le|x|/(1-|x|)\). Since \(|X-1|\le4\), averaging yields
\[
 \left|\int w(q^{-1}-j_0)\,dp_1dp_2+d\right|\le25d^2.
\]
It is nonzero. Therefore \(\partial_{u^2}\operatorname{Im}a_i(0,p)=\pi\,\mathrm{sgn}(C)\int w(q^{-1}-j_0)\ne0\) at this p, and \(\int|\operatorname{Im}a_i|>0\). The profile is continuous also in p, so this is not a measure-zero phenomenon. This rail is not in the oscillating coincident group, and its contribution to (4) is independent of \(\zeta_N\).

The first assertion in (1) follows from (4). For the second, \(\|B\|_{1,N}=\|\mathscr A_N\|_{1,N}\) and \(\operatorname{tr}_N \mathscr A_N=\gamma_N\) is exactly real by Weyl orthogonality. Thus (4) gives the nonnegative integral sum \(\sum_i\int(|a_{i,\zeta_N}|-\operatorname{Re}a_{i,\zeta_N})+o(1)\), strictly positive uniformly by the same singleton. In particular the mark cannot be replaced by a positive matrix up to \(o(N^{-3/2})\) normalized trace norm. This does not lower-bound its skew component on the commutant of U, establish the sign of \(\operatorname{tr}(U^j \mathscr A_N)\), or provide the needed signed correlation with the other three traces.

## 5. Coarse spectral-diagonal asymptotic for the literal U

The preceding profile also gives an actual statement about the diagonal in the U eigenbasis, but only on macroscopic spectral scales. For fixed R, (2) and the position-entry bound \(\max_{x,y}|(U^j)_{xy}|\le C_0^{|j|}N^{-1/2}\) (negative j by adjunction) give
\[
  |\operatorname{tr}_N(U^j\mathscr A_{N,R})|
     \ll_{\tau,R} C_0^{|j|} N^{-2},
     \qquad j\ne0 .
\]
Indeed the total absolute matrix-entry sum in (2) with the factor \(N^{-1}\) is \(O_R(N^{-1/2})\), by the Schwartz u and r sums; use the uniform entry cap in the trace and absorb its \(O_R(N^{-2})\) nuclear comparison. Comparing with the full nuclear tail, for any fixed \(0<c<1/(2\log C_0)\),
\[
 \sup_{0<|j|\le c\log N} N^{3/2}
          |\operatorname{tr}_N(U^j\mathscr A_N)|\longrightarrow0,
\]
by first taking \(N\to\infty\) for fixed R and then \(R\to\infty\). Let \(E_U(d\theta)\) be the spectral projections and \(m_{\mathbb T}\) Haar probability. The complex measures \(N^{3/2}\operatorname{tr}_N(E_U(d\theta)\mathscr A_N)\) have bounded total variation by the trace norm; hence by trigonometric approximation
\[
 N^{3/2}\operatorname{tr}_N(E_U(d\theta)\mathscr A_N)
       -N^{3/2}\gamma_N\,dm_{\mathbb T}(\theta)
       \ \rightharpoonup\ 0 .                                  \tag{6}
\]
In particular their imaginary part is weakly zero although the operator's skew nuclear norm is leading as in (1). This weak statement permits microscopic signed concentrations.

There is also a positive companion. From the sharp global \(\sum p_v^3\) and its dyadic rail tail, \(\|\mathscr A_N-\mathscr A_{N,R}\|_{2,N}=O_\tau(N^{-5/4}(1+R)^{-7/6})+o(N^{-5/4})\): take the square root of the rail cubic moment tail, summing the fixed number of rails, and use \(\|T\|_{2,N}\le\sqrt N\|T\|_{1,N}\) for the discarded \(O(N^{-2}\log^2N)\) full reduction error. Thus the product with the adjoint has error \(O_\tau(N^{-5/2}(1+R)^{-7/6})+o(N^{-5/2})\) in normalized nuclear norm by Schatten Cauchy. At fixed R, the local profile approximation has operator norm \(O_R(N^{-1})\); the actual fixed-window operator has the same bound from its summable Fourier packet and unitarity of \(K^*\). Their \(O_R(N^{-2})\) nuclear comparison therefore costs \(O_R(N^{-3})\) for the products. The explicit local shift product has absolute matrix-entry sum \(O_R(N^{-3/2})\) by the same joint Schwartz convolution (two \(N^{-1}\) factors and \(O(\sqrt N)\) effective rows). The actual entry cap gives \(O_R(C_0^{|j|}N^{-3})\) traces for these fixed-window products at nonzero j. Consequently the positive measures
\[
 \mu_N(d\theta)=N^{5/2}\operatorname{tr}_N\big(E_U(d\theta)
                                      \mathscr A_N^*\mathscr A_N\big)
\]
have bounded total mass, and \(\sup_{0<|j|\le c\log N}|\widehat\mu_N(j)|\to0\) for the same c. A normalized Fejér-square test of length \(\lfloor c\log N\rfloor\) is bounded below on an arc of reciprocal length and has Fourier coefficient absolute sum one. It gives \(o(1)\) mass uniformly on arcs at that scale and hence on microscopic arcs. In any eigenbasis of U the squared diagonal charges in any one such arc obey
\(\sum_{\theta_j\in I}|\langle j|\mathscr A_N|j\rangle|^2
 \le N^{-3/2}\mu_N(I)=o(N^{-3/2})\), by Cauchy and positivity. There is additionally a stronger aggregate upper bound on the actual diagonal: if \(\Pi\) is the normalized HS projection onto the commutant of U, then \(\|\Pi\mathscr A_N\|_{2,N}=o(N^{-5/4})\), hence \(\sum_j|\langle j|\mathscr A_N|j\rangle|^2=o(N^{-3/2})\) even without restricting the arc. Indeed at fixed R write \(\mathscr A_{N,R}=D_RK^*\), with \(D_R=\sum_r D_r(q)T_r\) and \(\sum_r\|D_r\|_{\rm HS,ord}=O_R(N^{-3/4})\) from the fixed-window position multipliers. Cutting the left q support to the union of \(N^{-1/3}\)-strips about the rails has negligible HS error by their Schwartz tails and gives rank \(O(N^{2/3})\). For \(1\le |j|\le \log N/(12\log C_0)\), ordinary HS triangle over the two shifts gives
\[
  \|D_R^*U^jD_R\|_{\rm HS,ord}\le
     \max_{x,y}|(U^j)_{xy}|\left(\sum_r\|D_r\|_{\rm HS,ord}\right)^2
     \ll_R C_0^{|j|}N^{-2}.
\]
In the adjoint autocorrelation
\(N^{-1}\operatorname{Tr}(D_R^*U^jD_RK^*U^{-j}K)\)
rank conversion gains the factor at most \(N^{1/3}\), so all nonzero autocorrelations are \(O_R(N^{-31/12})\) on this band. Cesàro averaging under \(\operatorname{Ad} U\) proves
\(\|\Pi\mathscr A_{N,R}\|_{2,N}^2\ll_R N^{-5/2}/\log N\). Finally remove the full HS tail and send R to infinity. These are upper bounds, not an asymptotic for the diagonal's absolute size or sign. None controls its correlation in the remaining Heisenberg-time marked pairing.
