# Inverse-logarithmic native Weyl escape and Hamiltonian commutant coercivity

**Claim:** `BGS-TRACE-1108`.

Use the original zero-characteristic \(U_N=e^{iN\tau A_N}M_N\),
\(\tau=10^{-80}\), \(N=41^n\), and normalized trace and
Hilbert--Schmidt norm. Let \(T_N=\operatorname{Ad}(U_N)\) in the
Weyl Hilbert--Schmidt space. Let \(\epsilon_R\) denote the
expectation of \((1-p_R)\) for the smooth ball cutoff in the
[two-sided polynomial escape theorem](native_two_sided_polynomial_chord_escape.md). Choose the smooth profile coordinatewise nonincreasing in the absolute coordinates (so \(p_{r/2}\le p_r\le p_R\) for \(r<R\)). The soft tail is distinguished from the hard tail of that theorem.

We prove for constants \(L_*,A_*,c>0\), independent of large
native dimension, first an inverse-logarithmic primitive Weyl
gap for centered exact commuters and then
\[
  \inf_{\substack{[Y,U_N]=0,\ \operatorname{tr}_N Y=0\\
                  \|Y\|_{2,N}=1}}
       \|[A_N,Y]\|_{2,N}\ \ge c(\log N)^{-A_*}.                 \tag{1}
\]
Neither bound is a dimension-independent positive constant.
The Hamiltonian statement is unrestricted in operator norm;
the bounded-operator-norm variant needs no entropy input.

## 1. Variable-radius escape

For a normalized trace-zero approximately invariant state
\(Z\) with \(\|(T_N-I)Z\|_{2,N}\le\varepsilon\), exact unitary
telescoping gives \(\|(T_N^{\pm H}-I)Z\|_{2,N}\le H\varepsilon\).
Consequently the two-sided cutoff inequalities from the
polynomial escape theorem hold with an added \(CH\varepsilon\).
The low-band test has the same extension: its proof bounds
\(\|B_H P_R\|\), \(B_H=H^{-1}\sum_{s=0}^{H-1}T_N^s\), before
applying exact invariance, so one uses
\(\|(I-B_H^*)Z\|\le H\varepsilon\) in the dual pairing.

