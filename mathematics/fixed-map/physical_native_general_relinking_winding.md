# Connected forward relinking: primitive winding, finite charge and circulation

**BGS-TRACE-609.** 12 December 2026. A purely integral statement and exact finite fixtures come first. The separate positive-weight and signed four-fibre arguments are not used in the winding proof. This does not evaluate the full spectral form factor.

## 1. Two cyclic orders and their common lag divisor

Use the physical inverse orbit convention, \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\lambda=3+2\sqrt2\), conjugacy \(\chi L=F\chi\), \(J=\chi^{-1}\). The conjugacy is isotopic to the identity with degree-one equivariant lifts. Only the toral conjugacy is needed for the exact identity below. Fix a rooted source \(x\in\mathrm{Fix}(F^m)\), \(X=Jx\). Split its \(m\) dates into \(n\) nonempty forward arcs, numbered \(0,\ldots,n-1\), lengths \(\ell_i\), start dates \(t_i=\sum_{j<i}\ell_j\). Write \(\rho(i)=i+1\bmod n\). At the end of arc \(i-1\), switch the arrival at cut \(i\) to arc \(\sigma(i)\). Assume \(\pi=\sigma\rho\) is one cycle, and \(\sigma\ne1\). Fixed cuts of \(\sigma\) are permitted. These conventions cover every single-orbit reordering of the forward arcs, not reversal or a multi-orbit target.

Rotate the target order to end with arc \(n-1\); it starts with \(\sigma(0)\). Let \(s_i\) be its arc start dates, \(T=s_{n-1}=t_{n-1}=m-\ell_{n-1}\), \(d_i=s_i-t_i\). Date comparisons are exact over the integers: for cut 0 only, subtract \(m\) from both predecessor endpoints. Thus
\[
 s_{\sigma(i)}-s_i=d_{i-1}-d_i,\qquad
 t_{\sigma(i)}-t_i=d_{i-1}-d_{\sigma(i)}.
\]
The two edge systems on the \(d_i\)'s are the connected cycles \(\rho\) and \(\pi\). Since \(d_{n-1}=0\),
\[
 G=\gcd_i |d_i|=\gcd_i |t_{\sigma(i)}-t_i|
             =\gcd_i |s_{\sigma(i)}-s_i|>0.
\tag{1}
\]
Zero entries are harmless. For the identity reordering no such positive \(G\) is needed: the aligned shadow is the source.

## 2. Arbitrary small jumps, with or without circulation

Write \(\Delta_i\) for the small lift of \(L^{t_{\sigma(i)}}X-L^{t_i}X\) at cut \(i\). Assume each physical jump is sufficiently small, uniformly in the schedule. The bare reordered word has a unique small periodic shadow \(Y\), hence so does the physical word, with \(y=\chi Y\). Indeed the label error at each date obeys \(E_j=LE_{j-1}-\text{jump}_j\). There is a unique real periodic solution by hyperbolicity; summing the stable past and unstable future geometric series gives a uniform sup bound by a constant times the maximum jump. Conversely any sufficiently small tracking errors obey the real recurrence by injectivity of small lifts. Conjugate using uniform continuity. In particular \(E_0\) compares \(Y\) to \(L^{t_{\sigma(0)}}X\), so
\[
 z=\Delta_0+E_0
\]
is the **small** lift of \(Y-X\). This choice of the first jump is essential even when a cycle anchor is not 0. Put \(D_j=L^j-I\). The jump at cut 0 happens at date \(m\) in the return recursion. Adding \(D_m\Delta_0\) after summing around the cycle moves its coefficient from \(I\) to \(L^m\) and gives
\[
 D_m z=\sum_i L^{m-s_{\sigma(i)}}\Delta_i.
\tag{2}
\]
In this expression the unreduced plane jumps \( (L^{t_{\sigma(i)}}-L^{t_i})\widetilde X\) telescope to zero for every real \(\widetilde X\): the first powers give the multiset \(L^{m-d_j}\), the second \(L^{m-d_{i-1}}\). This uses the reset cancellation in (1). Thus (2) is integral by subtraction of the unreduced jumps.

For each cycle \(A\) of \(\sigma\), its circulation \(w_A=\sum_{i\in A}\Delta_i\in\mathbb Z^2\) is the homology class of its short seam polygon. This is exactly the same integer in physical coordinates. Indeed the lift of \(J\) is \(u\mapsto u+b(u)\) with \(b\) periodic; a sufficiently short physical jump maps to its small bare lift by uniform continuity, and the changes in \(b\) telescope. In particular \(w_A=0\) for clusters contained in a sufficiently small common ball or if \(|A|\delta<1\) for the usual Euclidean norm and maximum physical jump \(\delta\). It is not enough to require just small individual jumps with no bound on valence.

