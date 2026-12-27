# The two genuine Dirichlet angles decorrelate on long clock windows

**BGS-TRACE-531 (scoped).**

Fix the unchanged physical odd-grid $U_N=e^{iN\tau A_N}M_N$,
$|\tau|\le10^{-80}$ fixed (in particular the literal pin). For an
open arc use the centered coordinate differences of the [two-ended Weyl
scattering](physical_native_all_weyl_dirichlet_scattering.md). Write
$K_N=\operatorname{End}(\mathbb C^N)$, $W=\operatorname{Ad}U$ on $K_N$,
$\mathfrak t=N^{-2}\operatorname{Tr}_{K_N}$, $u=u_\ell$,
$v=u_{\ell-1}$, $\omega=3-2\sqrt2$. The coherent, possibly signed
normalized two-angle moment of the **original** spatial path sectors is
\[
 M_{a,b,N}(\ell)=\mathfrak t\left(W^{-\ell}\sum_t
    e((a+bv)t/u)Z_\ell(t)\right),\qquad a,b\in\mathbb Z.           \tag{1}
\]
In particular $M_{0,0,N}(\ell)=1$. This observable is the overlap of
the entire original adjoint with its own coherent geometry filter; it
is **not** the positive square power of a single sector or a CUE trace.

## 1. Quantitative statement

There are explicit angular laws $\mu_-,\mu_+$ on $\mathbb T$, depending
on the pinned dynamics, with moments $m^-_a,m^+_b$. For every fixed
$a,b$ there is $C_{a,b}$ such that, uniformly over consecutive intervals
$I\subset[2,R_N]$ of any length $H\ge1$, for large odd $N$,
\[
 \frac1H\sum_{\ell\in I}|M_{a,b,N}(\ell)-m^-_a m^+_b|^2
 \le C_{a,b}\left(\frac1{\log(2N)}+\frac1H+E_A(R_N)^2\right),     \tag{2}
\]
where $E_A(R)=2[(1+2e^{-2.39N})^{R-1}-1]$ is the inherited native
centered-force alias bound. In particular at Heisenberg times, in **any**
window of diverging length, these signed moments approach the product
in mean square and in relative density. Each angular marginal is
*non-Haar* at nonzero fixed kick in the stated small range (in particular at the literal pin), and Haar at zero kick; their full quadratic variations agree,
although no symmetry of their higher terms is assumed. The proof does
not require Egorov at the observed clock: the only propagated symbols
are at an auxiliary sufficiently small multiple of $\log N$.

Moreover, on **every** long arc the moments (1) are asymptotic to
those of a *genuine positive probability* $\pi_{\ell,N}$, native
transport between two fixed endpoint unitary spectral measures.
The positive probabilities converge weakly to $\mu_-\otimes\mu_+$
in relative density on the above windows. For the actual signed
sector scalar distribution this last test statement is made for
functions with absolutely summable double Fourier coefficients, not
for arbitrary continuous functions: no uniform variation bound on
that original complex signed measure is assumed. Equation (2) is not
pointwise independence at every designated Heisenberg clock.

## 2. Split the exact two-source character, not the dynamics

Let $C_s X_{xy}=e(s[x-y]_N/N)X_{xy}$, a Schur HS unitary. The unwrapped
character $P_\ell(a+bv)$ can equivalently be built from two actual
integer insertions $n=a e_1+b e_{\ell-1}$. Indeed the open harmonic
record has $q_j=u_j t/u\pmod1$, so $n\cdot q=(a+bv)t/u$. The two
integer vectors differ from the concentrated representative by an
integer Dirichlet Laplacian: the map $n\mapsto\sum_j n_j u_j\bmod u_\ell$
surjects and its kernel is the image of the Dirichlet tridiagonal matrix
of determinant $u_\ell$. Changing the generating vector by such an
image gives precisely a multiple of the one-bin congruence, including
both endpoint corrections as in the [mixed Dirichlet arc](physical_native_mixed_dirichlet_arc_echo.md).
The unwrapped superoperators, not arbitrary single-copy global phases,
are equal. In that construction the harmonic weights are now
\[
 \theta_0=\theta_\ell=0,\qquad
 \theta_j=(a u_{\ell-j}+b u_j)/u_\ell\quad(0<j<\ell).
\]
The physical kick translates on step $j$ are
$(-4\theta_j,3\theta_j-\theta_{j-1})/N$; the site multiplier is
$D(n_j)$ **after** its translated kick-cat step, and the exterior Schur
multipliers are $C_{-\theta_{\ell-1}}$, $C_{-\theta_1}$. These are exact
signs and ordering before any tail estimate.

