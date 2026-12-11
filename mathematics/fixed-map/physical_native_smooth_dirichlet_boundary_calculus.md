# Long native arcs have a scalar angular boundary calculus

**BGS-TRACE-519 (scoped).**

This is the actual odd-dimensional model $U=\exp(iN\tau A_N)M_N$ of
[FM-001](fixed_map_path_model.md), not a phase ensemble. Fix real
$|\tau|\le10^{-80}$, independently of $N$. With $e(v)=\exp(2\pi iv)$,
$\lambda=3+2\sqrt2$, $\omega=\lambda^{-1}$, use the *centered* Dirichlet
subtotals $Z_\ell(t)$, $t\bmod u=u_\ell$, and their unwrapped HS-unitary
characters $P_\ell(a)$ from the [two-ended Weyl scattering construction](physical_native_all_weyl_dirichlet_scattering.md).
Write $\mathbf U=\operatorname{Ad}(U)$. Assume $\ell=\ell(N)\to\infty$
and $\ell e^{-2.39N}\to0$, in particular any Heisenberg window.
For $f$ in the circle Wiener algebra $\sum_a|\widehat f(a)|<\infty$ put
$Z_\ell[f]=\sum_t f(t/u)Z_\ell(t)$, using $f(x)=\sum_a\widehat f(a)e(ax)$.
Denote the normalized tracial Hilbert–Schmidt norm of a superoperator by
$\|T\|_{\mathrm{tr},2}^2=N^{-2}\operatorname{Tr}_{\mathrm{HS}}T^*T$.

## 1. Statement

There is one physical finite HS unitary
$V_N=\mathbf U^{-\ell}P_\ell(1)$ such that
\[
 \|\mathbf U^{-\ell}Z_\ell[f]-f(V_N)\|_{\mathrm{tr},2}\longrightarrow0.\tag{1}
\]
Here functional calculus identifies a point $w=e(x)$ with $x\in\mathbb T$.
The normalized eigenvalue distribution of $V_N$ converges to the law
$\mu_\tau$ of the following unit-modulus variable on *two independent
classical Haar phase-space coordinates* $X,Y\in\mathbb T^2$:
\[
  \zeta=b(X)\overline{b(Y)}\,e(-\omega[q_X-q_Y]_c).                \tag{2}
\]
The centered representative $[s]_c\in[-1/2,1/2)$ has one jump; its value
on the jump line does not matter to (2). The native generator $g$ is the
corrected ordinary midpoint symbol of FM-001. Let $G_s$ denote the flow
of $(g_p,-g_q)/(2\pi)$, $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$,
$F=S\circ G_\tau$, so $\mathbf U$ pulls smooth symbols back by $F$. Put
$d_j=(-4\omega^j,3\omega^j-1_{j\ge2}\omega^{j-1})$. Explicitly
\[
 b(X)=e\big(q(F^{-1}X)\big)
 \exp\!\left(i\sum_{j\ge1}\int_0^\tau
       d_j\cdot\nabla g(G_s F^{-j}X)\,ds\right).                  \tag{3}
\]
This series converges uniformly; the phase is evaluated along each
actual trajectory, not its average. In particular for every bounded
continuous $h$ the empirical singular-value test of $Z_\ell[f]$ tends
to $\int h(|f|)\,d\mu_\tau$. Polynomials in finitely many smooth filters
and their adjoints *in the interaction picture* likewise have the joint
tracial limit of their scalar functions at the same $\zeta$.
At fixed nonzero $\tau$ the limit is **not Haar**: the separate
[native lacunary response calculation](physical_native_dirichlet_boundary_lacunary_response.md)
evaluates its first moment at the literal pin. This is not the squared
power in a single sector or an eigenphase law of $U_N$.

## 2. First truncate the end product, then take the semiclassical limit

