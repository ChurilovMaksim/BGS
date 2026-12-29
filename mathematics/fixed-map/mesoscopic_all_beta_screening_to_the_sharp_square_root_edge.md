# Mesoscopic fused-charge screening up to the sharp square-root window

This companion uses the exact constants, unfolded circumference $n$, $\lambda=\beta/2>0$, factorial densities and notation of *Fused-charge screening: uniform many-point correlations and sharp overcrowding for every Sine beta law* (canonical proof SHA256 f47b7c68ca5f995725591efeb1e97f31d723bd1cd917eeb338631bfb78a47335). Its conclusions below are stronger than extrapolating a fixed-window big-O. No determinant or Pfaffian is used.

**Theorem.** Let $B_k>0$ with $B_k/\sqrt{k}\to0$. Uniformly for $0<b\le B_k$, $n\ge k$, and $y\in[0,b]^k$, the unfolded C$\beta$E factorial density satisfies the genuinely **multiplicatively** uniform law
$$
 \rho_{n,k}(y)=A_{n,k}|\Delta(y)|^\beta\exp[-\beta\pi^2(1/4-k^2/(12n^2))v(y)](1+o(1)).      \tag{1}
$$
In Sine$_\beta$ the same holds a.e. with $A_{n,k}=A_k$ and $1/n=0$. Repeated coordinates may be omitted or interpreted by the continuous finite quotient; zero density there is harmless. Uniformly under the same conditions,
$$
 \Pr(C_{[0,b]}=k)\sim\Pr(C_{[0,b]}\ge k)
 \sim\frac{A_{n,k}J_{b,k}}{k!}\exp[-\beta\pi^2(1/32-k^2/(96n^2))b^2].                  \tag{2}
$$
Given *exactly* $k$, the ordered full configuration converges in TV to the corresponding flat Jacobi$_{\beta,k}([0,b])$; for any fixed $\kappa<2/(\pi e)$, $\kappa>0$, with probability $1-e^{-c_\kappa k}$ there is no further point within unfolded distance $\kappa k$ of the window. All asymptotics include arbitrary shrinking $b$. For the uniform finite-ensemble correlation statement (1) the square-root boundary is genuine: for each $d>0$ there exist distinct arrays with $n=k$, $b=d\sqrt k$, for which the relative factor in (1) tends instead to $\exp[-\beta\pi^4d^4/720]\ne1$. This last assertion is not a negative result for the infinite Sine$_\beta$ alone.

## Exponentially good exterior and a truncated susceptibility

Only the finite C$\beta$E is needed inside the proof; for each fixed $k$ use convergence of factorial measures on its bounded interval exactly as in the companion when taking $n\to\infty$. Write $m=n-k$. The $m=0$ case of all environment estimates below uses empty sums and probability one for the good event. Under the fused law $\mu_0$, the expected density of a remaining angle at unfolded coordinate $z$ (representative in $[-n/2,n/2]$) is at most
$$ (A_{n,k+1}/A_{n,k}) |z|^{\beta k},\qquad k<n.                 \tag{3} $$
Indeed let $k$ distinct arguments in the exact finite density ratio $\rho_{n,k+1}/\rho_{n,k}$ coalesce at zero, cancel their mutual chord factors, and use the exact circular integrals. Their denominator likelihood then equals one and the numerator normalized fused likelihood is at most one by Hölder. The ratio is precisely the one-point intensity of the remaining $m$-particle fused ensemble, including the factor $m$; the limit is justified by boundedness of the original unsplit sine products and positivity of the fused normalizer. Thus (6) of the companion and Stirling imply that the probability under $\mu_0$ of any exterior angle within unfolded distance $2\eta k$ is $O(e^{-c k})$, for any fixed $2\eta<2/(\pi e)$, $\eta>0$. The same holds relative to the anchor of each $\mu_s$ by rotation.

Use the Hessian $H$ of minus log density on the ordered convex chamber, with $H^{-1}\le[2/(\lambda k)]\operatorname{diag}(1/g_j)$, $g_j=\csc^2(\theta_j/2)$. We use an elementary consequence of Brascamp–Lieb: if $F$ is bounded, locally Lipschitz with $\nabla F^tH^{-1}\nabla F\le a^2$, then
$$ \log\mathbb E e^{u(F-\mathbb EF)}\le C u^2a^2\quad(|u|a\le1).                    \tag{4} $$
Indeed apply the variance inequality to $e^{uF/2}$ to bound $(1-u^2a^2/4)\mathbb E e^{uF}$ by $(\mathbb E e^{uF/2})^2$, then iterate with $u/2^j$. The sum $\sum_{j\ge0}2^j[-\log(1-u^2a^2/4^{j+1})]$ is $O(u^2a^2)$ and the mean subtracts the limiting first derivative. Piecewise Lipschitz truncations below follow by smooth approximation; for each fixed finite system the quantities to which (4) is applied are bounded.

