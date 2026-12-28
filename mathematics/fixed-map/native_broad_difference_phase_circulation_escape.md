# Exact logarithmic escape for the mixed-sign broad proper-period seam by arithmetic phase circulation

**Registry:** BGS-TRACE-2041. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** We prove an exact coherent-loss theorem for the actual broad **difference** monitor used in TRACE-1972/1974, including every moving arithmetic center and arbitrary fixed numbers of spectator copies. Unlike TRACE-1801's same-sign total-label monitor, the first-order source on one difference fibre has two competing signs. The native complex Fourier coefficient supplies a phase-circulation obstruction which cannot be replaced by a same-sign Lie argument. On the literal \(41\)-power tower every such broad two-copy projector chronology loses norm strictly after \(O(\log N)\) clocks, except for the one exact scalar at zero center. For the genuine \(k\)-block proper-period fold this excludes every other exact lossless direction, even at nonzero arithmetic centers. **We do not obtain a dimension-uniform lower bound on the loss, an asymptotic evaluation of the proper-period signed mass, the dense generic primitive sector, or the canonical BGS limit.** The proof is at the literal algebraic coupling, not a perturbative range.

## 1. Statement and native data

Use modulation-first raw midpoint Weyls \(D_a\) indexed by \(a=(a_1,a_2)\in(\mathbb Z/N)^2\), with \(D_{(a_1,a_2)}f(x)=e_N(a_1(x+2^{-1}a_2))f(x+a_2)\), \(e_N(t)=e^{2\pi it/N}\). Put \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(M_ND_aM_N^*=D_{Ta}\) exactly (the established bare covariance) and
\[
 U(s)=e^{isA_N}M_N,\qquad Q(s)=\operatorname{Ad} U(s),\qquad A_N=\sum_b c_bD_b .
\]
The Hilbert space \(\mathcal K=\operatorname{End}(\mathbb C^N)\) is given its normalized Hilbert--Schmidt inner product, in which the \(D_a\) form an orthonormal basis. In particular \(D_0=I\) is a unit vector. We vary the dimensionless real exponent parameter \(s\) in a fixed dimension only to construct an algebraic rank certificate at \(s=N10^{-80}\).

Let \(N=41^n\) be sufficiently large. Put \(\lambda=3+2\sqrt2\) and define the adapted norm
\[
 |a|_*=\max(|a_1+a_2/\sqrt2|,|a_1-a_2/\sqrt2|).
\]
Choose \(R\ge9\) with \(8\sqrt2 R<N\), and set \(G=\{a\in\mathbb Z^2:|a|_*\le R\}\) identified with its injective modular image. In the actual proper-period fold one takes \(R=4096\tau N\), \(\tau=10^{-80}\), as in TRACE-1972 (4); these inequalities hold eventually. Choose
\[
 H\ge1,\qquad \lambda^H>2R^2,\qquad q=2H+1<5\,41^{n-1}.
\]
The least such \(H\) is \(O(\log N)\) for the actual radius. For any offset \(d\in(\mathbb Z/N)^2\) let \(P_d\) on \(\mathcal K^{\otimes2}\) be the diagonal orthogonal projection retaining precisely
\(\beta-\alpha+d\in G\bmod N\) on the Weyl basis \(D_\alpha\otimes D_\beta\). Then for every nonzero real algebraic \(s\),
\[
 \left\|P_{T^q d}Q(s)^{\otimes2}P_{T^{q-1}d}\cdots
               Q(s)^{\otimes2}P_d\right\|<1\quad(d\ne0)
\]
on the full space. At \(d=0\) the same strict inequality holds on the reducing orthogonal complement of \(I\otimes I\), which is exactly retained. All offsets are covered, with no numerical approximation to the kick and no dephasing.

In particular for \(k\ge2\) fixed, impose simultaneously the \(k\) cyclic broad difference conditions of TRACE-1972 at any offset calendar \(d_{a,j}=T^j d_{a,0}\) on \(Q(s)^{\otimes k}\). At a nonzero offset in even one of the conditions the \(q\)-step product has full norm strictly below one. When all offsets vanish the same holds on the complement of \(I^{\otimes k}\). The statement is at sufficiently large \(N\) when the indicated \(q\) exists, and is qualitative at each dimension.

