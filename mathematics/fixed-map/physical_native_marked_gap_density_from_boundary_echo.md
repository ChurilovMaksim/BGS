# Actual Floquet gap and eigenstate law marked by the coherent boundary echo

**BGS-TRACE-532 (scoped).**

These are eigenphases and eigenvectors of the **original** fixed-kick
Floquet operator $U_N$, with a specified weight. Let $U_N e_i=e(\theta_i)e_i$
in *any* orthonormal eigenbasis and take the ordinary, numerical-endpoint
unitary $R_{a,N}(\ell)=U_N^{-\ell}E_\ell(a)$ from the [single-copy
boundary law](physical_native_single_echo_boundary_law.md). Write
$b_a(X)=[b(X)e(-\omega\{q_X\})]^a$, $s_a=\int b_a$, $f_a=b_a-s_a$,
$F=S\circ G_\tau$. For the clock-independent infinite boundary unitary
$B^e_{a,N}=B_{a,N}D(-a\omega)$ center by its exact finite scalar,
$D_N=B^e_{a,N}-N^{-1}\operatorname{Tr}(B^e_{a,N})I$. Define the positive
weight on gaps of the unmodified spectrum by
\[
 \nu_{a,N}=N^{-1}\sum_{i,j}|\langle e_i,D_N e_j\rangle|^2
                    \delta_{\theta_j-\theta_i}.                    \tag{1}
\]
All conclusions remain valid for the actual finite $R_{a,N}(\ell)$ in
place of $B^e_{a,N}$ with an additional $O_a(\omega^\ell)$ error, e.g.
exponentially small in a Heisenberg window, since the finite clock
cut has this operator error. The weights, not the Floquet phases,
are altered. The positive measure is invariant under arbitrary choices
inside degenerate eigenspaces after grouping the equal gaps.

## Uniform intervals down to logarithmic resolution

Let the real analytic function $p_a$ have Fourier moments
\[
  \int e(hx)p_a(x)\,dx=r_h:=\int_{\mathbb T^2}\overline{f_a(X)}
                               f_a(F^{-h}X)\,dX,\quad h\in\mathbb Z.
\]
Then $p_a\ge0$, with integral $1-|s_a|^2$, and
\[
       \sup_{\text{circle intervals }I}
       \left|\nu_{a,N}(I)-\int_I p_a(x)\,dx\right|
                       \le C_a/\log(2N).                           \tag{2}
\]
Full and empty intervals are allowed; endpoint conventions change the
answer by at most the same bound. In particular intervals wider than
$1/\log N$ admit the local asymptotic with error small compared with
their width. No unit-spacing, CUE/Sine, or unweighted pair conclusion is
asserted. A fixed interval's analytic density is the native classical power
spectrum of the indicated actual boundary phase, not a random-phase ansatz.

