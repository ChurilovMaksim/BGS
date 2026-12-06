# Actual suppression of reversed coordinate copies by a fourth-order directional flux

5 December 2026. **Status:** exact project proof with independent mathematical review and finite arithmetic replay. **Actual** unchanged odd-dimensional \(U_N=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\). New quantitative gap for the coordinate-reversal contraction \(R_N=U_N\circ\overline{U_N^{\mathsf T}}\), not the absence of all antiunitary symmetries and not a statement about classical primitive-orbit reversal. There is \(c_\tau>0\) such that \(\|R_N\|_{\rm op}\le1-c_\tau\) along all sufficiently large odd dimensions. Hence the coordinate reverse-copy amplitude is exponentially small at \(m\asymp N\), including the primitive/non-forward-copy variants. The exact large-\(N\) entry count alone would not give this, and the zero-kick cat has no such coordinate reversal gap.

## 1. Fixed-step, asymmetric joint observation

Write \(\phi_t=\phi_{-g}^t\) for the actual classical kick in the one-step ordinary-half convention and \(t=\tau/(2\pi)\). Take \(L=S^{-1}=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), so the output dynamics is \(\phi_t\circ L\). Write \((Q,P)=L(q,p)\) so \(q=3Q+4P\). The unchanged real Hamiltonian has Fourier convention \(e_{a,b}(Q,P)=e^{2\pi i(aQ+bP)}\), with \(P\)-frequency in \(\{-1,0,1\}\), \(Q\)-frequency in \([-9,9]\), and the unique mode at \((-8,-1)\)
\[
 \widehat g(-8,-1)=-e^{i\alpha_0}/800 .
\]
This follows from the original ordinary half \(r(q+1/2)\cos(2\pi p-\alpha_0)/100\) term: \(r\)'s \(q=-8\) coefficient is \(-1/4\) and the half shift is even. The \(q\)-only part of the actual symbol has coefficient norm bounded by 2 along with the mixed part, since \(\|r\|_W=4\), the \(\cos7q\) norm is 1, and all other stated coefficients give total \(\le1.58\). The exact one-step semiclassical result applies, not an iteration at linear physical times: for the diagonal position characters \(D_k(x)=e^{2\pi i k x/N}\) and \(P_{xy}=|U_{xy}|^2\),
\[
 N^{-1}\sum_{x,y}P_{xy}e^{2\pi i(k y+\ell x)/N}
  =\operatorname{tr}_N(D_kU_N^*D_\ell U_N)
  \quad\longrightarrow\quad
 I_{k,\ell}(t)=\int_{\mathbb T^2}e^{2\pi i(kq+\ell Q_t(q,p))}\,dq\,dp .
\]
Here \(Q_t\) is the position component of \(\phi_t(L(q,p))\). This is only fixed-one-step Egorov (and trace orthogonality for a fixed smooth symbol); the weak error need not be uniform in \(\tau\). \(N_0\) can be very large at this pin.

Take \((k,\ell)=(1,29)\), and let \(\mathcal D\) be the actual \(-g\) Hamiltonian derivative. In the \((Q,P)\) coordinates, integrate \(e_{3k,4k}\) times \(e_{\ell,0}\circ\phi_t\). In the \(r\)-th Taylor coefficient at \(t=0\), the \(P\)-frequency comes from \(r\) products of \(g\) modes in \(\{-1,0,1\}\). Thus the first nonzero \(I_{1,29}\) coefficient cannot occur before order 4. At order 4, every \(g\)-mode has \(P\)-frequency \(-1\), and their total \(Q\) shift is \(-3-29=-32\). The smallest \(Q\)-index on the \(-1\) momentum slice is \(-8\), so ALL four modes are \(h=(-8,-1)\). There is no other term. The Poisson bracket factor with current test frequency \(a_j=(29,0)+j h\) has absolute value \((2\pi)^2|\det(h,a_j)|=(2\pi)^2\cdot29\), independent of \(j\). Consequently
\[
 |I_{1,29}^{(4)}(0)|=((2\pi)^2\cdot29/800)^4> 2 .
\]
The color-swapped \(I_{29,1}\) would require \(P\)-frequency \(-116\); all derivatives of orders 0–4 therefore vanish. A completely explicit common fifth-derivative majorant is \(10^{25}\) on the real circle and for all real flow times: each bracket factor in coefficient norm is at most \((2\pi)^2\cdot10(29+5\cdot10)\|g\|_W<10^5\), and real flow composition preserves the sup. Applying Taylor remainder to both tests shows \( |I_{1,29}(t)-I_{29,1}(t)|\ge t^4/32\) at the literal \(t=\tau/(2\pi)>0\). Its complex argument is immaterial. This is not a scaling expansion at \(\tau N\), since it used an exact fixed-step classical observable and then took the fixed-\(\tau\) semiclassical limit. Thus, for all sufficiently large odd \(N\),
\[
  \frac1N\sum_{x,y}|P_{xy}-P_{yx}|\ \ge\ t^4/64 .
\]

