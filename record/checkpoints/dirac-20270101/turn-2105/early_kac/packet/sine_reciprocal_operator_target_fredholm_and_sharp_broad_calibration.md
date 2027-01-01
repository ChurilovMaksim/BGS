# Explicit Sine₂ benchmark for every reciprocal operator test and its sharp broad calibration

**Exact target statistics, not an actual native evaluation.** The full positive weak-law sensor theorem 5ef9a208 and the one-raw-exterior equivalent of abe71f74 reduce weak native Sine₂ to convergence of bounded reciprocal operator tests at one fixed microscopic height H=1/(πa). Here their entire Sine₂ target hierarchy is given explicitly by a positive gamma-integrated reduced-Palm Fredholm determinant; and its single broad anchor has the sharp expansion

$$L_H(\mathrm{Sine}_2)=\frac12-\frac7{64\pi^2 H^2}+O(H^{-3}),\qquad H\to\infty.\tag{1}$$

Thus the successive-limit density target 1/2 of f7312def6 has a nonzero second-order universal calibration $7a^2/64$. A unit-density clock gives no such algebraic correction. The proof uses exact projection-DPP moment identities, including an elementary finite fourth-cumulant factorization that removes any appeal to a general linear-statistic CLT. Nothing here proves the sharp asymptotic or even unit density for the actual unheated native U_N.

## 1. Complete prescribed target moments as explicit Fredholm integrals

Write $K(t)=\sin(\pi t)/(\pi t)$, $K(0)=1$, and the unit-intensity Sine₂ process with determinant kernel $K(x-y)$. Its reduced Palm process at 0 is a determinant process with kernel

$$K^0(x,y)=K(x-y)-K(x)K(y).$$

For clarity this follows directly from the defining correlation determinants: the correlation of q further labels under Palm is the (q+1) determinant with the first site fixed 0 divided by $K(0)=1$. Its Schur complement gives the q determinant of $K^0$. This reduced Palm process is simple and the full rooted-label configuration includes one deterministic point at zero. In operator form K is the orthogonal projection P on Fourier band [-1/2,1/2] and $K^0=P-|\phi\rangle\langle\phi|$ with $\phi(x)=K(x)$, since $P\phi=\phi$ and $\|\phi\|_2=1$. Both are projections. The Campbell measure has total mass exactly one.

Let $p_H(x)=H/[\pi(H^2+x^2)]$. For the anchor $u_0$ exponent $k_0=1$, and any finite list of offsets $u_i$ with integers $k_i\ge0$, omit all zero-exponent factors. On the full Palm configuration $X^{\rm Palm}=\{0\}+X^0$ its density at $u_i$ is $p_H(u_i)+\sum_{x\in X^0}p_H(u_i-x)$. For every integer $k_i\ge1$, the positive gamma integral is

$$(1+y)^{-k_i}=\frac1{(k_i-1)!}\int_0^\infty s_i^{k_i-1}e^{-s_i(1+y)}\,ds_i,\qquad y\ge0.$$

Consequently the exact target in (5) of 5ef9a208 is

$$\boxed{\mathcal M_H(\mathrm{Sine}_2;{\bf u},{\bf k})=
\int_{(0,\infty)^d}\prod_i\frac{s_i^{k_i-1}e^{-s_i(1+p_H(u_i))}}{(k_i-1)!}\,
\det\big(I-\sqrt{g_{\bf s}}K^0\sqrt{g_{\bf s}}\big)\,d{\bf s},} \tag{2}$$

where the indexing includes the anchor and

$$ g_{\bf s}(x)=1-\exp\left[-\sum_i s_i p_H(u_i-x)\right].$$

The determinant in (2) is exactly the reduced Palm Laplace functional: expanding the product of (1−g) by factorial moments gives the Fredholm series. Each q×q PSD kernel determinant is bounded by the product of diagonal values ≤1 (Hadamard). Thus the absolute series is bounded by $\exp(\int g)$; here $0\le g\le1$, $\int g\le\sum_i s_i<\infty$. The operator is positive trace class: multiplication by sqrt(g) times projection has Hilbert–Schmidt norm squared $\int g(x)K^0(x,x)dx<\infty$. The determinant also lies in [0,1] as the Laplace functional. Tonelli for the initial gamma integral gives (2) without any factorial moment UI assumption on the actual native sequence. This formula is only the exact prescribed Sine₂ target.

It is directly computable with controlled truncations. Restrict all $s_i\le T$; the discarded gamma tail is bounded by the sum of corresponding unit-rate gamma tails since the determinant and deterministic root factors are ≤1. For fixed T, discard source positions |x|>R in g: the change in the Laplace functional is at most its intensity integral there, bounded $O_{H,{f u},d}(T/R)$ by $g\le\sum s_i p_H$. On compact source interval and bounded intensities the Fredholm series tail from q>Q is at most $\sum_{q>Q}(\sum_i s_i)^q/q!$. Its remaining finite continuous quadratures have uniform deterministic approximation as usual. These are explicit benchmark error controls, not numerical proof of actual limit.

## 2. A self-contained fourth cumulant identity for a projection determinant process

For a bounded real test f with $\int |f(x)|P(x,x)dx<\infty$, let $Z=\sum_{x\in X_P}f(x)$ for a projection determinant process P. In the block decomposition $\operatorname{ran}P\oplus\ker P$, write the multiplication operator

$$f=\begin{pmatrix}A&B\\ B^*&D\end{pmatrix},\qquad C=BB^*.$$

Then its variance is $\kappa_2=\operatorname{Tr}C=\|B\|_{HS}^2$. The exact fourth cumulant has the useful form

