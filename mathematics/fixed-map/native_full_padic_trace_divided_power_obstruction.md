# Exact full 41-adic normalized trace arithmetic at the literal native coupling, and its archimedean obstruction

**BGS-TRACE-2062, candidate: precise additional native arithmetic and an information obstruction, not a BGS solution.** Let \(p=41,N=p^n,\tau=10^{-80}\), and \(U_N=e^{iN\tau A_N}M_N\) be the actual native zero-characteristic frozen map. Work with the exact native split bare coordinates of TRACE-1458/1998. Remove the common bare phase and conjugate by the actual fixed metaplectic coordinate change: in this representation
\[
           M_N\ \widehat{=}\ P_\lambda,\qquad
           \lambda\in(\mathbb Z/p^n)^\times,\quad
           \operatorname{ord}(\lambda)=5p^{n-1}.
\]
As usual the hat denotes phase removal and unitary equivalence; the scalar cancels from \(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}\). We use raw modular-half Weyls in these split coordinates, so all their entries and multiplication phases belong to \(\mathbb Q(i,\zeta_N)\) with integral coefficients at every prime above \(p\). The fixed physical \(A=A_N\) is a centered finite Weyl sum whose coefficients have denominators prime to \(41\) (FM-001, TRACE-1973); exact metaplectic covariance does not change this integrality. By TRACE-1998 §1 all its nonzero carriers have **both** split Weyl coordinates units modulo \(41\). Throughout, the ordinary complex exponential and the \(p\)-adic exponential are two evaluations of the same formal power series with algebraic coefficients, not an asserted identification of their transcendental values. Fix any local completion \(K\) of \(\mathbb Q(i,\zeta_N)\) at \(p\), write \(\mathcal O\) for its valuation ring, and normalize \(\nu_p(p)=1\).

For every integer \(m\), let
\[
         d_m=\min\{n,\nu_p(\lambda^m-1)\},
\]
where the valuation truncated at \(n\) is well defined by the modular power, \(d_0=n\). For \(5\nmid m\), \(d_m=0\); for \(5\mid m\ne0\), \(d_m=\min(n,1+\nu_p(m/5))\) by the actual split order/LTE. The latter follows since the order modulo \(p\) is 5 and \(\lambda^5-1\) has valuation one when \(n\ge2\), with the usual binomial step increasing the increment valuation by one per power of \(p\).

Define the **entire full normalized formal trace**
\[
       F_m(z)=p^{-d_m}\operatorname{Tr}\big[(e^{izA}P_\lambda)^m\big]
               =\sum_{j\ge0} f_{m,j}\frac{z^j}{j!},\qquad m\in\mathbb Z.
\]
We prove the following exact claims.

1. For every integer \(m\) and every \(j\ge0\), \(f_{m,j}\in\mathcal O\), and \(f_{m,0}=1\). For \(d_m\ge1\) the native centered unit-shift support gives \(f_{m,1}=0\). There is no restriction to a selected calendar, root, Fourier mask, or short clock.

2. At the literal algebraic coupling \(s=N\tau\), the local \(p\)-adic evaluations converge and satisfy
\[
 \begin{split}
 F_m^{(p)}(s)&\in1+p^n\mathcal O \quad(\text{all }m),\\
 F_m^{(p)}(s)&\in1+p^{2n}\mathcal O \quad(d_m\ge1).
 \end{split}                                                         \tag{1}
\]
In particular the normalized complete trace intensity \(F_m^{(p)}(s)F_{-m}^{(p)}(s)\) is in the same congruence classes. Equivalently the \(p\)-adic trace has **exact** valuation \(d_m\) for every integer clock after bare-phase removal. This is an all-clock statement at the native literal parameter, with genuine \(p\)-adic evaluation, not the previously proved *complex* shrinking-coupling bare-cluster corridor.

