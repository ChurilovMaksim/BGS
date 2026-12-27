# Arbitrary differing-profile effective relative certificate

**Companion to BGS-TRACE-1764.** Independent differing-profile extension and Cesaro check, same claim TRACE-1764.

The proof below is the independently audited extension of the effective floor in [native-effective-profile-clock-floor.md](native-effective-profile-clock-floor.md), using exact complete-relative nonrelation TRACE-1745. References to formulas (7), (9), (10) are to that primary floor proof. All constants and its weak quantitative scale are unchanged.

The stronger, separately audited complete-relative-phase-independence theorem permits an immediate extension of (7) to any *two* charge profiles \(u\) (nonconstant native) and \(v\) (arbitrary alternate), each with \(\ell^1\)-norm \(\le R\). Use shifts \(a_u=\max(0,-\min u_i)\), \(a_v=\max(0,-\min v_i)\) and independently product over their respective permutation orbits. Each determinant-adjusted factor is
\[
 (\det{\cal U})^{a_u}\mu^{y+a_v\mathbf1}
     -(\det{\cal V})^{a_v}\lambda^{x+a_u\mathbf1},
       \quad x\in{\cal O}(u),\ y\in{\cal O}(v).
\]
Its degree is at most \(N(a_u+a_v)+R\le(2N+1)R\), so the same \(F,J\) and all subsequent bounds hold unchanged. Its actual modulus is \(|\mu^y-\lambda^x|\) and it is nonzero by the complete-relative theorem. This handles differing-profile mixed Fourier polynomials and gives effective factorization relative to the alternate's own empirical mean (no internal phase-independence assumption needed for half shifters).

For any unit-modulus z with \(|1-z|\ge\delta\), the finite geometric-series formula yields \(\left|B^{-1}\sum_{M=L}^{L+B-1}z^M\right|\le 2/(B\delta)\), uniform in any integer start. Hence the polynomial discrepancy (9) is correct by expansion, including the coefficient L1 bound. For the normalized offset trace moment (10), each of the \(N^{h+k}\) assignments has coefficient of modulus \(N^{-(h+k)/2}\), even for arbitrary signed offsets. If \(h+k<N\), a nonzero charge cannot be a constant vector, because every nonzero constant vector has L1 norm at least \(N\). If \(h=k\), the zero-sum charges have the same property without that restriction. Thus the exact orbit average equals the zero-charge contribution, all offset coefficients are bounded as claimed, and the sufficient \(B\) for the stated fixed-order late moment estimate follows. There is no claim of immediate finite-\(N\) Gaussianity independent of the moment asymptotics already in the source.
