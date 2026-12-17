# Positive order-\(N\) selected three-energy contribution for the original 41-adic map

**Registry anchor:** `BGS-TRACE-816`.

At fixed \(\tau=10^{-80}\), zero character, \(N=p^{2h}\) with \(p=41\), \(T=5p^{2h-1}\), and \(m=kT\) for any fixed positive odd \(k\), consider only closed words of the original discrete unitary \(U=e^{isA}M\), \(s=N\tau\), which visit exactly three distinct bare eigenspaces and change the bare level at every generator insertion. In each of six explicit native families, the normalized signed subtotal on selected reducing triangle blocks is positive of order \(N\); their disjoint union satisfies
\[
 \operatorname{Re}\mathcal C_{3,\mathrm{sw}}^{\rm union}
 \ge \frac{15(p-1)}{2p^5}N-o_{\tau,k}(N).
\]
One family by itself has lower bound \(5(p-1)N/(4p^5)-o_{\tau,k}(N)\). These wrap-safe exact selections display positive contributions at the same scale as the negative selected two-energy change-only divergence, not a compensation theorem for either complete sector. No all-onsite sign, complete three-energy subtotal, full trace, form factor, or BGS/CUE statement follows.

The native Fourier and Cartan conventions are those of [the native 41-adic comparisons](physical_native_41power_two_clock_weights.md); the projection-after-each-insertion convention and rare bare scalar are also the ones used for the [two-energy switching sector](physical_native_41_all_order_two_energy_switching.md). The proof never replaces the physical unitary by a static comparator.

## 1. Möbius closure is exact; define the scope

For a set \(J\) of bare levels, let \(U_J=e^{isE_JAE_J}M_J\) on their direct sum, \(s=N\tau\); this is the exponential of the compressed generator, not the compression of the full kick. Insert bare projections after each individual \(A\) in the convergent matrix exponential series. At fixed dimension/time, absolute convergence follows by bounding the entries by their magnitudes in a fixed basis. Thus \(\sum_{J\subset S}(-1)^{|S|-|J|}\gamma^{-k}\operatorname{Tr}U_J^{kT}\), with the empty term zero, keeps exactly the paths whose bare support equals \(S\). In the change-only sector, first delete every within-level \(A\) block, then use the same inclusion–exclusion; a singleton thereafter has just its bare unit scalar after phase unwind. Grouping by distinct, unordered triples prevents overlap.

The native potential-support census below certifies three isolated ports, one at each level of a specified triple. For that compressed triangle the three ports form a reducing block even with onsite couplings: there is no coupling from those ports to the other ports **inside the union of those three selected levels**. Every smaller compression retains the relevant sub-block. Therefore the Möbius expression restricted to the three ports is a genuine additive part of the original normalized change-only three-energy sector when the onsite blocks are deleted as stipulated. The chosen ports are not asserted reducing for the full \(N\)-dimensional kick.

## 2. Exact physical common-prefix block

Use the split dilation convention \(\lambda=3+2\sqrt2\), \(\sqrt2\equiv17\bmod p\). For raw ket shift/modulation \((u,v)\), action on a source coordinate \(x\) shifts to \(y=x+u\) with Weyl phase \(e_N(v(x+u/2))\). A primitive coordinate in its Cartan orbit has exact orbit index \(\ell(x)\) modulo \(T\), relative to its selected cycle representative. In the Fourier eigenbasis the raw matrix phase from source \(r\) to target \(r+j\) is
\[
 e_N(v(x+u/2))\,e_T((r+j)\ell(y)-r\ell(x)).
\]
The stationary polynomial on unit residues is \(v x(x+u)+(j/\eta)x-ru/\eta\), with \(\eta=p^{-1}\log(\lambda^5)\), \(\eta\equiv2\bmod41\). The exact native census on the entire row and column of coset index 5 (0-based, by smallest representative), for source and target residue \(24\bmod41\), gives precisely two raw incidences. One is \((u,v)\equiv(34,40)\), coefficient \(c=i/400\), source \(x\equiv26\) and target \(y\equiv19\), discriminant \(16\); the other is its exact adjoint-by-antipode and reverse residue. All other ports incident to either row or column are absent, including offdiagonal **onsite** ports. No unknown disappearing amplitude is assumed. The statement holds for different fine bare indices in this residue, and for the onsite \(j=0\) block.

