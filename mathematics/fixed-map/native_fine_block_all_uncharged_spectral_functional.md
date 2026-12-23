# All-cycle spectral functional and a quantified fixed-block limit

**BGS-TRACE-1046.**

Use the actual fixed map \(U_N\), \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), \(N=41^n\), and fixed integer \(b\ge40\). Put \(V=U^b\), grouped clock \(r\), cutoff \(L(r)=\lceil .07r\rceil\), \(M=r-kL>0\), \(k\le14\), and let \(w\) be the original physical weight, supported in \([5/4,7/4]\). Our statements concern the already sewn **uncharged signed marked-union shell**; the no-long-match remainder and full \(V_N\) limit are separate. Use the exact fine-tuple charge removal and residue reconstruction of [TRACE-1037](native_fine_block_all_cycle_charge_removal.md). The deterministic cutoff is permitted below; fixed finite periodic mixtures of bounded cutoff shifts have the same quantitative conditional bounds.

## 1. Complete cycle combination as one explicit spectral functional

For arbitrary eigenphases \(\theta_i\) of \(U\), put \(\lambda_i=e^{ib\theta_i}\), \(q=xy\), and
\[
 P_i=\frac{1-q}{(1-x\lambda_i)(1-y\bar\lambda_i)},\qquad p_i=P_i/N,\qquad
 D(t,z)=e^z\prod_{i=1}^{N}\frac{1-tzp_i}{1+(1-t)zp_i}.
\]
The complete prescribed order is \((k-1)![z^k]\int_0^1(D(t,z)-1)\,dt\). Since each ratio is \(1-zp_i/(1+(1-t)zp_i)\), the exact polynomial before \(e^z\) has degree-\(d\) coefficient
\[
 (-1)^d \sum_{\substack{\alpha\in\mathbb N_0^N\\|\alpha|=d}}
 \frac{\prod_i p_i^{\alpha_i}}{d-|\operatorname{supp}\alpha|+1}.
 \tag{1}
\]
Indeed each positive exponent \(\alpha_i\) contributes \((-1)^{\alpha_i}(1-t)^{\alpha_i-1}p_i^{\alpha_i}\). The scalar Borel correction is therefore exact and not absorbed into the exponent multiplicities. Equivalently set \(h_{\alpha,n}=[x^n]\prod_i(1-x\lambda_i)^{-\alpha_i}\), interpreted as zero for \(n<0\). One obtains the all-cycle uncharged diagonal coefficient
\[
 (k-1)!\sum_{d=0}^k
 \frac{(-1)^d}{(k-d)!\,N^d}\!
 \sum_{|\alpha|=d}\frac{1}{d-|\operatorname{supp}\alpha|+1}
 \sum_{a=0}^d(-1)^a\binom da |h_{\alpha,M-a}|^2 .
 \tag{2}
\]
This follows by factoring \((1-q)^d\), extracting the coefficients in \(x,y\) separately, and then restoring that finite difference. Holomorphic squares in (2) do not imply a sign after the finite differences.

Under the real twists \(e^{isH_{j,\nu}/N}V\), \(H_{j,1}=\cos(j\theta)\) and \(H_{j,2}=\sin(j\theta)\) in the eigenbasis of \(U\). Expand the Hardy square in (2) into paired compositions \(u_i,v_i\) of \(M-a\). In the residue reconstruction \(b\) times the central shell with sewn weight \((r/N)^2w(br/N)\), plus the half-sum of both second derivatives for each \(1\le j<b\) with sewn weight \(w(br/N)\), every such paired monomial is multiplied by exactly
\[
 w(br/N)\left[b(r/N)^2-\frac1{2N^2}
   \sum_{j=1}^{b-1}\left|\sum_i(u_i-v_i)e^{ij\theta_i}\right|^2\right].
 \tag{3}
\]
The first term includes both rooted grouped traces. For the second, a real twist adds a factor \(\exp(is\sum_i(u_i-v_i)h_{j,\nu}(\theta_i)/N)\); differentiating twice proves (3). Each bracket is at least \(b(r/N)^2-2(b-1)(M/N)^2\), which is positive at all \(k\ge5\) for large \(N\), but the individual phase products and the finite-difference stencil still carry signs.

