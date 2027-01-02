# The exceptional scalar clocks: individual high-conductor Bloch cycles still lose bare process fidelity

Use the original FM-001 fixed map at literal τ=10⁻⁸⁰, N=41^n, 5N/4≤m≤7N/4. Use L, H=L^{-T}, the actual returning sheet group X_m=ker(H^m−I), and the bare and fully perturbed return matrices B_{m,χ}, F_{m,χ} from the corrected comb formula 69d059e8 §2. Here and only here restrict to the **bare scalar residues** L^m≡I mod N. In our interval these are genuine clocks (m multiples of 5·41^{n−1}); they are precisely ones not handled by naively assuming the long bare dynamics mixes every Fourier label. Let b(χ)=|tr_N(B_{m,χ}*F_{m,χ})|². There is a canonical quotient
\[
 w_m(\chi)=(L^{Tm}-I)\tilde\chi\bmod N\ \in(\mathbb Z/N)^2 ,
 \qquad q_m(\chi)=\mathrm{ord}_{\rm additive}\big(w_m(\chi)\big).
\]
Neither choice of coordinate lifts nor cyclic position of a sheet affects q_m. **Theorem:** for any Q_n→∞,
\[
  \sup_{m:\, L^m=I\ (N)}\quad
  \sup_{\substack{\mathcal O\subset\mathcal X_m\ {m any\ single}\ H{\rm -orbit}\\q_m(\mathcal O)\ge Q_n}}
   \frac{1}{|\mathcal O|}\sum_{\chi\in\mathcal O}b(\chi)\ \longrightarrow 0 .
\]
The supremum over empty eligible families may be set to zero. Equivalently, any sequence of H-invariant probability measures at those clocks on which the additive conductor tends to infinity in probability loses the entire bare-referenced process fidelity, even if the measure is singular to uniform sheet counting. The supremum over per-sheet adapted phases tested against *stationary* unit-norm fields on each such H-orbit vanishes as well. This does not claim that b→0 pointwise at a chosen point of a long cycle. Bounded conductor, including the scalar zero-displacement/untwisted case, is NOT covered. The theorem is not a trace estimate for the unreferenced physical spectrum.

## 1. The actual scalar clock is not the scalar bare return on every twist

Set C=L^{Tm}−I, so Cχ is integral on X_m (in the fixed square), and C≡0 mod N. Thus the quotient homomorphism w_m on the sheets is well defined; it is surjective, since the lift C^{-1}a is a returning twist for every a∈Z² (C is real-invertible). The fibers have equal cardinality. Commutation C H=H C gives w_m(Hχ)=H w_m(χ) mod N EXACTLY; a recentering changes the integer by a multiple of N. Each individual H-cycle projects with equal multiplicity onto the entire corresponding modular orbit of w_m.

Use ordinary flat Weyl labels/midpoint, not a basis selected for the returning matrix. Exact covariance is
\[
      B_{m,\chi} W_0(u) B_{m,\chi}^{*}
           =e( u\cdot w_m(\chi)/N) W_0(L^m u).
\]
See 69d059e8 §2 and e4a9f70c §1 (transpose convention of those statements). Since L≡I mod 2 and N is odd, at precisely these clocks L^m≡I mod 2N. Therefore W_0(L^m u)=W_0(u) **also with the ordinary unreduced signs**. In the irreducible flat comb this is precisely the adjoint of a Weyl translation; any projective scalar of B cancels. Its actual classical displacement is w_m(χ)/N up to a fixed integral unimodular identification of symplectic and Fourier labels and a fixed sign, neither depending on N, m or χ. The scalar in the theorem title describes the linear return, not uniform identity of the bare adjoints across returning twists.

## 2. Anti-concentration in every linear strip on a *single* high-conductor orbit

The following elementary statement does not suppose a nonzero norm/conic parameter for w. Fix nonzero k∈Z², p=41. Let q=p^s and z be any primitive vector in (Z/q)². With empirical uniformity along the actual H-orbit one has, uniformly in z and in the strip center,
\[
   \lim_{\epsilon\downarrow0}\limsup_{s\to\infty}
      \sup_{z,t_0} \Pr_j\big(\|k\cdot H^j z/q-t_0\|_{\mathbb T}<\epsilon\big)=0.          \tag{1}
\]
Here j is uniform over the distinct points of the orbit, not all primitive vectors. In particular vectors supported on a split eigenspace are permitted.

Since 2 is a nonzero square mod 41 the matrix H diagonalizes over Z_p with an integral invertible eigenbasis and reciprocal eigenunits λ,λ^{-1}. Mod p their order is 5, and H^5=I+pD with D invertible mod p; the binomial lift gives ord_{p^s}(λ)=5p^{s−1}. The index in all units is thus 8 at each s. Both coordinates of k in this eigenbasis are nonzero in Q_p: the eigenline directions are quadratic irrational over Q, so no nonzero rational integer row annihilates either. Let K(k) be the maximum of their two finite valuations. In this basis k·H^j z = A x+B/x mod q, with x=λ^j, A and B products of the corresponding components of k and z. Since at least one z-component is a unit, e=min(v_p(A),v_p(B),s)≤K(k) when s>K(k). Divide A,B by p^e, obtaining a,b mod p^t where t=s−e, with at least one a unit or b unit. The phase as an element of R/Z is thus the residue (a x+b/x)/p^t on a uniformly traversed unit subgroup of fixed index 8. Uniformity follows from the actual period of a primitive z and from equal fibers under reduction mod p^t.

