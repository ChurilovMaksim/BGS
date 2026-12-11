# A growing dimension changes the necessary mesh scale for moments

**BGS-TRACE-571 (scoped).**

This note concerns the original literal physical coupling
\(\tau=10^{-80}\), the genuine compatible grid \(\Theta_m\), and
arbitrarily late dimension-dependent clocks. It is not a claim that
the following obstructing clocks can be put in a Heisenberg band.
It distinguishes bounded weak local tests from unbounded trace and
factorial moments.

Let \(\lambda=3+2\sqrt2\) and let \(K_N>0\) be any sequence for odd
\(N\to\infty\). Given **any** sequence of lower clock thresholds,
there is a clock \(m_N\) above them and a nonempty square \(I_N\)
centered at the exact pinned twist, of side
\[
                            w_N=K_N\lambda^{-m_N/2}\le1,
\]
such that the true conditional moments of the original compatible
returns satisfy, for each fixed integer \(s\ge1\),
\[
 \mathbb{E}_{\theta\in\Theta_{m_N}\cap I_N}
      |\operatorname{Tr}V_{\theta,m_N}|^{2s}
                \ \ge\ \frac{c_s N^{2s}}{(1+K_N)^2}.               \tag{1}
\]
The conditional process below uses an independent uniform spectral
origin and unfolding by \(N\). For each fixed \(r\ge2\) there is one
nonnegative smooth compactly supported product test of factorial
order \(r\), independent of \(N,K_N,m_N\), with conditional expectation
\[
              \ge \frac{c_r (N)_r}{N(1+K_N)^2}.                   \tag{2}
\]
Here \((N)_r=N(N-1)\cdots(N-r+1)\) counts different level labels
even if their points were to coincide. Both bounds occur at the
same clock choices and do not involve an external kick.

Thus uniformly bounded all-late-clock first energy for every
permitted centered square requires \(K_N\) at least of order \(N\);
\(K_N=o(N)\) gives divergence along the constructed clocks.
For all-late-clock convergence of **all fixed factorial orders**,
polynomial \(K_N\) is not sufficient: necessarily
\[
                        K_N/N^a\longrightarrow\infty
                        \quad\text{for every fixed }a>0.           \tag{3}
\]
This is a necessary statement for factorial moment convergence
uniform over the stated choices of clocks and square widths;
it does not assert necessity of (3) for weak local convergence
using bounded tests. In particular it does not contradict the
fixed-dimensional [sharp conjugacy-class mesh theorem](physical_native_optimal_conditional_twist_mesh.md),
which has fixed \(N\) outside the clock limit, or the
[positive Heisenberg conditional first energy theorem](physical_native_literal_first_energy_near_mesh.md)
with its expressly stronger resolution condition.

## Arbitrarily late genuine recurrence and grid packing

At the pin \(\theta=0\) the true compatible return is \(U_N^m\) up
to common phase by the literal comb identity. Write its one-step
eigenangles in turns as \(\phi_j\). Pick a prescribed integer \(T_N\)
above the lower-clock threshold and large enough that
\(K_N\lambda^{-T_N/2}\le1\). Apply simultaneous Dirichlet approximation
to \(T_N(\phi_j-\phi_1)\), \(2\le j\le N\), with accuracy \(N^{-3}\):
partition the unit cube in these \(N-1\) coordinates into cubes of side
\(N^{-3}\); among \(N^{3(N-1)}+1\) successive multiples, two lie in the
same cube. Their nonzero difference \(q_N\), and \(m_N=T_Nq_N\),
give
\[
 \max_j\|m_N(\phi_j-\phi_1)\|_{\mathbb T}\le N^{-3},\qquad
                  T_N\le m_N\le T_N N^{3(N-1)} .                  \tag{4}
\]
No scale such as \(m_N\asymp N\) follows. The argument allows every
prescribed lower bound, even one depending on other effective
finite-dimensional mixing thresholds.

