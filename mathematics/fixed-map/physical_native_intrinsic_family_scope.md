# A uniform finite-symbol family for intrinsic separated-cell cancellation

**BGS-TRACE-605.** 12 December 2026. Use TRACE-599, TRACE-600, TRACE-601 and the critical complete-turn estimate TRACE-603. The statements in the repository are for the literal model. The following is a deduction by retracing their parameter bounds, not a quotation asserting that each source was already stated uniformly. A possible much larger interval requires separate amendments and is not included here.

## 1. Concrete real family

Take the ordinary-midpoint **plane** symbol
\[
 a(q,p)=\sum_{|k|+|\ell|\le9}a_{k\ell}e^{2\pi i(kq+\ell p)},\qquad
 a_{-k,-\ell}=\overline{a_{k\ell}},\qquad \sum|a_{k\ell}|<2,
 \qquad |\tau|\le 10^{-28},\qquad t=\tau/(2\pi).
\]
All estimates below have margins also at coefficient sum 2. At each odd \(N\) use
\[
 h=(2\pi N)^{-1},\quad
 A_N(a)=\sum_{k,\ell}(-1)^{k\ell}a_{k\ell}T_N(\ell,k),\quad
 U_N(\tau,a)=e^{i\tau N A_N(a)} M_N.
\]
The matrices \(M_N,T_N\) are the original metaplectic matrix and **plus-shift** raw modular Weyl operators of odd_trace_and_algebraic_rigidity.md (2.1)–(2.2). With physical \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(S=L^{-1}=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), and \(X_a=(a_p,-a_q)\), the relevant map is
\[
 F=\Phi_a^{-t}\circ L=(S\circ\Phi_a^t)^{-1}.
\]
Thus the Hamiltonian sign is **minus** on the classical inverse-map side, **plus** in the propagator. No second parity correction is applied to an already raw modular coefficient. For the original generator take the corrected symbol \(a=g\) of fixed_model_symmetry_theorem.md (1), including \(r(q+1/2)\) in the mixed term, not \(r(q)\) there. It has frequency radius exactly 9, with 32 nonzero modes. An exact finite bound is \(\sum(|\Re a_{k\ell}|+|\Im a_{k\ell}|)=593/500<2\); the direct triangle bound \(1.58\) also suffices. The interval concerns physical \(\tau\), not Hamiltonian \(t\), and includes both signs and zero.

With these conventions **all four selected results** retain their powers, leading constants and uniformity on a fixed compact Heisenberg band:

* TRACE-599, the fixed four-switch half-density cell, including the \(\Theta(m^5/N^2)\) positive and central half-cell asymptotics;
* TRACE-600, the opposite graph upgrade, with its precise orientation qualifications. The separate lexicographic addendum has the same scope as its proof;
* TRACE-601, growing separated disjoint transpositions with the least-midpoint rule, single-cycle matchings, packing and signed estimates;
* the critical Gaussian-jet complete-turn result, including the \(O_{K,s_0}(N(M\log^2 N/N)^{s_0})\) topology/bin variation bound with the stated complete-turn and separation rules, and the original exceptions for independently refined lexicographic ties. The \(o(N)\) corollary requires \(M=o(N/\log^2 N)\), not a fixed positive fraction of that scale.

Each member uses **its own** physical foliation chart, classical action, periodic roots and exact quantum sectors. The cell is not held fixed in the old coordinates across changing maps. The constants, fixed small chart sizes, choice of sufficiently large gap constant and sufficiently large \(N\) threshold can be taken uniformly for the family above. There is no condition on arithmetic of the kick or a nonzero pressure curvature; the linear or constant-kick member is not excluded by any step here.

## 2. Quantum inputs with the original numerical inequalities

The three imported sources are in mathematics/spectral_research/proofs/research_continuation_2026_10_20/.

