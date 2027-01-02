# Exact single-port induced feedback phase budget and microscopic rotated-port obstruction

A principled candidate route to native rank-one reflection stationarity is to compare nearby apertures, rather than trace a long signed root pair. This note identifies an exact obstruction to the simplest such route. The result is general finite unitary algebra and applies to actual dark-free physical induced returns without any orbit cancellation. It is not a new scalar BGS value.

## 1. Single-port unitary feedback and exact common-origin phase budget

Let P' be a hard aperture of rank r+1 for any finite unitary U, with strictly stable complementary compression so its exact analytic induced V'(z) is contraction in |z|<1, unitary on the circle, and V'(0)=0. Split off a fixed rank-one port, with matrix blocks

    V'(z)=[[A(z),B(z)],[C(z),D(z)]],  D scalar.

For |w|=1 the one-port feedback is V(w;z)=A+B w(1−wD)^−1 C, the exact remaining rank-r induced return after terminating that port with phase w. Away from the finite singular boundary points it is unitary (standard colligation cancellation; follows directly from preservation of norm with port output/input related by w), and V(w;z) V(1;z)* differs from identity by rank at most one. By block determinant,

    det V(w;z)=−det V'(z) (w−overline D)/(1−wD),

since det(V'−w^-1 E_v)=det(V')(1−w^-1 overline D) for boundary unitary V'. Thus the only nontrivial relative phase is the ratio of scalar Blaschke factors b_D(w)/b_D(1). Its continuous increasing lift as w=e^{iφ} rotates from 1 is denoted Ψ_z(φ), with Ψ_z(0)=0. The derivative is the ordinary Poisson kernel

    dΨ_z/dφ=(1−|D(z)|²)/|e^{iφ}−overline D(z)|²
            = Re[(1+e^{iφ}D(z))/(1−e^{iφ}D(z))].           (1)

If B=C=0 at isolated points this formula is interpreted by a.e. continuity; if D is scalar inner identically on the circle then the port is exactly decoupled, V(w)=A independent of w and no rank-one perturbation occurs. Otherwise |D(e^{iθ})|<1 a.e. (finite rational analytic Schur function); possible boundary equality points form a finite set. For fixed φ, the real Herglotz expression in (1) is positive harmonic in z and has value 1 at z=0. Its boundary integral is ≤1, by radial Fatou, and equals 1 if it has no singular boundary mass. We need only the inequality: a boundary point with D unit and e^{iφ}D=1 could contribute an atom to the harmonic measure, so asserting equality for every φ without this qualification would be false. For noninner finite D, only finitely many possible boundary φ are exceptional (where |D|=1); for all other φ the function extends continuously and equality holds. Integrate the nonnegative derivative over φ, and by Tonelli obtain for 0≤φ≤2π

    E_θ Ψ_{e^{iθ}}(φ)=φ.                                   (2)

In the decoupled inner case the actual relative operator phase is zero, not the formal winding branch of the cancelled Blaschke formula; only inequality ≤φ is needed and trivially holds. For negative φ use the corresponding signed increasing lift and get E|Ψ|≤|φ|. Consequently for any fixed port and microscopic feedback w=e^{iη/r},

    P_θ(|Ψ|≥ε)≤|η|/(r ε).

This is an exact deterministic, dimension-uniform resonance budget. Even if D occasionally approaches 1 within 1/r, microscopic target shifts cannot turn into a finite rank-one reflection on a positive fraction of the common angular origin via a single fixed port. No assumption on the actual D law, relative QE, or proper delay distribution enters this inequality. This is directly relevant to attempts to derive fixed-phase rank-one stationarity by shifting the microscopic induced target and eliminating a port. The determinant identity det(λI−V')=(λ−D) det(λI−V(1/λ)) remains eigenvalue-dependent feedback, not a fixed φ reflection.

## 2. Rotated auxiliary eigenstate ports cannot create a typical microscopic resonance while preserving relative QE

A natural attempt to amplify such feedback is to choose K=o(N) actual eigenstates e_j of U with eigenangles θ_j, and an aperture P0 of rank r in their orthogonal complement. Rotate each orthonormal p_j in P0 with e_j by angle η_j (j≤min(K,r)), replacing p_j by cosη_j p_j+sinη_j e_j, leaving other directions unchanged. Assume a=r/N→0 and sin²η_j≤C a. This is exactly the scale that assigns the selected eigenstates the typical aperture weight a, avoiding the slow fake crossings obtained by including these eigenstates at full weight one.

In boundary Cayley coordinates H_U(θ)=diag(cot((θ−θ_j)/2)) in the original eigenbasis (a harmless common sign can be fixed consistently), the induced Cayley matrix is exactly the compressed H_U by the Schur resolvent identity. With C0 diagonal cosη_j on the rotated aperture coordinates and one elsewhere, its new matrix is therefore

    H_new=C0 H_old C0 + diag_j(sin²η_j cot((θ−θ_j)/2)).    (3)

No approximation or off-diagonal term: P0 is orthogonal to the invariant selected eigenspaces. With the actual induced microscopic H scaling r, the added normalized diagonal term has operator norm at most C/N max_{j≤K}|cot((θ−θ_j)/2)|. Exact uniform-origin union bound gives

    P_θ(||added/r||>ε)≤ C K/(N ε)→0.

If H_old/r is tight in operator norm (as under the previously proved local Gram reciprocal matching and unit-intensity bounds), then ||C0−I||≤Ca also gives ||H_new/r−H_old/r||→0 in probability. The apparent finite scalar feedback resonance at distance a from θ_j is only O(1) in H, not order r; a genuine normalized order-one resonance at distance a/r=1/N occurs with negligible origin mass for K=o(N). This is an exact obstruction to creating a root-independent typical rank-one shift through slightly rotating a sparse set of auxiliary physical eigenstate ports. Larger rotations can create slow selected crossings and violate the relative aperture mass premise. This does not preclude more complex collective processes with many interacting channels, and does not prove or disprove native rank-one stationarity.