Indeed the harmless single-copy version of (6) in the [two-end clock
proof](physical_native_two_end_dirichlet_clock_mixing.md) applies with
$K_N=\mathbb C^N$, $W=U_N$ and numerical coordinate jump at $q=0$
instead of the doubled centered-difference strip. The window Gram
argument and smooth approximants work verbatim in dimension two. Thus
$|\int e(hx)d\nu_{a,N}-r_h|\le CN^{-\gamma}$ for $|h|\le J=c\log(2N)$,
and $|r_h|\le Ce^{-c'|h|}$, including all derivatives needed for a
nonzero strip of analyticity. The orientation in (1) follows from the
$ij$ matrix element of $U^{-h}D_N U^h$. Fixed moments converge; hence
$p_a$ is nonnegative as a weak limit of positive measures, and has
mass $\int|b_a-s_a|^2=1-|s_a|^2$. No exclusion of exactly coincident
levels in (1) is required.

For the uniform rate let $F_J(x)=J^{-1}|\sum_{k=0}^{J-1}e(kx)|^2$ be
Fejér's positive kernel of mass one. Its convolution with $\nu_{a,N}$
is bounded uniformly, by the absolute sum of the above controlled
moments. As $F_J\ge cJ$ on $|x|\le1/(2J)$, every interval has finite
mass $\nu_{a,N}(I)\le C(|I|+1/J)$. For $Q=\lfloor J/2\rfloor$ take the
positive normalized Jackson kernel $K_Q=F_Q^2/\int F_Q^2$. Its degree
is $<J$ and $\int|x|_c K_Q(x)dx=O(1/J)$, from
$F_Q\le C\min(Q,(Q|x|_c^2)^{-1})$ and $\int F_Q^2\asymp Q$.
The symmetric difference of a translated interval and itself lies in
two arcs of length at most the circular displacement. Thus smoothing
either the finite measure or the bounded-density limit by $K_Q$ costs
$O(1/J)$ on **every** interval, by the positive local mass bound.
The two smoothed tests differ by at most $CN^{-\gamma}(1+\log J)$ by
the Fourier moment estimates and the interval's $O(1/(1+|h|))$ Fourier
coefficients. This proves (2). For $R_{a,N}(\ell)$, Cauchy–Schwarz on
entries of the difference bounds the full variation change of (1) by
$O_a(\omega^\ell)$, since both centered operators have bounded normalized
HS norm. The same proof applies to the doubled angular endpoint test,
where the spectral gaps are differences of two original Floquet gaps;
the primary (1) is explicitly single-copy.

## All degenerate blocks and arbitrary eigenbases

Taking just zero gap and using the single-point mass bound gives
\[
 \frac1N\sum_{\theta}\|P_\theta(B^e_{a,N}-s_a I)P_\theta\|_{\rm HS}^2
                 \le C_a/\log(2N),                                 \tag{3}
\]
where $P_\theta$ are the original full eigenspaces, with no arbitrary
simple-spectrum assumption. Replace the finite scalar by $s_a$ using
the $O(N^{-\gamma})$ estimate on the mean. For the actual relative word
the right side may be increased by $C_a\omega^\ell$. Hence in **every**
Floquet eigenbasis, all but $O_a(N/(\epsilon^2\log N))$ states satisfy
$|\langle e_i,R_{a,N}(\ell)e_i\rangle-s_a|\le\epsilon$ on Heisenberg
arcs, uniformly in the chosen basis. In the numerical endpoint
convention $s_1$ is a certified nonzero literal linear-in-$\tau$
quantity. For all fixed harmonic indices simultaneously this implies
density-one weak convergence of the spectral measures of the relative
unitary $R_{1,N}(\ell)$ **in original Floquet eigenstates** to the
non-Haar $\sigma_\tau$: apply the same proof to $(B^e_{1,N})^a$ (its
quantitative boundary symbol is $b_a$), take finitely many tests first,
then diagonalize a countable dense set. Equivalently for any prescribed
continuous angular test and tolerance the bad fraction tends to zero.
No bound on each individual original eigenvector follows, and (3) is
not a bound on the unweighted multiplicity of the zero gap.

Finally the one-endpoint Bessel bound is uniform in an arbitrary test.
For any fixed finite list of such bounded meters and independently
sampled clocks in separate intervals of lengths $H_j$, a cyclic trace
of the product of their individual Heisenberg translates converges in
mean square to the product of their means with error
$O(\sum_j[1/\log(2N)+1/H_j])$. Telescope by centering one factor at a
time, condition on all the other clocks, and test the lone translated
centered meter against the bounded product of the other factors in
cyclic order. This handles words with each sampled clock occurring
**once**; arbitrary repeated-clock noncommutative moments and a freeness
assertion are not consequences.

## The actual conditional transition probability and a bare calibration

If the mark is used as the prescribed *unitary* relative evolution instead
of subtracting its scalar, the weighted gap probability is exactly
$\nu_{a,N}+|N^{-1}\operatorname{Tr}B^e_{a,N}|^2\delta_0$ for the infinite
boundary unitary (and likewise for the finite actual word). All scalar
cross terms are at zero gap and their sum vanishes by centering. Its
limit is $p_a(x)dx+|s_a|^2\delta_0$, including the tiny nonzero
coherent return mass at the literal pin. In every original eigenbasis,
the phase gap (initial phase minus final phase) after applying the unitary to **individual** eigenstates
has this same weak distribution for a relative-density-one set of states.
Indeed its $h$th conditional moment on state $e_i$ is the diagonal
expectation of $(B^e_{a,N})^*U^{-h}B^e_{a,N}U^h$. For each fixed $h$
this bounded operator has symbol $\overline{b_a}\,b_a\circ F^{-h}$
with the same polynomially controlled smooth approximants: first approximate
the two meters separately, then apply fixed-$h$ Egorov and multiply. The
piecewise Hölder jump now lies on two fixed smooth curves; the nodal
strip and its fixed iterate have area $O_h(\delta)$ by area preservation
and finite distortion. The centered-block proof (3) therefore applies
to this observable too: mean-squared error of each conditional moment
is $O_h(1/\log(2N))$. Conclude by probability normalization, trigonometric
approximation and density-one diagonal selection. We do not claim a
uniform sharp-interval error for each individual eigenstate.

For $a\ne0$ the bare mark symbol has Fourier coefficients only at
$(k,-4a)$, equal there to $(e(-a\omega)-1)/[2\pi i(3a-a\omega-k)]$.
A positive lag $h$ needs $u_h\mid a(D_h-1)$, $D_h=(\lambda^h+\lambda^{-h})/2$;
when this holds the input horizontal index is $-a(D_h-1)/u_h$ and
the output is its negative by $D_h^2-8u_h^2=1$. Consequently
\[
 r_h(0)=1_{u_h\mid a(D_h-1)}
        \frac{(D_h+1)\sin^2(\pi a\omega)}{16\pi^2 a^2} .
\]
There are only $O(1+\log(1+|a|))$ possible lags: the distance from
$|a|\sqrt8$ to an integer is $\gtrsim 1/|a|$ whereas
$|a|(\sqrt8-(D_h-1)/u_h)=O(|a|\omega^h)$. (Rationalize the first
distance using $8a^2-k^2\in\mathbb Z\setminus\{0\}$.) For $a=1$
only $h=1$ survives, since the ratio rises from 2 strictly toward
$2\sqrt2<3$. Thus $r_1(0)=\sin^2(\pi\omega)/(4\pi^2)>0.006$ and the
entire bare density is $1+2r_1(0)\cos(2\pi x)$. At the physical pin,
$|r_1(\tau)-r_1(0)|<10^5|\tau|$: the single-copy uncentered symbol
is $O(1001|\tau|)$ from its bare value by the first-response bounds;
centering adds at most the same. To compare $F^{-1}$ and $S^{-1}$ in
the bare symbol, their max displacement is $\le64|\tau|$, and only an
area $\le128|\tau|$ can cross the numerical-coordinate jump. Away from
it the ordinary phase gradient is bounded by $2\pi(3+4+\omega)$. This
certifies genuine nonflatness of the marked gap density already in its
first character; it says nothing about an unweighted small-spacing law.