Put
\[
 Q=5p^h,\quad P=p^{h-1},\quad T=QP,\quad
 r_t=r_0+Qt,\quad 0\le t<P,\quad
 0\le r_0<Q,\ r_0\equiv24\bmod p.
\]
For any two such levels the high-digit shift does not change the stationary polynomial modulo \(p^h\). The forward raw root \(x_0\) mod \(p^h\) is unique by Hensel, is the same for all ordered pairs, and \(y_0=x_0+u\). The phase on \(x_0+p^h z\) is exactly linear in \(z\bmod p^h\): the Weyl phase is linear and each Cartan logarithm term of degree \(q\ge2\) has valuation at least \(hq-v_p(q)\ge2h\). It is constant on the unique stationary root, and fully cancels off it. Thus the forward branch contributes exactly \(p^h/T=\sqrt N/T\) times its raw coefficient and phase at any lifted anchor. Reverse adjacency is the exact conjugate because \(A\) is Hermitian and the corresponding raw mark is the adjoint.

Let \(C_0\) be the actual forward coefficient after multiplication by the anchor phase at \(r=r_0\), so \(|C_0|=1/400\), and use \(d=\ell(y_0)-\ell(x_0)\). For target \(t_i\), source \(t_j\), the forward branch has phase factor \(e_P(t_i\ell(y_0)-t_j\ell(x_0))\). Apply the same diagonal gauge \(e_P(t_i\ell(x_0))\) to the chosen ports in every compression, and set \(w_i=e_P(dt_i)\). This leaves all bare eigenspaces fixed and gives the exact kick matrix
\[
 [s A_J]_{ij}=a_N(C_0 w_i+\overline C_0\,\overline w_j),\qquad
 a_N=s\sqrt N/T ,
 \qquad M_J=\mu e_T(r_0)\operatorname{diag}(e_P(t_i)).
\]
This is rank at most two on any chosen subset. A further gauge by chosen half phases of the \(w_i\) makes its entries \(2a_N|C_0|\cos(\arg C_0+\tfrac12(\arg w_i+\arg w_j))\) with a consistent choice of arguments. In particular its diagonal is the physical nonzero onsite term \(2a_N|C_0|\cos(\arg C_0+\arg w_i)\). The change-only model subtracts this diagonal; it is not rank two in general. The exact bare factor \((\mu e_T(r_0))^{kT}=\gamma^k\) cancels at the specified rare clock; no claim at other clocks.

The congruence for the phase slope is
\[
 r_0\equiv24+pb\bmod p^2
 \quad\Longrightarrow\quad d\equiv24-9b\bmod p .
\]
It suffices to replay the stationary root modulo \(p^2\) and the primitive Cartan cycle modulo \(p^2\), since the full orbit index reduces modulo \(5p\). The independent finite verifier enumerates all 41 possibilities, obtains that exact affine rule, and also checks seven representative exact outer-product phases at \(N=p^4\). Thus exclude only \(b=30\), so \(d\) is a unit modulo \(P\). There are exactly \(G=5(p-1)p^{h-2}\) such prefixes when \(h\ge2\).

## 3. A positive signed complete selected change-only subtotal

There *is* a signed conclusion for the complete selected **change-only** triple expression, as distinct from the singleton contrast or the full-onsite expression. For the same good common-prefix class used above, let \(\mathcal C_{3,\mathrm{sw}}\) denote its selected sum over all unordered triples of distinct indices, with the pure-switch change-only compression on all subpieces, normalized by \(N\). Then
\[
 \operatorname{Re}\mathcal C_{3,\mathrm{sw}}
 \ge \frac{5(p-1)}{4p^5}N-o(N)>0
\]
along the whole sufficiently large even tower at fixed \(\tau\), with the claimed scope. Its absolute size is \(O(N)\). This isolates an actual order-\(N\), all-order contribution with the opposite sign to the known switching-only two-energy divergence. It does not prove that the complete three-energy sector, or the actual all-onsite selected subtotal, compensates either entire two-energy sector.