## 2. Two exact unconditional parts

The single-cycle \(k=1\) diagonal is zero for \(M>0\). Every other single-cycle even order vanishes after the \(t\)-integration. At odd \(k\ge3\), the single-cycle log coefficient is
\[
 -\frac{2(k-1)!}{k(k+1)}\,N^{1-k}
 [q^M]\frac{\sum_{a=0}^{k-1}\binom{k-1}{a}^2q^a}{(1-q)^{k-1}} .
 \tag{4}
\]
To see this, one power \(\operatorname{Tr}P^k\) produces an eigenphase-independent diagonal. Its generating series is \((1-q)^k\sum_{M\ge0}\binom{M+k-1}{k-1}^2q^M\), the displayed rational function by Euler's terminating transformation. The \(t\)-integral of \(-[t^k+(1-t)^k]/k\) supplies the constant and even order instead has the antisymmetric integrand. Every residue derivative of (4) vanishes exactly. Including the base factor \(b\) and passing \(N\to\infty\), (4) tends to
\[
 -\,\frac{2(k-1)}{k(k+1)}
   \binom{2k-2}{k-1}(1-.07k)^{k-2}\,b^{-k}\int s^k w(s)\,ds .
 \tag{5}
\]
The bounded rounding affects only lower-degree terms in the coefficient. Thus the entire one-cycle shell tends to zero as \(b\to\infty\), without native local-moment assumptions.

At total order \(k=2\), the two-cycle term is \((\operatorname{tr}_N H)^2/2\), because the length-two log coefficient integrates to zero. Put \(M=r-2L\), \(q_m=\operatorname{tr}_N U^m\). Consequently the reconstructed combined order-two term at clock \(r\) is the exactly nonnegative quantity
\[
 w(br/N)\Big\{[b(r/N)^2-(b-1)(M/N)^2]|q_{bM}|^2
  +\frac{(M/N)^2}{2}\sum_{j=1}^{b-1}(|q_{bM+j}|^2+|q_{bM-j}|^2)\Big\}.
 \tag{6}
\]
This still samples genuinely long physical times \(bM\sim .86br\), not a classical short prefix. Grouping alone does not make this trace energy small.

## 3. Uniform b-limit under the corresponding native local moments

For \(c\ge2\) set
\[
 A_{c,N}=\int_{\mathbb T} (\mathcal P_{e^{-1/N}}*\mu_U)^c\,
                   d\theta/(2\pi)
\]
where \(\mu_U\) is the empirical eigenphase probability, and \(\mathcal P_\rho\) is the usual circle Poisson kernel, of integral one. For each fixed \(b\ge40\), \(2\le c\le k\le14\), the reconstructed total of the \(c\)-cycle, degree-\(k\) uncharged shell satisfies
\[
 \big|\mathrm{Shell}^{\rm rec}_{k,c}(b,N)\big|
   \le C_k b^{c-k-1}(1+A_{c,N})+o_{b,k}(1),
 \tag{7}
\]
with \(C_k\) independent of \(b,N\). In particular uniform \(A_{14,N}\) would imply zero all-cycle marked shell in this iterated \(N\), then \(b\), limit. We do not have this native local-moment bound. The assertion is stronger than a single bound on the determinant on the conjugate ray: it extracts the actual timed window and keeps every residue derivative.

