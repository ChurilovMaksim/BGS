# Actual nonlinear terminal chord transform conjugates one-endpoint swap to the four-corner cotangent lift with exact area phase

**Native scope.** Use the genuine infinite corrected terminal transform of TRACE1524, its exact pure magnetic mixed envelope and half-density 9aa62b43, and the actual transverse stable/unstable product chart of the fixed Anosov map. We prove an exact local canonical relation identity: exchanging one chord endpoint between two copies becomes the physical four-corner swap of actual unmarked base roots, with exact oriented physical rectangle phase and cotangent-lift Jacobian. This identifies the principal geometric conjugation of the exact full terminal Fourier transform, not just its frozen quadratic model. It does NOT prove a finite modular operator implementation of that conjugation, an all-grid inverse frame, equality of local graph feedback terms, or the full signed same-M pair skew cancellation.

## 1. Matched endpoint coordinates and generating one-form

Use J=[[0,1],[-1,0]], σ(a,b)=a·Jb, ordinary physical guiding Fourier parameter ξ=k/N and v=Jξ. For an original base point x, TRACE1524's true infinite displaced root is y=H_v(x)=W^s(x)∩(W^u(x)−v), and z=y+v. Thus y has the stable-leaf label u_x and z the unstable-leaf label s_x. Equivalently

    x=[y,z]=W^s(y)∩W^u(z),   ξ=−J(z−y),   v=z−y.

Work in a common sufficiently small lifted product chart (and a smaller interior domain) so all these bracket intersections are the actual unique local ones. Label coordinates (u,s) such that constant u is stable leaf and constant s unstable leaf. The pure magnetic terminal function exp(2πiN s(x,ξ)) (separate unitary vertical feedback) has exact mixed envelope by 9aa62b43

    q=∂_ξ s(x,ξ)=H_v(x)+v/2=(y+z)/2,
    p=∂_x s(x,ξ).

Its Fourier synthesis kernel in the input position q has phase s(x,ξ)−q·ξ. Thus the canonical covector sign is output p=∂_x s and input ξ=−∂_q phase. In particular

    ds=p·dx+q·dξ,   p·dx−ξ·dq=d(s−ξ·q).                  (1)

These are equalities of actual C¹ generating functions on the chosen real lift (the mixed derivative is continuous as shown in 9aa62b43; no pure C∞ x regularity is presumed). Define the symmetric endpoint one-form θ(a)=½σ(a,da). With ξ=−J(z−y), q=(y+z)/2, direct differentiation gives

    ξ·dq=θ(z)−θ(y)−½ dσ(y,z),   ξ·q=−σ(y,z).

Substituting in (1), put

    G(x;y,z)=s(x,ξ)+½σ(y,z),
    p·dx=θ(z)−θ(y)+dG.                                    (2)

The signs above use the physical Fourier index of TRACE766 (negative Weyl cocycle), not the separate matrix shift/modulation label order. Equation (2) is exact without freezing K or replacing a nonlinear leaf rectangle by its tangent quadratic.

## 2. Exchange one endpoint: exact geometric map and base-phase independence from covectors

For two copies take endpoints (y_1,z_1),(y_2,z_2) and bases x_i=[y_i,z_i]. Exchange only z_1,z_2, keeping y labels (the alternative exchange of y labels differs by the two-copy permutation). This is the ordinary one-endpoint swap of chord phase-space variables: it exchanges the two z endpoint coordinates and leaves the other endpoint coordinates fixed. Its sum θ(z)−θ(y) is unchanged exactly. Let new base points be

    x'_1=[y_1,z_2]=(u_1,s_2),   x'_2=[y_2,z_1]=(u_2,s_1) = T(x_1,x_2),

