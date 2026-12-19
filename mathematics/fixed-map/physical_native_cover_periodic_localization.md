# Exact fourfold cover and all-dates localization onto true periodic-orbit tubes

Registered scope: **BGS-TRACE-880**.

The literal physical trace at polynomial clocks can be localized, to every inverse power of N, to position paths lying uniformly near actual periodic orbits of the fixed classical map. This controls the support of the weighted sum; it does not evaluate the weights, control orbit interference, or prove the canonical form factor.

## Exact cover

Use e(s)=exp(2πis), q modulo 4 and p modulo 1, and
`S0(x,y)=(-3x²+2xy-3y²)/8`. At samples q_j=j/N define
`M~_{jk}=e(3N/8)e(NS0(q_j,q_k))/(2√N)`, j,k modulo 4N.
This is the unitary positive DFT at dimension 4N with a scalar and two diagonal chirps. Shifting either variable by 4 changes S0 by an integer-affine function (`-3x+y-6` or `x-3y-6`), hence the sampled matrix is well-defined. Lift the finite Weyl kick generator by keeping exactly the same centered shifts and coefficients at the same sample spacing 1/N. Its symmetry and periodicity give a Hermitian deck-commuting generator A~. The isometric embedding Jf(j)=f(j mod N)/2 intertwines the kick generators and the metaplectic matrices: the latter is the four-term input Gauss sum giving precisely the physical kernel. Thus it intertwines the literal unitaries U~J=JU, with no change of strength or phase.

Let `D f(j)=f(j+N)` (pullback), and let `d_r(q,p)=(q+r,p)` be the geometric translation. The physical subspace projector is `JJ*=¼ Σ_{r=0}³ D^r`, so
`Tr U^m=¼ Σ_r Tr(D^r U~^m)` exactly. The identity
`S0(x,y-r)-S0(x+3r,y)=2rx+3r²`
implies the sampled covariance `U~_{j+3rN,k+rN}=U~_{jk}`, since the kick commutes with D. Equivalently `U~D^r=D^{3r}U~` and the classical map satisfies `F d_r=d_{3r} F`.

## All dates, including the seam

The fixed small Hamilton--Jacobi deformation S of S0 on the cover is a single branch: the mixed chord stays uniformly nonzero, and the integer-affine gluing of S0 remains unchanged by the periodic Hamiltonian. For any fixed order the same discrete Weyl transport recursion as in the one-edge local theorem gives the one-branch WKB approximation to each individual cover entry, uniformly with the required fixed-order symbol derivatives. The geometric generating equations are `p_out= ∂xS(x,y), p_in=−∂yS(x,y)` modulo 1; the corresponding cover map projects to the prescribed physical map.

A term in the r-trace has q_m=q_0+r; put
`S_r(q)=Σ_{j=0}^{m-2} S(q_{j+1},q_j)+S(q_0+r,q_{m-1})`.
At the seam the derivative is the sum `S_x(q_0+r,q_{m-1})+S_y(q_1,q_0)`, not just one of these two terms. Write H_t for a smooth high-alias tag of the corresponding derivative, vanishing within δ=N^(-1/2+ζ) of integers, equal to one beyond 2δ, and with fixed derivative costs O_j(δ^(-j)). The tags are genuinely smooth and periodic because all gluing changes the derivatives by integers. They are covariant under position-path deck translates (neighboring shifts in ratio 3 modulo 4).

For fixed A,B>0 and 3≤m≤N^B expand `1−∏(1−H_t)`. In a non-all-mark term rotate to a cut a at an unmarked date if necessary: wrapped positions are `q'_{j}=q_{a+j-m}+3^{a+j-m}r` mod 4, and unwrapped ones `q'_j=q_{a+j}`; the new twist is `3^a r` mod 4. Exact covariance preserves all literal kernel products and transports the marks (derivatives change by integers). Thus the cyclic runs of marked centers can be capped as ordinary blocks, with a deck unitary at the cut. For a block of L centers choose s≥L/3 centers separated by at least three, and condition on all other labels. Each center is estimated jointly with its two incident kernels, using two local WKB expansions and lattice Poisson integration by parts on its high tag. Neighboring tags in its amplitude still cost only δ^(-j). This gives a conditioned bridge O_Q(N^-Q) for arbitrary fixed Q. The cap entry is at most `C_Q^(L+1) N^((L−1)/2−Qs)` by the uniform kernel entry bound C/√N and counting unsummed labels, and its operator norm at most `C'_Q^(L+1) N^((L+1)/2−Qs)`. Compose with literal unitary powers in the gaps. For the all-mark ring, fix a root, choose an independent cyclic distance-two set excluding it with cardinality ≥m/10, and carry out the same coherent integrations before counting leftover labels. In both cases arbitrary Q beats the entropy m^L for each marked size L. Hence
`Tr(D^r U~^m)=Σ_q ∏_t(1−H_t(q)) ∏_j U~_{q_{j+1},q_j} + O_A(N^-A)`
uniformly in r and polynomial m. The low sum keeps *literal* entries. Replacing all entries in the surviving sum by a fixed-order parametrix would not follow from these arguments.

## True periodic-orbit support, with uniform distance

On real representatives the linear Hessian H0 of S_r is cyclic with diagonal −3/2 and nearest off-diagonals 1/4 (m≥3); the twist changes only its linear and constant terms. Strict diagonal dominance gives `||H0^{-1}||∞≤1`. The nonlinear correction is a sum of two-variable edge terms with uniformly small C² norm at the fixed literal strength, and each coordinate occurs twice, so `||∇²(S_r−S_r^0)||∞≤κ<1` uniformly in m and r. In a nonzero low term choose the integers k_t nearest the components of ∇S_r(q), within 2δ. The contraction
`q* = H0^{-1}(k−ell_r−∇(S_r−S_r^0)(q*))`
on real position vectors (`ell_r` the linear-gradient term) gives the unique exact alias root and `||q−q*||∞≤2δ/(1−κ)`. Integer-affine gluing gives the corresponding result modulo 4, independent of chosen representatives up to alias translation.

The generating equations at q* agree for adjacent edges modulo 1. Crucially this includes the momentum seam at q_0+r because ∂_0 S_r includes *both* incident edge derivatives. Hence the exact satellite is a true cover trajectory with `F^m z=d_r z`; it projects to an actual physical orbit of period dividing m. Its q-coordinates uniformly approximate the grid path to O(δ); if momenta are reconstructed by successive chords, the same bound follows from uniform C² estimates. Conversely a sufficiently small cube of scale δ about an alias root is in the all-low region by the uniform Hessian bound. No orbital amplitude formula, lower bound on occupied cubes, or control of the signed sum over these tubes is inferred.

The four twists recover the exact trace rather than supplying a cancellation. A simultaneous translation at date t by `3^t s` sends r to `r+(3^m−1)s` modulo 4 and leaves every raw kernel product unchanged.