Let $C_s X_{xy}=e(s[x-y]_N/N)X_{xy}$, with centered grid difference.
Apply the fixed-character estimate of the [open arc, §3](physical_native_mixed_dirichlet_arc_echo.md)
**without** its incoming endpoint diagonal. Replacing the separated
outer diagonals by $C_s$ gives, uniformly in $N$, at fixed $a\in\mathbb Z$,
\[
 \mathbf U^{-\ell}P_\ell(a)=\operatorname{Ad}(B_{a,N})C_{-a\omega}
             +O_g((1+|\tau|)|a|\lambda^{-\ell})                  \tag{4}
\]
in HS operator norm. Indeed the outgoing $C_{-a/u}$ costs $O(|a|/u)$
even after interaction-picture conjugation, and the incoming
$C_{-a u_{\ell-1}/u}$ tends to $C_{-a\omega}$ in operator norm. The
finite products defining the unitary $B_{a,N}$ are
\[
 U^{-r}Q_r\cdots Q_1,\quad Q_1=D(a)K(a d_1/N)M,\quad
 Q_j=K(a d_j/N)M\ (j\ge2),\quad D(a)_{xx}=e(ax/N).
\]
Here $K(s/N)=\exp(iN\tau\operatorname{Op}_N g(\cdot+s/N))$.
Discarding $j>r$ costs $C_g|a\tau|\omega^r$ uniformly in $N$ by
unitary Duhamel. Thus the following Egorov argument only applies at
**fixed** $r$, before passing to $r\to\infty$; no Heisenberg-time
semiclassical theorem is being presumed.

For clarity the smooth symbol facts follow directly from the ordinary
midpoint product. For integer indices $v=(k,l),w=(k',l')$ the two Weyls
multiply with phase $e((lk'-kl')/(2N))$ and sum of indices. Absolute
Fourier summation gives the product rule with $o(1)$ norm error, and
$iN[\operatorname{Op}g,\operatorname{Op}f]=\operatorname{Op}(Xf)+o(1)$,
$Xf=(g_p f_q-g_q f_p)/(2\pi)$. The bounds are uniform over a fixed compact
smooth-time interval by summing weighted Fourier tails. Duhamel against
$f\circ G_s$ proves the fixed-time flow Egorov in norm; the bare pullback
by $S$ is exact on all integer characters, with ordinary lift signs as
in [the midpoint covariance](all_dimensions_midpoint_quantization_20261129.md).
Normalized traces of smooth midpoint quantizations tend to the symbol
integral: each fixed nonzero Fourier label has zero trace for large $N$,
and the tail is bounded in norm. These elementary rules also give
$\|\operatorname{Op} f\|_{\mathrm{tr},2}^2\to\int |f|^2$ on the ordinary
$N$-dimensional space with its $1/N$ trace normalization.

In particular the bounded relative kick $K(a d/N)K(0)^*$ has symbol
\[
  \exp\!\left(ia\int_0^\tau (d\cdot\nabla g)(G_s X)\,ds\right) . \tag{5}
\]
To check the sign and ordering, write $K_t=\exp(itN\operatorname{Op} g)$.
For $K_t^*K_{t,a d/N}$ the bounded generator is
$iK_t^*[N(\operatorname{Op}(g(\cdot+ad/N))-\operatorname{Op}g)]K_t$;
its limiting symbol is $ia(d\cdot\nabla g)\circ G_{-t}$. A scalar
ODE with this symbol approximates the matrix ODE in norm by the product
rule and unitary Duhamel. Conjugation back by $K_\tau$ changes the shift
to $G_{\tau-t}$, giving (5). In the finite product $B^{(r)}$, the
factors from latest to earliest are $U^{-j}(Q_j U^{-1})U^j$;
at $j=1$ the integer $D(a)$ contributes $e(aq(F^{-1}X))$.
Multiplication and fixed-time Egorov give the $a$th power of (3)
truncated at $r$, in operator norm up to $o_{a,r}(1)$.

## 3. The jump and strong tracial representation

