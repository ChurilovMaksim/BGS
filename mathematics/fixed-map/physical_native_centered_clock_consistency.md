# Full centered Weyl data force the physical clock band

**BGS-TRACE-689.**
The original unitary is \(U=U_N\) at the literal kick and zero boundary
phase. Let \(N\to\infty\) through odd integers and
\(I_N=[5N/4,7N/4]\cap\mathbb Z\), \(M=|I_N|\asymp N\).
All traces below are unnormalized unless marked
\(\tau_N=\operatorname{Tr}/N\). Put \(\|A\|_\tau^2=\tau_N(A^*A)\) and
\(\Pi A=A-\tau_N(A)I\). The comparator \(V=V_N\) may be **any one**
unitary of dimension N; its powers must use that same V over the
whole clock interval. Neither one-step knowledge of V nor an assumed
pair correlation or microscopic multiplicity bound is required.

## C1. A direct stability theorem for two unitary clocks

Set
\[
 b=M^{-1}\sum_{m\in I_N}\|\Pi(V^m-U^m)\|_\tau^2,\quad
 d=M^{-1}\sum_{m\in I_N}\|V^m-U^m\|_\tau^2,\quad
 s=M^{-1}\sum_{m\in I_N}|\tau_N(V^m-U^m)|^2 .
\]
Thus \(d=b+s\). Write \(\kappa_N\) for the largest fraction of the
reference eigenangles (in turns) in any arc of length \(1/N\).
With a constant independent of V one has
\[
  \boxed{\quad d\le C b,\qquad
          s\le C b\left(\kappa_N+b\right).\quad}                    \tag{C1}
\]
The physical bound is \(\kappa_N=O(1/\log N)\). More generally (C1)
holds for any sequence of reference unitaries with \(\kappa_N=o(1)\).
Writing \(S=M b\), the total scalar error bound is
\(M s\le C(\kappa_N+S/N)S\), independent of the size of the
actual plateau energy.
In particular a **total** squared centered error \(M b=o(\log N)\)
gives \(M s=o(1)\). For \(M b=O(1)\) the stronger \(M s=O(1/\log N)\)
holds. These estimates concern compatible whole powers, not arbitrary
approximations to each centered matrix.
For any bounded nonnegative band weights w let
\[
  V_N(A)=\sum_{m\in I_N}w(m/N)|\tau_N(A^m)|^2.
\]
Then \(|\sqrt{V_N(V)}-\sqrt{V_N(U)}|\le\sqrt{\|w\|_\infty M s}\).
In particular two different finite plateau limits cannot occur when
\(M b=o(\log N)\). No estimate of either limit is implicit.

### Proof of (C1)

Write \(e(t)=e^{2\pi i t}\), with \(\|t\|\) distance to \(\mathbb Z\).
Choose orthonormal eigenbases \(u_i,v_j\), with eigenvalues \(e(x_i)\),
\(e(y_j)\) of U,V, respectively, and define the probability weights
\[
 \pi_{ij}=|\langle u_i,v_j\rangle|^2/N,\quad
 \Delta_{ij}\in[-1/2,1/2),\quad \Delta_{ij}=y_j-x_i\bmod1 .
\]
Both index marginals equal \(1/N\), including in the presence of
multiplicities. Direct expansion gives
\[
 \|V^m-U^m\|_\tau^2=\sum_{ij}\pi_{ij}|e(m\Delta_{ij})-1|^2,\qquad
 \tau_N(V^m-U^m)=\sum_{ij}\pi_{ij}e(mx_i)(e(m\Delta_{ij})-1).         \tag{C2}
\]
Uniformly for \(|t|\le1/2\),
\[
 \frac1M\sum_{m\in I_N}|e(mt)-1|^2\asymp\min(1,N^2t^2).
\]
For \(N|t|\le1/8\) use the linear sine bounds, for
\(1/8\le N|t|\le10\) the uniform Riemann sum for the strictly positive
continuous integral of \(|e(ru)-1|^2\) over \(5/4\le r\le7/4\)
with \(u=N|t|\), and for \(N|t|\ge10\) the geometric sum bound
\(|\sum_{m\in I_N} e(mt)|\le1/(2\|t\|)\). Thus
\[
  \mathbb E_\pi\min(1,N^2\Delta^2)\le C d.                          \tag{C3}
\]