$$\boxed{\kappa_4=\|AB-BD\|_{HS}^2-2\operatorname{Tr}C^2,\qquad |\kappa_4|\le6\|f\|_\infty^2\kappa_2.} \tag{3}$$

Proof: the correlation-determinant expansion gives $\mathbb E e^{tZ}=\det(I+(e^{tf}-1)P)$ in the usual trace-class symmetrized form. Expand its logarithm at zero through degree four. These finite-order trace coefficients are legitimate because f is bounded, $\int |f|P(x,x)<\infty$, and all localized block traces are absolutely finite. More explicitly one may work on ran P with trace-class $P(e^{tf}-1)P$, and use the exact finite series for the first four terms of the logarithm; positive and negative f are handled by the integrable magnitude. This yields

$$\kappa_4=\operatorname{Tr}(f^4P)-4\operatorname{Tr}(f^3P fP)-3\operatorname{Tr}(f^2P f^2P)+12\operatorname{Tr}(f^2P fP fP)-6\operatorname{Tr}(fP fP fP fP).$$

To expand, $Pf^2P=A^2+C$, $Pf^2(I-P)=AB+BD$, $Pf^3P=A^3+CA+AC+BDB^*$. Hence the first trace equals $\operatorname{Tr}(A^4+3A^2C+C^2+2ABDB^*+BD^2B^*)$; the second is $\operatorname{Tr}(A^4+2A^2C+ABDB^*)$; the third $\operatorname{Tr}(A^4+2A^2C+C^2)$; the fourth $\operatorname{Tr}(A^4+A^2C)$; the fifth $\operatorname{Tr}A^4$. The stated combination leaves $\operatorname{Tr}(A^2C-2C^2-2ABDB^*+BD^2B^*)$, precisely (3). All traces of these products are finite: A trace class, B Hilbert–Schmidt by $\operatorname{Tr}P f^2P<\infty$, D bounded. The inequality follows from $\|AB-BD\|_{HS}\le2\|f\|_\infty\|B\|_{HS}$ and $\operatorname{Tr}C^2\le\|f\|_\infty^2\operatorname{Tr}C$. In particular the fourth centered moment is at most $3\kappa_2^2+6\|f\|_\infty^2\kappa_2$. This identity is exact before any limit and applies equally to the reduced Palm projection $K^0$.

## 3. Broad reciprocal target through second order

At anchor 0 and H large, write $Y_H=\rho_H^{X^{\rm Palm}}(0)=p_H(0)+\sum_{x\in X^0}p_H(x)$. By (5) of 5ef9a208, $L_H(\mathrm{Sine}_2)=\mathbb E(1+Y_H)^{-1}$. Let $f=p_H$ and $\delta_H=Y_H-1$. Fourier transform with $e^{-2\pi i \xi x}$ gives $\widehat f=e^{-2\pi H|\xi|}$ and $\widehat{K^2}=(1-|\xi|)_+$. The exact mean is

$$\mathbb E\delta_H=f(0)-\int f(x)K(x)^2dx=\frac{1-e^{-2\pi H}}{2\pi^2 H^2}.\tag{4}$$

For the unconditioned Sine₂ projection, the exact variance of $\sum f$ is $\int |\widehat f(\xi)|^2[1-(1-|\xi|)_+]d\xi$, from the second correlation determinant. Hence

$$\operatorname{Var}_{P}(Z_f)=\frac{1-e^{-4\pi H}}{8\pi^2 H^2}.\tag{5}$$

Removing the rank-one Palm projection changes this variance by

$$ -\langle\phi,f^2\phi\rangle+2\langle f\phi,P f\phi\rangle-\langle\phi,f\phi\rangle^2.$$

Because $P\phi=\phi$, this *difference* is invariant under replacing f by f−f(0), as can be checked by direct expansion; no nonintegrable linear statistic is introduced in using this algebraic identity. Therefore its absolute value is at most $4\|(f-f(0))\phi\|_2^2=O(H^{-3})$. To see the last estimate, $f-f(0)=-x^2/[\pi H(H^2+x^2)]$ and $|\phi(x)|^2\le\min(1,1/(\pi^2 x^2))$; integrate on |x|≤1, 1<|x|≤H and |x|>H, with respective orders $O(H^{-6}),O(H^{-3}),O(H^{-3})$. The deterministic root does not affect variance. Thus

$$\mathbb E\delta_H^2=\frac1{8\pi^2 H^2}+O(H^{-3}).\tag{6}$$

By (3) for the Palm projection, $\|f\|_\infty=1/(\pi H)$ and variance O(H^-2) give centered fourth moment O(H^-4). Together with (4), $\mathbb E\delta_H^4=O(H^{-4})$ and Cauchy–Schwarz gives $\mathbb E|\delta_H|^3=O(H^{-3})$. Since $Y_H\ge0$, $\delta_H\ge-1$, exact scalar division gives

$$\frac1{2+\delta_H}=\frac12-\frac{\delta_H}{4}+\frac{\delta_H^2}{8}-\frac{\delta_H^3}{8(2+\delta_H)}.$$

The last expectation is O(H^-3). Inserting (4),(6) proves (1), with coefficient $-1/(8\pi^2H^2)+1/(64\pi^2H^2)=-7/(64\pi^2H^2)$. In the broad native scale a=1/(πH), the Sine₂ target is $1/2-7a^2/64+O(a^3)$ after the dimension-first limit. By contrast for the unit clock Palm field, the exact periodized Poisson identity gives $Y_H=\coth(\pi H)$, hence $(1+Y_H)^{-1}=\tfrac12(1-e^{-2\pi H})$. The second-order algebraic discrepancy is real even though both processes satisfy the weaker density criterion. These are sharp target statistics and not a claim that the actual microscopic reciprocal field is already Sine₂.