On the doubled HS space a product symbol
$f(X)\overline{h(Y)}$ corresponds to $X_0\mapsto
\operatorname{Op} f\,X_0(\operatorname{Op}h)^*$. Its normalized trace
factorizes, and smooth products satisfy the same principal calculus.
In particular functions of $q_X-q_Y$ are the usual diagonal Schur
multipliers in the two spatial indices. Approximate the bounded
piecewise continuous $e(-a\omega[s]_c)$ by a trigonometric polynomial
$L$ of sup norm at most one with arbitrarily small $L^2$ error (Fejér
means suffice). The normalized tracial HS square of the multiplier
error is its grid $L^2$ average, converging to the circle integral by
Riemann integrability; equivalently, isolate an arbitrarily narrow strip
around $s=1/2$. This generally gives **no operator-norm** jump removal.
Combined with (4),(5), this says that for each fixed $a$ the bounded
matrix $\mathbf U^{-\ell}P_\ell(a)$ has (2)$^a$ as its tracial $L^2$
symbol. Concretely, first choose the finite product at $r$ and the smooth
Schur approximation $L$; the doubled smooth quantization error in
normalized HS norm has limsup bounded by their two truncation errors.
The approximants have operator norm at most $1+o_{a,r,L}(1)$ since
both smooth factors of (3) at that $r$ approximate true unitaries and
the multiplier has norm at most one. For any fixed word, telescoping
its bounded factors therefore passes the word to the product of symbols
in tracial $L^2$ as the truncations are removed. Applying this also
to the adjoint, then taking the trace of the squared difference, proves
$\|\mathbf U^{-\ell}P_\ell(a)-V_N^a\|_{\mathrm{tr},2}\to0$ for every
fixed positive or negative integer. Its first moments give (2)'s limiting
spectral law by trigonometric approximation. The original signed
character differs from $P_\ell(a)$ in HS operator norm by
$E_A=2[(1+2e^{-2.39N})^{\ell-1}-1]=o(1)$, uniformly in $a$;
the bound at smaller $|\tau|$ follows from the same absolute Taylor
majorants used for the literal model. A fixed finite Fourier cutoff,
then the Wiener tail using uniform character norm $\le1+E_A$, proves (1).
Singular-value convergence follows by Hoffman–Wielandt or by traces of
polynomials in $T^*T$ on the common bounded norm range.

## 4. Hard intervals, with the origin averaged

Let $I$ be any circle interval and rotate it by $s$ with uniform
Lebesgue measure. For each bounded Lipschitz singular-value test $h$,
\[
 \int_0^1\left|N^{-2}\sum_i h(s_i(Z_\ell[1_{I+s}]))-
 \big[\mu_\tau(I+s)h(1)+(1-\mu_\tau(I+s))h(0)\big]\right|ds\to0.\tag{6}
\]
Here $\mu_\tau(I+s)$ means the mass of the circle arc under (2).
In particular the *averaged* singular-value law is exactly Bernoulli
of parameter $|I|$ in the limit, at the physical fixed kick. This does
not claim an individual fixed sharp interval has this limit.

Indeed use a smooth Fourier approximation $f$ to $1_I$ in $L^2$, with
$0\le f\le1$. In the translate variable the integer Fourier coefficient
of $Z_\ell[1_{I+s}-f(\cdot-s)]$ is the corresponding scalar Fourier
coefficient multiplied by the original bounded physical character.
Parseval in $s$ gives integrated squared tracial HS error at most
$(1+E_A)^2\|1_I-f\|_2^2$, with no clock, grid-size or Wiener factor.
The scalar limit has the same averaged $L^2$ bound by Fubini, even if
$\mu_\tau$ has atoms. The singular-value Hoffman–Wielandt inequality,
Cauchy–Schwarz and (1) applied to each fixed smooth translate prove
(6) (bounded convergence suffices). Averaging the scalar result uses
$\int\mu_\tau(I+s)ds=|I|$. This is an averaged **geometry interval
origin**, not randomization of the physical operator or an assertion
about the native spectral point process.