**Exact pair averaging in a common prefix.** After deleting the diagonal, an isolated pair is a pure-switch SU(2) block. Write \(u=t_i+t_j\bmod P\), \(v=t_j-t_i\bmod P\), \(A_N=2 a_N|C_0|\), \(\theta=\arg C_0\), and
\[
 c_u=\cos\!\left(A_N \cos(\theta+\pi d u/P)\right),\qquad
 \Omega_c(\phi)=\arccos(c\cos\phi).
\]
Since \(P\) is odd, \((t_i,t_j)\mapsto(u,v)\) is a bijection on the product grid. The original physical phase-unwound pair trace is exactly
\[
  2(-1)^v\cos\!\left(m\,\Omega_{c_u}(\pi v/P)\right).
\]
Indeed the offdiagonal modulus from §2 is \(A_N|\cos(\theta+\pi d(t_i+t_j)/P)|\), whose sign is immaterial inside the outer cosine. The bare pair midpoint raised to the rare clock is \((-1)^{kQ(t_i+t_j)}=(-1)^{v}\), since \(kQ\) is odd. Adding \(P\) to the sum \(u\) changes only the sign inside the outer cosine. Adding \(P\) to \(v\) changes \(\Omega\) to \(\pi-\Omega\) and the parity sign flips; \(m\) is odd so the two cancel. Thus the formula is truly periodic in both grid indices, including bare wraps.