Only the reference spectral measure \(\mu=N^{-1}\sum_i\delta_{x_i}\)
needs an occupancy estimate. Each arc of length \(1/N\) has mass
\(\le C/\log N\). Indeed by [TRACE-113, (1)](fixed_kick_uniform_trace_bound.md)
\(|\operatorname{Tr}U^l|\le C a^l\) for all \(l\ge1\) and some
fixed \(a>1\). Take an integer \(J\asymp\log N\) with \(a^J\le\sqrt N\).
The Fejér kernel
\(F_J(t)=J^{-1}|\sum_{j=0}^{J-1}e(jt)|^2\) has convolution with
\(\mu\) bounded by \(1+2N^{-1}\sum_{l<J,l\ge1}C a^l=O(1)\),
and is \(\ge c J\) within \(1/(2J)\) of zero. This proves the claim.

For any finite positive measure \(\nu\) with \(1/N\)-arc mass
\(\le R\) and complex coefficients f on its atoms,
\[
 \sum_{m\in I_N}\left|\int e(mx)f(x)\,d\nu(x)\right|^2
                 \le C N R\int |f|^2 d\nu.                          \tag{C4}
\]
More generally use any finite list of weighted points, allowing
different f on coincident points. Take \(Q=4N\); its Fejér Fourier
weights \(1-|m|/Q\) are at least \(1/2\) on the band.
The kernel \(F_Q(t)\le C N(1+N\|t\|)^{-2}\) has each row integral
\(\le C N R\) by summing \(1/N\)-shells in both directions. Expand the
Fejér average and use \(2|f(x)f(y)|\le |f(x)|^2+|f(y)|^2\).
In particular (C4) applied to \(\mu\) gives
\(M^{-1}\sum_{m\in I_N}|\tau_N(U^m)|^2\le C\kappa_N\).

Split (C2) at \(|\Delta|\le1/N\). The remaining mass
\(\delta=\Pr_\pi(|\Delta|>1/N)\) is \(\le C d\) by (C3), so its
contribution has modulus \(\le2\delta\) at every clock and total square
\(\le4M\delta^2\). On the near part use
\[
 e(mx)(e(m\Delta)-1)
        = 2\pi i\,(m/N)\int_0^1 e(m(x+t\Delta))\,N\Delta\,dt .
\]
For every t the images of the near weights at \(x_i+t\Delta_{ij}\)
have \(1/N\)-arc mass at most \(3\kappa_N\): enlarge the arc by \(1/N\)
on both sides and use the U marginal. Apply Cauchy in t and (C4) to
the weights \(\pi_{ij}\) with \(f_{ij}=N\Delta_{ij}\) on this near
part, using (C3). Its total square is at most \(C N d\kappa_N\).
Consequently \(s\le C_1 d(\kappa_N+d)\).

To absorb the d on the right, the fact that both sequences consist
of unitaries matters. At each m,
\[
 \left||\tau_N(V^m)|^2-|\tau_N(U^m)|^2\right|
   =\left|\|\Pi V^m\|_\tau^2-\|\Pi U^m\|_\tau^2\right|
   \le 2\|\Pi(V^m-U^m)\|_\tau .
\]
Hence \(d=b+s\le b+C\kappa_N+4\sqrt b\). Fix \(b_0>0\) small
in terms of \(C_1\). If \(b\le b_0\) and N is sufficiently large,
then \(C_1(\kappa_N+d)\le1/2\), so \(d\le2b\). If \(b>b_0\), use
\(d\le4\le4b/b_0\). Substitution proves (C1).

## C2. The actual one-insertion frame on **all** centered Weyl modes

Let
\[
 \mathcal L_N=\{-(N-1)/2,\ldots,(N-1)/2\}^2,\quad
 L=S^{-1},\quad T=S^t,\quad G_m=\operatorname{Fix}(L^m).
\]
For \(n\in\mathcal L_N\) let \(\beta_X^n\) be the actual displaced
closure coefficient in [the macroscopic chord formula, (O1)–(O2)](physical_native_raw_macroscopic_chord.md),
with the common trace scalar fixed so that
\(\sum_X\beta_X^n=\operatorname{Tr}(U^m W_n)\).
In particular \(\beta_X^0=\beta_X\). These are not just pointwise
Fourier multipliers on the ordinary periodic coefficients; (O2)'s
additional phase and transverse ratio are retained. The centered
representatives are fixed **before** indexing the sectors.