Put $P=C_0(n/k)^2$, choosing $C_0$ sufficiently large depending on $\eta$ that $g_j\le P$ whenever the angular distance to zero in unfolded units is at least $\eta k$ (use $\sin(\pi z/n)\ge2z/n$ for $0\le z\le n/2$). Let $S=\sum_j\min(g_j,P)$, $Y=\sqrt{k S}/n$. On the active branches $|g'_j|^2/g_j\le g_j^2$, so $\|\nabla S\|_{H^{-1}}^2\le C P S/k$ and $\|\nabla Y\|_{H^{-1}}\le C/k$. Also $\mathbb E Y^2\le C$ by the Ward identity (7) of the companion. Apply (4) to see $\Pr(Y>C_1)\le C e^{-c k}$ for a sufficiently large fixed $C_1$. Since $S=M=\sum g_j$ whenever all exterior distances exceed $\eta k$, this proves $\Pr(M>C_2 n^2/k)\le Ce^{-ck}$ for a sufficiently large fixed $C_2$. The loss in $\mathbb E M$ from replacing it by $S$ is likewise exponentially small on the $n^2/k$ scale, by the halo, Cauchy–Schwarz and the second-moment bound (8) of the companion. Consequently
$$ \mathbb E Y^2=\tfrac12(1-k^2/n^2)+O_\beta(1/k),\quad
 \operatorname{Var}Y=O_{\beta,\eta}(k^{-2}).                                                 \tag{5} $$

Choose a fixed large $C_3$. The *same* event
$$ \mathcal G=\{\text{all actual exterior distances to }0\text{ are at least }\eta k,\quad M\le C_3 n^2/k\} $$
has exponentially small complement both under $\mu_0$ and under every $\mu_s$ at shift $|s|\le2\pi b/n$. In fact the translated good event with distances to $s$ at least $2\eta k$ and $M_s\le C_2 n^2/k$ implies the displayed one once $b=o(k)$: the distances shift by at most $b$ and corresponding sine denominators change by a factor at most 2. Choose $C_3\ge4C_2$. Thus the companion shifted-event Hölder inequality gives $\mathbb E_{\mu_0}[1_{\mathcal G^c}P_s]\le C e^{-ck}$ even for an arbitrary vector of the $k$ small shifts. This is stronger than truncation under the fused law only.

## Odd cubic field: the reason the range reaches $o(\sqrt k)$

Let $u_j=\cot(\theta_j/2)$ and clamp it to $w_j\in[-\sqrt{P-1},\sqrt{P-1}]$. Set $f_j=(1+w_j^2)w_j$. Then $|\sum f_j|\le\sqrt P S$ and $\|\nabla\sum f_j\|_{H^{-1}}^2\le C P^2 S/k$: where not clamped, $|f'_j|\le Cg_j^2$; where clamped the derivative is zero. Choose a smooth $0\le\chi\le1$ equal to one on $[0,C_3]$, zero on $[2C_3+1,\infty)$, with bounded derivative. The field
$$ Z= (k^2/n^3)\,\chi(k S/n^2)\sum_j f_j                                     \tag{6} $$
is bounded by an absolute parameter-dependent constant, is odd under reflection of all angles, and equals $(k^2/n^3)\sum g_j u_j$ on $\mathcal G$. By the two displayed gradient bounds for $S$ and $\sum f_j$, $\|\nabla Z\|_{H^{-1}}\le C/k$: differentiating the cutoff only where $S\le(2C_3+1)n^2/k$ bounds its contribution by $(k^2/n^3)(\sqrt{P}S)(Ck/n^2)\sqrt{CPS/k}\le C/k$; the term without cutoff derivative obeys the same bound. The symmetry, using order reversal in the chamber, gives $\mathbb E Z=0$ exactly.

For shifts $s_a=2\pi(y_a-\bar y)/n$, $\sum s_a=0$, Taylor-expand $\log|\sin((\theta_j-s_a)/2)|$ to order three on $\mathcal G$. Its second derivative at zero shift is $-g_j/4$ and the coefficient of $s_a^3$ is $-g_j u_j/24$. The fourth derivative along the segment is bounded by $C g_j^2$ since $b=o(k)$ and the distance is at least $\eta k$. On $\mathcal G$, $\sum g_j^2\le P M\le C n^4/k^3$. Hence
$$ \log P_s=-tY^2+wZ+O_\beta(b^4/k^2),\quad
 t=\tfrac{\beta\pi^2}{2}v(y)\ge0,\qquad w=-\frac{\beta n^3}{24 k^2}\sum_a s_a^3 .              \tag{7} $$
Here $t=O(b^2)=o(k)$ and $|w|=O(b^3/k)=o(k)$ uniformly. An absolute bound on the cubic field alone before averaging would restrict the window to $o(k^{1/3})$; the centering and concentration of the odd field are essential.