## 2. A distinctive native complex carrier

The exact raw Fourier table of TRACE-939 §6 and the original midpoint symbol give support in \(|b_1|\le9,\ |b_2|\le1\); for \(b=(0,1)\) the native coefficient is
\[
 c_b=(-3-4i)/1000,\qquad
 \xi=c_b/\overline{c_b}=(-7+24i)/25 .
\]
Changing the convention for the \(p\)-harmonic sign conjugates both constants and leaves the argument unchanged. In the stated raw modulation-first convention the coefficient comes from the constant Fourier component of \(r(q)\) in \(e^{-i\alpha}r(q)/200\). The algebraic number \(\xi\) is not a root of unity: otherwise \(\xi+\xi^{-1}=-14/25\) would be a rational algebraic integer and hence an integer. In particular \(\xi^j\notin\mathbb R\) for any positive integer \(j\), since a real point on the unit circle is \(\pm1\).

The invariant form \(b_2^2-2b_1^2\) is preserved by \(T\). Among the entire stated support rectangle the values congruent to \(1\bmod41\) occur only at \((0,1),(0,-1)\): for \(b_2=\pm1\) this forces \(b_1=0\), and for \(b_2=0\) it requires \(b_1^2=20\bmod41\), whose two roots are \(\pm15\). Modulo \(41\), \(T\) has order five and \(Tb\ne b\); its orbit cannot include \(-b\) since it has odd order and \(b\ne-b\). Thus the entire modular \(T\)-orbit of \(b\) meets the native support **only at \(b\)** at every tower level. The same holds for \(-b\) on its disjoint orbit. Indeed the matrix valuation lemma of TRACE-1974,
\[
 T^5-I=41\begin{pmatrix}82&58\\116&82\end{pmatrix},
 \qquad
 T^{5u}-I=41^{1+\nu_{41}(u)} B_u,\ \det B_u\not\equiv0\bmod41 ,
\]
gives the exact period \(T_N=5\,41^{n-1}\) of the primitive \(b\); at other positive powers not divisible by five the difference is invertible modulo \(41\). It also gives \(T_N\) as the exact order of the bare permutation. Finally \(\det[b,Tb]=-2\) is a unit modulo \(N\). These certificates require no assumption on simplicity of the physical kick or spectrum.

## 3. Bare no-wrap and the first-order difference source

Use the extended Hilbert space \(\mathscr K=\bigoplus_{d\in(\mathbb Z/N)^2}(\mathcal K^{\otimes2})^{(d)}\) and send offset \(d\) at each step to \(Td\) with the actual \(Q(s)^{\otimes2}\). Denote this extended unitary by \(\mathscr Q(s)=e^{is\mathscr A}\mathscr D\), where \(\mathscr D=\mathscr Q(0)\) and \(\mathscr A\) is the same \(\operatorname{ad}_{A_N}^{[1]}+\operatorname{ad}_{A_N}^{[2]}\) in every offset. Here \(\operatorname{ad}_B X=[B,X]\). The base label of \(D_\alpha\otimes D_\beta\) at offset \(d\) is \(a=\beta-\alpha+d\bmod N\). Bare \(\mathscr D\) transports base \(a\) to \(Ta\) exactly and is a basis permutation. The projection \(P=\bigoplus_d P_d\) retains bases in \(G\). Let \(\Pi\) be the scalar line \(I\otimes I\) in offset zero; it is fixed by \(\mathscr Q(s)\) for every real \(s\), belongs to \(P\), and is reducing for both.