For \(m\in I_N\) we claim
\[
 \boxed{\quad\left|\sum_X\beta_X^n\overline{\beta_X^{n'}}
                          -{\bf1}_{n=n'}\right|\le C e^{-9.2m}
                  \quad(n,n'\in\mathcal L_N).\quad}                  \tag{C5}
\]
In particular the operator norm of the Gram error is bounded by
\(C N^2 e^{-9.2m}=O(e^{-9m})\) by a row sum.

**Exact Fourier and supertrace argument.** By
[the inserted comb identity, (R6)](physical_native_raw_synchronized_analytic.md)
and [the chord proof, §O3](physical_native_raw_macroscopic_chord.md),
the Fourier transform on \(G_m\) of each inserted vector is the
corresponding fibre trace \(\operatorname{Tr}(R_\theta W_n^\theta)\)
up to a unit scalar common to n, where \(R_\theta\) is the compatible
m-step return. This follows also by linearity in the single inserted
operator in (R6). Thus the left Gram entry is the uniform average over
all return characters of
\[
 \operatorname{Tr}(R_\theta W_n^\theta)
                  \overline{\operatorname{Tr}(R_\theta W_{n'}^\theta)}.
\]
No factor of N occurs. This product is the ordinary supertrace on
the N-by-N matrix space of the map
\[
       A\longmapsto W_n^\theta R_\theta A R_\theta^*(W_{n'}^\theta)^*.
                                                                    \tag{C6}
\]
Indeed the supertrace of \(A\mapsto C A D^*\) equals
\(\operatorname{Tr}(C)\overline{\operatorname{Tr}(D)}\).

Use [TRACE-502's exact fibre dictionary](physical_native_bloch_near_grid_energy.md).
For clarity, the comb parameter \(\theta=(\alpha,\delta_0)\) used in
(O7) corresponds to the central character
\(\vartheta=(\delta_0,-\alpha)\): the central multiplier for integer w
is \((-1)^{N w_1w_2}e(\vartheta\cdot w)\).
The compatible \(\vartheta\) range once over
\(\ker((T^m-I)^t)\) on the torus. Indeed \((L^m)^t\theta=\theta\)
and the coordinate change intertwines \(L^t\) with \(S=T^t\) by
the determinant-one identity. The actual carrier on a return fibre is
\(W_n^\theta=\pi_\vartheta(E_n)=e(\vartheta\cdot n/N)W_n\)
in the periodic gauge, **not** the twist-independent matrix \(W_n\).
In fact (R6)'s comb has \(v_{j+N}=e(-\alpha)v_j\).
Writing \(v_j=e(-\alpha j/N)\widetilde v_j\) with periodic
\(\widetilde v\), the sampled midpoint Weyl with \(n=(k,l)\)
has precisely the extra multiplier \(e((k\delta_0-l\alpha)/N)\).
This is also the carrier of (O2) before the Fourier average, by
the inserted plane identity, not a phase to discard.
On the integer cover the one-step
adjoint is the exact Weyl–Lie transfer of
[TRACE-500, (2)](physical_native_weyl_small_deck_classes.md).

Compute (C6) in the orthonormal ordinary Weyl basis on that fibre.
Start with centered label v. An ordered lifted history ends before
the two exterior multipliers at label \(v_m\); after them its label is
\(v_m+n-n'\). The term contributes only for
\(v_m+n-n'=v+Nw\). The two Weyl product phases are independent of
the central character, since the integer generators themselves are
used in this fibre. The diagonal reduction has the ordinary alias
sign times \(e(\vartheta\cdot w)\). Averaging therefore keeps just
\(w\in(T^m-I)\mathbb Z^2\). When \(w=(T^m-I)l\), replace the start by
\(v_0=v-Nl\); the whole lifted path shifts at time j by \(-NT^j l\).
The endpoint now satisfies \(v_m^{\rm new}=v_0+n'-n\).
Every sine modulus is unchanged by the integer multiples of N, while
the two exterior insertion phases and the diagonal alias sign have
modulus one. Thus this rebasing bounds the absolute contribution by
the corresponding history on the integer cover, with no assertion
that the extra signs separately equal one. It is unique since
\(T^m-I\) is nonsingular. These facts use the ordinary signs and
absolute ordered-history convention of
[TRACE-496, (2)–(4)](physical_native_weyl_null_deck_class.md).
At fixed N,m the expansion and grouping are absolutely convergent.
The input identity has no nontrivial insertions and contributes just
\({\bf1}_{n=n'}\); here the centered choice guarantees that two different
labels cannot differ by \(N\mathbb Z^2\).

**Uniform arithmetic bound.** With
\(u(v)=v_1+v_2/\sqrt2,\ s_0(v)=v_1-v_2/\sqrt2\) and
\(h(v)=\exp[8(|s_0(v)|-|u(v)|)]\), the absolute one-step weighted
column bound [TRACE-501, (2)](physical_native_weyl_deck_eighty_percent.md)
is \(e^{-22}e^{-\|v\|_\infty/10}\) at every nonidentity input.
These histories never enter the identity residue. Iterating and
undoing endpoint weights for \(D=n'-n\) costs at most
\[
 h(v_0)/h(v_0+D)
   \le e^{8(|s_0(D)|+|u(D)|)}
   = e^{16\max(|D_1|,|D_2|/\sqrt2)}\le e^{16(N-1)} .
\]
In particular a bound with exponent \(8\max(|s_0(D)|,|u(D)|)\)
would not suffice as an explanation of the endpoint estimate.
Summing the initial columns with the retained first factor gives
\[
 \sum_{v_0\notin N\mathbb Z^2}
   \sum_{\text{histories }v_m=v_0+D}|\text{weight}|
   \le \Big(\sum_{v\ne0} e^{-\|v\|_\infty/10}\Big)
                       e^{-22m+16(N-1)}\le C e^{-9.2m}.
\]
This proves (C5), without an assumption about the signed plateau.
The proof uses the one-step estimate itself, not just the published
large radius for deck **multiples** of N.

## C3. Consequence for one shared phase array per clock

For \(m\in I_N\), let \(g_m:G_m\to\mathbb C\). Suppose the full
centered readout of one unitary V is represented as
\[
 \operatorname{Tr}((V^m-U^m)W_n)
      =\sum_{X\in G_m}\beta_X^n g_m(X)+r_{m,n}
      \qquad(n\in\mathcal L_N\setminus\{0\}).                        \tag{C7}
\]
There is **no** condition on the scalar channel \(n=0\).
The same \(g_m\) must work for all the indicated insertions at that
clock; the array may vary by clock. For a common phase retuning take
\(g_m=e^{i\theta_m}-1\), but neither small angles, cyclicity nor
phase-only form is needed. Set
\[
  E_m^2=\sum_{X\in G_m}|g_m(X)|^2,\qquad
  \mathcal E^2=M^{-1}\sum_{m\in I_N}E_m^2,\qquad
  \mathcal R^2=N^{-2}\sum_{m\in I_N}\sum_{n\ne0}|r_{m,n}|^2 .
\]
Here the sum over roots is **not** divided by \(|G_m|\).
By the operator-norm bound in (C5) and Weyl Parseval,
\[
  (M b)^{1/2}
        \le (1+O(e^{-c N}))\,\frac{\sqrt M}{N}\mathcal E+\mathcal R.
                                                                    \tag{C8}
\]
Indeed \(\sum_{n\ne0}|\operatorname{Tr}(A W_n)|^2=N^2\|\Pi A\|_\tau^2\).
In particular
\[
 \mathcal E^2=o(N\log N),\qquad \mathcal R^2=o(\log N)
       \quad\Longrightarrow\quad
 \sum_{m\in I_N}|\tau_N(V^m-U^m)|^2=o(1).                            \tag{C9}
\]
At \(\mathcal E^2=O(N),\ \mathcal R^2=O(1)\) the right-hand side is
\(O(1/\log N)\). Conversely a fixed positive difference between
the two square roots of weighted band energies, with
\(\mathcal R^2=o(\log N)\), requires
\(\mathcal E^2\ge c N\log N\) on that subsequence.
The proof is (C8), then (C1).

This is a genuine cross-clock obstruction to extending independent
phase retunings of the scalar into all the displaced Weyl sectors
with a **single** new unitary. It is not a statement that every
physical perturbation would keep the displaced ratios \(\beta_X^n/\beta_X\)
unchanged. Nor can (C7) be inferred from equality of centered local
packet fields or from the intensities of the inserted moments.

## C4. Optional improvement for phases: the real factor one half

In the same full grid one also has
\[
             \sup_{n,n'}\left|\sum_X\beta_X^n\beta_X^{n'}\right|
                             \le C e^{-c m}.                        \tag{C10}
\]
Here both insertions are **unconjugated**. In [§§O2–O3](physical_native_raw_macroscopic_chord.md)
the ratios in (O2) have the form of a bounded ordinary Wiener
multiplier times \(e(n\cdot HX)\) and the exponential of i times
a real function of \(\mathcal A_{1/100}\)-norm \(O(N)\), using
the bounded weighted extension of the displaced critical value.
The carrier \(H=\mathrm{id}+u\) has \(u\) uniformly bounded in
that same weighted norm. Consequently
\(\|\beta^n/\beta\|_{\mathcal A(G_m)}\le C(1+N)^C\), uniformly.
For completeness, truncate a real function of weighted norm \(O(N)\)
at radius \((1+N)^{100}\); its tail has bounded ordinary Wiener norm.
The exponential of i times the real low polynomial has \(H^2\) norm
at most a fixed power of N by direct differentiation, hence ordinary
Wiener norm at most a fixed power by Cauchy and
\(\sum_{k\in\mathbb Z^2}(1+|k|^2)^{-2}<\infty\). Use a symmetric
cutoff and take real parts if necessary before exponentiating.
Restriction does not increase the norm.

The exact [TRACE-625, (W4)–(W6)](physical_native_exact_wiener_sector_harmonics.md)
comparison at N and \(2N\) yields, up to a common unit scalar,
\[
       \beta_X^2=\lambda^{-m/2} b^{\rm plane}_{2N,m}(X)
                                   \exp(2A_{N,m}-A_{2N,m})(X).
\]
The norm of the exponent is at most \(.001m+O(1)\), and the all-character
bound [TRACE-624, (A5)](physical_native_actual_phase_encounter_array.md)
for the plane coefficient is \(2N\), including its even dimension.
Multiplying by the preceding two polynomial-cost ratios proves (C10).
In addition \(\max_{X,n}|\beta_X^n|\le C5^{-m/2}\) by (O2)'s bounded
modulus ratio and the [physical modulus comparison, §1](physical_primitive_diagonal_phase_modulus_joint_20261208.md)
with the cone bound.

For \(g_m=e^{i\theta_m}-1\), the identity
\(g_m=i\sin\theta_m-|g_m|^2/2\) implies
\[
 \left(\sum_n\left|\sum_X\beta_X^n g_m(X)\right|^2\right)^{1/2}
 \le (1/\sqrt2+O(e^{-cm}))E_m+C N5^{-m/2}E_m^2.                       \tag{C11}
\]
Indeed the real matrix of rows \((\operatorname{Re}\beta^n,
\operatorname{Im}\beta^n)\), meaning the \(2N^2\) separate real rows
with columns indexed by X, has row Gram \(I/2+O_{\rm op}(e^{-cm})\):
expand each product by (C5) and (C10), absorbing every polynomial
mode factor. Apply this bound to the real vector \(\sin\theta_m\).
For the quadratic remainder use the maximum entry and \(N^2\)
output rows. For polynomial-size \(\mathcal E^2\), (C8) can therefore
use \(1/\sqrt2+O(e^{-cN})\) instead of \(1+O(e^{-cN})\) for phase
arrays. The coefficient is the sharp unrestricted real tangent norm,
not a claim of sharpness for a compatible sequence of unitary powers.

The original value of the physical weighted plateau and of the
remaining signed quadrature are still open.

## C5. Sharpness with exact powers, not a physical counterexample

Both terms in (C1) are necessary at their indicated orders for general
unitaries. Even the short-clock input \(|\operatorname{Tr}U^j|\le C a^j\)
for a prescribed \(a>1\), simultaneous for the two unitaries, cannot
improve the logarithmic threshold \(M b=o(\log N)\) by replacing
little-o with big-O. The following explicit spectra have a common
determinant and two **finite** different plateaux. They are not the
original kicked cat, and do not give sharpness for its particular
unknown \(\kappa_N\).

### The occupancy term

Use odd \(q\to\infty\), let L be the nearest odd integer to
\(3\log(q)/\log(a)\), and \(N=qL\). Thus \(L\asymp\log N\)
and \(N\le a^L\) eventually. Let \(\rho\) be an even nonnegative
Schwartz probability density on the line with Fourier transform
supported in \([-1/8,1/8]\). For example take the modulus square of
the inverse Fourier transform of a nonzero smooth function supported
in \((-1/16,1/16)\), real even and nonnegative, and normalize.
The Fourier convention is \(\widehat\rho(t)=\int e(-tx)\rho(x)\,dx\).
Take the q midpoint quantiles \(x_l\) of this density, \(1\le l\le q\).
For uniformly bounded Lipschitz tests h with uniformly bounded Lipschitz
constant, the empirical mean differs from the integral by
\(O(q^{-3/4})\): clamp x to \([-q^{1/4},q^{1/4}]\), use the CDF
error \(\le1/q\) and variation \(O(q^{1/4})\) there, and bound the
two tails by the Schwartz estimate plus \(O(1/q)\).
In particular the bound is uniform for \(e(tx)\) on each fixed
compact t range.

Set
\[
 c_l=\cos(3\pi x_l)-q^{-1}\sum_{a'=1}^q \cos(3\pi x_{a'}),\qquad
 \eta=\gamma q^{-1/2}
\]
with a fixed \(\gamma>0\). The unitaries are diagonal in the same basis
with angles in turns
\[
 U:\quad j/L+x_l/N,\qquad
 V:\quad j/L+(x_l+\eta c_l)/N,\qquad 0\le j<L .
\]
They have the same determinant since \(\sum_l c_l=0\). All power
traces vanish except at multiples of L, proving the claimed exponential
bound. Moreover \(\kappa_N\asymp1/L\): the lower bound follows from
the positive fraction of the q coordinates in \([-1/2,1/2]\), and
the upper from the order-L Fejér test because the first \(L-1\)
traces vanish. If simple spectra are desired, the \(x_l\) can be
perturbed by less than \(q^{-2}\) before defining the centered cosines,
avoiding all collisions modulo q in either coordinate list. For the
second list its pairwise differences are differences of
\(x+\eta\cos(3\pi x)\), strictly increasing for large q, so successive
choices encounter only countably many forbidden values.

For \(m=Lj'\in I_N\) denote \(t=j'/q\).
Uniformly on this band the preceding quadrature and the support of
\(\widehat\rho\) give
\[
  \tau_N(U^m)=O(q^{-3/4}),\qquad
  \sqrt q\,\tau_N(V^m-U^m)
       =i\pi\gamma t\,\widehat\rho(3/2-t)+o(1).
\]
Indeed Taylor-expand \(e(t\eta c_l)\) through first order with uniform
\(O(q^{-1})\) remainder and note that
\(\widehat\rho(-3/2-t)=0\). For the canonical
\(w(t)=16(1-4|t-3/2|)_+^2\), the two band energies therefore tend to
\[
       0,\qquad
       \pi^2\gamma^2\int_{5/4}^{7/4}
            w(t)t^2|\widehat\rho(3/2-t)|^2\,dt>0,
\]
by Riemann summation on the q-grid. In particular \(\gamma\) can tune
the second limiting level to any prescribed positive constant.
The unweighted energy of the trace difference on this band likewise
has a finite positive limit, so \(s\asymp1/N\).
At **every clock in the band**, not just the multiples, one has
\[
 \|V^m-U^m\|_\tau^2=q^{-1}\sum_l|e((m/N)\eta c_l)-1|^2
                      \asymp q^{-1}
\]
since \(q^{-1}\sum_l c_l^2\to1/2\). Hence
\(b\asymp1/q\), \(M b\asymp L\asymp\log N\), and
\(s\asymp\kappa_N b\gg b^2\), where the last comparison is strict
in order.

### The quadratic term

For odd N take U with angles \(j/N\) on centered residues,
\(r=\lfloor\sqrt N\rfloor\), and replace just \(0<|j|\le r\)
by \(j/N^2\) for V in that same basis. The spectra are simple and
determinants equal. For \(1\le l<N\), U has zero trace and the
unnormalized discrepancy is \(O(l r^2/N)=O(l)\) by the unit-circle
Lipschitz bound. For \(l\ge N\) use the trivial N. Both matrices
therefore satisfy a uniform exponential short-clock bound as above.

On the band \(m/N\in[5/4,7/4]\) the sum of removed phases is
\(O(1)\) by the geometric series, while that of the new ones is
\(2r+O(1)\) by the same Lipschitz bound at the smaller scale.
Also the sum of the relative phase cosines on the modified indices
is \(O(1)\): the ratio uses \(m(N-1)/N^2\), still uniformly separated
from the integers. Thus uniformly in m,
\[
  \tau_N(V^m-U^m)=(2r+O(1))/N,\qquad
  \|V^m-U^m\|_\tau^2=(4r+O(1))/N .
\]
Here \(\kappa_N\asymp1/N\), \(s\asymp b^2\asymp1/N\) and
\(\kappa_N b=o(s)\); the canonical band energies tend to zero and
\(4\int w=32/3\), respectively. This shows why (C1) cannot simply
discard the quadratic term for an unrestricted comparison V.

## C6. Optional exact inverse for the actual inserted frame

At a fixed clock take any subset of centered insertion labels, and
let \(B=(\beta_X^n)_{n,X}\) on these rows. For any prescribed vector
\(y\) on the rows, \(\|y\|_2\le2N\), one has
\[
 \min\left\{\sum_X |e^{i\theta_X}-1|^2:
         \theta_X\in\mathbb R,\quad B(e^{i\theta}-1)=y\right\}
                         =(2+O(e^{-c m}))\|y\|_2^2.                 \tag{C12}
\]
The angles are **not** required to be cyclic; the same angle at X
acts on every chosen insertion. No matrix dynamics for the marks
alone is asserted.

Indeed let \(T:\mathbb R^{G_m}\to\mathbb C^{\rm rows}\) be the real
map \(T\theta=i B\theta\), treating its target as real Euclidean.
By (C5),(C10), \(TT^t=I/2+O_{\rm op}(e^{-cm})\). Its right inverse
\(P=T^t(TT^t)^{-1}\) has \(2\to2\) norm
\(\sqrt2+O(e^{-cm})\) and \(2\to\infty\) norm
\(O(N5^{-m/2})\) by the maximum entry bound. On the ball
\(\|w\|_2\le4N\), the function
\[
                H(w)= B(e^{iPw}-1)-w
\]
vanishes at zero and is \(O(e^{-cm})\)-Lipschitz in the real Euclidean
norm: differentiate and use \(\|B\|_{2\to2}=O(1)\),
\(\|\operatorname{diag}(e^{iPw}-1)\|\le\|Pw\|_\infty\) and the bounds
on P. The contraction \(w\mapsto y-H(w)\) maps this ball into itself.
Its fixed point gives an admissible \(\theta=P w\) of squared chordal
norm at most \((2+O(e^{-cm}))\|y\|_2^2\).
A minimizer exists by compactness of the product of circles. For
this minimizer the upper estimate just proved ensures a polynomial
bound on its chordal norm, so (C11) gives the matching lower estimate.

For the centered data of any one V use all \(n\ne0\) and
\(y_n=\operatorname{Tr}((V^m-U^m)W_n)\). Its Euclidean norm equals
\(N\|\Pi(V^m-U^m)\|_\tau\le2N\). Thus the least mean squared mark
cost in (C7) with zero residual and unrestricted phases equals
\((2+O(e^{-cN}))N^2 b\). This exact metric comparison uses the
actual reference frame. The examples of C5 concern only the general
matrix estimate (C1); they are **not** examples for the actual
kicked-cat frame or its original spectral law.