## 2. Positive intensity asymmetry forces a spectral gap

Let \(K_{xy}=|R_{xy}|=\sqrt{P_{xy}P_{yx}}\), \(P_s=(P+P^{\mathsf T})/2\), \(u=N^{-1/2}\mathbf 1\). These symmetric nonnegative matrices satisfy \(0\le K\le P_s\) entrywise and \(P_s\) is doubly stochastic. \(K\) is substochastic by Cauchy. By the actual one-step intensity mixing \(\|P_s-J\|\le\rho<1\). The nonnegative deficiency matrix \(D=P_s-K\) has row norm at most one, hence \(\|D\|\le1\). Its flat-vector defect obeys
\[
  \Delta_N=\langle u,Du\rangle
   =\frac1{2N}\sum_{xy}(\sqrt{P_{xy}}-\sqrt{P_{yx}})^2
   \ge\frac18\left(\frac1N\sum_{xy}|P_{xy}-P_{yx}|\right)^2
   \ge \Delta_*>0 .
\]
The middle inequality is Cauchy applied to the difference of squares, since \(\sum_{xy}(\sqrt P+\sqrt{P^\mathsf T})^2\le4N\).

Let \(x\ge0\) be a unit Perron eigenvector of \(K\). If \(\|x-u\|\le\Delta_*/4\), the \(D\) quadratic form at \(x\) is at least \(\Delta_*/2\), using \(\|D\|\le1\). Then \(\langle x,Kx\rangle\le1-\Delta_*/2\). Otherwise, \(\langle x,Kx\rangle\le\langle x,P_s x\rangle\le1-(1-\rho)(1-\langle x,u\rangle^2)\le1-(1-\rho)\Delta_*^2/32\). Since \(K\) is nonnegative symmetric, this bounds its full spectral norm, not merely its largest positive entry. The entrywise inequality \(|Rz|\le K|z|\) now implies \(\|R\|\le\|K\|\le1-c_\tau\). This shows decay directly in the coordinate reversal summation, not an assumption that all near-degenerate eigenpairs are absent.

## 3. Coordinate copy counts and proper-period correction

For the fixed reverse shift \(y_j=x_{h-j}\), the exact signed path contraction is \(\operatorname{Tr}R^m\); multiplying by the \(m\) shifts gives \(m\operatorname{Tr}R^m\) when the x histories are primitive (minimal rotation period \(m\)). Subtract proper periods in the unrestricted \(\operatorname{Tr}R^m\) using divisor Möbius. A proper period \(d\le m/2\), \(r=m/d\), has absolute contribution at most \((C/N)^{m-d}\operatorname{Tr}K^d\le N(C/N)^{m-d}\): use \(|R_{xy}|^r\le(C/N)^{r-1}K_{xy}\), then \(K\) substochastic. Polynomial divisor factors do not affect exponential smallness. For unrestricted periods the reverse-copy union is recovered exactly by the weight \(d(x)/m\) times sum over shifts, also polynomial Möbius coefficients. The intersection with forward copies additionally imposes a reflection \(x_i=x_{h-i}\); at most \((m+2)/2\) free colors and the one-step \((C/N)^m\) bound make this negligible too. In fact arbitrary additional **bounded** coordinate guards are allowed: after taking absolute values, every reverse-copy path contributes the product of \(K\) entries, so the total over all shifts is at most \(m\operatorname{Tr}K^m\le mN(1-c_\tau)^m\). No signed cancellation has to survive a later mask.