3. More generally, if any centered Hermitian Weyl generator \(A'\) has coefficients congruent to those of \(A\) modulo \(p^J\mathcal O\), \(J\ge0\), then the corresponding divided-power coefficients satisfy
\[
      f'_{m,j}-f_{m,j}\in p^J\mathcal O \quad \text{every }m,j,\qquad
      F_m'{}^{(p)}(s)-F_m^{(p)}(s)\in p^{J+n}\mathcal O
                       \quad \text{every }m.                         \tag{2}
\]
The complete intensity coefficient sequences, and their local evaluations, satisfy the corresponding congruences as well. The entire local characteristic polynomial of \(e^{isA'}P_\lambda\) agrees with that for \(A\) coefficientwise modulo \(p^{J+n}\mathcal O\); both determinants agree exactly.

Neither the native \(p\)-adic congruences (1), nor arbitrarily precise full congruence information (2) combined with the robust fixed-degree common-mark information of TRACE-2061, suffices by itself for the **complex** canonical asymptotic. We give explicit comparison families with (2) at arbitrarily prescribed precisions \(J=J_N\), while their complex canonical energies have incompatible limits. This is a single-prime, full divided-power arithmetic obstruction; it does not contradict the earlier finite many-good-prime symbolic reconstruction with an explicit bounded height class (TRACE-1779). In particular it leaves open a method using the exact native sparse coefficients, all coefficient identities, and simultaneous archimedean height/action estimates.

## 1. Exact p-adic trace ideal for the entire Weyl order

Use modulation-first raw Weyls
\[
       D_{a,b}f(x)=e_N(a(x+2^{-1}b))\,f(x+b),
       \qquad e_N(v)=\zeta_N^v,\qquad
       P_\lambda f(x)=f(\lambda^{-1}x).
\]
Here \(2^{-1}\) is the inverse modulo \(N\); multiplication phases are powers of \(\zeta_N\), hence units in \(\mathcal O\). The normalized trace labels in these coordinates may be exchanged relative to the original shift-first convention without changing the displayed formula. The \(\mathcal O\)-span
\(\mathscr W=\sum_{a,b}\mathcal O\,D_{a,b}\) is a complete finite free \(\mathcal O\)-algebra (the \(N^2\) ordinary Weyls are linearly independent over the number field and local completion by exact finite Fourier orthogonality). \(P_\lambda\) normalizes it by exact label scaling; this follows directly from the permutation formula, not a semiclassical covariance.

For arbitrary raw label \((a,b)\) the trace of \(D_{a,b}P_\lambda^m\) is supported on diagonal entries satisfying
\[
                 (\lambda^m-1)x=b\bmod p^n.
\]
If no solution it vanishes. Otherwise the solutions are \(x=x_0+p^{n-d_m}t\), \(t\bmod p^{d_m}\). Summing their diagonal phases gives
\[
 \operatorname{Tr}(D_{a,b}P_\lambda^m)
    =e_N(a(x_0+2^{-1}b))
                 \sum_{t\bmod p^{d_m}} e_{p^{d_m}}(at).
\]
Thus the trace vanishes unless both \(a,b\) are divisible by \(p^{d_m}\); when both are divisible it is **exactly** \(p^{d_m}\) times a root of unity. This includes \(m=0\) and full bare periods, where \(d_m=n\) and only the zero label survives. For the zero Weyl label the trace is precisely \(p^{d_m}\). In particular the linear functional
\[
       T_m:\mathscr W\to\mathcal O,\qquad
       T_m(X)=p^{-d_m}\operatorname{Tr}(XP_\lambda^m)
\]
is integral on the **entire** order, with \(T_m(I)=1\) and \(T_m(p^J\mathscr W)\subset p^J\mathcal O\), uniformly over all clocks. This is the exact split arithmetic input.

## 2. Formal divided powers, specialization and determinant

For \(m>0\), remove the final \(P_\lambda^m\) factor:
\[
      (e^{izA}P_\lambda)^m P_\lambda^{-m}
         =\prod_{\ell=0}^{m-1} e^{iz A_\ell},\qquad
           A_\ell=P_\lambda^\ell A P_\lambda^{-\ell}.
\]
Every \(A_\ell\in\mathscr W\). For negative \(m\) the inverse \(P_\lambda^{-1}e^{-izA}\) gives the same kind of finite product of rotated negative generators. At \(m=0\) it is the identity. Its \(j\)-th formal derivative at \(z=0\) lies in \(\mathscr W\): summing noncommutative products of \((i A_\ell)^{j_\ell}\) (or their negative counterparts) over \(\sum_\ell j_\ell=j\), each coefficient is the ordinary integer multinomial \({j!}/{\prod j_\ell!}\). Hence \(T_m\) of this coefficient lies in \(\mathcal O\); this is exactly \(f_{m,j}\). The first derivative is a sum of conjugated native nonzero unit-carrier Weyls with their actual coefficients. Bare dilation preserves unity of both split coordinates. If \(d_m\ge1\), every term is killed by \(T_m\), so \(f_{m,1}=0\). The \(m=0\) case is immediate.

If \(A'-A\in p^J\mathscr W\), the two generators and every conjugate coincide modulo that ideal. The previous explicit integer polynomials in the finitely many operators thus coincide modulo \(p^J\mathscr W\) for all derivative orders and every finite clock, simultaneously with no clock-dependent factor. Applying the full normalized trace gives the first assertion of (2). The same holds for products of such divided-power series: the coefficient of order j in the product is the sum with integer binomial weights. In particular it applies to the actual formal intensity \(F_m(z)F_{-m}(z)\), which at real z is the original complex intensity divided by \(p^{2d_m}\) when the exponential is evaluated complexly.

Now \(\nu_p(s)=n\) because \(\tau\) is a \(p\)-adic unit. The elementary factorial valuation bound
\(\nu_p(j!)=\sum_{r\ge1}\lfloor j/p^r\rfloor\le (j-1)/(p-1)\) for positive j shows that \(s^j/j!\) has valuation at least \(jn-(j-1)/40\), tending to \(+\infty\). For each \(j\ge1\) this valuation is at least \(n\); for \(j\ge2\) it is at least \(2n\) (j=2 has no denominator factor, and \(j\ge3\) the bound suffices). Thus the local exponential and all divided-power series converge in the finite-dimensional complete local order. Finite products preserve their formal identities. Their constant coefficient is 1, and when \(d_m\ge1\) the first derivative vanishes. This proves (1), exact valuation \(d_m\), and the evaluated congruence (2). The complete local intensity has the same congruences since both normalized factors belong to \(1+p^n\mathcal O\), hence are integral units. No factor grows with \(m\), even if \(m\) itself is enormous or has very large p-power divisibility.

The matrix \(e^{isA'}-e^{isA}\) in the local completion lies in \(p^{J+n}\mathscr W\), by the same coefficient differences of the power series themselves. Multiplying by \(P_\lambda\) gives entrywise congruence modulo \(p^{J+n}\mathcal O\) of the actual local matrices. Every characteristic-polynomial coefficient is an integer polynomial of matrix entries (principal minor sums), giving the claimed entire local spectral determinant congruence. Their local determinants are exactly \(\det P_\lambda\) by \(\operatorname{Tr}A'=\operatorname{Tr}A=0\) and \(\det e^B=e^{\operatorname{Tr} B}\) wherever the matrix exponential converges; the same formal algebraic identity also holds complexly. This last identity follows for a matrix via triangularization over the algebraic closure, or directly as a formal power-series identity. Thus removing/restoring the same actual bare scalar phase changes neither the relative determinant equality nor the complex or local trace intensity.

## 3. Exact-arithmetic information barrier even with a same-support deformation

The ring \(p^J\mathbb Z_{(p)}\) is dense in the ordinary real line: for example choose positive integers \(q\equiv1\bmod p\) tending to infinity and pick the numerator \(p^J k\) nearest to \(qx\); then \(p^J k/q\to x\) and its local valuation is at least \(J\). This holds for every finite \(J\), however large. Every rational denominator used is prime to \(p\).

Given **any** sequence of positive precisions \(J_N\), choose integers \(q_N\equiv1\bmod p^{J_N}\) so large that \(q_N^{-1}\) is much smaller than every desired Archimedean error scale, e.g. \(e^{-N}\). Set \(A'_N=q_N^{-1}A_N\). This is centered Hermitian, the exact same finite raw Weyl support, and differs by an element of \(p^{J_N}\mathscr W\), since \(q_N^{-1}-1\in p^{J_N}\mathbb Z_{(p)}\). Thus (2) holds at those prescribed depths on every normalized full formal trace and every integer local clock, including characteristic-polynomial congruences. Yet its complex free step \(e^{iN\tau A_N/q_N}M_N\) has \(\|e^{iN\tau A_N/q_N}M_N-M_N\|\le C N|\tau|/q_N\). This is far inside the bare transfer window of TRACE-1998/1973; its complex canonical statistic and all fixed factorial windows are the arithmetic bare-cluster law (canonical scalar strictly greater than \(8/3\), TRACE-1977). In particular the p-adic data (1)--(2) alone cannot establish the desired complex universality limit within this same-support class. The scalar is rational but no longer the prescribed literal coefficient scale, and this vanishing-strength deformation need not retain the fixed-degree norm gaps of the native actual map.

## 4. Simultaneous arbitrarily deep p-adic arithmetic and full history stability with incompatible complex residues

A stronger comparison also retains the **robust** information of TRACE-2061, including actual common-mark joint moments, counting-\(\ell^2\) closeness of full histories/correlations, short trace prefix accuracy, every fixed-degree character gap and the exact native determinant. This time one must allow additional Weyl carriers: we make no assertion that the full sparse native support permits arbitrary small complex changes with independently prescribed spectral shifts.

Fix \(\tfrac12<\alpha<1\), \(0<\beta<(2\alpha-1)/3\), and any integer precision schedule \(J_N\ge1\). Take the high/low same-eigenbasis generic determinant-corrected comparison matrices \(B_N^{\rm high},B_N^{\rm low}\) of TRACE-2061, in the same phase-removed split physical representation. Both have determinant \(\det P_\lambda\). For either matrix \(B_N\), \(B_NP_\lambda^{-1}\in{\rm SU}(N)\). At fixed N there exists a traceless Hermitian matrix \(H_N\) with \(e^{isH_N}=B_NP_\lambda^{-1}\): diagonalize the unitary, choose real angles, and shift one angle by an integer multiple of \(2\pi\) so the sum of all angles is zero (determinant one); divide by \(s\ne0\). No uniform bound on \(H_N\) is needed.

For odd N each nonzero raw Weyl label pairs with a different negative label, and \(D_v^*=D_{-v}\). The matrices \(D_v+D_{-v}\) and \(i(D_v-D_{-v})\) for one representative per opposite pair form a real basis of traceless Hermitian matrices in the split complex representation. Their coefficients are integral in every local Weyl order. Expand \(H_N-A_N\) in this finite basis. Approximate each real coefficient by an element of \(p^{J_N}\mathbb Z_{(p)}\), arbitrarily closely over the reals as above. The resulting additional generator yields a traceless Hermitian \(A'_N\) in the algebraic raw Weyl order, \(A'_N-A_N\in p^{J_N}\mathscr W\) at every prime above p, and at the same time \(\|A'_N-H_N\|\) arbitrarily small. For real s, the exact unitary Duhamel bound gives
\[
       \|e^{isA'_N}P_\lambda-B_N\|
          \le |s|\|A'_N-H_N\|\le \eta_N ,
\]
where we can prescribe \(\eta_N\le e^{-N}\) and also any smaller N-specific tolerance controlling the simple eigenbasis neighborhoods of the finite comparison spectrum. Restoring the original common phase and inverse metaplectic conjugation gives comparators of the actual complex form \(U'_N=e^{isA'_N}M_N\) with algebraic centered generators, exact native bare step and determinant; the primed generator notation after restoring coordinates means the corresponding exact conjugate. No exact native eigenbasis or generic balanced angular independence is asserted for these new comparison matrices. They can however be made simple, and their eigenbasis arbitrarily close to that of the original TRACE-2061 comparators, by taking \(\eta_N\) below the minimum positive finite eigenvalue separation with a suitable margin; this is ordinary continuity of isolated finite spectral projections.

The operator-norm rates to the native \(U_N\) are unchanged from TRACE-2061: \(O(N^{-\alpha})\) and \(O(\log N/N)\). Exact cyclic marked words using the **same actual** physical scalar Weyl modulation satisfy the deterministic bound
\[
 \big|\operatorname{Tr}Y_{U'}(a)-\operatorname{Tr}Y_{B}(a)\big|
                   \le Nm\eta_N
\]
for every sequence \(a\), by unitary product telescope, including the unmarked sequence. Since every trace magnitude is at most \(N\), this preserves all fixed-degree mixed complex moments of these marks with the native traces at positive proportional Heisenberg clocks (errors bounded by a fixed-degree polynomial in N times \(\eta_N\)); it likewise preserves the coupled full-history/correlation counting-\(\ell^2\) comparisons by the exact Fourier Parseval identities TRACE-2061 (4). It preserves the \(m\le N^\beta\) prefix sup error \(o(1)\). The scalar trace changes by at most \(Nm\eta_N\), so the canonical energies change by at most
\[
  N^{-2}\sum_{m\asymp N} w(m/N)\,2N^2m\eta_N=O(N^2\eta_N)=o(1).
\]
Hence one such algebraic-generator comparison family still satisfies \(\mathcal V_N(U'_{\rm high})\ge c N^{1-\alpha}\to\infty\), while the other satisfies \(\mathcal V_N(U'_{\rm low})\to8/3\). All separate fixed-degree norm gaps are stable by the original operator-norm perturbation estimate TRACE-2061. Both families share (2) with the actual native generator at **arbitrarily prescribed** \(41\)-adic depth \(J_N\), for all normalized formal derivative orders, all integer local clocks and the full local characteristic polynomial.

This is not a counterexample to the literal sparse native map, nor to a putative proof from its exact coefficients or exact archimedean action identities. The dense generator freedom and unrestricted rational prime-to-\(41\) denominators are essential to this simultaneous comparator construction; no height bound uniform in \(N\) was imposed. It proves that even complete normalized \(41\)-adic modular trace/determinant information at arbitrarily high prescribed precision, together with the previously proved robust common-mark and all fixed-degree gap information, does not by itself determine boundedness of the complex canonical statistic. A successful arithmetic attack on the actual signed residual must exploit additional height-controlled, exact sparse native archimedean structure or a stronger signed readout than these modular congruences plus counting-\(\ell^2\) array stability.

**Predecessors and validation boundary.** TRACE-1458/1998 supply split cyclic dilation and unit split Weyl carriers; FM-001/1973 supply the actual centered p-integral Weyl coefficients. TRACE-1778/1779 address exact symbolic coefficient-only reduction at good primes, finite many-prime height reconstruction, and discontinuity of reducing numerical approximations; they do not supply this full normalized split trace-ideal/convergence theorem at the bad ramified tower prime itself or the simultaneous algebraic-generator common-mark counterexample. TRACE-2061 supplies the incompatible complex comparators and history stability; TRACE-1998/1977 supply bare complex comparison in §3. Only elementary finite Weyl character algebra, p-adic factorial bounds, integral power-series products and real density of prime-to-p rationals are new inputs. Finite exact checks and Lean can verify trace ideal, divisibility and coefficient congruence kernels, not establish the fixed-map complex BGS asymptotic.
