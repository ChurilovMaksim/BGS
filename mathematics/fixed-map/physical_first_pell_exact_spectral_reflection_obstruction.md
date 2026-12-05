# No exact spectral reflection of the physical Pell returns

5 December 2026. **Exact algebraic obstruction at the literal coupling \(\tau=10^{-80}\).** This is about the entire first-Pell spectrum, not a perturbation with bounded \(\tau N\), a classical approximation to the second return, or a numerical threshold. It rules out an exact spectral pairing sometimes used to seek a second-lap revival; it does not bound the magnitude of a nearly scalar second return as \(N\to\infty\).

Let odd \(s\to\infty\), \(N=u_s\), where \((1+\sqrt2)^s=u_s+v_s\sqrt2\); put \(V_N(z)=(e^{izN A_N}M_N)^s M_N^{-s}\) for the actual centered Weyl generator and actual cat matrix. For every odd \(s\ge5\), the finite spectrum of \(V_N(10^{-80})\), including multiplicities, is not invariant under \(w\mapsto\omega\overline{w}\) for **any** \(|\omega|=1\). Equivalently there is no unitary (whether or not algebraic or Clifford) conjugating that operator to a scalar multiple of its adjoint. Because \(M_N^s\) is scalar, the same statement applies to every nonzero power of \(U_N^s\) with an adjusted axis, including the actual full second return \(U_N^{2s}\). For example, an exact phase times self-adjoint first return, or an exact pairing of all first-lap eigenphases as opposite relative to some center, is impossible. The prior exact all-\(m\) nonscalar theorem does not by itself exclude an exact nontrivial reflection-symmetric spectrum with more than two points.

## 1. Model-specific third trace of the chronological first derivative