Fix an integer J≥1 and then t>2J. Remove the critical x with a x²−b=0 mod p^J. If a is not a unit then b is a unit and there are no such x. If a is a unit then the unit quadratic congruence has at most two solutions mod p^J (or none), by the invertible derivative 2x. Thus the removed proportion on our subgroup is ≤C p^{-J} (C can depend only on p). For the rest the derivative a−b/x² has valuation d<J. Inside each fixed unit class c mod p^J with this property, d is constant. For x,y in that class
\[
      (a x+b/x)-(a y+b/y)=(x-y)(a-b/(xy)),
\]
and the second factor has the same valuation d (congruence mod p^J). Consequently each output has at most p^d preimages in this class mod p^t; across all classes at most p^{2J} will suffice. A cyclic interval of normalized length ≤2ε contains ≤2ε p^t+2 possible residues. Dividing by the subgroup size gives an upper bound C[p^{-J}+p^{2J}(ε+p^{-t})]. Let first s→∞, then ε↓0, then J→∞. This proves (1), including when one of the two eigencomponents of z vanishes modulo q. No equidistribution assumption or exclusion of the zero conic was used. Apply it to w_m divided by its common p-power: normalization by N becomes normalization by its additive conductor q, and H preserves primitivity. A fixed unimodular coordinate identification is absorbed into k. Even on this arithmetic scalar locus all non-small conductors remain plentiful, since w_m is surjective and counting on the complete group pushes forward uniformly; but rarity of small conductors is NOT what proves the assertion for one orbit.

## 3. Fixed-lag trace nullity and exact stationary readout

For each fixed r≥1 use D_{r,ζ}=F_{r,χ} M_{r,χ}* on the final sheet ζ=H^rχ, its actual short bare path M, and its analytic near-identity classical canonical map R_r. Independently checked source eca6ce76 §1 gives: R_r is not a translation (centralizer of a hyperbolic affine iterate and the true kick's nonzero first harmonic). For some nonzero integer frequency k_r of its lift displacement, R_r T_v R_r^{-1} cannot agree with a translation on a positive-volume set unless k_r·v is integral. Indeed analyticity turns positive measure into equality; the lift's difference of displacements must be constant, with zero mean, forcing that Fourier condition. The actual finite-time quantizations obey Egorov uniformly in changing sheets and translations. The partition-of-unity trace-null proof on a fixed-set complement gives
\[
 \sup_{\zeta,\;v_N,\,u_N:\,\|k_r\cdot v_N/N\|\ge\epsilon}
  |\operatorname{tr}_N(W_0(u_N)^*D_{r,\zeta}W_0(v_N)D_{r,\zeta}^*)|\longrightarrow0
\]
in torus-displacement labels, uniformly for each fixed ε>0. This uses no Egorov at m. The standard fixed-time reference for the microlocal trace criterion is Marklof–O'Keefe, Nonlinearity 18 (2005), Prop. 5.1, https://doi.org/10.1088/0951-7715/18/1/015 ; its use here is along moving translations with uniform fixed smooth test seminorms.

Take the true scalar-clock correlation c_r(ζ)=tr_N(B_{m,ζ}* D_{r,ζ} B_{m,ζ} D_{r,ζ}*). The two occurrences of B are the same Weyl translation, projective phases cancel. Its modulus therefore tends uniformly to zero away from the k_r-strip, and is ≤1 everywhere. Apply (1) on ANY single orbit with conductor→∞, not a second averaging of different orbits; it proves average |c_r|→0 uniformly in the stated sequences. Each fixed lag may have its own k_r and each strip estimate is for a fixed k_r. There is no assumption of independence between several consecutive positions of a sheet.

On the matrix-field Hilbert space of this ONE finite cyclic orbit with its uniform probability, let Q transport by physical conjugation and H. This is unitary and Y=F_{m,χ} is stationary by the exact pointwise cyclic product identity. For any field X_χ=s_χ B_{m,χ}, |s_χ|≤1, exact bare chronology gives |⟨X,Q^r X⟩|≤E_orbit |c_r| even if s is freely selected on every sheet. Thus for every fixed R, and every stationary norm-one Y,
\[
  |\langle X,Y\rangle|^2\le R^{-1}\|X\|^2+
     (2/R)\sum_{r=1}^{R-1}(1-r/R)\mathbb E_{\rm orbit}|c_r|.
\]
It follows from taking arithmetic means of the first R cyclic translates before Cauchy–Schwarz. For the actual Y choose the scalar s=tr_N(B*F) to get (E b)^2≤(E b)/R+o(1), uniformly over qualifying orbits. First send N and the conductor to infinity, then R→∞. Nonnegative H-invariant laws are mixtures of orbit-uniform laws, proving the claimed extension. This adds scalar-clock individual singular-orbit control to eca6ce76's density-one-clock arbitrary-orbit theorem and e4a9f70c's every-clock but uniform ensemble theorem. It does not settle the small-conductor scalar-clock exceptional family, does not diagnose the fixed zero-displacement pins, and does not deduce any value of the physical unreferenced trace, J₂, or cold local spacings.