The actual grid has \(D_m=|\det(R^m-I)|\asymp\lambda^m\).
Its distinct points are separated by \(c/\sqrt{D_m}\).
Indeed for a nonzero centered torus difference \(x\) of compatible
points, \(k=(R^m-I)x\) is a nonzero integer vector. The quadratic
\(q_R(z)=\det(z,Rz)\) is nonzero at every nonzero integer vector,
since \(R\) has no rational eigenline. Commutation gives
\(q_R(k)=\det(R^m-I)q_R(x)\), whence
\(1\le D_m C\|x\|^2\). Ordinary disk packing in a bounded number
of local torus charts proves
\[
         1\le\#(\Theta_m\cap I_N)\le C(1+K_N)^2.                   \tag{5}
\]
The lower bound merely uses the exact pin in the centered box.
For \(K_N\to\infty\) one may instead use the relative interval
brackets and the true dual-mesh cutoff of the sharp mesh theorem to
obtain \(\#(\Theta_m\cap I_N)=(1+o(1))K_N^2\) as both \(m\to\infty\)
and the stated width is feasible. This refinement is not needed for
(1)–(3).

## A positive exceptional fiber cannot be canceled

Remove the common phase in (4). The real part of each of the \(N\)
eigenvalues at the pin is at least \(\cos(2\pi/N^3)\); hence
\[
             |\operatorname{Tr}V_{0,m_N}|^{2s}
                          \ge N^{2s}\cos(2\pi/N^3)^{2s}.
\]
All summands defining the conditional trace moment are nonnegative.
Keeping the pin alone and using (5) proves (1).

For factorial tests choose \(f\in C^\infty_c(\mathbb R)\), \(f\ge0\),
equal to one on \([-1/8,1/8]\), and use
\(F(x_1,\ldots,x_r)=\prod_i f(x_i)\) on the distinct-label periodic
unfolded levels. At the pinned return choose the independent origin
within \(1/(32N)\) turns of the reference phase in (4). Its exact
probability is \(1/(16N)\). At that origin every pinned phase has an
unfolded copy inside \([-1/8,1/8]\) for all sufficiently large \(N\):
the scaled displacement is at most \(1/32+N^{-2}\).
Thus the pinned expectation of the nonnegative factorial score is at
least \((N)_r/(16N)\). Keeping this one term in the genuine
conditional mixture gives (2). The corresponding Sine\(_2\)
factorial moment is finite (its correlation determinant is bounded
by one by the Gram/Hadamard bound). If \(K_N/N^a\) remains bounded
along any subsequence, choose an integer \(r>2a+1\).
Then (2) diverges on that subsequence along the chosen late clocks,
proving (3). The same proof applies to any fixed target process with
finite factorial expectation for the chosen test.

## A bounded number of twists also prevents a uniform weak law

There is a weaker necessary scale even for bounded local tests:
under the same all-late-clock uniformity, weak Sine\(_2\) would
require \(K_N\to\infty\). If \(K_N\) stays bounded along a subsequence,
(5) gives one finite upper bound \(M\) on the number of compatible
points in the constructed pin squares. At the pin and at the late
clock (4), for every fixed unfolded interval of length \(L\) the
probability of no point tends to one: the interval can meet the
whole cluster only for an origin set of length \(O(L/N+N^{-3})\)
on the circle. Hence the conditional void probability has liminf
at least \(1/M\). For Sine\(_2\) the variance of the count in this
interval is at most its mean \(L\), by the determinantal two-point
formula. Its void probability is at most \(1/L\) by Chebyshev;
choose \(L>2M\). The interval endpoints have zero Sine\(_2\) intensity,
so the void event is a continuity test for weak point-process
convergence. This gives a contradiction on that subsequence.
It does not exclude weak convergence when \(K_N\) diverges slowly.

**Boundary.** Exceptional mass \(1/\#(\Theta_m\cap I_N)\) tends
to zero if the number of tested twists grows. The lower bounds are
possible because the observable at that mass grows with \(N\).
They give no matching lower bound for a bounded Laplace functional,
for the fraction of typical twists, or for the original pinned
Sine\(_2\) question at \(m\asymp N\).