Write \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(A_j=M_N^j A_NM_N^{-j}\), and \(Q_s=\sum_{j=0}^{s-1}A_j\), so \(V_N'(0)=iNQ_s\). In the coordinate order \(v=(l,k)\) (momentum and position Fourier indices), \(S\) acts by multiplication by \(\lambda\) on \(l+k\sqrt2\). Negative Pell gives \(N^2-2v_s^2=-1\), hence \(\lambda^s-1=2N(N+v_s\sqrt2)\), so \(S^s=I\bmod 2N\). The bare Weyl action therefore has period dividing \(s\), and \(M_N^s\) is scalar by exact Weyl basis irreducibility.

Use the ordinary half Weyl basis \(\mathcal W_N(l,k)=(-1)^{lk}T_N(l,k)\), where \(T_N\) uses the modular inverse half. Integer labels are periodic modulo \(2N\); \(\mathcal W_N(v)\mathcal W_N(w)\) differs from \(\mathcal W_N(v+w)\) by the ordinary phase \(e^{\pm\pi i\Omega(v,w)/N}\), the sign depending on the order convention but irrelevant to the limiting real cubic coefficient. Since \(S=I\bmod2\), the exact covariance is \(M_N\mathcal W_N(v)M_N^{-1}=\mathcal W_N(Sv)\). In this basis the **physical** Fourier coefficients \(a_v\) are those of
\[
 a(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100-1/10+
         r(q+1/2)\cos(2\pi p-\alpha_0)/100 ,
\quad
 r(q)=1+\cos(2\pi q)-\cos(14\pi q)-\tfrac12\cos(16\pi q)-\tfrac12\cos(12\pi q),
\]
with \(\cos\alpha_0=-3/5\), \(\sin\alpha_0=4/5\). The forced \(q+1/2\) correction matters to the coefficient below. The constant mode is zero, all nonzero modes lie in \(|l|\le1,\ |k|\le9\), and there are 32 of them. These conventions and exact descent are those in the repository's [odd-dimensional trace and rigidity source, §§3–5,10–11](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md).

Cyclic conjugation by \(M_N\) makes the cubic trace equal to
\[
 \frac{1}{s}\mathrm{tr}_N(Q_s^3)=
 \sum_{a,b\bmod s}\mathrm{tr}_N(A_0A_aA_b).
\]
Each Fourier triple can contribute only if \(v+S^a w+S^b z=0\bmod N\) as a vector. To classify all such congruences, consider the three exponents \(0,a,b\) on their clock of length \(s\). A longest empty arc has width at least \(s/3\), also for coinciding exponents. Uniformly shift all exponents so that the complementary arc lies within \([-s/3-1,s/3+1]\) as integers. This is legal modulo \(2N\), by exact periodicity; equivalently it is conjugation by a power of \(M_N\). Since the real and conjugate embeddings of each fixed mode have modulus \(<14\), the components of each transported integer vector have modulus \(O(\lambda^{s/3})=o(N)\) there. Thus for all sufficiently large \(s\), the shifted congruence is a genuine integer relation.

The embeddings of each nonzero mode also have modulus \(>1/14\): their product is a nonzero integer field norm, the other factor being \(<14\). In a real zero relation between three ordered times, a gap of at least four between the largest and second-largest times would make the largest unstable term exceed the sum of the others, since \(\lambda^4>392\). Likewise, in the conjugate embedding a gap of at least four between the smallest and second-smallest times is impossible. The whole span is therefore at most six. Subtract the time corresponding to the first factor, now over the integers: the other two exponents lie in \([-6,6]\), with distinct representatives for \(s>12\). Conversely, every integer zero relation with those representatives is counted in the exact quantum sum. This proves an exhaustive finite classification, irrespective of how large the accumulated physical kick phase \(\tau N\) may be.

In all those relations the final label is exactly zero in \(\mathbb Z^2\), and the ordinary-half phases tend to 1 with error \(O(N^{-1})\) since the labels now range over one fixed bounded set. It follows that
\[
 \frac1s\mathrm{tr}_N(Q_s^3)
 =\sum_{-6\le a,b\le6}\ \sum_{v+S^a w+S^b z=0}a_v a_w a_z+O(N^{-1})
 =-\frac{141993}{10^7}+O(N^{-1}).
\]
Here is the arithmetic with coefficients scaled by \(4000\), so all products are Gaussian integers. If \(r_k\) is four times the \(k\)-th Fourier coefficient of \(r\), then \(r_0=4,r_{\pm1}=2,r_{\pm7}=-2,r_{\pm8}=r_{\pm6}=-1\), and the other \(r_k\) vanish. Add \(2000\) at \((0,\pm7)\), add \(-400\) at \((0,0)\), and for each \(k\) add \(100r_k\) at \((0,k)\), \(-5i r_k\) at \((0,k+1)\), \(5i r_k\) at \((0,k-1)\), and \((-3-4il)(-1)^k r_k\) at \((l,k)\) for \(l=\pm1\). Enumerating zero sums gives:

| \((a,b)\) | Number of time pairs in group | Zero sums per time pair | Contribution per time pair, scaled by \(4000^3\) |
| --- | ---: | ---: | ---: |
| \((0,0)\) | 1 | 414 | \(-861120000\) |
| \((-1,-1),(0,1),(1,0)\) | 3 | 32 | \(-184960\) |
| \((-1,0),(0,-1),(1,1)\) | 3 | 32 | \(-173440\) |
| \((-2,-1),(-1,-2),(-1,1),(1,-1),(1,2),(2,1)\) | 6 | 4 | \(-7760000\) |

All other time pairs have no zero sums. The 630 contributing ordered triples sum to \(-908755200\); dividing by \(4000^3\) gives the displayed rational. The [exact Gaussian-integer replay](../../computations/verification/physical_first_pell_exact_spectral_reflection_replay.js) builds the coefficients and checks the sums.

## 2. Transfer from the actual algebraic value, not an asymptotic Taylor approximation

For large \(N\), \(\operatorname{Tr}A_N=0\): no nonzero original frequency has both coordinates zero modulo \(N\). Thus \(\det V_N(z)=1\) for every \(z\). The exponentials \(e^{izNA_j}\) and their inverses are entire finite exponential polynomials with algebraic frequencies and algebraic coefficients after spectral resolution of the algebraic Hermitian \(A_j\). Absolute exactness of this statement does not require quantitative smallness of \(zN\). Products and traces, including traces of any integer power of \(V_N(z)\), retain that structure. The input from the linked source §11 is the direct Lindemann–Weierstrass consequence: if such a finite sum vanishes at one nonzero algebraic \(z_*\), it is identically zero after combining equal frequencies.

If the claimed spectral reflection held at \(z_*=\tau\), determinants of the multisets would imply \(\omega^N=1\), so \(\omega\) itself is algebraic. In particular for \(j=1,2,3\) the functions
\[
 f_j(z)=\operatorname{tr}_N V_N(z)^j-\omega^j\operatorname{tr}_N V_N(z)^{-j}
\]
would all vanish at \(z_*\), hence everywhere. At \(z=0\), \(V_N(0)=I\), so \(f_1(0)=0\) forces \(\omega=1\). Taking the linear combination for the binomial cube now gives
\[
 \operatorname{tr}_N\big[(V_N(z)-I)^3-(V_N(z)^{-1}-I)^3\big]=0
 \quad\text{for all }z.
\]
But its degree-three Taylor coefficient is \(2(iN)^3\operatorname{tr}_N Q_s^3\ne0\) for large \(s\), a contradiction. This Taylor coefficient diagnoses an *identically vanishing* exponential polynomial; it is not being used to expand a long quantum word at large fixed-pin phase. The reversal unitary need not itself have algebraic entries, because all hypotheses were converted to scalar trace identities before applying uniqueness.

**Limits.** This is model-specific and excludes exact finite spectral-reflection mechanisms beyond the scalar-period obstruction. Lindemann–Weierstrass here is only injectivity, and the cubic test is at \(z=0\), not at the physical \(z_*\). There is no lower bound uniform in \(s\) on the distance to a reflection-symmetric spectrum, nor a nontrivial asymptotic upper bound on the actual anti-linear pairing or \(|\operatorname{tr}_N U_N^{2s}|\). No local pair or Sine₂ law is claimed.

## 3. Explicit cutoff, exceptional early dimensions, and all harmonics

For odd \(s\ge23\), the cyclic-gap lifting follows already from \(42\lambda^{s/3+1}<N\): the bound on each embedding of a transported input is \(14\lambda^{s/3+1}\), which also bounds each of its two coordinates; the sum of three has the stated bound. Use \(N>\lambda^{s/2}/3\) and \(\lambda^{17/6}>126\) (for instance \(29^{17}>126^6 5^{17}\) and \(\lambda>29/5\)). In each qualified zero sum the entire Weyl multiplication phase is \(e^{\pi i\Omega(v,S^a w)/N}\) because the third label cancels the sum of the first two. An independent exact reconstruction of the same 630 triples gives the arithmetic bounds
\[
  \max |\Omega|=24,\qquad
  \sum |\Omega|\prod_{\rm three\ modes}\|4000a_v\|_{\ell^1(\mathbb Z[i])}=1797841440.
\]
Thus the explicit cubic error is \(<0.113/N\). In particular all these cubics are strictly negative.

For \(5\le s\le21\) odd, the [exact finite replay](../../computations/verification/physical_first_pell_exact_spectral_reflection_finite_replay.js) uses \(a,b=0,\ldots,s-1\), rotates mode labels modulo \(2N\) and collects the Gaussian-integer coefficients according to the phase exponent modulo \(2N\). For each qualifying triple \(v+w+z=N(\ell_1,\ell_2)\), the exponent before reduction is \(\Omega(v,w)+\Omega(v+w,z)+N\ell_1\ell_2\). The winding sign is from \(\mathcal W_N(N\ell)=(-1)^{\ell_1\ell_2}I\), not from a semiclassical action. At \(s=11,13,15,17,19,21\) the phase-zero bucket is \(-873600000\), and the sum of Gaussian \(\ell^1\) norms of every nonzero phase bucket is \(60307200\), so the real cubic is strictly negative. At the smaller admissible \(s\) there are additional modular triples. Write \(P(T)\in\mathbb Z[T]\) for the phase polynomial after replacing a Gaussian-integer coefficient \(a+ib\) at exponent \(j\bmod2N\) by \(aT^{2j}+bT^{2j+N}\). Its actual value at \(\zeta_{4N}=e^{\pi i/(2N)}\) is the scaled exact cubic. For these three dimensions the replay constructs the following certificates:

| \(s\) | \(N\) | Count | Prime \(p\) | \(g\) of order \(4N\) modulo \(p\) | \(P(g)\bmod p\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 41 | 1110 | 821 | 32 | 5 |
| 7 | 239 | 678 | 1913 | 9 | 53 |
| 9 | 1393 | 634 | 5573 | 2 | 1039 |

If \(P(\zeta_{4N})=0\), its monic minimal cyclotomic polynomial divides \(P\) over \(\mathbb Z\). Reduction at the stated \(g\) would give zero: an element of exact order \(4N\) is a zero of that cyclotomic factor, because it is a zero of \(T^{4N}-1\) but not of any factor for a proper divisor. Thus all three cubics are nonzero, regardless of their sign. Together this includes every odd \(s\ge5\); no reflection claim for \(s=1,3\) is made.

For any nonzero integer \(h\) (no uniform bound on \(h\) needed even if chosen separately at each \(N\)), replace \(V_N(z)\) by \(V_N(z)^h\) throughout §2. The determinant stays one and the first derivative becomes \(h iNQ_s\). The same contradiction is multiplied by \(h^3\). This proves the statement for every harmonic, particularly the actual second return. It is still an exact exclusion, not quantitative anti-linear cancellation.

## 4. Logarithmic non-Pell interaction-picture echoes

The same coefficient argument provides a general version with no arithmetic period. At any odd \(N\) take \(m\ge1\) with \(42\lambda^{\lceil(m-1)/2\rceil}<N\), and define \(V_{N,m}(z)=U_N(z)^mM_N^{-m}\). Rotate the triple of exponents on the **line** by centering the whole time interval \(0,\ldots,m-1\); the bound above lifts every zero congruence to a genuine integer relation without a Pell assumption. After subtracting the first time, offsets \((a,b)\) are again in \([-6,6]\), and a given \((a,b)\) and qualified mode triple occur exactly \((m-\operatorname{span}\{0,a,b\})_+\) times. Grouping by span, the scaled cubic is
\[
 4000^3\,\mathrm{tr}_N(Q_m^3)
 =-861120000m-1075200(m-1)_+-46560000(m-2)_+
   + O\!\left(m\pi\cdot 1797841440/N\right),
\]
where the displayed error coefficient is an actual upper bound on the magnitude. This is strictly negative for every \(m,N\) allowed (in particular \(N>42\)). The same exact trace and determinant argument excludes reflection at the literal pin for all nonzero powers of this echo. The corresponding claim for \(U_N^{hm}\) follows only when \(M_N^m\) happens to be scalar.

Terminological caution: “spectral reflection” is symmetry of the eigenvalue multiset under conjugation up to phase, equivalently similarity by a **unitary** to a scalar multiple of the adjoint. It is not the ordinary antiunitary time-reversal relation (an antiunitary in a unitary matrix's own eigenbasis always maps it to its adjoint). The exponential-polynomial argument applies verbatim at any nonzero algebraic coupling, but only the literal pin is used here.