For the entrance let $B_{a,N}$ be the unitary already constructed in
[the smooth boundary calculus](physical_native_smooth_dirichlet_boundary_calculus.md),
without its exterior Schur multiplier. Set $I_{a,N}=\operatorname{Ad}(B_{a,N})C_{-a\omega}$.
For the exit put
\[
 d^+_0=(0,-\omega),\qquad d^+_h=\omega^h(-4,3-\omega)\quad(h\ge1),
\quad Q^+_h=D(b1_{h=1})K(bd_h^+/N)M,
\]
where $K(s/N)=\exp(iN\tau\operatorname{Op}g(\cdot+s/N))$ in physical
ordinary-midpoint quantization. Define the norm-convergent limit
$L_{b,N}=\lim_{r\to\infty}Q^+_0 Q^+_1\cdots Q^+_{r-1} U^{-r}$,
and $O_{b,N}=C_{-b\omega}\operatorname{Ad}(L_{b,N})$. For $r\ge2$ its
tail costs $O_g(|\tau b|\omega^r)$, by the same shifted-symbol Duhamel
estimate as at the entrance. Now uniformly in $N$, at fixed $a,b$,
\[
      \|P_\ell(a+bv)-O_{b,N}W^\ell I_{a,N}\|_{2\to2}
                       \le C_{a,b}\omega^{\ell/2}.                 \tag{3}
\]
Use the input infinite tail on steps $j\le\lfloor\ell/2\rfloor$ and
the output tail on later steps, in the correct product order. Binet's
identity $|u_{\ell-j}/u_\ell-\omega^j|\le C\omega^{2\ell-j}$ and its
reflection show the summed translate differences are $O((|a|+|b|)
\omega^{\ell/2})$, including the two exterior Schur errors; the true
unitary factors allow norm telescoping. The finitely many very short
arcs, where insertions can coincide, are absorbed in the constant.
No independence of dynamical segments is used.

The input symbol on two phase-space coordinates is $\zeta_-$ from the
smooth calculus. Let $G_s$ be the flow of $(g_p,-g_q)/(2\pi)$,
$F=S\circ G_\tau$. The exit has symbol $\zeta_+(X,Y)=b_+(X)\overline{
 b_+(Y)}e(-\omega[q_X-q_Y]_c)$ with
\[
 b_+(X)=e(q(FX))\exp\!\left(i\sum_{h\ge0}\int_0^\tau
       d_h^+\cdot\nabla g(G_s F^hX)ds\right).                       \tag{4}
\]
Indeed factor the relative exit product from $h=0$ upward as
$\prod_{h=0}^{r-1} U^h(Q^+_h U^{-1})U^{-h}$, and apply fixed-time
midpoint Egorov to the finite $r$ before removing the uniform tail.
The outgoing site insertion is at $h=1$, hence the *forward* map $F$.
As on entry, approximate the centered jump in tracial $L^2$, not in
operator norm. The powers $I_{1,N}^a,O_{1,N}^b$ then agree in normalized
tracial HS to $o(1)$ with $I_{a,N},O_{b,N}$ respectively and have limiting
symbols $\zeta_-^a,\zeta_+^b$. Their Haar phase-space pushforwards are
the two laws $\mu_-,\mu_+$.

For their first nonzero response, $b_{+,0}=e(3q+4p)$ and its first
angular variation in the braces is
$(3-\omega)g_p-4g_q+\sum_{h\ge1}d_h^+\!\cdot\nabla g(S^hX)$;
the $g_q,g_p$ not in a sum are evaluated at $X$. The zero-step term
has no $p$ frequency $-4a$ for $a\ne0$. At positive $h$, projection
requires $4u_h k+D_h l=-4a$; $|l|\le1$ and odd $D_h$ force $l=0$.
Thus $k=-a/u_h$, residual $q$-frequency $-k u_{h-1}$, and $d^+_{h,q}=-4\omega^h$
give exactly the same leading coefficient $K_a$ as the
[entrance lacunary response](physical_native_dirichlet_boundary_lacunary_response.md).
The actual outgoing literal witness follows with the same conservative
scale of error: $\|F^h-S^h\|_{C^0,\infty}\le448|\tau|(7^h-1)/6$,
$\|G_s F^h-S^h\|\le 139\,7^h|\tau|$ for $h\ge1$. With the native
gradient/Hessian bounds this gives an angular phase remainder
$<2\cdot10^6|\tau|^{3/2}$ by the minimum/geometric-mean sum used on
entry; the unsummed first character costs at most $1.1\cdot10^6\tau^2$.
The linear phase is bounded by $400(7+\omega+7\omega/(1-\omega))<3500$.
Consequently $|m^+_1/\tau^2-K_1|<2\cdot10^{-30}$ at $\tau=10^{-80}$,
well below $K_1=0.04470965\ldots$. The original relative direction of
the flow has not been reversed to force this match.

