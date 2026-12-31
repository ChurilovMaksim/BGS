# Actual fixed-clock syndetic bright dimensions with a wide neighboring Gauss trough: obstruction to low-rank cross-dimension transport

**31 December 2026, candidate theorem.** Retain the original odd zero-twist U_N=exp(i Nτ A_N) M_N, τ=10^-80, raw ordinary dictionary including the mandatory p-dependent +1/2 shift. This is a genuine asymptotic same-physical-map obstruction to bounded-rank dimension-to-dimension extension/compression schemes. It is not a disproof of microscopic Sine₂, nor a Heisenberg-clock J₂ evaluation. The period is the fixed integer m=101, not a dimension-dependent time. The primary mathematical input is the established full physical fixed-period action trace formula and Pell connection phase computation in `native_syndetic_odd_dimension_pell_echoes.md`, §§1–3, itself using TRACE765/FΜ001 and the full physical odd trace formula. That source obtained syndetic bright echoes at specific odd clocks and an all-period alternative; the new part is a direct **complete neighboring reference Gauss law** and its simultaneous transfer to actual adjacent dimensions, including the low-rank obstruction. The earlier finite `physical_three_consecutive_odd_dimensions_20261203.md` concerns a separate signed finite observable and does not imply the theorem here.

## 1. Statement

Put \((1+\sqrt2)^m=h_m+v_m\sqrt2\), choose the actual fixed m=101, and set
\[
 h=h_{101}=228725309250740208744750893347264645481,\qquad R=\lfloor h/100\rfloor.
\]
There exists a syndetic subset of the odd dimensions \(N\) which, after dropping its finite initial segment, satisfies simultaneously for every integer \(|r|≤R\)
\[
          \boxed{\big|\,|\operatorname{Tr}U_{N+2r}^{101}|-\gcd(h,r)\,\big|<1.}       \tag{1}
\]
Here \(\gcd(h,0)=h\), and N is sufficiently large that every indicated dimension is positive. The set has positive lower natural density relative to the odd integers (no useful gap constant claimed). In particular |Tr U_N^101|>h−1, while every noncentral neighbor 0<|r|≤R has |Tr U_{N+2r}^101|<|r|+1. The width R is a fixed, extremely large finite integer; it is **not** asserted to grow with N. Neither dimensions nor phases are randomized in this observable; the syndetic subsequence merely proves existence of infinitely many literal neighboring configurations with the indicated contrast.

As a consequence for these N,
\[
 \inf_{V,W,\alpha}\left\|U_{N+2}-V(e^{i\alpha}U_N\oplus W)V^*\right\|_1\ge \frac{h-5}{101},                       \tag{2}
\]
where V ranges over all U(N+2), W over all U(2), and α any real phase. The trace norm is unnormalized. Thus no rank-r₀ extension correction with o(1) trace-norm residual can hold across all sufficiently large adjacent odd dimensions for any fixed r₀<(h−5)/202 (in particular rank one or two or any fixed small rank). More generally if one permits an error whose trace norm stays below a small constant, the lower bound changes only by that constant. This explicitly rules out naive globally low-rank geometric dimension embedding schemes as an exact or o(1) trace-norm way to establish native rank-one interlacing invariance. It does NOT rule out weaker common-origin spectral comparisons, high-rank corrections, or an asymptotic relation of microscopic spectra alone. Although the obstruction constant is enormous, it is fixed as N→∞ and its normalized trace-norm version tends to zero; hence (1)/(2) do not imply any microscopic obstruction.

## 2. Physical action and weight input at this fixed period