**Limits.** The gap is extremely small but nonzero at the actual fixed coupling (a bound of power \(\tau^8\) is available); convergence has no numerically useful onset here. This does not imply classical orbit reversal estimates, spectral Sine₂, or the full pair law. It removes one exact coordinate-copy family from the post-Heisenberg accounting. The argument relies on the actual low-frequency support and potential phase, not generic absence of an antiunitary symmetry.


**Sharper gap from the same positivity argument.** Since \(D\) is nonnegative with row sums at most one, \(\|Du\|^2\le\Delta_N\) (square of each normalized row deficiency is at most that deficiency); similarly for its transpose. Thus if \(\|x-u\|\le\sqrt{\Delta_N}/8\),
\[
 \langle x,Dx\rangle\ge\Delta_N-2\sqrt{\Delta_N}\|x-u\|-\|x-u\|^2
  \ge \tfrac12\Delta_N.
\]
If farther, mixing gives gap at least \((1-\rho)\Delta_N/128\). Consequently one may take \(c_\tau=c\,t^8\) with a fixed positive \(c\), not merely order \(\tau^{16}\). No numerical threshold \(N_0\) inferred.

The same criterion gives a uniform nonzero gap for coordinate-relabelled reverse-copy matrices \(R_f(x,y)=U_{xy}\overline{U_{f(y),f(x)}}\), for all lattice isometries \(f(x)=\pm x+c\bmod N\), uniformly even for \(c=c_N\). Indeed the swapped joint position moment of \(Q_{xy}=P_{f(y),f(x)}\) is a scalar unit times the swapped or simultaneously sign-reversed moment of \(P\). The absolute-value gap between the \((1,29)\) and \((29,1)\) moments is bounded below (the latter classical integral is \(O(t^5)\)), so the same Hellinger bulk defect lower bound holds uniformly. Here \(K=\sqrt{PQ}\) entrywise is not necessarily symmetric. Use nonnegative unit maximizing left/right singular vectors \(x,y\), \(S=(P+Q)/2\) doubly stochastic with \(\|S-J\|\le\rho\), and \(D=S-K\) nonnegative with both row/column sums at most one. For \(\alpha=\langle x,u\rangle,\beta=\langle y,u\rangle\),
\(\langle x,Sy\rangle\le1-\frac{1-\rho}{2}[(1-\alpha^2)+(1-\beta^2)]\).
If either vector is far, this gives a gap of order \(\Delta_N\); if both within \(\sqrt{\Delta_N}/8\), the same cross-term estimate using \(\|Du\|,\|D^*u\|\le\sqrt{\Delta_N}\) gives \(\langle x,Dy\rangle\ge\Delta_N/2\). Thus \(\|R_f\|\le\|K\|\le1-c t^8\). This optional corollary is only for these fixed-coordinate relabelings, not a basis-independent antiunitary statement.

**Egorov input, proof-level provenance.** The exact ordinary-half Weyl product in the repository's [physical kick trace and symbol calculus](physical_kick_trace_decay.md), equations (4)–(5), gives the fixed-step commutator with \(A_N\) through \(2i\sin(\pi\Omega/N)\). Replace sine by its linear term: after multiplication by \(N\) the operator norm of the remainder is \(O(N^{-2})\) times the third Weyl Fourier norms. Duhamel on the fixed bounded time interval between 0 and \(\tau\), with the smooth symbols transported by the actual Hamiltonian flow, gives the required norm Egorov (no logarithmic-time estimate used and constants may depend on fixed \(\tau\)). The metaplectic conjugation is exact on integer Weyl labels and \(S\equiv I\bmod2\). The trace against \(D_k\) tends to the classical integral by the Weyl product and the Fourier tails at labels congruent to zero mod \(N\). This verifies in particular that the shape of the one-step joint observation uses \(Q_t\) after \(L\), not before.

**Exact replay.** [Exact Fourier replay](../../computations/verification/physical_reverse_coordinate_flux_replay.js) recomputes 32 Gaussian-integer modes at scale 4000, then iterates bracket Fourier coefficients through degree five. It recovers the first nonzero pair \((-372737087,237646416)\) at degree four after the common scalar factors are removed, with magnitude \((5\cdot29)^4\), and all six reversed coefficients zero. Independent analytical peer Chain checked the physical order, determinant and Hellinger/Perron transfer. The replay does not compute actual \(U_N\) entries or the large-\(N\) convergence.
