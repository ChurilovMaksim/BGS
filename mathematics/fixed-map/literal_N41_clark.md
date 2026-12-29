# A certified finite value of the positive exterior readout at the literal N=41 map

**Companion to BGS-TRACE-1884.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


At N=41, zero characteristic, τ=10^{-80}, physical U=exp(iτ N A)M and native position aperture e₀, a strict certificate gives
\[
 16.7250803169732<\int_{\mathbb T}V_{41}(a)\,da<16.7250803169735,
 \qquad 21.2586980993791<V_{41}(1)<21.2586980993794 .
\]
This measures the precise auxiliary rank-one mean entering (C3) versus the actual physical pin. It is an initial finite dimension, not an obstruction, trend, or proof of the N→∞ result. The continuum estimate and the replay use no floating-point predicates.

**Bare reduction.** From the fixed native definition write M_{xy}=p^{-1/2}e_p(αx²+βxy+αy²), p=41, α=−3/8=15, β=1/4=31 in F_p. If M^k has c/√p and coefficients (A,B,C), composing on the right with M when D=C+α≠0 uses
\[
 \sum_u e_p(Du^2+bu)=\chi(D)\sqrt p\,e_p(-b^2/(4D))
\]
(the classical quadratic Gauss sum with p≡1 mod 4). The next row has phase coefficients (A−B²/(4D),−Bβ/(2D),α−β²/(4D)) and amplitude sign cχ(D). For k=1,2,3,4 the exact rows (c,A,B,C,D) are respectively (+1,15,31,15,30), (−1,21,12,21,36), (−1,20,29,20,35), (+1,26,10,26,0). Thus cχ(A+B+C)=1 is each bare trace for 1,…,4. The last composition imposes y=x because B+β=0 and A+α=0, giving M⁵=I with no phase. These rows also give the e₀ bare returns in one period as (1,ρ,−ρ,−ρ,ρ), ρ=1/√41. Consequently M has multiplicity 9 at 1 and 8 at each other fifth root by discrete Fourier inversion; cyclicity of the bare M is NOT claimed.

With g=(1+ρz−ρz²−ρz³+ρz⁴)/(1−z⁵), the determinant lemma (which does not require bare cyclicity) gives the phase-a characteristic polynomial of the bare rank-one perturbed matrix, in the reciprocal variable:
\[
 (1-z)(1-z^5)^7\left[
 1+(1-a)\rho(z-z^2-z^3+z^4)-az^5\right].
\]
The fixed factors contribute 1+35·1_{5|m} to each trace. For the degree-five bracket with coefficients q_j(a), Newton gives p_m=−m q_m−Σ_{j=1}^{min(5,m−1)}q_j p_{m−j} for the reduced power sums (q_m=0 when m>5). These are polynomials in a over Q(√41). Adding the fixed trace and summing squared coefficients gives the Haar phase mean of each squared trace, exactly by Fourier orthogonality. Weight with the original w(m/41)/41² for m=52,…,71. The certificate compares the resulting element x+y/√41 to rational decimal endpoints by comparing signed rational squares; no radical approximation is used. At the physical pin the bare rational number is 60072000/2825761.

**Bound from the bare to the exact literal kick.** All raw Weyl monomials have norm one; the coefficient Wiener norm of r=(1−cos(14πq))(1+cos(2πq)) is ≤4. Thus ||A||≤1+4/10+4/100+4/100+1/10=79/50. Functional calculus gives ||U−M||≤Nτ·79/50. Left multiplying both by the same rank-one unitary reflection preserves this norm. A telescoping and trace bound gives |Tr(U_a^m)−Tr(M_a^m)|≤N m||U−M||. There are exactly 20 clocks, and sup t√w(t)=6, so
\[
 |\sqrt{V(U_a)}-\sqrt{V(M_a)}|
 \le 6N\sqrt{20}\,||U-M||<10^{-74}
\]
uniformly in a. Each square root separately is ≤4√20<18, hence the difference of V is <10^{-72}, uniform in a and after Haar averaging. The stated intervals strictly enclose the certified bare intervals with this extra error. The proof does not set the kick to zero in the physical model.

Replay from the repository root: `python3 computations/verification/literal_N41_clark.py` (standard library only). Native model source: record/remaining_breakthrough_task_20261021.md, §1; positivity readout: the companion (C3). No determinant normalization ambiguity or phase choice for the physical zero port is used.