## 3. A positive transport representation on every long clock

Let $P_{x,N}$ and $Q_{y,N}$ be the spectral projections of the fixed HS
unitaries $I_{1,N},O_{1,N}$ at respective angular eigenvalues $x,y$.
Define
\[
 \pi_{\ell,N}(x,y)=\mathfrak t(P_{x,N}W^{-\ell}Q_{y,N}W^\ell)
        =N^{-2}\|Q_{y,N}W^\ell P_{x,N}\|_{\rm HS}^2.               \tag{5}
\]
This is a probability, with both marginals exactly the endpoint spectral
laws regardless of the choice of eigenvectors in degenerate spaces.
Its $a,b$ characteristic is $\mathfrak t(W^{-\ell}O_{1,N}^b W^\ell I_{1,N}^a)$.
By (3), the physical alias estimate and the tracial power approximation,
this differs from (1) by $o_{a,b}(1)+C_{a,b}\omega^{\ell/2}+E_A(\ell)$,
uniformly for the stated clock range. Thus each subsequential limit of
these long-arc coherent harmonic tests is a coupling of the explicit
marginals, even before taking a window. This is different from the
earlier squared Weyl-entry power distribution on individual labels.

## 4. Short independent propagation, uniformly in the center of the window

Here are details supporting the logarithmic rate rather than a qualitative
interchange of unbounded times. We use only smooth torus calculus and
actual area mixing. For any fixed integer $a$ or $b$, let $B_N$ be an
endpoint meter $I_{a,N}$ or $O_{b,N}$ (or a fixed power of its unit
meter or its adjoint), with limiting symbol $f$ on $\mathbb T^4$.
With $\mathcal T_N B=W^{-1}BW$, there are positive $c,\gamma,C$ depending
on the fixed harmonic such that, for $0\le h\le c\log(2N)$,
\[
 \left|\mathfrak t(B_N^*\mathcal T_N^h B_N)
  -\int\overline f\, f\circ(F\times F)^{-h}\right|\le CN^{-\gamma},
 \quad \left|\mathfrak t(B_N)-\int f\right|\le CN^{-\gamma}.        \tag{6}
\]

**Quantitative symbol approximation.** For smooth symbols in the two
or four dimensional fixed torus take a fixed large derivative count
$s$ (for the basic product, commutator and trace estimates $s=10$
suffices). Absolute Fourier summation of the exact Weyl product gives
$\|\operatorname{Op}f\operatorname{Op}h-\operatorname{Op}(fh)\|
\le C N^{-1}\|f\|_{C^s}\|h\|_{C^s}$ by
$|e(x)-1|\le2\pi |x|$. In the flow commutator use the two sine phases
before summing: after multiplication by $N$ the difference from the
Poisson bracket is $O(N^{-2})$ times the two cubically weighted Fourier
norms. Normalized trace vs integral is $O(N^{-1}\|f\|_{C^s})$ by
the nonzero grid aliases. Conjugation by one fixed kick and cat has
Egorov error $O(N^{-1}\|f\|_{C^s})$ by unitary Duhamel and exact
linear covariance. The doubled kernel uses the ordinary representation
on one copy and its conjugate on the second, so it pulls back by
$F\times F$ (first verify on $f(X)\overline{g(Y)}$). Composition with
either $F$ or its inverse is bounded on each fixed $C^s$; telescope to
obtain error $C N^{-1} e^{C|h|}\|f\|_{C^s}$ for $|h|$ steps. Constants
may increase when $s$ is raised, but $s$ does not grow with time.