Here is the proof. Let \(R=N/b\), \(\rho=e^{-1/R}\), \(x=\rho e^{i\theta}\), \(y=\rho e^{-i\theta+i\phi}\). For real deformation \(t=s/N\), write \(V_{t,H}=e^{itH}U^b\). Its angle map is the degree-b fold of \(\psi(\theta)=\theta+(t/b)h_j(\theta)\). For \(|t|\le1/2\), \(\psi'\in[1/2,3/2]\), uniformly in \(b,j\); moreover the degree-one map and inverse are Lipschitz in circular distance. Pointwise comparison \(\mathcal P_{e^{-1/N}}(\psi(\theta)-\psi(\vartheta))\le C\mathcal P_{e^{-1/N}}(\theta-\vartheta)\) follows from the envelope \(N/(1+N^2d^2)\). Change variables to bound the pushed density in \(L^c\). Exact Fourier identity
\[
 (\mathcal P_{\rho}*\mu_{V_{t,H}})(\theta)=
 \frac1b\sum_{h=0}^{b-1}
 (\mathcal P_{e^{-1/N}}*\psi_*\mu_U)((\theta+2\pi h)/b)
\]
now gives its \(L^c\) bound \(C(1+A_{c,N})^{1/c}\) by Jensen. It holds for both angle centers and every tilt \(\phi\). The log singleton \(\operatorname{tr}_N(D_x+D_y-2I)\) is a sum of the analytic or antianalytic parts of these two Poisson densities minus their constants. Their \(L^c\) bounds follow from the \(L^c\) boundedness of the circle conjugation operator for \(1<c<\infty\).

For every \(\ell\ge2\), on the same tilted circles use \(P=D_x+D_y-I\), the eigenvalue bound \(|D|\le CR\), and \(|D|^2=\mathcal P_\rho/(1-\rho^2)\) entrywise. Thus
\[
 \left|N^{-\ell}\operatorname{Tr}P^\ell\right|
 \le C_\ell b^{1-\ell}(1+J_x+J_y),
\]
where \(J_x,J_y\) are the two Poisson densities just bounded. Every \(k\)-degree, \(c\)-cycle term is a finite sum of products of \(c\) such log factors of degrees \(\ell_i\) summing to \(k\), with the singleton as stated. Hölder gives its angular \(L^1\) bound \(C_k b^{c-k}(1+A_{c,N})\) uniformly in \(\phi\).

For the exact time extraction, angle integration gives the diagonal series \(\sum_M d_{M,M}\rho^{2M}e^{iM\phi}\). Split \(r=100s+a\) into the 100 residue classes. In each class \(M=(100-7k)s+\mathrm{const}\); multiply the appropriate outer weight by \(\rho^{-2M}\). The Fourier polynomial of this sampled weight has circle \(L^1\) bounded by \(C_k\) times its amplitude, uniformly in \(R\): the weight samples have \(\ell^1=O_k(R)\), second differences with \(\ell^1=O_k(R^{-1})\) after dividing by amplitude, and two summations by parts give the envelope
\[
 C_k R/(1+R^2\operatorname{dist}((100-7k)\phi,2\pi\mathbb Z)^2).
\]
Its integral is uniformly bounded, including every alias. The weight profiles are either \(w(r/R)\) or \((r/R)^2w(r/R)\); they are compact Lipschitz with derivative of bounded variation. Basic Fourier inversion now gives the bound \(C_k b^{c-k}(1+A_{c,N})\) for the derivative observable before differentiation, and the same times \(b^{-2}\) for the base sewn weight.

To recover the differentiated observable rather than estimate its phase derivative directly, at fixed \(N,b\) the timed shell is a finite exponential sum in \(s\) of bandwidth \(2M_{\max}/N\le 7/(2b)\). Choose a fixed Schwartz kernel \(L\) whose radians Fourier transform equals one on \([-7/2,7/2]\), and use \(L_b(s)=b^{-1}L(s/b)\) to reproduce its second derivative at zero. Then \(\|L_b''\|_1=b^{-2}\|L''\|_1\). On \(|s|\le N/2\) the uniform angular bound applies. On the complement the trivial unitary contour bounds give a polynomial bound in \(N\) for the timed shell, uniformly for all real \(s\) at fixed \(b,k\); Schwartz decay gives \(o_{b,k}(1)\) there. Multiply the base by \(b\), and count \(2(b-1)\) derivatives with factor \(1/2\), proving (7). No interchange of a growing b with the native charge/restart asymptotics is used.

## 4. Why coarse trace/arc information and algebraic grouping cannot force this limit

This is a nonnative diagnostic, not a counterexample to the actual map. On the same size tower \(N=41^n\) take eigenphases uniformly on \(P=41^{\lfloor\log_{41}\log N\rfloor}\) roots of unity, with each root repeated exactly \(N/P\) times. Then \(q_m={\bf1}_{P\mid m}\); the exact growing short prefix vanishes, and \(\mu(I)\le C(|I|+1/\log N)\) and \(\sum_{|m|\le CN}|q_m|^2=O(N/\log N)\). For each fixed \(b\), \(q_{b m}={\bf1}_{P'\mid m}\), \(P'=P/\gcd(P,b)\asymp_b\log N\).

At \(k=c=14\) the singleton power has sign \(+\), coefficient \((\operatorname{tr}_N H)^{14}/14\), and all products of the scalar \(q_{b m}\) on positive or negative one-shore clocks are nonnegative. For \(M\equiv0\pmod{P'}\), the contribution of the split seven upper and seven lower clocks alone is \(\gg_b(M/P')^{12}\) before the external weight; the integer counts on each shore are \(\binom{M/P'-1}{6}\). The derivative correction cannot cancel this on the central clocks. For any split \(a,14-a\), an allowed phase-marked term imposes congruences on at most two of its clock variables; each congruence, when feasible, specifies one residue modulo \(P'\). Each positive-duration composition \(d_i=P'n_i+\rho_i\), \(1\le\rho_i\le P'\), has count within factor \(1+O(P'/M)\) above the unmarked count on each shore: for \(M/P'=m_0\) the shifted count is at most \(\binom{m_0+a-2}{a-1}\) versus \(\binom{m_0-1}{a-1}\). Every ordered derivative pair has product of clock magnitudes at most \(M^2\); there are 196 such pairs. Hence the absolute adverse derivative factor relative to the base is at most
\[
 (1+o(1))\frac{196(b-1)M^2}{2b r^2}<.05
\]
since \(M/r\to.02\). This estimate applies to each split, without assuming matching phases or lower bound for any derivative. If \(M\not\equiv0\pmod {P'}\), any surviving mark must involve opposite shores: an untouched shore would force \(M\equiv0\); the opposite signed clock product is negative, so its second derivative contribution has nonnegative sign. Thus noncentral clocks cannot cancel the positive lower bound. On any fixed interior physical subwindow of positive weight there are \(\gg_b N/P'\) central clocks, because along each residue \(r\bmod100\), \(M\) increases by 2 and \(P'\) is odd. This establishes a lower bound \(\gg_b N^{13}/(\log N)^{13}\) for the reconstructed \(k=c=14\) term.

To see that no other order or cycle number changes this conclusion, for a single eigenphase and \(\ell\ge2\) the mixed positive coefficient \([x^Ay^B]P_i^\ell\), \(A,B\ge1\), is \(O_\ell((1+A+B)^{\ell-2})\): take the \(\ell\) simultaneous differences of the polynomial \(\binom{A+\ell-1}{\ell-1}\binom{B+\ell-1}{\ell-1}\) of degree \(2\ell-2\). The omitted negative exponents in the finite sum produce zero, because their first or second binomial argument lies in the roots \(-1,\ldots,-(\ell-1)\) in duration coordinates. A one-shore coefficient is \(O_\ell((1+A+B)^{\ell-1})\); at \(\ell=1\) there is no mixed positive coefficient. For \(c\) cycles of which \(p\) allow mixed positive clocks, with total degree \(k\), the number of schedules is \(O_{k}(M^{c+p-2})\) under the two independent sum constraints, and coefficient powers contribute \(M^{k-c-p}\). Since \(N^{c-k}\) comes from trace normalization, the resulting per-clock absolute bound is \(O_k(N^{c-k}M^{k-2})\). The same bound with a fixed factor holds for the second derivatives, because total phase bandwidth is at most \(2M/N\). Including the time band and the fixed b residue count gives \(O_b(N^{12})\) for all remaining \((k,c)\). This holds for arbitrary unitary spectra, not just for the root grid.

Consequently the full reconstructed marked shell in this diagnostic grows positively for every fixed \(b\ge40\), even after all coefficient ranks, orders and residue derivatives are combined. It satisfies the native short-prefix/coarse-cap inputs but not the missing local moments or any native dynamical information. Thus taking \(b\to\infty\) after \(N\to\infty\) cannot be asserted solely from those inputs or the exact algebra. In the actual map (2)–(7) leave a true native multi-angle/time estimate open; none of these claims evaluates the independent no-long-match remainder or the full canonical limit.
