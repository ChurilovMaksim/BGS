# An optimal binary shift tests marked gaps of the unmodified Floquet spectrum

**BGS-TRACE-538 (scoped).**

Let $N\ge3$ be **any odd dimension**, $U=e^{iN\tau A_N}M_N$ the actual
[fixed model](fixed_map_path_model.md), $\tau=10^{-80}$, and define the
single native coordinate operation
\[
   (B\psi)(x)=s((x-2)/N)\,\psi(x-4),\qquad
       s(q)=\operatorname{sgn}\cos(4\pi q).                         \tag{1}
\]
All indices are cyclic. No zero of this sign lies on an odd grid; the
half-shift $x-2$ is the actual midpoint of the four-site translation.
There is no modified Floquet quantization, mask randomness, time average,
semiclassical approximation, or large-$N$ condition in the following
fixed-pin test. The register operation (1) is unitary and traceless.
With $Ue_i=e(\theta_i)e_i$, $e(q)=\exp(2\pi iq)$, define the probability
\[
   \rho_N=N^{-1}\sum_{i,j}|\langle e_j,B e_i\rangle|^2
                         \delta_{\theta_i-\theta_j}.                \tag{2}
\]
This is the actual phase change (initial minus final) after applying the
specified operation to a uniformly chosen Floquet eigenstate; whole
atoms are basis-independent even at degeneracies. Its first character
has the exact dimension-uniform enclosure
\[
 \left|\int e(x)d\rho_N(x)-\frac1{N^2\sin^2(\pi/(2N))}\right|
            < 5000|\tau| .                                         \tag{3}
\]
Hence its cosine expectation is $>4/\pi^2-5\cdot10^{-77}>0.40528$
at **every** odd $N\ge3$. At $N=7$ the kick generator is scalar and
(3) is an exact equality without error. The baseline Haar *angle*
probability has zero such expectation. This tests a specified
transition-weighted difference of actual eigenphases. It does not
contradict CUE/Sine₂ of the unweighted eigenphases or evaluate their
spacing correlations. At the macroscopic one-step scale a trace-zero
marked autocorrelation for a Haar-distributed **entire unitary** has
zero ensemble mean by Haar twirling, a substantially stronger comparator
than an eigenphase-only prediction.

## Exact finite optimizer at zero kick

For an arbitrary cyclic mask $|s_x|=1$ use the same midpoint rule
$B_s\psi(x)=s_{x-2}\psi(x-4)$ and
$\widehat s_k=N^{-1}\sum_x s_xe(-kx/N)$. In the genuine ordinary-half
Weyl notation $W_{k,l}\psi(x)=e(k(x+l/2)/N)\psi(x+l)$,
\[
      B_s=\sum_{k\bmod N}\widehat s_k W_{k,-4},\qquad
      N^{-1}\operatorname{Tr}(B_s^*M^{-1}B_s M)
                    =\overline{\widehat s_2}\,\widehat s_{-2}.      \tag{4}
\]
In fact the exact inverse frequency matrix is
$T^{-1}=\left(\begin{smallmatrix}3&-2\\-4&3\end{smallmatrix}\right)$.
The output second frequency $-4k-12$ is $-4\bmod N$ exactly for
$k=-2\bmod N$ since $N$ is odd; use the lift $(-2,-4)\mapsto(2,-4)$
with no half-phase sign. Changing the first label by $N$ at second
label $-4$ also gives no sign. This proves (4) including composites. As a separate direct check from the native coordinate kernel, if $Q(z,x)=3z^2-2zx+3x^2$, then $Q(z-4,x-4)-Q(z,x)=-16(z+x)+64$. Multiplication by $-8^{-1}$ gives exactly $2(z-2)+2(x-2)\pmod N$ in the raw doubled sum, the same factored DFT.

For fixed unit phases rotating the two coefficients,
\[
 |\widehat s_2|+|\widehat s_{-2}|
 \le\frac2N\max_\phi\sum_x |\cos(4\pi x/N+\phi)|.
\]
The sum is even and $\pi/N$ periodic by $\gcd(4,N)=1$. Its signs are
fixed for $|\phi|<\pi/(2N)$ (the nearest phase giving a zero), so on
this interval it is its value at zero times $\cos\phi$ by evenness.
It is maximized at zero. The actual binary (1) has equal real positive
$\widehat s_{\pm2}$ and attains this triangle bound. Permute $x$ by
$2x$ and sum the centered positive arc $|2x|_N\le\lfloor N/4\rfloor$:
\[
 \widehat s_2=\frac2N\frac{\sin((2\lfloor N/4\rfloor+1)\pi/N)}
                              {\sin(\pi/N)}
        =\frac1{N\sin(\pi/(2N))}.
\]
Arithmetic–geometric mean proves that the center of (3) is the **exact
largest possible modulus** of (4) over *all* unimodular masks on that
grid. There is no assumption that a sign-aligned mask maximizes the
nonzero-kick objective over an unrestricted set of rough masks.

## Uniform original-operator perturbation: trace norm, not operator norm