with the displayed ordered T swapping stable labels. Pair's 9aa/cecf convention swaps unstable labels instead; composing with the overall copy permutation interchanges those orders, with the same local area conclusions. The base transformation is **independent of original covectors**, not merely to leading order, because u(y_i)=u(x_i), s(z_i)=s(x_i). The new v'_i=z_(3−i)−y_i and ξ'_i=−Jv'_i are the exact corresponding terminal parameters, all within the small local parameter chart by choosing the inner common ball sufficiently small.

Subtract (2) for the two-copy input from its two-copy output. The endpoint forms cancel, so with x=(x_1,x_2), x'=T x and paired covectors p,p',

    p'·dx'−p·dx=d A,
    A=Σ_i G(x'_i;y_i,z_(3−i))−Σ_i G(x_i;y_i,z_i).         (3)

Since x,x' are fixed when varying the input terminal parameters at fixed bases, the left side vanishes on all such variations. Thus A is independent of these input parameters on the connected local domain. In particular it can be evaluated at v_1=v_2=0: the straight parameter interpolation from any admitted small v to zero remains in the chosen larger local chart (the fixed inner margins and |H_v−x|≤C|v| suffice). This proves the base-phase conclusion without needing to differentiate the stable charts to arbitrarily high pure order. The mixed Hessian nondegeneracy of 9aa62b43 guarantees the local invertibility of ξ→p at fixed x, so this is a genuine cotangent canonical relation, not an underdetermined endpoint parametrization.

## 3. Exact value and orientation of the base action

At v_i=0 the original endpoints y_i=z_i=x_i, G(x_i;x_i,x_i)=0. After the swap, let R=(u_1,s_2), S=(u_2,s_1), v'=x_2−x_1, ξ'=−Jv'. The new pair is (R;y=x_1,z=x_2) and (S;y=x_2,z=x_1), with opposite terminal parameters. The two output +½σ(y,z) terms cancel exactly. Thus

    A(x_1,x_2)=s(R,ξ')+s(S,−ξ').                          (4)

We evaluate this true pure magnetic sum by invariant leaf transports. For x=[y,z], take the stable leaf arc x→y and unstable leaf arc x→z. Comparing the positive-time marked trajectory following y with x uses only the actual invariant stable connector; comparing negative times following z with x uses only the actual invariant unstable connector. Because the lift is connection-preserving and each leaf connector is mapped to the same ordered leaf arc, the intermediate comparison factors telescope exactly on either side. At remote times the connectors shrink exponentially. Equivalently take finite root branches and pass to the infinite connector limit of TRACE1524, or compare the straight chord formula to leaf paths: the differences at each date are small-loop holonomies and telescope, with only the local seam remaining. At the mark the exact ordinary magnetic transport is e(ξ·y) times P_(z→y)^straight at level N (TRACE1524's e^{2πi k·y} convention). Hence the normalized pure magnetic generating phase in this local lift is

    s(x,ξ)=ξ·y−Area[x→z along unstable, z→y straight,
                                  y→x along stable].        (5)

The loop sign is that of TRACE1524: oriented area defined with σ gives exp(−2πiN Area). Equation (5) follows exactly at quantized parameters from the actual connection and on the continuous local real lift by the same real chord formula normalized at zero (or integrated envelope). No deck loop is created here since every local endpoint and bracket is kept in one lifted chart. The two opposite terms of (4) have explicit terms ξ'·x_1−ξ'·x_2=−ξ'·v'=0, and their straight chords cancel with opposite orientations. The remaining loop is

    R→x_2 (unstable) →S (stable) →x_1 (unstable) →R (stable).

Define j(x_1,x_2)=∫_(u_1)^(u_2)∫_(s_1)^(s_2) ρ(u,s) ds du, with the true physical chart area density. The oriented loop just found is the reverse of x_1→S→x_2→R→x_1, so its physical area is −j. Combining (4)–(5) gives the exact base action

    A(x_1,x_2)=j(x_1,x_2).                                  (6)

This is the actual nonlinear rectangle integral, not uv, and it has the original connection sign. T reverses j. Equation (3) therefore is the cotangent lift of the genuine four-corner swap plus the exact one-form shift dj (at the input base). In output coordinates the phase is j(Tx')=−j(x'), matching the sign of Pair cecf's actual inverse-join four-corner factor. Swapping y instead of z permutes both output copies and preserves the same sum (4).

## 4. Principal half-density and the exact local Hermitian candidate

The corresponding local cotangent-lift pullback operator with principal half-density, interpreted on physical product area², is

    R_pr f(x') = sqrt(Jac T(x')) exp(−2πiN j(x')) f(Tx').      (7)

Indeed the action at the output is −j by (6), and the half-density for the inverse map T^-1=T uses the positive physical Jacobian. This is the same principal phase/amplitude as the actual isolated physical four-corner switch theorem cecf2e24/TRACE599, written in the chosen stable-swap order (the other order is the overall copy permutation). The explicit density ratio is Jac T(x_1,x_2)=ρ(R)ρ(S)/(ρ(x_1)ρ(x_2)) with absolute Jacobian, independent of the order of the two corner outputs. As an actual continuous operator on a T-invariant chart-pair domain, (7) is self-adjoint unitary: |weight|²=Jac T and T²=I, j∘T=−j, so the two weights multiply to one. This exact operator is the natural local candidate, not an arbitrary abstract rotation.

The terminal FIO's actual principal amplitude from 9aa62b43 is sqrt(det D_x∂_ξ s)=sqrt(Jac H_v), with the true x,v dependence. For the conjugated canonical relation the principal half-density in (7) is the compatible cotangent-lift half-density. At the differential level this can be checked without invoking global quantization: D_ξ p has determinant Jac H_v, and since x'=T x, the covector map in (3) has p'-derivative (DT)^(-T) at fixed x. Thus the parameter-fibre Jacobians satisfy

    |det(∂ξ'/∂ξ)_x| = [∏_i Jac H_{v_i}(x_i)] /
                     [|det DT(x)| ∏_i Jac H_{v'_i}(x'_i)].

The input and output mixed determinants and this fibre determinant give exactly the expected cotangent-lift area factor. One must not merely multiply the two frozen terminal amplitudes and omit the fibre Jacobian. The unitary O(N^-1) feedback phases in the actual terminal factors are **separate** from this principal pure connection identity; numerical equality of their separate crossed vertical histories with the isolated ordinary four-corner feedback is not asserted. They can differ near the seam since translation preserves the incoming vertical graph rather than resetting it to the actual unmarked invariant graph at the new base. These factors need the genuine relative localized transfer if retained.

## 5. Exact geometry versus still open finite marked operator and signed pairing

Equations (2)–(8) (where the final displayed operator is (7)) identify the classical canonical conjugation and principal half-density of the actual one-endpoint swap through the full nonlinear terminal generating function. In particular this is not the flat full-swap identity nor a claim that the source/target phase-space symbols automatically commute with an artificial shear. The real finite Weyl labels, folding/deck transitions, two cut-dependent physical tensors, finite trajectory corrections and selected earlier histories still enter the actual quantum/graph word. Turning (7) into a uniform finite operator conjugation requires a genuine local FIO frame with controlled alias remainders and composition through the endpoint swap. The area synthesis of 04d5d6fb gives an approximate right inverse on its logarithmically shrinking macro band, not an inverse on arbitrary signed atomic periodic-root measures or on the entire phase-space grid. In particular the endpoint exchange can send covectors of size up to the physical chart scale r, and the near-tight synthesis has currently been shown only for |ξ|=O(1/log N), generally narrower than the coarse prescribed encounter radius. Projection, tails and history-dependent masks cannot be dropped. Finally even a correct implementation of the Hermitian R_pr does not by itself make a rank-one outer product of distinct source/target entry modes Hermitian; it needs the actual synchronized matched-mode transfer of the four-root representation. The local canonical bridge is exact; that signed operator identification and full BGS/J₂ remain open.
