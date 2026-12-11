# The boundary angle is non-Haar; its quadratic response is not a measure

**BGS-TRACE-520 (scoped).**

Use the explicit scalar limiting law $\mu_\tau$ of the [actual smooth
Dirichlet boundary calculus](physical_native_smooth_dirichlet_boundary_calculus.md).
Write $m_a(\tau)=\int z^a\,d\mu_\tau(z)$, $a\in\mathbb Z$, $z=e(x)$,
$u_0=0,u_1=1,u_{j+1}=6u_j-u_{j-1}$, $\omega=(3+2\sqrt2)^{-1}$ and
$\operatorname{sinc}(x)=\sin(x)/x$, with continuous value one at zero.
At $\tau=0$ the law is Haar: $b_0=e(3q-4p)$ has uniform conditional
phase at every position. Below $|\tau|\le10^{-80}$, fixed in taking
the quantization limit; response in $\tau$ is a separate subsequent
question about this genuine scalar limiting law.

## 1. Complete coefficientwise law, including a non-Haar literal witness

For every integer $a\ne0$ define
\[
 K_a=\sum_{j\ge1,\ k\in\mathbb Z:\ a=-k u_j}
  (8\pi a\omega^j k)^2 |c_{k,0}|^2\operatorname{sinc}(\pi k\omega^j),
 \qquad K_0=0,                                                     \tag{1}
\]
where $c_{kl}$ are the true ordinary midpoint coefficients of FM-001;
only $|k|\le9$ are possible. Then
\[
 \left|\frac{m_a(\tau)}{\tau^2}-K_a\right|
 \le 1.1\cdot10^9\big(a^2\sqrt{|\tau|}+|a|^3|\tau|\big).        \tag{2}
\]
In particular at the fixed literal $\tau=10^{-80}$,
\[
 \left|10^{160}m_1(10^{-80})-
 64\pi^2\omega^2\frac{101}{40000}\operatorname{sinc}(\pi\omega)\right|
 <2\cdot10^{-31}.                                                  \tag{3}
\]
The center is $0.04470965365852094310033\ldots$. The same exact calibration gives $-1415<K_7<-1414$ and $9577.04<K_{245}<9577.05$; the (2) residual here is below $10^{-26}$ even for $a=245$. In particular the full variation norm of the literal limiting law from Haar exceeds $9577\cdot10^{-160}$. Thus the genuine
boundary angle is not exactly Haar even after $N\to\infty$ at this
fixed coupling. This does **not** evaluate the squared label-mass
character, an eigenphase statistic, or the bare trace form factor.

Here are effective errors. Let $S,G_s,F,d_j$ have the meanings of (3)
in the smooth boundary proof. In particular $\sum\|d_j\|_1<7\omega/(1-\omega)$
(with $\le$ also sufficient); fixed-map Euclidean bounds
$\|\nabla g\|<400$, $\|D^2g\|<3000$ are in [FM-001](fixed_map_path_model.md).
Then $b=b_0\exp(i\tau L+iR)$ with a real continuous $L$,
\[
 L(X)=-g_p(S^{-1}X)+\sum_{j\ge1}d_j\cdot\nabla g(S^{-j}X),\qquad
 \|L\|_\infty<1000,\quad \|R\|_\infty<2\cdot10^5|\tau|^{3/2}.     \tag{4}
\]
Indeed $\|G_s-1\|_{C^0,\infty}\le64|s|$ in circle displacement,
$\|F^{-j}-S^{-j}\|_{C^0,\infty}\le64|\tau|(7^j-1)/6$ by the
Lipschitz constant seven of $S^{-1}$. The gradient difference in the
$j$th integral costs at most
$\|d_j\|_1\min(800,4500\cdot21\cdot7^j|\tau|)$ by the Hessian bound.
The geometric mean of these two estimates is
$<8700\|d_j\|_1(\sqrt7)^j\sqrt{|\tau|}$. Summing
$\|d_j\|_1\le7\omega^j$ costs $<51000\sqrt{|\tau|}$.
The first character in $b$ has angular correction
$-\int_0^\tau g_p(G_{-s}S^{-1}X)\,ds$, differing from
$-\tau g_p(S^{-1}X)$ by at most $144000\tau^2$. These bounds prove (4)
without differentiating the full infinite hyperbolic history twice.

Put $h_a(q)=\int b(q,p)^a\,dp$, and
$L_a(q)=ia\int e(a(3q-4p))L(q,p)\,dp$. For $a\ne0$ the constant
term vanishes. The unit-circle Taylor bound and (4) yield
\[
 \|h_a/\tau-L_a\|_\infty\le 2\cdot10^5|a|\sqrt{|\tau|}
                         +5\cdot10^5 a^2|\tau|,\quad
 \|h_a/\tau\|_\infty\le1001|a|,\quad \|L_a\|_\infty\le1000|a|.
\]
The two factors in (2) of the smooth proof are independent before
the centered-position twist, hence
\[
 m_a=\int h_a(q)\overline{h_a(q')}e(-a\omega[q-q']_c)\,dq\,dq'. \tag{5}
\]
Replacing both factors by $\tau L_a$ proves the error (2) once this
last scalar integral is evaluated. In fact (5) is real by swapping the
two positions and ignoring their measure-zero antipodal difference.

