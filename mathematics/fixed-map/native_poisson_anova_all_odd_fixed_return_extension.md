# All-odd extension of native Poisson ANOVA influence and radial-mask homogenization through fixed-date diagonal return suppression

**Scope extension only.** The previous independently audited Poisson influence/mask proofs used as their sole native input the fixed-date diagonal-return statement (9) on the literal tower. We prove that same input along **all odd N** directly by a dimension-independent argument. Consequently their exact influence limit and uniform mask homogenization hold along all odd dimensions for the original fixed coupling and zero-boundary fibre. No all-odd W6 matched evaluation, microscopic density pin, Sine₂ law or canonical pair limit follows from this extension. In particular we do not claim that the full WKB regular-slab collective-compactness theorem has been independently extended: its original regular-action input TRACE1439 explicitly starts with the 41-power tower.

The only newly needed assertion is
$$
 \boxed{\frac1N\sum_{i=1}^N |\langle\psi_{i,N},U_N^d\psi_{i,N}\rangle|^2
             \longrightarrow0\quad(N\to\infty\text{ odd})}     \tag{1}
$$
for every fixed integer $d\ne0$, uniformly in the choice of exact orthonormal eigenbasis $\psi_{i,N}$ of the actual generator $A_N$. We establish it below without WKB or an operator-norm transition compactness assertion.

## 1. All-odd semiclassical inputs at fixed dates

Use the original ordinary-half Weyl convention. The all-dimensional midpoint quantization note `all_dimensions_midpoint_quantization_20261129.md`, especially its exact product and bare covariance, and scalar equivalence to the original odd family, gives the following identities for every odd $N$. The product of Weyl monomials with labels $k,l\in\mathbb Z^2$ is the single monomial at $k+l$ multiplied by $e(\sigma(k,l)/(2N))$, where $\sigma$ is the fixed integer symplectic form. The norm of each Weyl monomial is one. Bare conjugation is the exact integer cat action on these labels. At odd $N$ the generator made from the ordinary-half symbols is exactly the original $A_N$; changing to the displayed chirp factorization of the bare operator would only introduce a scalar phase and would not change the quantities in (1). The exact odd-dimensional comb quotient also appears in `fixed_power_plane_comb_flatness.md`, statement and input at lines 3–18, but no comb estimate is needed for the following fixed-symbol argument.

For any fixed smooth torus symbols $f,g$, absolute Fourier summability and the exact product phase give
$$
 \|\operatorname{Op}_N(f)\operatorname{Op}_N(g)
                   -\operatorname{Op}_N(fg)\|=O_{f,g}(N^{-1}).
$$
Indeed $|e(\sigma(k,l)/(2N))-1|\le C|k||l|/N$ and the two first Fourier moments are finite. Identity and adjoint of the ordinary Weyl system give exact quantization of the constant one and exact selfadjointness for a real symbol. The nonconstant fixed Fourier monomials have zero normalized trace once $N$ is large enough (a nontrivial shift has zero trace, and a nontrivial diagonal character sums to zero). The absolutely summable tails thus give the fixed-symbol normalized trace limit as its torus average.

For the literal generator symbol $a$, the sine expansion of the exact Weyl commutator gives $iN[A_N,\operatorname{Op}_N(f)]$ equal to the quantization of the corresponding classical infinitesimal Hamiltonian derivative of $f$, with norm error $O_f(N^{-2})$. More explicitly the commutator multiplier of each Fourier pair is a fixed convention sign times $2N\sin(\pi\sigma(k,l)/N)$, whose difference from the linear multiplier is bounded by $C|k|^3|l|^3/N^2$. The classical derivative and Hamiltonian time are those of this maintained ordinary-half convention; the fixed constant normalization does not change level sets or the nonvanishing of the Hamiltonian field on regular energies. Absolute third Fourier moments of the two symbols are finite. Integrate the derivative comparison by unitary Duhamel along the fixed classical Hamiltonian flow, using smooth symbol seminorms on a fixed compact time interval. This proves fixed-time kick Egorov along all odd dimensions, not merely along the tower. Exact bare covariance and a finite number of compositions give the corresponding fixed-date Egorov for $U_N^d$ and the actual classical map $G^d$. The map $G$ is analytic and isotopic to the underlying bare hyperbolic integer cat, since the kick Hamiltonian flow is isotopic to the identity.

The energy Weyl law also follows along all odd dimensions: $A_N=\operatorname{Op}_N(a)$ has uniformly bounded norm, each fixed power differs in norm by $o(1)$ from $\operatorname{Op}_N(a^k)$ by the preceding product estimate, and the normalized trace limit holds for these symbols. Uniform polynomial approximation of continuous functions on a common bounded energy interval gives the empirical energy limit $a_*m$, with $m$ torus Haar measure. This pushforward is atomless because $a$ is nonconstant real analytic, so every level has source Haar measure zero.