A single unit relative kick in an endpoint product approximates the
smooth symbol in (5) of the boundary calculus with $O_a(N^{-1})$ in
operator norm, uniformly in its tail index: its shift vector is
bounded and the scalar time-ODE gives bounded fixed-order derivatives.
Through endpoint truncation $r$ the derivatives of its accumulated
scalar phase are at most $e^{C_s r}$, by summing $C_s^j$ for the
composed phases and differentiating the exponential of a **real** sum
only a fixed number of times. Replacing the next true relative unitary
by the next smooth symbol and comparing its product with the *accumulated*
symbol therefore costs $N^{-1}e^{C_s j}$ at step $j$; telescope on the
true unitary side. Thus the finite $r$ quantization error in operator
norm is $N^{-1}e^{C_s r}$, not an iteration at the original clock.
Smooth the centered Schur factor only in a strip of width $2\delta$
(clear the periodic jump, preserve sup norm at most one); its grid
tracial HS change is at most $C\sqrt{\delta+1/N}$ and smooth derivatives
are $O_s(\delta^{-s})$. Combining the factors by the product rule and
the uniform end-tail $O(\omega^r)$ gives a doubled smooth symbol
$f_{r,\delta}$ approximating $B_N$ in tracial HS with error
\[
 C[\omega^r+\sqrt{\delta+1/N}+N^{-1}e^{C_s r}\delta^{-C_s}],
 \quad \|f-f_{r,\delta}\|_{L^2}\le C(\omega^r+\sqrt\delta),\quad
 \|f_{r,\delta}\|_{C^s}\le C e^{C_s r}\delta^{-C_s} .             \tag{7}
\]
For powers, telescope the same bounded smooth approximate operators and
use products; for the middle $2\to2$ bound, their operator norms are
$\le1+N^{-1}e^{C_s r}\delta^{-C_s}$ by comparing smooth factors to
true finite-end unitaries times the bounded smoothed multiplier. Take
$r=\lfloor\epsilon\log(2N)\rfloor$, $\delta=N^{-\epsilon}$, and
$h\le\epsilon\log(2N)$, with $\epsilon>0$ small enough for all the
fixed seminorms. Every term in (7) and the smooth Egorov/trace errors
is then $O(N^{-\gamma})$ for some $\gamma>0$. Comparing the two
classical autocorrelations by $L^2$ unitarity proves (6). The same
bounds yield the quantitative tracial power approximation used for (5).

**Summable classical correlations.** At the literal pin $F$ is the
smooth topologically mixing area-preserving Anosov of FM-001; area is
the Gibbs measure identified by FM-006. Explicit transfer to exponential
mixing for smooth observables is given in [FM-018, §4, O11](frozen_operator_transfer_coercivity.md).
The estimate also holds for smooth observables of $F\times F$: expand
in the two factors' Fourier characters and apply O11 in any coordinate
where both frequencies are nonzero. A coordinate with only one nonzero
frequency gives zero, and constants are removed. A sufficiently large
fixed smooth seminorm sums the resulting polynomial weights. The
endpoint scalar before the centered jump is at least $1/2$-Hölder:
$F^{\pm j}$ have Lipschitz constants at most $8^j$ by the explicit
native small-flow and $S$ bounds, while $\omega\sqrt8<1$. Bound each
term by its sup and Lipschitz estimates and take their geometric mean.
Across the one centered-position jump the function is bounded. Smoothing
at scale $\delta$ therefore costs $O(\sqrt\delta)$ in $L^2$ (inside the
strip by measure, outside by Hölder regularity) and the needed smooth
seminorm costs only $O(\delta^{-C})$. In O11 take $\delta=e^{-c_0 h}$
for sufficiently small $c_0$; this gives exponentially summable centered
classical autocorrelations also for the actual endpoint symbol.
Smaller fixed $|\tau|$ retain the same hyperbolicity and Gibbs argument;
no uniformity of mixing constants near another system is needed.

**A uniform Bessel bound with one physical endpoint.** Center $B=O_{b,N}$
by subtracting its finite normalized trace, denoting the result by $B^0$.
For $J=\lfloor c\log(2N)\rfloor$, the Gram matrix of the $J$ vectors
$\mathcal T_N^{L+j}B^0$ in normalized tracial HS, $0\le j<J$, has
entries $r_{k-j}=\mathfrak t((B^0)^*\mathcal T_N^{k-j}B^0)$ independent
of $L$. By (6), the centered autocorrelations are bounded on these lags
by $C(e^{-c'|k-j|}+N^{-\gamma})$. Every absolute row sum is thus
$O(1+J N^{-\gamma})=O(1)$. The analysis-operator norm squared equals
the Gram operator norm. Consequently for **any** HS test $A_N$, even
nonclassical, selected with knowledge of the dynamics, and without any
smoothness assumption on it,
\[
 \frac1H\sum_{\ell\in I}
 |\mathfrak t(A_N\mathcal T_N^\ell B^0)|^2
 \le C(1/J+1/H)\mathfrak t(A_N^*A_N).                            \tag{8}
\]
Partition $I$ into consecutive blocks of at most $J$ clocks; within
each block use the Gram norm and $A_N^*$ as the test. The estimate even
allows different tests on different blocks with a common norm bound,
not a different one at every single clock. Take $A_N=I_{a,N}$ and add
(3), whose squared error has a summable geometric series over even the
initial short clocks, the means in (6), and $E_A(R_N)$ to obtain (2).
For continuous tests of (5), approximate uniformly by a fixed
trigonometric polynomial and use positive probability normalization.
For the signed physical tests use Wiener tails against the uniform
character bound $1+E_A$ instead. For qualitative convergence alone
one can first fix the auxiliary short clock cutoff and let it increase
after $N$, using a centered weak-mixing autocorrelation-square average
in a tensor mean-ergodic argument. The rate (2) uses the displayed,
stronger summable fixed-map correlations.