For every fixed \(\varepsilon>0\) the corresponding \(v\)-average is \(o(1)\), uniformly for \(\varepsilon\le|c|\le1-\varepsilon\). Use centered \(v\), remove the fraction \(O(\eta)\) near \(v=0\), and treat the remaining positive and negative intervals separately. On them
\[
 \Omega_c'''(\phi)=
 -\frac{c(1-c^2)\sin\phi(1+2c^2\cos^2\phi)}
 {(1-c^2\cos^2\phi)^{5/2}} .
\]
Consequently the real phases \(f(v)=\pi v \pm m\Omega_c(\pi v/P)\) have third derivative of constant sign and magnitude comparable to \(1/P\), with constants depending only on fixed \(\varepsilon,\eta,k,p\), since \(m=5kpP^2\). One differencing with \(H=\lfloor P^{1/4}\rfloor\), averaging translated sequences extended by zero if necessary, reduces to differences with second derivative of magnitude comparable to \(a/P\) for \(1\le a\le H\) after dropping \(O(H)\) interval endpoints. The second derivative bound
\[
 \left|\sum_{v\in I} e^{if(v)}\right|
 \ll |I|\sqrt{\lambda}+\lambda^{-1/2},
 \quad \lambda\le|f''|\le C\lambda,\quad f''\text{ of constant sign},
\]
is elementary here: unit increments are monotone with spacing comparable to \(\lambda\), omit increments within \(\sqrt\lambda\) of \(2\pi\mathbb Z\), and use discrete telescoping with reciprocal \(e^{i\Delta f}-1\) on the surviving monotone intervals. There are \(O(\lambda |I|+1)\) possible bands; the removed count is \(O((\lambda|I|+1)(1+\lambda^{-1/2}))\), and telescoping on each interval costs \(O(\lambda^{-1/2})\). This proves the bound with constant depending on \(C\). Apply it to the differences and then let \(\eta\downarrow0\), giving the asserted uniform \(o(1)\) for good \(c\)'s.

Only \(O(\sqrt\varepsilon)+o(1)\) of the \(u\)'s have \(c_u\) outside the good range, uniformly in \(\theta\) and unit \(d\). To see this, take continuous even \(\pi\)-periodic upper test functions supported within a slightly enlarged union of neighborhoods of the zeros and extrema of \(\cos\), with total normalized integral \(O(\sqrt\varepsilon)\). Approximate each by finite even \(\pi\)-periodic cosine polynomials. For each fixed nonconstant test harmonic, reindex the half-angle mesh using the unit \(d\) and odd \(P\); evenness of the test makes composition with \(\cos\) invariant under an added \(\pi\), so the resulting average is
\[
 \frac1P\sum_{t\bmod P}\cos\!\left(2\ell A_N
              \cos(\theta+2\pi t/P)\right),\qquad \ell\ge1.
\]
It tends to zero uniformly in \(\theta\): \(A_N=(2\tau |C_0|p^2/5)P\), and on arcs at fixed distance from the zeros of the inner cosine the second derivative has constant sign and magnitude comparable to \(P^{-1}\). Apply the elementary bound above on those arcs, then let the excluded arcs shrink. This proves the bad-fraction estimate. Taking the limit for the good \(v\)-averages and then \(\varepsilon\downarrow0\) proves that the normalized ordered-pair average is \(o(1)\), uniformly across good prefixes. The \(P\) repeated-index pairs and conversion to unordered pairs cost no change to \(o(P^2)\).

**The triple lower bound needs no eigenphase equidistribution.** At the rare power the 3×3 pure-switch block after unwinding belongs to \(SU(3)\): its kick has zero diagonal and trace zero, and its bare determinant raised to \(m\) is one. For any \(SU(3)\) matrix, write its three eigenphases as \(x+y,x-y,-2x\); then
\(\operatorname{Re}\operatorname{Tr}=2\cos x\cos y+\cos2x\ge-3/2\) since \(2|\cos x|^2-2|\cos x|-1\ge-3/2\). This is exact for all couplings. Every pair trace is repeated \(P-2\) times in the triple Möbius sum and their aggregate is \(o(GP^3/N)=o(N)\) by the preceding estimate. Every triple adds \(+3\) from its bare singletons. Thus each triple supplies at least the baseline \(3-3/2\) after the *aggregate* pair subtraction, giving
\[
 \operatorname{Re}\mathcal C_{3,\mathrm{sw}}
 \ge \frac{3G}{2N}\binom P3-o(N)
   =\frac{5(p-1)}{4p^5}N-o(N).
\]
The determinant-one step applies after deleting onsite. Neither this positivity nor its exact numerical coefficient is a sign bound on the complete all-onsite triple sector.

## 4. Six disjoint native families

The result of §3 extends to six literal isolated-port families. All source and target residues match the first column; the port is 0-indexed. For the indicated forward branch the second incidence is always its exact adjoint reverse. In each row \(r_0=\mathrm{residue}+41b\bmod41^2\), and a single indicated value of \(b\) is omitted.

| phase residue | port | forward ket/modulation residue | coefficient numerator /4000 | forward source→target | phase slope \(d\bmod41\) | excluded \(b\) |
|---:|---:|:---:|:---:|:---:|:---:|---:|
|24|5|(34,40)|10i|26→19|24+32b|30|
|24|7|(34,40)|10i|22→15|17+9b|30|
|29|1|(3,18)|5i|33→36|25+24b|28|
|29|4|(3,18)|5i|5→8|16+17b|28|
|30|1|(30,16)|−5i|2→32|18+15b|7|
|30|4|(30,16)|−5i|9→39|23+26b|7|

There are precisely these six same-residue isolated ports with exactly a simple antipodal pair, as the exact finite census verifies. Distinct phase residues choose disjoint level triples. For the two ports sharing a residue, the selected triple compression is a direct sum and their exact word histories stay in distinct one-port-per-level blocks. Hence nothing is double counted by summing their Möbius contributions. In every row d is a unit for 40/41 prefixes; each gives the same positive coefficient independent of branch amplitude \(|c|=1/400\) or \(1/800\), since upon varying u, \(2a_N|c|\) is a fixed nonzero multiple of \(P\), and the same pair cancellation is uniform. The union therefore has the exact lower bound
\[
 \operatorname{Re}\mathcal C_{3,\mathrm{sw}}^{\rm union}
 \ge \frac{15(p-1)}{2p^5}N-o(N),
 \qquad p=41.
\]
This is approximately \(2.589416858\cdot10^{-6}N\) before the lower-order error. This is a genuine signed contribution from complete selected isolated change-only three-energy Möbius pieces, not an all-onsite or complete triple sector result. Its lower bound does not establish the necessary full compensation of the original two-energy switching sector; different selections and complements are uncontrolled.

## Reproducibility and boundary

- `computations/verification/replay_native_41_three_energy_exact_prefix_SU3.py`: exact support incidences and the isolated phase/port census, affine unit-slope rule modulo \(p^2\), and seven exact phase-factor checks at \(N=p^4\).
- `computations/verification/replay_native_41_three_energy_six_isolated_prefix_classes.py`: all six row/column-isolated simple antipodal support pairs and all six affine phase slope tables, including each excluded digit.
- Both are independent exact standard-library finite verifiers, not simulations of the physical rare trace; the oscillatory cancellation and complete selected sign are analytical. The theorem is on the even \(41\)-power tower at fixed strength and fixed odd \(k\), not all odd dimensions, and the exclusion of onsite insertions is essential to the argument.