Let L=[[3,−4],[−2,3]] be the bare inverse cat, λ=3+2√2. For odd m, \(L^m-I=2h_m B_m\) with \(B_m=[[h_m,-2v_m],[-v_m,h_m]]\) of determinant −1. Hence all bare period-m fixed points are exactly z=a/(2h), with a∈(Z/(2h)Z)², and their weights are 1/(2h). Use hyperbolic continuation to label the actual fixed points at τ. The prior fixed-period trace formula gives along odd dimensions
\[
 |\operatorname{Tr}U_D^m|=\left|\sum_z e(D A_z(τ)) w_z(τ)\right|+o_{m,τ}(1),\qquad D\to\infty,            \tag{3}
\]
where e(t)=exp(2πit), the relative real lifts A_z include the genuine deck action, and w_z>0 are the actual stability weights. The per-step unit global phase may depend on D, but its modulus is one and (3) uses magnitudes. This is the same full-root formula used in the syndetic Pell source; we never use its asymptotic error at finitely chosen reference dimensions D=h+2r. Those references are only phase multipliers in the finite classical principal sum.

The literal ordinary g has ||g||∞<4 (its exact Fourier mass bound, e.g. the source `native_two_continuous_observer_off_diagonal_measure_rigidity.md` §1; also follows immediately from the displayed physical trigonometric formula). At each smoothly continued closed orbit the Hamilton–Jacobi derivative of its critical action in turns with respect to the physical strength equals ±(2π)^−1 times the sum of g along its m points, as in §2 of the syndetic Pell source. Therefore, after a harmless common action choice, for every z,
\[
                       |2\pi(A_z(τ)-A_z(0))|≤4mτ .                  \tag{4}
\]
For weights the same proof in that source used the bare eigenbasis derivative bound ρ=1000|τ| per step and its m≤207 product bound to obtain \(|2h_m w_z(τ)-1|≤10^4mτ\). That argument is independent of the four selected periods there: it uses the per-step C¹ perturbation from FM001, the product error λ^m((1+ρ)^m−1), trace error at most twice that, and \(4h_m²=\lambda^m(1-\lambda^{-m})²\). It therefore applies at m=101 exactly. In particular for the 4h² roots
\[
                  |w_z(τ)-(2h)^{-1}|≤(2h)^{-1}10^4mτ .             \tag{5}
\]
The sum of bare weights is 2h, not h. Equations (4),(5) give for any positive odd reference multiplier D the physical correction in the classical finite sum:
\[
 \left|\sum_z e(D A_z(τ)) w_z(τ)-\sum_z e(D A_z(0))/(2h)\right|
         ≤8hDmτ+2h\,10^4mτ.                                      \tag{6}
\]
A possible common phase in defining deformations only rotates the sums consistently and gives the same absolute-magnitude comparison. No time uniform semiclassical error at D→m scaling or at D=h is required.

## 3. Complete bare reference Gauss law, including non-coprime neighbors

The symmetric ordinary connection formula of the prior Pell echo source §1 says that the relative bare multiplier of the fixed point z=a/(2h), winding n=B_m a, at any odd reference D is
\[
                 (-1)^{n_1n_2} e\big(\pm D\sigma(n,z)/2\big)
     =(-1)^{a_1(a_1+a_2)} e\big(\pm Dv_m(a_1²-2a_2²)/(4h)\big).     \tag{7}
\]
The equality uses n1≡a1, n2≡a1+a2 mod2 (h,v odd), and σ(n,z)=v_m(a1²−2a2²)/(2h), with either consistent global inverse convention sign. The sign (-1)^{n1n2} is crucial; it is raised to the odd dimension D in the actual deck convention and therefore equals the displayed sign at every allowed D. Replacing it by a common phase would change the parity sum.

Every a_i mod2h is uniquely represented as \(2b_i+h\epsilon_i\), b_i mod h, ε_i∈{0,1}. Here h odd. Substitute into a1²−2a2²: division by 4h gives the sum of (b1²−2b2²)/h, the integer b1ε1−2b2ε2, and h(ε1²−2ε2²)/4. Thus the four-term parity multiplier sum has values 1,−1,ζ,ζ with ζ=i^{±D v_m h}∈{±i}; its sum has modulus 2. The remaining two one-dimensional complete Gauss sums modulo h are G_h(±Dv_m) and G_h(∓2Dv_m), with \(G_h(k)=\sum_{b\pmod h} e(kb²/h)\).