Jensen and the tangent bound $-tY^2\le-t(\mathbb EY)^2-2t(\mathbb EY)(Y-\mathbb EY)$ sandwich $\mathbb E e^{-tY^2+wZ}$ between $e^{-t\mathbb EY^2}$ and
$$ e^{-t(\mathbb EY)^2}\exp[O((t+|w|)^2/k^2)] . $$
For the upper, apply (4) to the **single** centered linear combination $-2t\mathbb EY(Y-\mathbb EY)+w Z$ with intrinsic gradient bound $C(t+|w|)/k=o(1)$; independence is neither used nor true. Their ratio tends to one by (5). The contribution of $\mathcal G^c$ to this expectation is at most $e^{C|w|-ck}$ since $Y^2\ge0$ and $Z$ is bounded. Both this and $\mathbb E[1_{\mathcal G^c}P_s]$ are negligible **relative** to the main exponential $\ge e^{-Ct}$ because $t,|w|=o(k)$. With (5) and $t/k=o(1)$ this proves the multiplicative analogue of (10) of the companion. Finally the sinc expansion error is $O(k^2b^4/n^4)=o(1)$, yielding (1).

## Strong Jacobi concentration and removal of extra points

For flat Jacobi on $[0,1]$, take angular variables $x_i=(1+\cos\phi_i)/2$, $0<\phi_1<\cdots<\phi_k<\pi$ (ordering can be reversed). The pair potential splits into $-\beta\log|\sin((\phi_i-\phi_j)/2)|$ and $-\beta\log|\sin((\phi_i+\phi_j)/2)|$ plus a constant. Together their Hessians dominate $(\beta/2)(e_ie_i^t+e_je_j^t)$. The Jacobian $\prod\sin\phi_i$ adds at least the identity. Thus the whole Hessian is at least $[1+\beta(k-1)/2]I$. For $v_1=k^{-1}\sum(x_i-\bar x)^2$ its Euclidean gradient is $O(1/\sqrt k)$, hence the intrinsic gradient is $O_\beta(1/k)$. In addition $\operatorname{Var}(p_1)=O_\beta(1)$ for $p_j=\sum x_i^j$ by the same variance bound. Reflection symmetry gives $\mathbb E p_1=k/2$. Integrating by parts on the flat Jacobi ensemble using $x_i^2(1-x_i)$ (zero boundary flux and integrable collision derivatives as $\beta>0$) gives the finite identity
$$ [3+\beta(k-3/2)]\mathbb E p_2=[2+\beta(k-1)]\mathbb E p_1-(\beta/2)\mathbb E p_1^2.         \tag{8} $$
Indeed the pair divided difference is $x_i+x_j-x_i^2-x_i x_j-x_j^2$. Thus $\mathbb E v_1=1/8+O_\beta(1/k)$. For $h=\beta\pi^2(1/4-k^2/(12n^2))b^2=o(k)$, apply (4) at $-h$ and $-2h$. The random likelihood $e^{-h(v_1-\mathbb E v_1)}$ converges in $L^2$ to one (its first moment is at least 1), and $h|\mathbb E v_1-1/8|=o(1)$. Equation (1) can therefore be integrated with *relative* error and the normalized factorial law differs in TV from Jacobi by $o(1)$, uniformly in the growing window.

Extras satisfy $(k+1)S_{k+1}/S_k\le C e^{C b^2} b^{1+\beta k} A_{k+1}/A_k=o(1)$ by (6) of the companion, since $b=o(\sqrt k)$. At $k=n$ extras are impossible. The same removal of factorial weighting as in the companion proves (2) and the true conditional TV statement. The halo bound acquires factors $e^{O(b^2+b)}=e^{o(k)}$ relative to the fixed-$b$ proof, retaining an exponentially small bound for every stated $\kappa$.

## A sharp finite obstruction to uniform extension

Take even $k=n$, $b=d\sqrt k$, and $k/2$ distinct points in each of $[0,b/k^2]$ and $[b-b/k^2,b]$. With no environment the entire normalized density is exactly the product of the sinc chord factors. Uniformly for all its arguments, $\log(\sin z/z)=-z^2/6-z^4/180+O(z^6)$. The quadratic produces precisely the exponent of (1). The crossed pairs give $\sum_{a<c}(y_a-y_c)^4=(1+o(1))k^2b^4/4$ and the remaining sixth-order error is $O(k^2 b^6/k^6)=o(1)$. The quartic residual is therefore $-\beta\pi^4d^4/720+o(1)$, as asserted. This is a relative likelihood obstruction, not a contradiction to weak local universality or to a hypothetical higher-order formula recovering the quartic term.

**External scope.** No external hypotheses beyond the finite ensemble densities, Morris–Selberg normalizers, the convex-domain Brascamp–Lieb inequality, and the fixed-order circular-to-Sine convergence fully specified in the companion are used. The result is a reference-ensemble theorem, not an estimate of the native literal trace, signed remainder, or deterministic BGS law.
