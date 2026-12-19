# Rooted common-run union, signed return shells, and the Q-only obstruction

Registered scope: **BGS-TRACE-934**.

Fix the literal map X=U or X=CU in its corresponding relative C eigenbasis. The argument for any abstract unitary below is explicitly distinguished from the final comparison example, which is not an adjoint representation and not the native map. The clock is the fixed canonical squared tent w, with m approximately N. All masks below are for one fixed rooted alignment.

## Common-run union

On E=End(H), Y=Ad_X is unitary; P projects onto basis-diagonal matrices and Q=I−P. Let e=I/√N in the ordinary Hilbert–Schmidt norm. Y and P fix e, Q annihilates it. The restriction P Y P is the signed-free matrix M=|X|² with ordinary row and column sums one. Suppose its centred operator norm is at most γ<1, as verified for the literal model.

For any mask with positive mismatches, the event of at least L consecutive common dates on the cyclic clock is the union of starts i bearing Q at i−1 and P at i,…,i+L−1. When m≤L the positive-mismatch event is empty. Otherwise in a nonempty intersection of b starts, every directed gap between successive starts is at least L+1 (otherwise one imposed Q lies in another imposed P window). The b P blocks are disjoint, including across wrap, and impose (PYP)^(L−1) on e-perp. Other slots impose P, Q, or I and each transfer is a contraction. Any Q eliminates the fixed centre; cut the trace at any P, so its effective rank is at most N−1. Hence the absolute signed intersection subtotal is at most (N−1)γ^[b(L−1)]. Exact finite inclusion–exclusion over the starts bounds the union by N[(1+γ^(L−1))^m−1] = O(Nmγ^(L−1)) when mγ^(L−1)→0. For m approximately N, the canonical N^−2 sum over O(N) clocks is o(1) if L=C log N with C sufficiently large, and superpolynomial if L=log²N. The all-P sector is separate and exactly identical for U and CU because their squared matrices agree. No union over relative cyclic lags is justified.

## Exact first-return accounting and contiguous contact shells

Write A=PYP, B=PYQ, C₀=QYP, T=QYQ, and Φ(z)=zA+z²B(I−zT)^−1C₀. On |z|<1 this is contractive with norm ≤|z|. Indeed, setting y=(I−zT)^−1C₀x in the unitary colligation gives ||x||²+|z|²||y||²=||A x+z B y||²+||y||²; multiply the output map by z. The coefficient A_ℓ=[z^ℓ]Φ(z) is exactly the transfer between two consecutive shared dates, with ℓ−1 internal Q dates. This includes ℓ=1. If S_(m,j) is the sum of ALL rooted masks with exactly j common dates (j≥1), then
    S_(m,j) = (m/j) [z^m] Tr Φ(z)^j.
In fact the coefficient lists positive return lengths totalling m with a shared date at the fixed origin, while marking one shared date gives j choices per mask and the origin has m choices. In particular S_(m,1)=m Tr B T^(m−2) C₀ when m≥2. The all-mismatch sector is Tr T^m. The scalar e part of Φ is z, hence contributes only at m=j; we may use the centred P′=P−ee* throughout for any positive-mismatch sector.

At r=e^(−1/N) the Fourier kernel ∑_m m w(m/N) r^(−m) exp(−imθ) has L¹ O(N). Indeed its coefficients are N F(m/N), where F(t)=t w(t)e^t has compact support and piecewise C² with derivative of bounded variation; the second finite differences have ℓ¹ O(1), while the kernel sup is O(N²). Integrate min(CN²,C/||θ||²). For each j, ||Φ||≤1 then gives canonical absolute signed subtotal ≤C/j, so a shell of width o(j) is o(1).

For any contiguous j interval [a,b], let G_(a,b)(z)=∑_(j=a)^b Tr Φ(z)^j/j. For |λ|≤1, write λ=r₀ exp(iθ), δ=|θ|≤π. The j≤1/δ part of ∑ Im λ^j/j costs at most 1; the tail has partial sums of exp(ijθ) bounded by π/δ, and the decreasing r₀^j/j sequence costs at most π by Abel. At θ=0 the sum vanishes. Trace sums eigenvalue powers even for nonnormal Φ, so |Im G_(a,b)|≤(1+π)rank(P), uniformly in a,b. Positive Fourier coefficients of Im G at radius r are r^m [z^m]G/(2i). The same L¹ multiplier gives O(1) for the canonical signed subtotal of any contiguous contact-count shell, independent of the endpoints. For all j≥1 the exact G=−logdet(I−Φ); its imaginary part is also bounded directly by π rank(P)/2. The same proof includes all-P or removes it explicitly. These are signed complete-shell estimates, not absolute path sums or estimates for arbitrary refinements.

## Why the native Q sector and microscopic contact limit remain open

On e-perp put p=N−1. Then T* T=I_Q−B*B, and BB*=I_(P′)−AA*. Consequently T has dim(Q)−p exact singular values one and its remaining p singular values equal those of the centred Markov matrix A. Moreover I_Q−(T^k)*T^k=∑_(j<k)(T^j)*B*BT^j has rank at most kp. Thus at least (N−k)(N−1) singular values of T^k are exactly one for k<N. There cannot be a fixed- or logarithmic-time operator-norm contraction of this compression. At Heisenberg m>N this rank bound neither estimates Tr T^m nor determines its sign.

For the literal U/CU comparison, on Q let D=Ad_C|_Q. The PU and UP blocks give T_V=DT, B_V=B, C₀,V=DC₀. Therefore
    Φ_V(z)−Φ_U(z)=z² B(I−zDT)^−1(D−I)(I−zT)^−1C₀ .
Colligation flux estimates bound each coupled resolvent by (1−r²)^−1/2, which is of order √N on the needed circle r=e^(−1/N). D−I is O(R/N) only for relative basis index differences ≤R, so even this restriction alone does not give o(1) for a normalized return trace. No native microscopic boundary estimate of N^−1 Tr Φ or N^−1 logdet(I−Φ) is currently established. Such an estimate at θ=x/N for bounded x would suffice in the canonical Fourier test, since its tail after |x|>R is O(1/R). Short-time diagonal Markov agreement does not by itself prove it.

Exact comparison showing this last logical limitation, NONNATIVE: on an abstract N²-dimensional space, take one fixed centre e and N−1 disjoint cyclic delay lines, one P′ vector per line; complete the remaining Q dimensions by any unitary. Let p₁=floor((N−1)/2) lines have length T=floor(3N/2) and the other lines have length floor(2N/5). This fits in total dimension for large N. Give each long line closing phase +1 in one comparator and −1 in the other, identically fixing all other lines. For both, P Y^k P=ee* for every positive k shorter than the shorter line. Yet the long-line Φ entries are ±z^T, and the exact canonical contact difference is 2 p₁ T w(T/N)/N²→24, since only the first T multiple intersects the canonical support. This is a unitary colligation obstruction to inferring microscopic log agreement from fixed-k compression bounds. It is not a counterexample for Y=Ad_X, the literal map, or BGS.

## Finite verification

The companion exact Gaussian-integer control independently checks rooted first-return coefficients, no-contact traces and the relative-deck resolvent identity. It does not check the literal model's spectral sign or its asymptotic.