Let $V(s)=\sum_x|s_{x+1}-s_x|$ be cyclic total variation. In the native
midpoint formula $A_N=\sum_{l=-1}^1 a_l((x+l/2)/N)S_l$, $S_l\psi(x)=\psi(x+l)$;
$a_l$ are the momentum Fourier coefficients of the single fixed $g$.
Write the $l$th band of $[A_N,B_s]$ as a weighted $(l-4)$-site shift.
Its coefficient is
\[
 a_l((x+l/2)/N)s_{x+l-2}-s_{x-2}a_l((x-4+l/2)/N).
\]
The trace norm of a weighted cyclic shift is exactly the sum of absolute
weights. By the triangle inequality and periodic mean value,
\[
 \|[A_N,B_s]\|_1\le\sum_{l=-1}^1
       \big(4\|a_l'\|_\infty+|l|\|a_l\|_\infty V(s)\big)
 \le4800+4V(s).                                                     \tag{5}
\]
Here $\|a_l'\|\le\|g_q\|<400$ by FM-001 and $\|a_l\|\le\|g\|<2$
by the explicit generator. For (1), $V(s)\le8$ on every grid: only
four jumps of height two occur around the full circle. For real $\tau$,
unitary Duhamel gives $\|e^{-iN\tau A}B_s e^{iN\tau A}-B_s\|_1
\le N|\tau|\|[A,B_s]\|_1$. Dualize the trace against the unitary
$M B_s^* M^{-1}$ and divide by $N$. The cancellation of $N$ proves
(3), including dimensions arbitrarily larger than $1/|\tau|$. The
bound also shows the *optimal value* among all masks with $V(s)\le8$
differs from the displayed bare optimum by less than $5000|\tau|$
(the binary is admissible and every such mask satisfies the upper
bound). For larger fixed total variation use (5); no uniform variation
bound is claimed over all possible rough masks.

## Actual long-dimensional transition laws, not just one moment

The symbol of the unitary (1) is $a(q,p)=s(q)e(-4p)$, of modulus one
and zero integral. Apply the [marked gap and eigenstate argument](physical_native_marked_gap_density_from_boundary_echo.md) directly to it:
there is a nonnegative real analytic density $p_\tau$ of mass one,
with moments
$r_h=\int\overline{a(X)}a(F^{-h}X)dX$ for the genuine $F=S\circ G_\tau$,
and $\sup_I|\rho_N(I)-\int_I p_\tau|=O(1/\log N)$ on circle intervals.
To check the symbol premise without interpreting a discontinuous
quantization in operator norm, smooth the four spatial jumps in strips
of width $\delta$: the sampled normalized HS error is
$O(\sqrt{\delta+1/N})$ and fixed smooth seminorms grow polynomially
in $1/\delta$. The centered shift is exactly a single smooth Weyl
mode. The smooth approximant of its midpoint-grid product is a genuine
ordinary torus quantization up to negligible grid aliases (equivalently
apply the smooth product rule to position multiplication followed by
the shift, whose center differs by $2/N$). These are the hypotheses
of the short Egorov, positive-window, and area mixing proof. No spatial
sign cut changes the dynamics $U_N$ being measured.

In fact for a set of relative density one in **every** orthonormal
Floquet eigenbasis, the probabilities
$\rho_{i,N}=\sum_j|\langle e_j,B e_i\rangle|^2\delta_{\theta_i-\theta_j}$
from individual eigenstates converge weakly to the same $p_\tau(x)dx$.
For fixed $h$ their $h$th moment is the diagonal expectation of
$A_{h,N}=B^*U^{-h}BU^h$ in $e_i$. This uniformly bounded operator has
symbol $a_h=\bar a\,a\circ F^{-h}$, with finitely many smooth seam
curves for fixed $h$. Smooth the factors first; the $O(\sqrt{\delta+1/N})$
tracial bound is preserved by the exact unitaries $U^{\pm h}$.
Fixed-time Egorov then gives the same polynomially controlled smooth
approximation as for the original meter. Classically the bounded
symbol is piecewise Hölder; the union of its input and fixed iterate
seam strips has area $O_h(\delta)$ by smooth area preservation and
bounded distortion at fixed $h$. The centered short-time Bessel/zero-gap
estimate therefore gives, uniformly over all choices of Floquet eigenbasis,
\[
 \frac1N\sum_i\left|\int e(hx)d\rho_{i,N}(x)-r_h\right|^2
                  \le C_h/\log(2N).                                \tag{6}
\]
Trigonometric approximation and probability normalization prove the
density-one statement, first for any finite list of tests then by
countable diagonal extraction. This need not hold for *every* individual
eigenstate; the rate for a single fixed harmonic is not a microscopic
individual-state spacing estimate.

There is an exact continuum bare calibration. More generally, for
$a(q,p)=s(q)e(-4p)$ and arbitrary unimodular position mask, the only
possible positive lag has to obey $k=(1-D_h)/u_h$ for an integer $k$,
where $D_h=(\lambda^h+\lambda^{-h})/2$, $u_h=(\lambda^h-\lambda^{-h})/(\lambda-\lambda^{-1})$.
This is from $T^{-h}(k,-4)$ having second component $-4$. The ratio
$(D_h-1)/u_h=2\sqrt2\tanh(h\log\lambda/2)$ is $2$ at $h=1$ and
strictly between $2$ and $2\sqrt2<3$ thereafter. Thus $r_h^0=0$ for
$h\ge2$, and $r_1^0=\overline{\widehat s_2}\widehat s_{-2}$. The
binary mask gives precisely
\[
              p_0(x)=1+\frac8{\pi^2}\cos(2\pi x).
\]
At the literal nonzero coupling the first harmonic differs in modulus
from $4/\pi^2$ by $<5000|\tau|$ by (3) and the limiting theorem.
Alternatively the displacement of $F^{-1}$ from $S^{-1}$ is $\le64|\tau|$
in maximum norm; a binary seam crossing has area at most $512|\tau|$,
and the smooth $p$ phase costs at most $512\pi|\tau|$. This improves
the first-harmonic continuum error to $3000|\tau|$. No uniform bound
on *all* nonzero-coupling high harmonics by their bare values is used.