1. **Odd sectors.** odd_trace_and_algebraic_rigidity.md (5.1) is mode by mode. The plane \(e^{it\operatorname{Op}_h^W(a)/h}\mu_L\) descends to \(\zeta_N^{-1}U_N(\tau,a)\), since \(t/h=\tau N\). The common scalar cancels in each pair. The summable translated-metaplectic expansion and coherent/Abel identifications in §§6–8 use real translations and finite Fourier support, not algebraicity or the particular symbol values. They are exact identities at each finite \(m,h\), not asserted uniform absolute bounds on the raw word series. The generating-function deck law (9.2) follows from periodicity and Hamilton–Jacobi uniqueness; its own half term is integral since \(L\equiv I\pmod2\). The sector endpoint half term \(-n_p n_q/2\) in (9.3) cancels (9.6)'s odd character because \(N\) is odd. This preserves the physical action and the local ribbon signs.
2. **Amplitude.** exact_amplitude.md §§1–6 explicitly give the full frequency-radius bound, \(|t|\le10^{-12}\) auxiliary estimates, \(\|G\|_{.003}\le10|t|\) for the phase correction, \(\|D^2G\|_{\max,.002}\le2\cdot10^7|t|\), and a uniform real-\(h\) Dyson series for the exact amplitude. Use (22)–(24), not the tiny literal-time numbers in (25). The exact kernel, \(B_0=2\sqrt{\mathcal F_{Qq}}\) and \(B_{-h}=\overline{B_h}\) on the real plane follow from §§7–9 by the same modewise equations. The analytic strips, two \(h\) derivatives and the required spatial derivatives are uniform for the whole family.
3. **Gaussian propagation.** Here \(|t|<1.6\cdot10^{-29}\) and \(\eta\le2\cdot10^7 |t|\). In gaussian_cocycle_and_modulus.md (4.6) keep its first numerical inequality, giving
\[
 \|K_0-K_G\|_1\le 10^{12}\eta\le 2\cdot10^{19}|t|<3.2\cdot10^{-10}.
\]
Do not quote the final literal \(10^{-60}\). The contour coercivity, trace norm convergence and the finite jets (7.1) have common Gaussian majorants and strip bounds from item 2, yielding one \(h_0\) in (4.7). All bounds \(10^{-4},.172,.174,.209\) in §§4–6 are unchanged. In particular (5.11), (8.6)–(8.7), (9.5) give the true relative per-root exponential residual, the imaginary first jet, \(\|p_h-p_0\|_\infty=O(h^2)\) and the exact periodic identity \(S_mp_0=-S_m\phi\). No summation of a uniform absolute \(O(N^{-1})\) error at a vanishing signed term is being performed.

## 3. Classical bounds, coding, and uniformity

The complex flow bounds of exact_amplitude.md §2 give displacement at most \(300|t|\), and the derivative differs from identity by at most \(e^{20000|t|}-1\). The adapted coordinate change has norms with product \(<3\) and \(\|L^{\pm1}\|_\infty=7\) in physical coordinates. Hence the adapted derivative deviations for \(F^{\pm1}\) are at most \(21(e^{20000|t|}-1)<10^{-20}\). Replace the literal \(10^{-70}\) by this bound in the slope cones and the periodic Green contraction. It preserves the same \(B=5.829,\rho_*=5.828\), broad-cone expansion 5, uniform transversality, \(C^{1,.99}\) and critical \(C^{1,\Omega}\) bounds. The stable and unstable physical position components stay away from zero. The Gaussian Riccati denominators and conditional \(t_R,t_L<.18\) and the same-orbit endpoint products in the critical argument are unchanged. All derivative and finite Gaussian jet inputs use bounded order derivatives on one smaller fixed strip.

For the bad-source exclusion use the inequalities of displacement_density_trace_bound.md §1 with new constants. On the width .001 input strip \(Lz\) lies in width .007; the subsequent flow remains inside width .01. Put \(\epsilon=5\cdot10^{-27}>300|t|\). Its (3) still holds with the same unused exponential margin. Its (4) gives \(\epsilon_R\le10^{22}\epsilon=5\cdot10^{-5}\), hence
\[
 \|R_\perp\|\le e^{-.0005}+5\cdot10^{-5}<1-1/8000,
 \quad \sup_{n\ge1}\|q_n\|_\infty\le1+8000\epsilon_R\le1.4.
\]
This is exactly enough for the uniform \(O(\delta^2)\) one-lag near-return upper bound. The literal near-flatness constant is not claimed.

