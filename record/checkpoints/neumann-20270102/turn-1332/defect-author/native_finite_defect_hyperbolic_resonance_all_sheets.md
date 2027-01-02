# Singular returning orbits at bounded arithmetic defects of the bare Heisenberg resonance

Take the literal 2D FM-001 quantum map at τ=10⁻⁸⁰, N=41ⁿ, 5N/4≤m≤7N/4. Use L, H=L^{-T}, actual returning-twist group X_m, F_{m,χ} full and B_{m,χ} bare true return matrices, and b(χ)=|tr_N(B_{m,χ}*F_{m,χ})|². Fix integers B≥0 and D≥1. For 0≤b_0≤B, write q=41^{b_0}, M=N/q. Consider clocks with
\[
                  L^m\equiv L^d\pmod M,\qquad |d|\le D.                              \tag{1}
\]
Here d is an integer offset; d=0 and d≠0 give different statements. For large N the distinct fixed d's cannot be congruent mod M. These are concrete physical clocks: when n>b_0 the condition is precisely m≡d mod 5·41^{n-b_0-1}. In particular the covered sparse clocks include exact nonzero offsets from each large scalar resonance, and bounded-conductor detunings from such offsets. No uniformity for arbitrary increasing B or D is claimed.

**(i) Nonzero offset d:** There exists a common s_N→∞ such that, uniformly over *every* clock satisfying (1) with 0<|d|≤D, and every individual sheet χ,
\[
                    \sum_{t=0}^{s_N-1}b(H^t\chi)\le1+o(1).                         \tag{2}
\]
In particular every single periodic cycle's averaged fidelity vanishes, and on bounded-period sheets it vanishes pointwise, including at the originally distinguished zero twist. There is NO conductor hypothesis on the displacement or requirement on its distribution. This is a true all-clocks-of-the-stated-class assertion; the density-one-clock theorem eca6ce76 alone does not provide estimates at these specific congruence classes.

**(ii) Center d=0:** In this case w^M(χ)=(L^{Tm}−I)·tildeχ mod M is a well-defined H-equivariant epimorphism to (Z/M)². Every single H-orbit at which the additive order of w^M tends to infinity has averaged b→0, uniformly as in 3c260c02, now for the whole bounded-defect window 0≤b_0≤B and not only exact scalar all the way mod N. Mixtures with order tending to infinity in probability satisfy the same. No assertion for a bounded-order target at d=0 and no pointwise bound on a chosen position of an individual long cycle in either case.

## 1. Why the actual long bare return is a bounded Weyl packet near one fixed affine dynamics

Use the original ordinary-midpoint flat comb with normalized Weyl basis W_0(v), v mod N chosen with fixed representatives, and its true deck displacement, as in 69d059e8 §2. For every integer label v,
\[
 B_{m,\chi} W_0(v) B_{m,\chi}^*
       =e( v\cdot w/N) W_0(L^m v),\qquad w=(L^{Tm}-I)\tilde\chi\in\mathbb Z^2.      \tag{3}
\]
At d≠0 this lift w is generally NOT defined as a homomorphism mod M or N. None is needed in (i). Let E=L^d and let M_E be the fixed zero-characteristic metaplectic matrix implementing E on these flat Weyls (the literal bare step to the dth power, or the inverse when d<0). Regard this single matrix in each identified flat-coordinate fibre; it is not asserted to be the physical d-step monodromy of that fibre. Put U=B_{m,χ}M_E*. The ordinary midpoint W_0(v) is 2N-periodic in each coordinate without an additional central sign. Since L, E, E^{-1}≡I mod 2 and M is odd, (1) gives L^m E^{-1}≡I mod 2M. Thus on the subgroup of labels qu, u∈Z²,
\[
       U W_0(qu) U^*=e(q u\cdot E^{-T}w/N) W_0(qu).                            \tag{4}
\]
This uses both the true deck numerator and the actual parity choice.

Expand U in the N² orthonormal flat Weyls. Conjugation by W_0(qu) multiplies the coefficient of W_0(v) by an explicit character e(± qσ(u,v)/N), with the fixed nondegenerate unimodular symplectic form σ. Equation (4) makes U an eigenvector for *every* such conjugation; hence the nonzero coefficients have indices in ONE coset mod M in both coordinates, namely v=J E^{-T}w mod M for a fixed integral symplectic sign/axis identification J. The annihilator of all qu has q² elements in (Z/N)². Write therefore
\[
          B_{m,\chi}=\sum_{v\in S_{m,\chi}} c_v W_0(v)M_E,\qquad
          |S_{m,\chi}|\le q^2,\quad \sum |c_v|^2=1,\quad \sum |c_v|\le q.             \tag{5}
\]
While all the coefficients, centers, phases and ordinary representatives may vary with χ,N,m, the number bound is fixed. No exact Gauss sum or lower estimate on a particular coefficient is needed, and no eigenfrequency of the perturbed map is deleted.

## 2. A two-sided affine obstruction at every fixed short lag for d≠0

At every fixed r≥1 use the actual short relative unitary D_{r,ζ}=F_{r,χ}M_{r,χ}* on ζ=H^rχ, whose fixed-time classical map R_r is real analytic, of degree identity and not a translation (eca6ce76 §1). Briefly, a putatively affine G^r implies G commutes with a hyperbolic affine map of linear part S^r; subtracting the mean in the lift equation and iterating forwards/backwards forces G affine, impossible for the nonzero exact first harmonic of the fixed kick. Consequently R_r is genuinely nonlinear at every fixed r. The short Egorov here is for fixed r, not m.