For every integer k and odd h, not necessarily coprime,
\[
 |G_h(k)|²=\sum_{b,d\pmod h} e(k(b²-d²)/h)=\sum_{u,v\pmod h}e(kuv/h)=h\gcd(h,k),               \tag{8}
\]
using the invertible transform u=b−d,v=b+d since h odd, then exact character orthogonality (h|ku holds for gcd(h,k) choices of u). The Pell relation implies gcd(h,v_m)=1; also gcd(h,2)=1. Hence both Gauss moduli equal √(h gcd(h,D)), so their product has modulus h gcd(h,D). Weight 1/(2h) and parity modulus 2 give the exact complete law
\[
                   \boxed{\left|\sum_z e(D A_z(0))/(2h)\right|=\gcd(h,D).}               \tag{9}
\]
In particular D=h gives h, D=h+2 gives one, and for ANY |r|≤R with D=h+2r, the magnitude is gcd(h,r), since h odd. This direct arithmetic uses no numerical eigensolver, no conjectural prime distribution, and no fixed-reference quantum remainder.

## 4. Simultaneous syndetic passage to actual dimensions

For the explicit h above and |r|≤R, D=h+2r lies in [0.98h,1.02h], odd and positive. The right side in (6) at its maximum D=h+2R is strictly below 0.44, by exact integer/rational arithmetic (τ=10^-80, m=101). Choose a fixed precision ε>0 so that ε Σ_z w_z(τ)<0.1. The list of actual phase multipliers A_z(τ) is huge but FINITE, since m fixed. Compact torus rotation recurrence applied to the vector (2A_z(τ))_z, as in the prior syndetic echo proof, gives syndetically many nonnegative integers k such that |e(2kA_z(τ))−1|<ε for every z. Explicitly closure of the cyclic subgroup is compact; its translates of the identity neighborhood by finitely many forward multiples cover the closure, so every sufficiently long consecutive segment of integer multiples has a return. This works even for rational relations and no independence of actions is assumed.

Set N=h+2k. For every reference D=h+2r simultaneously, multiplying its principal action phase by e(2kA_z(τ)) produces e((N+2r) A_z(τ)); hence the absolute discrepancy of these two finite sums is ≤ε Σ w<0.1, uniformly over r. The universal phase factors discarded in (3) affect neither magnitude. Take N large enough that the fixed-period physical stationary-phase error in (3) at ALL D'=N+2r is <0.1. This is legitimate because r lies in a fixed finite set: in fact D'≥N−2R→∞. Combining the reference Gauss law (9), physical perturbation (6), recurrent error and asymptotic trace error gives the claimed strict bound 0.44+0.1+0.1<1. The infinite odd set is syndetic and remains so up to dropping a finite initial segment. This proves (1).

## 5. Low-rank obstruction and precise scope

For unitary A,B of the same size, telescoping yields \(|\operatorname{Tr}A^m-\operatorname{Tr}B^m|≤m\|A-B\|_1\), because every multiplication by unitary preserves trace norm. Take A=U_{N+2}, B=V(e^{iα}U_N⊕W)V*. The |r|=1 neighbor bound gives |Tr A^m|<2. The bright bound gives |Tr B^m|≥|Tr U_N^m|−|Tr W^m|>h−3, since W is unitary 2×2. Hence the trace-magnitude difference exceeds h−5, proving (2) for every V,W,α and infimum.

Suppose A−B=E_N+R_N with rank R_N≤r₀ and ||E_N||₁→0. Then ||R_N||op≤||A−B||op+||E_N||op≤2+||E_N||₁, so ||A−B||₁≤2r₀+(r₀+1)||E_N||₁. Along the syndetic subset, (2) contradicts any fixed r₀<(h−5)/(2m). In particular exact rank-two interlacing embeddings between consecutive odd dimensions, and o(1) trace-norm perturbations thereof, cannot hold uniformly in the actual dimensions. This is a strong *low-clock unnormalized* obstruction, consistent with the previously proved large mesoscopic dimension echoes. It does not imply an obstruction to microscopic common-origin weak point-law stability between consecutive dimensions: normalized |p_m|/N→0 at this fixed m. It rules out a precise, tempting finite-rank operator comparison approach to native rank-one stationarity, not the general rank-one stationary-law characterization or a weaker statistical mechanism.