## 3. Primitive integer winding for zero circulation

Assume \(w_A=0\) for every cycle. Choose one anchor \(a(A)\) in each cycle. Set \(v_a=0\) and \(v_{\sigma(i)}-v_i=\Delta_i\) along the cycle. This defines real vectors exactly; \(v_i\equiv(L^{t_i}-L^{t_a})X\bmod\mathbb Z^2\). They need not all be small on a long cycle. Put \(r=n-\#\mathrm{cycles}(\sigma)\), and let \(i\) below range over the \(r\) nonanchors. Define commuting integer blocks
\[
 C_i=(L^{t_i}-L^{t_a})D_G^{-1},\qquad
 B_i=(L^{T-s_i}-L^{T-s_{\sigma(i)}})D_G^{-1}.
\tag{3}
\]
The quotients are signed monomials times geometric sums by (1). Let \(C\) be the block column and \(B\) the block row. The telescoping above implies \(BC=0\): first sum the full \(B_i\)-numerators over each cycle to see that subtracting \(L^{t_a}\) changes no term in the total. Substitute the anchored differences into (2). Then
\[
 \boxed{D_m z=L^{m-T}D_G\,\mathcal H,\qquad
         \mathcal H=Bv\in\mathbb Z^2.}
\tag{4}
\]
Integrality follows from \(v\equiv CD_G X\bmod\mathbb Z^{2r}\) and \(BC=0\). As the outer real matrices are invertible and \(z\) is small,
\[
 \mathcal H=0\quad\Longleftrightarrow\quad y=x
 \quad\text{at the prescribed alignment}.
\]
It does not test another cyclic rotation.

The integer normalization in (3) is primitive on **both** sides. For \(C\), the absolute exponents \(|t_i-t_a|\) over nonanchors have gcd \(G\) by following each cycle; for \(B\), the omitted edge difference in each cycle equals minus the sum of the others, so the remaining \(|s_{\sigma(i)}-s_i|\) still have gcd \(G\). For any finite family of exponents with this gcd, repeated use of \(D_u-L^{u-v}D_v=D_{u-v}\) for \(u>v\), and the integer unit \(L\), gives commuting integer blocks \(U,V\) with \(UC=BV=I\). No Euclidean property of the ambient polynomial ring is being assumed.

For the real \(v\) define \(t=Uv\equiv D_G X\bmod1\), \(k=v-Ct\in\ker U\cap\mathbb Z^{2r}\), so \(\mathcal H=Bk\). The abstract internal kernel of \(U\) is a direct summand of rank \(2r-2\). The map \(B\) restricted to this lattice has right inverse \(V-CUV\), hence Smith invariants \(1,1\) and kernel rank \(2r-4\). Indeed \(r\) is a positive even integer by the sign of \(\pi\) versus \(\rho\). This proves the primitive rank-two quotient for **every** nonidentity connected forward reordering with zero circulations. Imposing additional short-cut, period, or incidence constraints can restrict realizability; this assertion is not surjectivity of actual small shadows.

## 4. A strictly smaller finite image, and its general correction

Use the fixed-point group \(A_m=\mathbb Z^2/D_m\mathbb Z^2\), with \(X\mapsto n_m(X)=[D_m\widetilde X]\). Set \(d=\gcd(m,G)\). Because \(L^{m-T}\) is an integer unit, the abstract displacement image of (4) in \(A_m\) is \(D_G A_m\), of exact index
\[
 [A_m:D_G A_m]=|\det D_d|.
\tag{5}
\]
Indeed \(D_G\mathbb Z^2+D_m\mathbb Z^2=D_d\mathbb Z^2\) by exponent subtraction. This is the index of the ideal image of the **abstract** normalized lattice, an upper envelope for the cutoff-realizable displacements. In the torus coordinates the equivalent conserved charge is
\(\sum_{j=0}^{m/d-1} L^{dj} X\in\mathrm{Fix}(L^d)\), obtained by applying \(D_d^{-1}\) to the deck label modulo \(D_d\mathbb Z^2\). Under a rotation by \(j\) dates that charge changes by \(L^j\), so for \(d>1\) compare unrooted charge orbits, not just representatives.

Even without zero circulation there is an exact correction. If \(a\) is the chosen anchor for cycle \(A\), then
\[
 n_m(Y)-n_m(X)\equiv
       \sum_A L^{m-s_a} w_A \pmod{D_d\mathbb Z^2}.
\tag{6}
\]
To reduce the coefficients in (2), **first** subtract the unreduced jumps so that every vector multiplied is integral. They still sum to \(w_A\) on each cycle, and the exponents within a cycle agree modulo \(d\) by (1).

In particular \(D_1\mathbb Z^2=2\mathbb Z^2\), \(L\equiv I\bmod2\). The two-bit charge \(c(X)=n_m(X)\bmod2\) is independent of root and its change is \(\sum_A w_A\bmod2\). Thus every zero-circulation forward relinking, however many encounters it uses, preserves this charge. The same holds for any succession of such operations. For a date bijection piecewise given by forward translations and satisfying \(\mathrm{dist}(F^j y,F^{\pi_*(j)}x)\le\epsilon\) at every date, partition into source arcs by taking the images of its maximal consecutive target pieces; they are disjoint forward intervals. Consecutive target pieces give source seam jumps at most \((1+\mathrm{Lip} F)\epsilon\). Consequently distinct charges force a switch cycle, and hence a piece count, at least \(1/[(1+\mathrm{Lip} F)\epsilon]\), for all sufficiently small \(\epsilon\). This lower bound uses the physical lift, without a Hölder exponent loss.

The index-four subgroup and the horizontal winding parity have precedents in physical_half_clock_signed_collision_20261208.md §§1,3–4. Here the assertion is their compatibility with *arbitrary* connected forward relinking and the precise correction when the seam cycles wrap. This is not a statement about invariant coordinate subspaces of the original finite-dimensional operator.

## 5. Two counterexamples to stronger interpretations

**A rotation.** The two-swap example from physical_native_interleaved_winding_threshold.md, with gaps \(1,4,2,4\), \(\sigma=(0\,2)(1\,3)\), \(X=(8317,8317)/16238\), has \(\mathcal H=(99,-70)\) and \(Y=(8351,8293)/16238=L^5X\). The orbit is primitive of period 11. The alignment changes, the unrooted orbit does not.

**An arbitrarily small genuine seam with nonzero circulation.** For odd \(D\ge3\), write \(A=L^D\), \(j=(D-1)/2\) and
\[
 nI=\sum_{u=-j}^j L^u,\quad A-I=nL^j(L-I).
\]
Here \(n=7,41,239,\ldots\) is odd, since \(L\equiv I\bmod2\), and \(n\asymp\lambda^{D/2}\). The order of \(L\bmod n\) is exactly \(D\): \(A\equiv I\bmod n\), while for \(0<r<D\), \(0<|\det D_r|\le|\det D_{D-1}|<|\det D_D|/4=n^2\). The strict ratio is bounded by \(\lambda^{-1}<1/4\). Let \(e=(1,0)\), \(m=nD\), and in real lifts take
\[
 X=(A-I)^{-1}e/n,\qquad Y=2X+e/n.
\]
On the torus \(A^i X=X+i e/n\), \(A^i Y=Y+2i e/n\), because \(Ae\equiv e\bmod n\). Both are primitive of period \(m\): any return forces \(L^r e=e\bmod n\) (use \(2e\) for \(Y\)). The pair \(e,Le\) has determinant \(-2\), a unit modulo odd \(n\), so \(D\mid r\); the displayed progressions force \(m\mid r\).

Use \(n\) arcs of length \(D\), \(\sigma=\rho\), \(\pi=\rho^2\) connected. The target starts at arc 1 and takes every second arc. Jumps are all \(e/n\), totaling \(e\). At every arc start the error from \(Y\)'s track to the reordered source is \(X\), and throughout an arc \(\max_{0\le l<D}\|L^lX\|\le C/n\) by the stable/unstable formula for \((A-I)^{-1}\). Therefore \(c(Y)-c(X)=e\bmod2\), also seen directly from \(n(A^n-I)X=\sum_{i=0}^{n-1}A^i e\) and the definition of \(Y\). The two primitive orbits are **unrooted distinct**. On the literal physical map the Hölder exponent \(\gamma>1/2\) of \(\chi\) yields error \(O(n^{-\gamma})=o(m^{-1/2})\); one may take odd \(N\asymp m\) in a strict Heisenberg band. This example rules out any unconditional extension of the two-bit charge obstruction from individually localized encounters to arbitrary long chains of small jumps. It does not by itself give a positive-mass asymptotic.
