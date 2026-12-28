# BGS-TRACE-2016: sparse caustic ranks transfer the third factorial law up to the square-root exponent

## 1. Statement

Use the zero-characteristic bare \(M_N\) on \(N=41^n\), the native split position basis, and \(U_N(t)=e^{iNtA_N}M_N,\ u=N^2|t|\). Take the actual native Hermitian kick, or any Hermitian split Weyl array \(A_N\) with at most \(S\) terms, uniformly bounded coefficient sum, and **both** translation and frequency units modulo \(41\) in each term. \(S\) is fixed; individual labels and coefficients may depend on \(N\). Then:

1. All compact Lipschitz and finite hard rectangle local **third factorial** common-origin statistics transfer to their exact bare arithmetic limits, uniformly on
\[
                 0\le u\le b_N=o\!\big(\sqrt{N}/(\log(2N))^7\big).          \tag{1}
\]
In particular every \(u=O(N^{1/2-\eta})\), \(\eta>0\), is covered. The second local factorial law and global canonical statistic already transfer on the larger logarithmic endpoint in TRACE-2009.
2. For each fixed \(k\ge4\), the same local \(k\)-factorial transfer holds uniformly for
\[
                    b_N=O(N^{\,1/3+2/(3(k+1))-\eta}),\quad \eta>0.          \tag{2}
\]
These improve the third and higher order exponents \(1/3+1/(3k)\) of TRACE-2009. They are separate fixed-order statements, not a simultaneous increasing-order estimate. No conclusion is made at fixed nonzero \(\tau\), or about the crossover at \(u\asymp\sqrt N\).

The new ingredient is **rank versus operator norm**, not interpolation of the same Frobenius estimate: on cut-distance dyads, two-sided arithmetic sparsity makes the combined small part norm less than one. The exceptional part has small third *rank* moment. The p-adic graph estimates, including simultaneous support information in three different directions, are stated next.

## 2. Three-direction arithmetic sparsity

Write \(p=41,\ T=5p^{n-1},\ L=u^2/N\). The bare teeth have indices \(l\bmod T\), and at position depth \(r\) the tooth subspace has rank at most eight. Every unit translation connects a positive depth only to depth zero. For one oriented Weyl, use the operators \(L_0=E_0WE_0,\ L_r=E_0WE_r\) for \(r\ge1\). The full Hermitian kick is the sum of these weighted pieces and adjoints, taking one half of the symmetric sum at depth zero; use the corresponding orientation from the Hermitian Weyl expansion. For each \(r<n\) put \(m=n-r\); a source tooth is \(l'=p^r v\), \(v\bmod 5p^{m-1}\), with unit split shift \(a\), unit frequency \(b\), and common principal character slope \(\kappa\in\mathbb Z_p^\times\). Let \(d=l-l'\), \(c_*=ab/\kappa\), and
\[
      e=\min(r,v_p(ab-\kappa d),v_p(v)),\qquad h=\min(r,v_p(ab-\kappa d)).
\]
Choose compatible integer tooth representatives. At cut wraps the principal restriction is unchanged, as justified in TRACE-2009 §§1–3. We use its stationary-phase and trivial entry estimates; the only additional information needed is where an entry of a given size can occur.

Each depth splits into \(O(1+n)\) graph classes. In a class let \(A\ge1\) denote its *amplitude parameter* (not a kick). With constants depending only on \(p\), every scalar matrix element between cycles on a class edge is at most \(C\sqrt{A/N}\), and:

* fixing either endpoint, the other endpoint has at most \(C(1+H/A)\) allowed teeth in any cyclic interval of \(H\ge1\) consecutive teeth;
* fixing any tooth difference \(d\), at most \(CN/A^2\) shifts \(l'\bmod T\) give a class edge;
* for certain assigned \(e_0\ge0\), all targets of this class belong to a *fixed* residue modulo \(p^{e_0}\), all sources to a fixed residue modulo \(p^{r+e_0}\). Moreover
\[
                     A/p^{r+2e_0}\le C N^{1/3}.                         \tag{3}
\]
The two-sided degree bound is for fixed opposite endpoint; the last assertion is a separate, coarser global row/column grid condition, needed only for \(k>3\).

**Simple and terminal classes.** If \(e<m-1\) and \(e<h\), the reduced phase is nonstationary and its sum vanishes. If \(e=h<r,\ e<m-1\), the squared entry is \(\le C p^e/N\). Use one class per \(e_0=e\), \(A=p^e\). Because \(p^e\mid v\) and \(p^e\mid ab-\kappa(l-l')\), we have \(l'\equiv0\bmod p^{r+e}\) and \(l\equiv c_*\bmod p^e\). These grids prove both degree bounds; the fixed-gap support fraction is at most \(C p^{-(r+e)}\le C A^{-2}\), and (3) follows. If \(e\ge m-1\), combine into one class with \(e_0=m-1,\ A=p^{m-1}\). The trivial squared entry \(\le C p^{-r}=Cp^m/N\) gives the claimed amplitude (the extra \(p\) is fixed). Here \(e_0\le r\) and the same two coarse residues apply; the source grid has at most five teeth. The preceding degree, fixed-gap, and (3) arguments apply again. This includes \(m=1\). At \(r=n\) there is one position, one source tooth and squared entries \(O_p(1/N)\); use \(A=1,e_0=0\). Its single source satisfies the counting version \(C(1+H/p^n)\) of the grid bound, even though \(p^n\) need not divide \(T\).

**Cubic classes.** It remains that \(e=h=r<m-1\), and \(M=n-2r\ge2\). Set \(l'=p^{2r}w,\ l=c_*+p^r z\); \(z\) can be p-adic but consecutive target indices on this grid increment it by one. The actual character discriminant of TRACE-2009 is
\[
 \Delta=(\kappa(p^r w-z))^2-4ab\kappa w.
\]
Let \(s=\min(v_p(\Delta),\lfloor2M/3\rfloor)\), treating infinite valuation as the cutoff. Take \(e_0=r,\ Z=p^{s/2},\ A=p^rZ\). This gives \(O(1+M)\) classes. The bound (5) of TRACE-2009 and cycle normalization give squared entry \(\le C A/N\), including the cutoff since flooring costs at most \(p^{1/2}\). For each fixed \(d\), \(\Delta=((ab-\kappa d)/p^r)^2-4ab\kappa w\) is affine in \(w\) with unit slope. If the coarse congruence in \(d\) fails there are no edges. Otherwise the condition \(p^s\mid\Delta\) specifies one class of \(w\bmod p^s\); the \(5p^{M-1}\) consecutive admissible source indices give at most \(C N p^{-2r-s}=CN/A^2\) of them. Here \(s\le M-1\); this also makes all class tests consistent with the circular periods. Equivalently, on the top class use this divisibility as a majorant, not a claim that the valuation equals the cutoff.

Fixing the source \(w\), \(\Delta\) is quadratic in \(z\) with unit leading term. For any odd prime, roots of a unit-leading quadratic modulo \(p^s\) lie in at most two residue classes modulo \(p^{\lceil s/2\rceil}\). Indeed complete the square. For \(x^2\equiv D\bmod p^s\) with \(p^s\mid D\) there is only one residue modulo this smaller modulus. Otherwise the valuation must be \(2a<s\); after division the unit roots are the two signs modulo \(p^{s-2a}\), giving at most two classes of \(x\bmod p^{s-a}\), hence the stated bound. This includes \(s=0\) trivially. Thus for \(H\) consecutive target teeth the degree is \(\le C(1+H/(p^r Z))\). In the opposite direction fix \(z\). If \(r=0\), the polynomial in \(w\) is also unit-leading quadratic. If \(r>0\), it reduces to a linear polynomial of unit slope modulo \(p\), and its derivative is \(2\kappa^2 p^r(p^r w-z)-4ab\kappa\), everywhere a unit. Each solution modulo \(p^a\) has exactly one lift modulo \(p^{a+1}\) by the one-digit linear Taylor formula. There is therefore at most one class of \(w\bmod p^s\). In both cases the number of source teeth in length \(H\) is \(\le C(1+H/(p^{2r} Z))\le C(1+H/A)\). A cyclic interval can be split into at most two ordinary intervals; constants include this and the two signs. Finally \(l\equiv c_*\bmod p^r,\ l'\equiv0\bmod p^{2r}\) and
\[
 A/p^{3r}=p^{-2r}Z\le p^{-2r}p^{(n-2r)/3}\le N^{1/3}.
\]
This proves the claimed three-direction structure, independently of any sign cancellation between the Weyl coefficients.

## 3. Schur norm on cut dyads and the exceptional rank moment

Fix \(0<\epsilon<\min(1,(N/T)/8)\) and either sign of the native Cayley cut. At cut \(j\) use the positive bare spectral weights \(g(j-l)=|\cot(\pi((j-l)/T\pm\epsilon/N))|\), as in TRACE-1998/2004. Decompose the integer circular distance to \(j\), with one added, into dyads \(X\le1+\operatorname{dist}_T(j,l)<2X\), and independently \(Y\) for \(l'\), where \(X,Y\) are powers of two. Each dyad is a union of at most two arcs of length \(O(X)\), respectively \(O(Y)\), and \(g(j-l)\le C_\epsilon N/X\). The cut-dyad choice uses no perturbed eigenvectors.

Expand the main Cayley term \((Nt/2)|D|^{-1/2}A_N|D|^{-1/2}\) in arithmetic graph classes, cut dyads, and the finitely many Weyls as above. Write it as a sum of pieces and their adjoints; a fixed scalar coefficient is absorbed into the bounds. There are at most \(J=C_S(1+n)^4\) pieces per cut: \(O(n)\) depths, \(O(n)\) types per depth (the simple contents and the cubic valuations are alternative cases), \(O((1+n)^2)\) cut dyad pairs. Pad the list by zero pieces if needed. Let \(B_{j,\tau}\) be any one of these, with \(X,Y,A\) fixed by its type \(\tau\), independent of \(j\).

A nonzero scalar entry of \(B_{j,\tau}\) is \(\le C_\epsilon\sqrt{LA/(XY)}\) in absolute value. Each scalar row has at most \(C(1+Y/A)\) entries and each column \(C(1+X/A)\) (rank at most eight per depth tooth). By the row/column sum inequality \(\|B\|_{\rm op}^2\le\|B\|_1\|B\|_\infty\), where these are maximum absolute column and row sums,
\[
 \|B_{j,\tau}\|_{\rm op}^{\,2}
 \le C_\epsilon L\frac A{XY}(1+X/A)(1+Y/A)
 \le C_\epsilon L\big(3+A/(XY)\big).                           \tag{4}
\]
The same bound holds for the adjoint, without a positivity assumption on \(B_{j,\tau}\).

Call a class/box **exceptional** if \(XY\le C'_\epsilon L J^2 A\), with a sufficiently large fixed \(C'_\epsilon\). In the announced windows \(LJ^2\to0\). Therefore the sum of all nonexceptional pieces and their adjoints has operator norm \(<1/2\) for large \(N\), by (4) and the triangle inequality (choose \(C'_\epsilon\) to absorb all fixed factors). The higher tangent correction \(E=\tan(Nt A_N/2)-(Nt/2)A_N\), after weighting, has squared Frobenius norm at *each* cut \(\le C_\epsilon u^6N^{-3}=C_\epsilon L^3\), by the summed nonnegative correction estimate of TRACE-1998/2004; its norm is therefore \(o(1)\). The retained part including the correction is Hermitian of operator norm \(<1\). Subtracting it from the bare signature matrix cannot change its strictly negative inertia, since the eigenvalues of that signature are \(\pm1\). Reintroducing the exceptional Hermitian sum changes inertia by at most its rank, even at a zero of the final pencil. Thus for the absolute pole-inclusive cut discrepancy,
\[
                    D_j^\pm\le 2\sum_{\tau\ {\rm exceptional}} R_{j,\tau},
             \qquad R_{j,\tau}=\operatorname{rank} B_{j,\tau}.            \tag{5}
\]
Here rank bounds both directions of the possible inertia change; an adjoint pair need not be separately Hermitian. If \(u=0\) the discrepancy is zero.

Write \(\langle f\rangle=N^{-1}\sum_{j\bmod T} f(j)\). First \(R_{j,\tau}\le C\min(X,Y)\) by the numbers of permitted scalar rows and columns. For its mean, rank is at most a constant times the number of class edges in the box. Write \(x=j-l,\ y=j-l'\), so \(d=y-x\) is fixed for each of the \(O(XY)\) choices of offsets and does not change as \(j\) varies. The fixed-gap condition of §2 then permits at most \(C N/A^2\) cuts for each offset pair. Therefore
\[
 \langle R_{j,\tau}\rangle\le C XY/A^2,\qquad
 \langle R_{j,\tau}^3\rangle
   \le C\min(X,Y)^2 XY/A^2
   \le C(XY/A)^2
   \le C_\epsilon L^2 J^4                                      \tag{6}
\]
for every exceptional box. This is the point at which the third power becomes available: one mean edge count and two powers of the smaller side exactly cancel both side lengths. Equation (5) with the triangle inequality in normalized \(\ell^3\) now gives
\[
                        \langle (D^\pm)^3\rangle\le C_\epsilon L^2 J^7. \tag{7}
\]
This tends uniformly to zero on (1), since \(J=O((1+n)^4)\), \(L=u^2/N\) and \(n=\log_p N\).

For higher powers use the additional coarse row/column grids of §2: the cut box has at most \(C(1+X/p^{e_0})\) occupied scalar rows and \(C(1+Y/p^{r+e_0})\) occupied scalar columns. Their minimum is at most \(C(1+\sqrt{XY/p^{r+2e_0}})\). On the exceptional boxes, (3) gives
\[
 R_{j,\tau}\le C_\epsilon(1+J\sqrt L\,N^{1/6})
              =C_\epsilon(1+JuN^{-1/3}).
\]
Consequently \(\max D_j^\pm\le C_\epsilon J(1+JuN^{-1/3})\). Combining with (7) for any fixed \(k\ge4\),
\[
 \langle(D^\pm)^k\rangle
   \le C_{k,\epsilon} L^2 J^7
               [J(1+JuN^{-1/3})]^{k-3}.                         \tag{8}
\]
For \(u=O(N^\alpha)\) with \(\alpha>1/3\), the largest power of \(N\) here has exponent
\(4\alpha-2+(k-3)(\alpha-1/3)=(k+1)\alpha-(k+3)/3\).
For \(\alpha\le1/3\) the exponent is at most \(-2/3\). All fixed logarithmic factors are absorbed by the margin in (2). The correction, \(LJ^2=o(1)\), and all cut estimates are uniform over those windows.

## 4. Spectral readout and limits

Use the exact cut-to-count implication of TRACE-1998 §§4–5 and TRACE-2004 §3, as in TRACE-2009 §4. Counts of neighborhoods of the bare teeth and of the separating gaps, in the fixed half-open convention including actual eigenvalues at a bare antipodal pole, differ from the bare counts by sums of the two neighboring \(D^\pm\)'s. Match at most the original tooth occupancy at each tooth within unfolded distance \(\epsilon\). The normalized \(k\)th moment of both unmatched source and unmatched destination bin counts vanishes by (7) or (8). The matched local counts have bounded fixed moments by the bare depth formula. Discrete Hölder and the finite support radius control the contribution of every tuple containing an unmatched label, while matched tuples change Lipschitz tests or common-origin hard-rectangle averages by \(O_f(\epsilon)\). Sending \(\epsilon\downarrow0\) after the limsup proves (1)–(2).

Neither an individual caustic entrywise bound nor fixed-gap fourth moments alone imply (4); both directional degree controls are needed. In particular an \(H\times H\) matrix with every entry \(1/H\) has norm one, whereas a single matching with the same nonzero entries has norm \(1/H\). The new rank argument sums the exceptional pieces individually and hence only asserts the fixed \(S\) class above, not the unrestricted Wiener class of TRACE-2009. The varying-coupling arithmetic law is not a statement for the literal fixed coupling \(10^{-80}\). Inputs: the split character normalizations, fixed-gap discriminant and stationary-phase bounds of TRACE-2009; depth grids and rank inertia of TRACE-2004; original pole-inclusive Cayley readout and tangent remainder of TRACE-1998. No additional external arithmetic result is assumed. The finite verification is scoped to the graph support, cut/rank estimates and small arithmetic cases, not the full stationary-phase or limiting theorem.