For every sequence of unit states one may extract semiclassical probability measures for their fixed-symbol expectations. For completeness, Fourier monomial expectations are uniformly bounded, hence a countable diagonal extraction gives limits on trigonometric polynomials, extended to all smooth functions by absolute Fourier bounds. The limit functional is nonnegative on a nonnegative smooth symbol $f$, since $f+\epsilon$ is the square of a smooth real function and the product estimate gives nonnegative expectations up to $o(1)$; then let $\epsilon\downarrow0$. Its value on one is one, so positivity bounds it in supremum norm, and it defines a probability measure. No rate or special dimension subsequence is used.

## 2. Finite joint fibres at fixed date, and direct diagonal overlap estimate

Use the dimension-free classical argument in TRACE1447, section `Literal fixed-iterate compactness on regular energy slabs`, specifically its homology argument for the joint analytic map $(a,a\circ G^{-d})$ and the finite exceptional joint-fibre paragraph. These assertions are purely classical: the two constant rails at $q=0,1/2$ have distinct energies $9/10,-11/10$. Regular level circles between the rails include a vertically essential family. If the Jacobian of $(a,a\circ G^{-d})$ vanished identically, the second function would be constant along every such regular level circle, and, by analyticity and nonconstancy, its values over an essential regular annulus could not form a single constant. One could choose a circle whose image energy is regular and avoids both rail values. Its image under $G^{-d}$ would then be an essential component of another regular level circle, which must be vertical in the cylinder avoiding the rail. But its homology is the image of the vertical class by the $d$th inverse hyperbolic bare cat, and that class is not vertical (the hyperbolic eigendirections are irrational). This contradiction establishes the nonidentical Jacobian assertion. By the same compact subanalytic joint-fibre argument stated in TRACE1447, the joint map has finite fibres when both energies lie outside its finite exceptional set $\mathcal E_d$ of critical and collapsed-fibre energies. No regular-action WKB input of TRACE1439 is required here.

Take a compact energy set $K$ avoiding $\mathcal E_d$. We claim that along all odd $N$,
$$
 \sup_{i:E_{i,N}\in K}|\langle\psi_{i,N},U_N^d\psi_{i,N}\rangle|\to0.
$$
This is the same elementary support separation argument as in the actual one-step TRACE1348 proof, now with the preceding fixed-date joint fibres. If the claim failed, take a sequence of labels and odd dimensions with overlaps bounded away from zero and energies tending to a good energy $E\in K$. Extract semiclassical measures $\mu,\nu$ of $\psi_{i,N}$ and $U_N^d\psi_{i,N}$. The exact eigenvalue equation, fixed-symbol product law and fixed-time Egorov give
$$
 \operatorname{supp}\mu\subset X=\{a=E\},\qquad
 \operatorname{supp}\nu\subset Y=\{a\circ G^{-d}=E\}
$$
with the consistent state-map orientation (reversing the convention exchanges $d$ and $-d$ and the same argument applies). For instance the first support claim follows from the limiting expectation of $(a-E)^2$, which is zero by the eigenvalue equation and product estimate. The fixed-time generator-flow Egorov and the exact scalar action of $e^{is N A_N}$ on its eigenstate also give invariance of $\mu$ under the Hamiltonian flow of $a$. Since $E$ is regular, this flow has no stationary points on $X$. An atom would generate infinitely many distinct orbit points of equal positive mass, so $\mu$ is atomless.

The intersection $X\cap Y$ is finite by the preceding classical fixed-date theorem and thus has $\mu$-mass zero. Choose an open neighborhood $O$ of it with $\mu(O)<\epsilon$, and a smooth real $0\le f\le1$ equal to one near $X\setminus O$ and zero near $Y$. The two compact sets are disjoint, so this cutoff exists. Split the overlap into
$$
 \langle\psi,\operatorname{Op}_N(f)U_N^d\psi\rangle+
 \langle\operatorname{Op}_N(1-f)\psi,U_N^d\psi\rangle.
$$
The first term tends to zero by the fixed-symbol squared-norm limit for the second state, since $f=0$ on $Y$. The limsup of the absolute second term is at most $\sqrt\epsilon$ by the analogous squared-norm limit for the first state and $(1-f)^2\le1$ supported in $O$ on $X$. Let $\epsilon\downarrow0$ to contradict the assumed overlaps. This proves the claimed uniformity, without any dependence on the choice of eigenbasis.

The empirical energy Weyl law and atomlessness allow taking such compact good sets with complement of arbitrarily small limiting energy probability (choose finite interval cuts with zero-mass boundaries). Every omitted diagonal overlap has modulus at most one. Divide their squared sum by $N$, use the uniform good-set estimate first and then exhaust the exceptional complement. This proves (1).

## 3. Consequence for the previously proved Poisson ANOVA packages

The finite identities, Schur recursions, rowwise contraction telescopes, order of limits and exact uniform comparison in the parent influence and mask proofs depend on dimension only through $r=e^{-a/N},t=e^{-b/N}$ and the fixed-date diagonal-return input (1). That input is now proved along all odd dimensions. Therefore, for every fixed $0<a<b<\infty$, the genuine all-odd native total coordinate influence is $I_N\to2b$, and the same all-odd uniform-in-$q\in[0,1]$ radial mask homogenization holds. The finite coarse-density noise estimate was already universal for every unitary and needs no extension. This note permits no assertion of the original projected matched ratio limit outside its previously admitted scope; it broadens only the actual positive harmonic representation results.