Here is why fixed-map symbolic bounds become uniform rather than merely pointwise. Write \(F=L+v\) in lifted coordinates. Solve \(H=\mathrm{id}+w,\ H L=F H\) by the stable/unstable inverse of \(w\circ L-Lw=v\circ(\mathrm{id}+w)\) on bounded continuous periodic sections. Its inverse norm is below 2 in the adapted sup metric by the geometric series. The derivative smallness gives a contraction and \(\|w\|_\infty\le2\|v\|_\infty\). The resulting \(H\) is onto by degree one, injective by expansivity of \(L\) and small uniform displacement, and respects integer lifts. Thus the same primitive code of \(L\) gives a genuine Markov code by \(H\), including the same number of periodic points per period and the same winding labels. Take the linear partition small relative to the common cone radius. Agreement for \(2j+1\) dates implies physical distance \(O(5^{-j})\) at the middle by the two-ended cone estimate. In particular the code Hölder constants are uniform. The linear boundary-avoiding word and boundary orbit membership pull through \(H\), so the bad-code word can be chosen once.

On that single primitive shift all real physical potentials pulled to the code are bounded in a common Hölder norm. After the usual bounded cohomology to future coordinates they form a relatively compact set in a weaker fixed Hölder norm, by the sup compactness and interpolation of variations. Every real potential in its closure has a simple positive leading Ruelle eigenvalue and a gap. Local perturbation of that simple eigenvalue and projection and a finite cover of the compact closure give uniform normalized gap, positive eigenfunction bounds, distortion and Gibbs constants. The padded-cylinder and fixed-word arguments of weighted_periodic_equidistribution.md §§3–5 then have uniform constants, including the correction for non-period-preserving codes. The classical equilibrium projects to area by smooth volume preservation and the unstable-Jacobian formula, and the true \(p_h\) comparison is still relative to each word's positive mass. These facts give the uniform coding and gap choices used at each stage, not a claim that the original fixed-map equidistribution theorem itself had already stated this family.

## 4. What is and is not automatic outside this family

A sufficient **conditional** formulation for other maps is: a uniformly \(C^3\)-controlled real analytic area-preserving perturbation of \(L\) with the same strict cone, coding, local displacement and chart bounds above; a globally consistent physical odd-sector quantization with one sector per periodic root, exact Abel action, the same deck/prequantum transitions and no extra orbit-dependent scalar; a one-edge phase with uniformly coercive centered contour, small twist-Hessian perturbation and a uniformly strip-analytic actual amplitude with \(B_0=2\sqrt{\mathcal F_{Qq}}\), imaginary first \(h\) jet and uniform \(O(h^2)\) analytic remainder; uniform graph domination as in (4.7), physical Hölder bounds for the scalar and derivatives of the finite jets. For the critical version retain the conditional Gaussian form (6) and strict polynomial recurrences, the nonvertical symplectic frame and the exact endpoint multiplier identities. With uniform versions of these hypotheses the downstream estimates apply verbatim.

The concrete family in §1 is open in the real **finite Fourier coefficient space** at the original symbol, not a theorem about an open neighborhood of arbitrary analytic area-preserving maps in an infinite-dimensional topology. General small analytic perturbations may lack even the required deck-compatible quantization or may have a different subprincipal amplitude. The finite-support proofs alone are not a blanket theorem for infinite Fourier tails. No centralizer, non-reversibility, arithmetic nonresonance, winding-sector sign or lower bound, pressure-curvature coefficient, literal-\(\tau\) numerical witness, or full form-factor/Sine₂ claim is being transported here. In particular retaining the same deck **identity** is not a family theorem for any other winding **statistic**.
