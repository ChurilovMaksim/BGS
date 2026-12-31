# Tangent uncertainty excludes high-weight low-rank compact approximants by coherent-state variance

This is a general structural implication of the native universal tangent uncertainty theorem; it does not assert that physical near-horizontal frames have a compact approximant. Unlike pure Bott index arguments, it needs only the one-body tangent variance statement and normalized-HS distance to model words. It explains a distinct obstruction to the earlier large-highest-weight fixed-rank factor comparators, while leaving many finite/tensor models (including the explicit order-three Weyl product) untouched.

Let Wd be a probability law on U(N), and suppose for every pure unit v and traceless Hermitian A,

    E_w Var_v(w* A w) ≥ κ tr_N A²,     Var_v(A)=||Av||²−|<v,Av>|².

Let G≤U(N) be compact with an invariant irreducible summand W of dimension D. Suppose the tested words w can be projectively approximated by g(w)∈G with root-mean-square normalized HS error at most ε, meaning E_w inf_{g,z∈U(1)}||w−zg||²_(2,N)≤ε². Let A_1,…,A_m be Hermitian traceless matrices supported on W, whose real span admits the displayed basis transformed orthogonally by every g∈G, with

    Σ_a A_a²=C P_W,   C>0.

For each v_0∈W unit define δ=1−C^-1 Σ_a |<v_0,A_a v_0>|²∈[0,1]. Then

    sqrt(κ D/N) ≤ sqrt(δ)+3 sqrt(N/D) ε.                         (1)

No op-norm error multiplied by N is used; averaging over the model orbit makes the HS error sufficient.

Proof. Give v the law of g_0 v_0 for independent Haar model g_0. Schur on W yields E vv*=P_W/D; orthogonality of the adjoint basis implies Σ_a Var_v(A_a)=Cδ identically on this orbit, also at zg(w)v by scalar invariance. To avoid any measurable-selection issue for approximants, choose a countable dense set in compact projective group and first element within distance inf+ζ, let ζ→0 at end. Write R(x)=((I−xx*)A_a x)_a as a direct-sum vector for unit x. Since the operator sum of squares is C P_W, ||(A_a x)_a||≤√C and difference at x,y ≤√C||x−y||, and ||xx*−yy*||op≤2||x−y||. Therefore ||R(x)−R(y)||≤3√C||x−y|| for all units (including x outside W). In joint probability replace x=wv by y=zg(w)v; Minkowski gives

    (E_{w,v} Σ_a Var_{wv}(A_a))^1/2 ≤ √C(√δ+3√(N/D) ε),

using E_v||(w−zg)v||²=|| (w−zg)P_W||_F²/D≤(N/D)||w−zg||²_(2,N). Conversely the stated uncertainty bound for every v and every A_a, summed and averaged, gives ≥κ Σ_a tr_N A_a²=κ C D/N for the squared left side. This proves (1).

## Lie application

Assume the dominant W has a single connected isotypic type of G° (e.g. W is a primitive irreducible compact representation). For any G-stable orbit of represented nontrivial simple ideals, take orthonormal bases for the negative Killing forms, represented as Hermitian generators A_a on W and zero on W⊥. Automorphisms preserve these forms and permute ideals; their sum of squares commutes with the full G and is C I on W by Schur. The generators have zero trace because the Lie algebra is semisimple. The connected irreducible type is an external tensor of the simple highest-weight factors, tensor identity on multiplicity space. Choose v_0 a product of highest-weight vectors and any multiplicity vector. The quadratic Casimir on simple factor j is c_j=||Λ_j||²+2<Λ_j,ρ_j> (consistent metric on Cartan dual); the total squared generator expectation on the highest-weight vector is ||Λ_j||² since every root operator carries that vector into an orthogonal weight space. Consequently

    δ=(Σ_j 2<Λ_j,ρ_j>)/(Σ_j (||Λ_j||²+2<Λ_j,ρ_j>)).

The representations of ideals within a transitive orbit are transported by group conjugation, hence their highest weights agree up to isometric root-system automorphisms after choosing positive roots. Thus δ=2<Λ,ρ>/(||Λ||²+2<Λ,ρ>) for any one factor in that orbit. This is purely compact representation theory; the full primary Casimir theorem is not a native dynamical statement.

For D/N→1, ε=N^(-c) with any c>0 and native κ≥N^-o(1), (1) forces δ≥κ/2 for all sufficiently large N (weaken constants if needed). In particular ||Λ||≤4||ρ||/κ by Cauchy. On any fixed-rank simple type, ||ρ|| is fixed after Killing normalization, so Weyl's dimension product in finitely many positive roots gives defining representation dimension N^o(1). Thus no polynomial-dimensional fixed-rank high-weight factor can occur in such an approximate compact model. For example SU(2) spin j has δ=1/(j+1) with its natural angular generators; SU(3) highest weight (s−1,s−1) has δ=O(1/s), so the explicit fixed-rank high-weight tensor comparator for rare short-arc norm ratio cannot meet the stronger native tangent uncertainty at polynomial HS accuracy. This is not a classification of growing-rank representations, a prohibition on tensor factors of bounded dimension, nor a proof that a compact model exists or that native F₂=o(N).

The same argument permits an arbitrary compact group and a G-invariant generator family satisfying the hypotheses of (1). In particular it works without Lie theory whenever such a generator family and a coherent low-variance orbit are directly exhibited. No additional high-order Haar moments are assumed. For the actual native application, approximation of all required word factors in normalized HS yields approximation of their bounded-length products by triangle/telescope, but a general inverse from large physical common near-horizontal rank to such a compact model remains missing.
