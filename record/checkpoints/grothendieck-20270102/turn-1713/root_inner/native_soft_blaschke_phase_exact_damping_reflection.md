# Native soft bounded determinant phase reflection with an explicit microscopic damping error

Companion to a632c443 and actual block loss 9d1f5634a. Use C=AW(g) with inner unit and buffered half plateaux, a=Tr C/N, r=Na, u=e^-s/r for fixed s>0, soft return S and normalized nearly inner F_C,s. Define K_u=D_u U, D_u=(I−C)+uC, and the unimodular signed physical determinant phase
    G_C,s(e^{iθ}) = overline{det(I−e^{iθ}K_u)}/det(I−e^{iθ}K_u).
Then for a unit scalar χ_N (explicit determinant phase of U and (-1)^N),
    ||F_C,s(e^{iθ})−χ_N e^{iNθ}G_C,s(e^{iθ})||_2→0.         (1)
Thus the positive integer Blaschke weak point-process criterion transferred in a632c443 can be expressed entirely by shifted products of this bounded physical soft-occupation phase, with the deterministic degree translation N per factor. There is no inner hard-aperture approximation, unknown outer winding gauge, or raw secular coefficient explosion in (1). The actual value of the mixed bounded phase means remains unknown.

## Proof
The real commuting soft aperture matrices satisfy the exact identity
    D_u D_(1/u) = I+ε B,   B=C(I−C),  ε=u+u^-1−2=O_s(r^-2).
Hence D_(1/u)^−1=D_u(I+ε B)^−1. Define K̃=D_(1/u)^−1 U. Both K̃ and K_u are contractions; ||K̃−K_u||=O_s(r^-2).
By the exact determinant Schur identity in a632c443 and reciprocal determinant relation, at |z|=1,
    F_C,s(z)=χ_N z^N M_N overline{det(I−z K̃)}/det(I−z K_u),
    M_N=u^r det D_(1/u)>0.
Indeed det(I−zD_(1/u)U)=(-z)^N det(D_(1/u)U) det(I−z^-1 U*D_(1/u)^−1), whose last determinant equals conjugate det(I−zK̃). Taylor of log D_(1/u) gives log M_N=O_s(N/r²)→0.

Prove the logarithm difference L(z)=log det(I−zK̃)−log det(I−zK_u) →0 in L² on the circle. From actual 9d1f5634a two-sided loss at real w=u,
    ||K_u^J||≤1−c_s/r,   J=(logN)^(1+o1).
The J-step perturbation of K̃ is at most O(J/r²)=o(1/r), so the same bound holds with smaller c_s. By iteration both powers have norm ≤C exp(−c_s m/(r J)), with constant independent N for all m≥0. The ordered m-fold difference telescope gives
    |Tr K̃^m−Tr K_u^m| ≤ C_s N m r^-2 exp(−c_s(m−1)/(rJ)).
Their spectral radii are strictly <1. Use the actual convergent trace logarithm series and Plancherel:
    ∫|L(e^{iθ})|² ≤ C_s N² r^-4 · r J = C_s N² J/r³→0
at the native inverse iterated-log area. Thus on the unit circle
    |F_C,s−χ_N z^N G_C,s| = |M_N exp(overline{L})−1|→0
in probability, since L→0 in L² and M_N→1. To obtain L² rather than mere in-probability, use the proved approximate-inner result || |F_C,s|²−1 ||_1→0 from a632c443. It implies uniform integrability of |F_C,s|², while G_C,s is exactly unit modulus. The squared difference is uniformly integrable (≤2|F_C,s|²+2), hence (1). Alternatively compare to B_C,s directly via its bounded modulus.

For finitely many fixed integer powers and microscopic shifts, the product of G factors is unit bounded. The quantitative log/outer errors in a632c443 yield convergence of products of F to the corresponding products of B: each F has sup N^o(1), so fixed product telescope is oL². Equation (1) gives product convergence of B to e^{iNθ}G by pointwise bounded product telescope in L². The fixed shift e^{iN(θ+t/N)} contributes exactly e^{it} in the autocorrelation; for integer multiplicities the physical Fourier index translation is N times their sum. Thus the original full integer-positive Blaschke criterion on U is equivalent to convergence of these all bounded induced occupation phases, evaluated at the same fixed soft cell and same uniform Θ.

The scalar ∫G_C,s equals up to χ_N (and vanishing error) the N-th Fourier coefficient of the actual normalized determinant F_C,s. The current arguments determine neither this coefficient nor its cross-phase counterparts at nontrivial shifts. The clock comparator has entirely different bounded phase statistics while satisfying the determinant reflection and soft cusp. This is a genuine physical bounded representation and small error, not native phase cancellation or proof of J2/Sine2.