## 2. Why only the lacunary positional modes survive

For any integer Fourier index $(k,l)$ the index of its pullback by
$S^{-j}$ is $(S^{-j})^\top(k,l)$, whose second component is
$-4u_jk+D_jl$, $D_j=3u_j-u_{j-1}$. This follows by Cayley–Hamilton
from $T^{-1}=\left(\begin{smallmatrix}3&-2\\-4&3\end{smallmatrix}\right)$,
$T=S^\top$. $D_j$ is odd, either $1$ or $3$ mod four. Projection in
$p$ requires that second component to equal $4a$. Thus $l=0$ because
all actual midpoint modes have $|l|\le1$. In particular the term
$g_p(S^{-1}X)$ disappears. For $l=0$, $k=-a/u_j$ and the residual
position frequency is $3a+D_j k=-k u_{j-1}$. Hence exactly
\[
 L_a(q)=8\pi a\sum_{j:\,k=-a/u_j\in\mathbb Z}
            \omega^j k c_{k,0}\, e(-k u_{j-1}q).                  \tag{6}
\]
The frequencies in (6) from different $j$ are distinct: they are
$a u_{j-1}/u_j$ with strictly increasing continued-fraction slopes.
The centered kernel in (5) is translation invariant, so (6)'s cross
terms integrate to zero. A surviving diagonal term at frequency $n$
contributes $\operatorname{sinc}(\pi(n-a\omega))$.
The exact identity $u_j\omega-u_{j-1}=\omega^j$ gives
$n-a\omega=k\omega^j$, proving (1). For $a=1$ only $j=1,k=-1$
occurs, and direct expansion of $g$ gives $c_{-1,0}=1/20+i/200$.
This verifies (3), including the correction that the coefficient itself
is squared only *after* conditional momentum projection.

## 3. No finite second-order response measure, with a quantitative cost

In the distributional sense
$(\mu_\tau-\mathrm{Haar})/\tau^2\to K$ with Fourier moments (1):
for smooth tests use (5) and $|m_a(\tau)|/\tau^2\le1001^2a^2$ to
pass under the Fourier sum. The distribution $K$ is **not a finite
signed (or complex) measure**. In fact, for sufficiently small nonzero
real $\tau$, writing TV for the full variation norm of a signed measure,
\[
           \|\mu_\tau-\mathrm{Haar}\|_{\rm TV}
                 \ \ge c\,\tau^2\sqrt{\log(1/|\tau|)}.             \tag{7}
\]
This is a norm of the **limiting angular law**, not an interchange of
$\tau\to0$ with finite-dimensional sharp-filter or Floquet statistics.

First $K_{u_j}\to 2\pi^2|c_{-1,0}|^2>0$. For $j\ge3$ only $k=-1$
contributes: the previous $u$ fails to divide $u_j$ by coprimality
and $u_j/u_{j-2}>25$ when $u_{j-2}>0$, beyond the finite $|k|\le9$.
Use $u_j\omega^j=(1-\omega^{2j})/(\lambda-\lambda^{-1})$ in (1).
Yet all $K_a$ are supported on the finite union of the two-sided
progressions $\{\pm k u_j:j\ge1\}$, $1\le k\le9$. A trigonometric
polynomial $P$ on this union satisfies $\|P\|_4\le C\|P\|_2$.
For a single progression $u_{j+1}>5u_j$: a zero sum of at most
four signed frequencies must cancel its largest magnitude against an
opposite copy, then the remaining pair cancels. In the fourth-moment
expansion the resulting three pairings cost at most
$3(\sum |\widehat P(a)|^2)^2$ by Cauchy–Schwarz. For a union, assign
each frequency to its first progression and use the triangle inequality
and finite Cauchy–Schwarz. Interpolation gives
$\|P\|_1\ge C^{-2}\|P\|_2$. The Fejér mean of $K$ to order $H$
therefore has $L^1$ norm at least $c\sqrt{\log H}$ by the positive
limiting $K_{u_j}$ for $u_j\le H/2$ and Parseval. This is inconsistent
with being the positive-kernel smoothing of a finite measure.

Finally let $H=\lfloor |\tau|^{-1/12}\rfloor$. By the *uniform in $a$*
remainder (2), the Fejér polynomials of $(\mu_\tau-\mathrm{Haar})/\tau^2$
and $K$ differ in sup norm by
$O(\sqrt{|\tau|}H^3+|\tau|H^4)=o(1)$. Their $L^1$ norms differ by
at most that quantity. Convolution with a probability density does not
increase total variation; this proves (7). No assertion that a fixed
nonzero $\mu_\tau$ itself is singular follows from the singular nature
of its second-order variation.