For any nonzero retained integer base \(a\) the product of its two adapted coordinates is a nonzero half-integer. Thus each coordinate has magnitude at least \(1/(2R)\) while both are \(\le R\). As long as successive lifts remain in \(G\), their modular relation to the bare image is the exact integer relation: the error in coordinate sup norm is at most \(8\sqrt2R<N\), so cannot be a nonzero \(N\)-lattice vector. The same holds for backward propagation. The adapted coordinates then dilate by \(\lambda,\lambda^{-1}\), and every nonzero retained base exits \(G\) in at most \(H\) steps both forwards and backwards. Consequently for
\(f\in\operatorname{ran}P\), splitting it by its base-zero and nonzero components,
\[
 \sum_{j=1}^H\|(I-P)\mathscr D^j f\|^2
       \ge \|f^{(\ne0)}\|^2 .                                      \tag{1}
\]
Indeed each nonzero input base exits at a chosen date, with unchanged component norm; distinct input bases remain orthogonal at each bare date.

Assume for contradiction that there exist arbitrarily small nonzero real \(s_i\to0\) and unit survivors \(f_i\in\operatorname{ran}P\ominus\Pi\) of the \(q=2H+1\) step monitored product. Exact equality of norms under consecutive projections and unitaries means that the entire unprojected sequence \(f_{i,j}=\mathscr Q(s_i)^j f_i\) lies in \(\operatorname{ran}P\ominus\Pi\) for every \(0\le j\le q\). Analytic finite-dimensional comparison of the leakage stack in (1) at \(s_i\) and zero gives \(\|f_i^{(\ne0)}\|=O_N(|s_i|)\). The same holds at every retained date by finite telescoping \(\mathscr Q(s_i)^j=\mathscr D^j+O_{N,q}(|s_i|)\). After taking subsequences let \(f_i\to f_*\) be unit and base-zero, let \(f_j^0=\mathscr D^j f_*\), and let \(f_j^1\) be the limits of \(s_i^{-1} f_{i,j}^{(\ne0)}\), supported in \(G\setminus\{0\}\). These limits need no differentiable family of initial survivors.

For each nonzero base \(a\), expanding one step gives
\[
 (f^1_{j+1})_a=(\mathscr D f^1_j)_a+
    i\big(c_a\operatorname{ad}_{D_a}^{[2]}
             +c_{-a}\operatorname{ad}_{D_{-a}}^{[1]}\big) f_{j+1}^0 .
                                                                    \tag{2}
\]
The source is wholly in base \(a\), since a second-copy shift adds its mark to the difference and a first-copy shift subtracts it. This is the essential opposite-sign distinction from a total-label derivative. It includes exterior bases, whose scaled survivor components are exactly zero. Terms from nonzero base parts of \(f_{i,j}\) in the kick derivative vanish in the limit by their \(O(|s_i|)\) norm.

Consider the bare space-time characteristic through \(b\) at date \(H\), between its first backward and forward exterior exits (within the dates \([0,2H+1]\)). Because \(q<T_N\), it cannot revisit \(b\) in this interval. Because the orbit of \(b\) is isolated from all other native marks and from \(-b\), (2) has exactly one possible source on this characteristic: at base \(b\) at the central date. Here the two coefficients arise respectively from \(b\) on the second leg and \(-b\) on the first leg. The exterior endpoint values are both zero. Propagating the recurrence from the backward exterior endpoint, the value vanishes before the central source, and propagating onwards to the other endpoint forces the source itself to be zero by unitary bare transport. Repeat with the central date \(H+1\), whose two exits also lie in the prescribed time range. We obtain both
\[
 \big(c_b\operatorname{ad}_{D_b}^{[2]}
       +\overline{c_b}\operatorname{ad}_{D_{-b}}^{[1]}\big)
       \mathscr D^j f_*=0,\qquad j=H,H+1.                            \tag{3}
\]
Thus we use the *linearized vector support* at fixed dimension, not a sum of absolute quantum path probabilities, a near-fixed spectral estimate, or any dimension-growing perturbation expansion.

## 4. Phase circulation eliminates the whole diagonal difference fibre