For \(N^{-2/5}\le d=R/N\le d_*\), put
\[
 H=\lfloor c_{\rm time}\log(1/d)\rfloor,\qquad d'=r/N=d^{1+\kappa},
\]
where \(c_{\rm time}>0\) is sufficiently small and
\(0<\kappa<\min(c_{\rm time}\log2,1/100)\).
Choose the fixed \(d_*\) sufficiently small so that every such
step has \(H\ge1\) and \(2^H d^\kappa\) exceeds the fixed
cutoff and norm-equivalence constants.
All forward and backward dates from a chord at most \(2d\)
stay in the small lift corridor:
their sizes are bounded by \(2d L^H\le C d^{1/2}\) for
\(c_{\rm time}\log L<1/2\).
Consequently the two-sided classical hyperbolic cutoff
inequality is valid without a torus wrapping assumption. The
smallest cutoff scale satisfies
\(d'\ge N^{-(2/5)(1+\kappa)}\), strictly above the coherent
scale by a fixed power. By further reducing \(c_{\rm time}\), the
transported cutoff and the initial smaller cutoff belong to
one fixed exotic \(S_\rho\) class with \(\rho<1/2\) throughout
these steps. The exact pair Weyl multiplier, finite-mode
Moyal propagation and sharp Gårding estimate of the
[mesoscopic annulus theorem](native_mesoscopic_chord_annular_escape.md)
give uniform polynomial error. The pointwise soft-tail inequality \(1-p_r\le (1-p_{r/2})p_R+(1-p_R)=\psi_{r,R}+(1-p_R)\) uses the chosen monotonicity, so the transported-shell estimate applies to this soft tail without equating it to the hard tail:
\[
      \epsilon_{Nd'}(Z)\le
      3\epsilon_{Nd}(Z)+C(N^{-\gamma}+H\varepsilon).            \tag{2}
\]
Iterate until \(d_s\le N^{-2/5}\). This takes
\[
 s\le 1+\frac{\log((2/5)\log N/\log(1/d))}{\log(1+\kappa)}
\]
when the logarithm is positive, and zero otherwise. The last
cutoff remains above the supercoherent threshold, and the
fixed polynomial-margin theorem at exponent \(61/100\) gives positive hard mass outside \(N^{61/100}\), which lies outside \(2N^{3/5}\) for large \(N\). Since the latter set has \(p_{N^{3/5}}=0\), monotonicity yields the soft bound
\(\epsilon_{Nd_s}(Z)\ge\epsilon_{N^{3/5}}(Z)\ge c_1>0\)
for exact normalized centered commuters. The same lower
constant with a fixed factor loss holds for approximate
invariants with \(\varepsilon=o(1/\log N)\), because the
finite cotangent steps followed by the low-band estimate
absorb the additional \(O(H\varepsilon)\) errors.

Inverting (2) along the variable sequence gives
\[
 \epsilon_{Nd}(Z)\ge c\left(\frac{\log(1/d)}{\log N}\right)^{L_*}
                    - C N^{-\gamma}-C\varepsilon\log N,
 \qquad L_*=\frac{\log3}{\log(1+\kappa)}.                       \tag{3}
\]
Here the weighted geometric error sum does not grow with the
number of inverse steps. At any fixed sufficiently small
physical \(d\), (3) and the exact Weyl sine identity imply
\[
 \sum_{i=1}^{2}\|[D_{e_i},Y]\|_{2,N}^2\ge
             c(\log N)^{-L_*}
\]
for every exactly commuting normalized centered \(Y\).
This is a fixed physical-scale inverse-logarithmic chord
lower bound; it does not assert a positive limiting tail.

## 2. A fixed-support near-diagonal state

Use the [finite observation theorem](actual_hamiltonian_delay_finite_exceptions.md).
For the finite signed dates let \(g_j=g\circ F^j\),
\(f(x,y)=\sum_j|g_j(x)-g_j(y)|^2\), and
\(E=f^{-1}(0)=\Delta\cup E_{\rm off}\) with \(E_{\rm off}\)
finite, invariant, and disjoint from the diagonal.
Let \(Y\) satisfy the conditions in (1), \(e=\|[A_N,Y]\|_{2,N}\),
and \(\Gamma_Y^N\) be its positive doubled coherent-state
measure of mass one. For each fixed delay let
\(G_j=\operatorname{AW}(g_j)\). Exact multiplication gives the
observation cost
\[
 \begin{split}
 \int |g_j(x)-g_j(y)|^2\,d\Gamma_Y^N
 &=\|[G_j,Y]\|_{2,N}^2\\
 &\quad+\operatorname{tr}_N\big[
   (\operatorname{AW}(g_j^2)-G_j^2)(YY^*+Y^*Y)\big].
 \end{split}
\]
The bounded fixed-symbol Weyl product, AW approximation and
fixed-time Egorov then give
\(\int f\,d\Gamma_Y^N\le C(e^2+N^{-1/2})\).
All errors are operator-norm errors against normalized
positive marginals, or normalized Hilbert--Schmidt states;
no operator-norm bound on \(Y\) is used.

Choose a fixed even smooth chord cutoff \(0\le\chi\le1\)
supported in the ball exactly matched by the pair Weyl
relabeling to \(|v|_\infty/N\le D\). Take \(D>0\) small enough
for (3), and below the minimum positive chord distance of all
off-diagonal exceptional pairs. Let \(\chi=1\) near the
diagonal, and define \(Z=\operatorname{Op}_{\rm pair}
(\chi(y-x))Y\). The left-right Weyl character formula makes
this exactly a diagonal multiplier on Weyl coefficients;
in particular \(\operatorname{tr}_N Z=0\) and its tail beyond
\(ND\) vanishes exactly. The smooth fixed symbol
\(b=\chi\circ(F\times F)-\chi\) vanishes on a neighborhood of
both components of \(E\). Thus \(|b|^2\le C f\), simply by
compactness away from the zero set. Fixed pair Egorov and
fixed product and AW calculus show
\[
  \|(T_N-I)Z\|_{2,N}^2\le C(e^2+N^{-1/2}).                    \tag{4}
\]
There is no assertion that cutting preserves exact invariance.

Along any sequence \(e\to0\), \(\|Z\|_{2,N}\) is uniformly
bounded below. Otherwise a subsequential weak positive
limit of \(\Gamma_Y^N\), by the preceding observation cost and
the \(\chi^2\) expectation, is supported entirely on
\(E_{\rm off}\). Its first marginal is a limit of positive
normalized mixtures of actual Floquet eigenstates, since
\(YY^*\) commutes \(U_N\). Choosing eigenvectors with mass
outside a shrinking neighborhood of the finite exceptional
projection no larger than their ensemble masses would give
an actual eigenstate semiclassical measure supported on a
finite invariant set. This contradicts the strictly positive
native entropy bound of Nonnenmacher, Theorem 7(ii) and
Section 5.2(3), with exact quantization hypotheses as checked
in the [polynomial stationary commutant theorem](native_polynomial_commutant_gap.md).
For bounded operator norm, the exact AW marginal per-site
bound \(B^2/N^2\) gives the same contradiction without entropy.

Normalize \(Z_0=Z/\|Z\|_{2,N}\) along this sequence. Its
trace is zero, \(\epsilon_{ND}(Z_0)=0\) exactly, and
\(\|(T_N-I)Z_0\|\le C(e+N^{-1/4})\).
If \(e\le(\log N)^{-A_*}\) infinitely often, choose
\(A_*>L_*+1\) and apply (3) at \(d=D\):
\[
 0\ge c(\log N)^{-L_*}-C N^{-\gamma}
      -C\log N\,(e+N^{-1/4})>0
\]
eventually, a contradiction. This proves (1).
The exact support argument avoids any quantitative analytic
recognition inequality or coherent-state noise inversion.

## 3. Native consequences and limits

For all signed clocks, the exact commutator identity applied
to \(U_N^m-q_m I\) gives
\[
 c_0-C_m \ge c'(\log N)^{-2A_*}(1-|q_m|^2).
\]
Using the [exact undressed Loewner comparison](native_opposite_record_negative_gap_and_twohop_deficit.md)
also gives \(P_0-P_m\ge c''(\log N)^{-2A_*}(1-|q_m|^2)\),
with reference to the exact finite \(P_0\).
A polynomial-rate approach of the signed echo to its maximum
therefore forces the scalar return modulus to approach one.
No rate of approach of the actual early Pell echo is inferred.

There is also a strengthened exact shared-power stability
statement. If \(V^T=U^T\) and the actual \(U^T\) is simple,
then \(D=U^*V\) commutes \(U\), \(D^T=I\). The smallest
nonzero root distance \(d_T=2\sin(\pi/T)\asymp N^{-1}\).
For a nonscalar \(D\), its normalized centered variance is
at least \(d_T^2(N-1)/N^2\). Thus (1) gives
\[
 \|V^*AV-U^*AU\|_{2,N}=\|[A,D]\|_{2,N}
       \ge c N^{-3/2}(\log N)^{-A_*}.
\]
In operator norm the lower bound is
\(cN^{-1}(\log N)^{-A_*}\): without a dominant root use the
variance lower bound \(d_T^2/4\); with dominant scalar
root \(\omega\) of multiplicity \(N-k\), use
\(\|D-\operatorname{tr}_ND\|_2^2\ge
 (1-k/N)\|D-\omega I\|_2^2\) and
\(\operatorname{rank}[A,D]\le2k\).

More generally the variance inequality gives
\(k=N(1-\max_\omega p_\omega)\le
 C N^3(\log N)^{2A_*} \|[A,D]\|_2^2\).
For every signed time, \(U^m(D^m-\omega^m I)\) has rank at
most \(k\) and operator norm at most two, so the normalized
trace difference from the scalar-phase multiple is at most
\(2k/N\). Weighted Minkowski on the canonical nonnegative
window gives a difference of square-root energies
\(O(k/\sqrt N)=o(1)\) if the normalized Hamiltonian
discrepancy is \(o(N^{-5/4}(\log N)^{-A_*})\).
This does not assert an unsquared energy difference without
an independent energy bound, or approximate commutation from
approximate powered spectra. The native scalar return,
unmarked Heisenberg comparison, and full BGS limit remain open.