**Affine rigidity lemma.** Let R be analytic of degree identity on T² and nontranslation. For any fixed hyperbolic integral E' and any two translations y,z, the maps R T_y E' and T_z E' R cannot agree on a positive-volume set. Otherwise real analyticity makes the maps agree everywhere. A lift R(x)=x+h(x) with h continuous periodic would then satisfy
\[
                h(E'x+y)-E' h(x)=c
\]
with some constant c (the lifted identity differs from equality by a single constant integer deck vector). Integrate against Haar, preserved by T_y E'. Subtracting the mean gives h_0(E'x+y)=E'h_0(x). Forward and backward iterations through the same bijective affine map are bounded, so the unstable and stable components of h_0(x) both vanish. Hence R was a translation, a contradiction. It is crucial here that the two translations may be DIFFERENT: the two Weyl-packet terms below need not coincide. The same lemma holds for an ergodic integral E' of possibly neutral spectrum, by the two-sided Fourier recursion of 8652a872 §2, but the stated FM-001 theorem needs only hyperbolic E'.

For fixed E=L^d, d≠0, each V_v=W_0(v)M_E implements (up to the fixed Fourier/symplectic axis convention) a canonical map T_{v'}E', where E' is fixed hyperbolic. Along any subsequence with the two translations in V_u,V_v converging, the canonical commutator V_u* D_{r,ζ} V_v D_{r,ζ}* has limiting fixed set of measure zero by the preceding lemma. Indeed a positive fixed set is a positive-volume agreement of R_r T_y E' with T_z E' R_r, after an area-preserving change of variable. Uniform fixed-time Egorov in changing sheets and Weyl translations is as in eca6ce76 §1: the metaplectic factor is fixed and smooth observables transported by translations stay in bounded seminorm classes. The disjoint-neighborhood trace partition (standard fixed-time form: Marklof–O'Keefe, Nonlinearity 18 (2005), Prop. 5.1, https://doi.org/10.1088/0951-7715/18/1/015 ) then gives
\[
           \sup_{\zeta,u,v}|\operatorname{tr}_N(V_u^*D_{r,\zeta}V_v D_{r,\zeta}^*)|\to0.     \tag{6}
\]
Compactness of the two translations and uniform Egorov in the true rational twist give the supremum. The only possible E here range over a *fixed finite* set. Absolute summation of (5) twice costs at most q², fixed, so the full actual |tr_N(B*D B D*)|→0 uniformly in all m,χ of case (i), including in the principal fibre. No trace asymptotic for the bare product at m was used.

For each individual χ transport the genuine m-step bare returns at H^tχ back to the starting fibre by the t-step physical paths, forming unit HS vectors Z_t as in eca6ce76 §4. By both cyclic identities the Gram entry at t≠s has exactly the modulus of the preceding full correlation at lag |t−s| on the later sheet. For any fixed number l the Gram therefore tends to identity in operator norm uniformly in these clocks/sheets. Its pairing with the actual unit F_{m,χ} is exactly b(H^tχ) after modulus square. Bessel with the Gram operator norm gives (2) for fixed l; diagonalizing over l and the finitely many offsets/defects gives one s_N→∞ with off-diagonal row sum o(1). This makes no claim that arbitrary one point of an orbit whose period also tends to infinity is individually small.

## 3. At the scalar center the proper quotient survives exactly

When d=0, C=L^{Tm}−I≡0 mod M so (w mod M) is well-defined independently of the fundamental square; C commutes with H, giving exact equivariance; C^{-1}a is an actual returning twist mapping to any a mod M, giving surjectivity. In (5) E=I and v≡Jw (M). The single-relevant-strip trace criterion eca6ce76 §1 supplies a fixed nonzero k_r for each r such that outside ||k_r·v/N||_T<ε the traces in (6) tend uniformly to zero even with arbitrary u. If ANY index in the packet is bad, multiplication by q= N/M shows
\[
                 \|k_r\cdot Jw/M\|_{\mathbb T}<q\epsilon.
\]
The actual residue orbit of w mod M is traversed uniformly on each individual sheet orbit. By 3c260c02 §2 the last strip has vanishing upper proportion as the additive order tends to infinity and then ε decreases, uniformly for the finite allowed q; this includes isotropic and nonprimitive residues after dividing their common p-power. On the good positions the finite packet costs at most q² times the uniform trace-null bound. On the bad positions the original entire unitary correlation is bounded by 1. Hence the mean absolute short correlation tends to zero separately on each qualifying whole orbit. Apply exact physical cyclic Fejér on that orbit (3c260c02 §3) and then let its fixed lag cutoff grow to obtain (ii). At bounded additive order no above strip argument applies.

**Scope and credit.** This is a fixed-physical-strength, bare-referenced full Hilbert–Schmidt process statement. Existing literal TRACE1513 remains quantitative for the zero-twist clock average. Density-one-clock arbitrary-orbit and every-clock uniform-whole-ensemble estimates do not imply (i) at these *specified* sparse clocks. Neither the finite coset reduction nor affine rigidity is claimed as new in isolation. No statement about unreferred eigenphase local universality, the signed quantum form factor, cold Half, or J₂ follows.