Each bare state \(\mathscr D^j f_*\) at its offset \(d\) is base-zero, so write it as
\[
 \sum_{\alpha\bmod N} x_\alpha \, D_\alpha\otimes D_{\alpha-d}.
\]
For a fixed carrier \(b\), let
\(r_b(\alpha)=2\sin(2\pi (2^{-1}\omega(b,\alpha))/N)\) with the modular phase convention; here \(\omega\) is the alternating determinant in the chosen Weyl multiplication, or its consistent negative. This is real, invariant under \(\alpha\mapsto\alpha+b\), and zero exactly when \(\omega(b,\alpha)=0\bmod N\). The raw commutator is \( [D_b,D_\alpha]= i r_b(\alpha)D_{b+\alpha}\). In (3), the coefficient at the basis vector \(D_\alpha\otimes D_{\alpha-d+b}\) has precisely two possible sources. The second-leg term comes from \(\alpha\), the first-leg term from \(\alpha+b\), whose alternating phase changes sign. Cancelling the common \(i\), (3) gives for every \(\alpha\)
\[
      c_b r_b(\alpha-d)x_\alpha
        =\overline{c_b}\,r_b(\alpha)x_{\alpha+b}.                    \tag{4}
\]
The two real sine values are constant along the \(b\)-progression, including modular crossings. If only one of them is nonzero, (4) forces every coefficient on that progression to vanish (use the preceding position when necessary). If both are nonzero and \(x_\alpha\ne0\), iteration around the full \(N\)-step progression (the carrier is primitive) yields
\[
       1=\xi^N\big(r_b(\alpha-d)/r_b(\alpha)\big)^N .
\]
This is impossible because the second factor is real nonzero, whereas \(\xi^N\notin\mathbb R\). If both vanish there is no constraint from (4). We conclude that every nonzero coefficient must satisfy **both**
\[
          \omega(b,\alpha)=\omega(b,\alpha-d)=0\bmod N.             \tag{5}
\]
This argument is valid at composite modulus, including nonzero but nonunit symplectic pairings. It does not divide by a residue integer or demand a uniform sine bound.

Use (5) at both dates \(H,H+1\) in (3). The bare map permutes labels and offsets by \(T\) and preserves the alternating form. Pull back to the original base-zero tensor in its original offset \(d_0\): if its coefficient at \((\alpha,\alpha-d_0)\) is nonzero, both labels annihilate the pair of carriers \(T^{-H}b,T^{-(H+1)}b\). Their determinant is a unit modulo \(N\), by the native carrier data. Thus both labels must be zero; hence \(d_0=0\) and \(\alpha=0\). Across all offsets this leaves nothing but the line \(\Pi\). This contradicts the unit norm of \(f_*\in\Pi^\perp\). We have proved strict monitored norm loss at every sufficiently small punctured real \(s\) in each fixed qualifying dimension.

This proof makes explicit why the same-sign collective-invariant argument would not establish (5). In the difference source two opposite signs can cancel at the **same output pair**. For a real carrier, setting \(\xi=1\) would not obstruct a constant coefficient along a progression at zero offset, and the above individual-rail step would fail. The literal complex phase is essential to this particular certificate. No claim is made that every real-symbol difference monitor has exact survivors.

## 5. Arithmetic transfer, and every proper-period moving center

In the fixed algebraic coordinate basis of \(\operatorname{ran}P\ominus\Pi\) consider the finite stacked leakage map \(((I-P)\mathscr Q(s)^j)_{1\le j\le q}\) restricted to that space. Its kernel is exactly the \(q\)-step lossless initial states. By the preceding theorem it has full column rank at some punctured real \(s\). Each entry is a finite exponential polynomial in \(is\) with real algebraic frequencies and algebraic coefficients: \(A_N\) is Hermitian algebraic-entry with algebraic spectral projectors (use the finite distinct-eigenvalue Lagrange formula); \(M_N\)'s raw conjugation, the tensor Weyl basis, all permutations and projections are algebraic. A nonzero full-rank minor therefore stays nonzero at every nonzero real algebraic \(s\) by Lindemann--Weierstrass after grouping equal frequencies, in exactly the registered form used in TRACE-1801 §4 and FM-008 §4 (EXT-POPESCU-2023 Theorem 3.2). The map is injective there. Compactness of the sphere in each fixed finite dimension and the equality condition for projection products gives the strict norm claim on the indicated complement. The offset permutation is bijective, so each actual chronological offset block has the asserted strict norm, with scalar exclusion only at offset zero.

For a \(k\)-tape chronology and one retained adjacent pair, the other tapes can be treated as arbitrary unitary spectators: surviving all the full uncompressed observations implies surviving those pair-only observations. At each date the spectator unitaries can be removed from an equation of the form \(((I-P_{d_j})(Q(s)^j)^{\otimes2}\otimes (Q(s)^j)^{\otimes(k-2)})f=0\), since the second tensor factor is invertible. The pair stack therefore has the same kernel tensored with spectator space. If the selected offset is nonzero, this kernel is zero. At offset zero it is exactly \(I\otimes I\) tensored with spectators. Taking every adjacent pair, whose coordinates cover all \(k\) tapes, shows that the intersection for the all-zero calendar is exactly \(I^{\otimes k}\). This line reduces every true factor. The same unit-sphere argument now gives strict loss of the actual simultaneous broad-difference product on the specified complement, not merely a bound on a sum of narrow affine calendars.

For the literal proper-period fold of TRACE-1972 with \(m=kh\), the successive offsets are exactly \(d_{a,j}=-T^j(T^h)^a z\), with the finitely many centers \(z\) satisfying \(P_k(T^h)z=0\pmod N\), where \(P_k(X)=I+X+\cdots+X^{k-1}\). If \(z\ne0\) all these offsets are nonzero because \(T\) is invertible. If \(z=0\) every offset is zero. For this fixed \(N,k,s\), let \(\rho_{N,k}(s)<1\) be the maximum of the above strict norms for \(q\)-clock blocks over all adjacent-pair starting offset tuples (for all-zero tuples restrict to the scalar complement). This is over a finite set and is less than one; we supply no lower bound for \(1-\rho_{N,k}(s)\). Tiling the actual \(h\) chronological steps, using the true unitary/projection norm bound on leftover steps and the unitary cyclic seam, gives the following precise raw consequence of TRACE-1972 (6):
\[
 \left|E_{k,h}-1\right|
   \le N^{2k+2}\rho_{N,k}(N\tau)^{\lfloor h/q\rfloor}
         +O_{k,\tau}(e^{-c_{k,\tau}N}) .                            \tag{6}
\]
Here \(E_{k,h}\) is the actual full signed rooted pair mass for all structural displacements of period dividing \(h\), exactly as defined there, on the positive proportional macroscopic band. The unit contribution is exactly the scalar in the zero-center block and cyclic seam. We bounded the remaining trace by dimension \(N^{2k}\) per center, at most \(N^2\) centers, and the already established exponential whole-cut error. No scalar is inserted at nonzero centers, nor is there a multiplicity of the scalar. In the zero-center case the previously proved geometric deletion of TRACE-1974 also identifies \(E_{k,h}-1\), up to exponential error, with the selected distinct-primitive score on that displacement subgroup. If a separate quantitative estimate gave \((1-\rho_{N,k})N/(\log N)^2\to\infty\), (6) would imply its vanishing on the proportional band. That estimate is not obtained here. In particular nonvanishing at finite algebraic pins does not imply a positive asymptotic lower bound on the norms or signed scores, and strict loss does not imply an adequate time to mix at a growing dimension.

**Dependencies and boundaries.** The isolated carrier/exit/linearized observation strategy and qualitative arithmetic transfer are inherited from TRACE-1801, which treats the same-sign **total-label** condition and its Haar invariant span. TRACE-1972/1974 give the exact mixed-sign broad difference fold; TRACE-1983 shows why absolute Fourier expansion of plateaus does not give the needed uniform contraction. The new two-source cancellation is resolved here using the actual complex Fourier coefficient and a closed nonunit-character phase circulation, yielding logarithmic exact escape for all moving difference offsets and the complete proper-period folded family. This does not evaluate the dense generic complementary displacement interference. No external novelty claim about algebraic rank arguments is made. The same finite-dimensional proof applies to odd moduli with the displayed no-wrap, primitive isolated carrier orbit, long period, consecutive-carrier unit determinant, and nonroot coefficient phase conditions; the quantitative and literal tower applications above require the verified native arithmetic data. Finite tests and the narrow Lean kernel concern only the stated arithmetic and circulation identities, not the analytic rank transfer or an asymptotic gap.
