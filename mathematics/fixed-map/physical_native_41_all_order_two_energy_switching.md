# Original fixed-coupling rare trace: a divergent all-order two-energy switching sector

**Registry anchor:** `BGS-TRACE-814`.

For the unmodified physical 41-adic sequence \(p=41,N=p^n,T=(5/41)N\), fix the literal zero-character \(U_N=e^{isA_N}M_N\), \(s=N\tau,\ \tau=10^{-80}\). Here \(A_N\) uses the maintained native 32-mark convention, and \(M_N^T=\gamma_N I\). At the integer rare clock \(m=kT\) for any fixed positive **odd** \(k\) (in particular \(k=13\)), take the exact power-series expansion of \(\gamma_N^{-k}\operatorname{tr}_N U_N^m\) in the individual \(A_N\)-insertions. Define a sector by including **all nonempty closed words that visit precisely two distinct bare energies and in which every \(A_N\)-insertion changes the bare energy**. Words that stay at a bare energy across any number of bare \(M_N\)-factors are allowed; words with a within-energy \(A_N\)-insertion are not in this sector.

This actual, fully resummed selected sector is real and nonpositive for every \(n\), and along an infinite even-\(n\) subsequence obeys the explicit upper bound
\[
  \operatorname{Sector}_{2,\mathrm{switch}}\le-\frac{75}{8\cdot41^4}N+O_k(\sqrt N).
\]
The divergence is already linear in \(N\) by a simpler consecutive-shift argument; the displayed coefficient follows from a quarter-band sum.
Thus omitting other energy-visit classes cannot be justified even if one resums all paths that switch only between a pair. This is an obstruction **on the original discrete physical unitary at the literal fixed coupling**, with no static approximation and no randomized phases. The switching theorem is not a result on the complete rare trace, the form factor, a finite \(n=33\) bound, or a limiting counterexample to BGS: the complement must compensate a divergent negative selected subtotal.

## 1. Exact all-order selection, no double count

Remove the common bare scalar in the split Cartan dilation by writing \(M_N|_{E_r}=\mu_N e_T(r)I\) for \(r\in\mathbb Z/T\), including arbitrary degeneracy and empty levels. Then \(\gamma_N=\mu_N^T\). Expand each of the \(m\) factors \(e^{isA_N}M_N\). Inside every term \(A_N^\ell\), insert \(\sum_r E_r=I\) after *each* individual \(A_N\), not merely once per kick. Insert the same resolution between the bare factors; \(M_N\) is diagonal on them. At each finite dimension and clock, the resulting scalar series in these marked paths is absolutely convergent (one may bound absolute values with entrywise magnitudes in a bare eigenbasis and the absolutely convergent exponential series). Thus exact grouping by level subset and whether a level changes is legitimate; no coupling-size estimate or asymptotic interchange is used.

For each unordered pair \(r,s\), let \(A_{rs}^{\rm off}=E_r A_NE_s+E_s A_NE_r\) on their direct sum and let \(M_{rs}\) be the bare restriction. The power-series trace of \((e^{is A_{rs}^{\rm off}}M_{rs})^m\) has exactly the original coefficients for paths using only these two energies and switching at every \(A_N\). Every nonempty contributing closed path thus visits both and only those energies; summing pairs cannot double count. The zero-mark bare contribution must be subtracted once on each pair; at \(m=kT\) it is \(\gamma_N^k(\dim E_r+\dim E_s)\). This yields the defined sector exactly after division by \(N\) and removal of \(\gamma_N^k\). Empty levels or unmatched zero singular values contribute zero.

## 2. Two-energy resummation before taking any limit

In the block pair \(s=r+j\), singular-value decompose \(E_s A_NE_r\). Scalarity of the bare operator on the two levels retains each \(2\times2\) matched singular block independently (both basis changes stay within a level). Any remaining dimensions are uncoupled. For a singular value \(\sigma\), put \(a=s_{\rm kick}\sigma\), \(s_{\rm kick}=N\tau\), \(\phi=\pi j/T\). After extracting \(\mu_N e_T(r)e^{i\phi}\), this block is conjugate to
\[
 e^{ia\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}}
       \operatorname{diag}(e^{-i\phi},e^{i\phi}),
\]
a determinant-one unitary with half trace \(\cos(a)\cos\phi\). Let \(\Omega=\arccos(\cos a\cos\phi)\). Because \(m=kT\), extracting the common \(\gamma_N^k\) leaves exactly the real contribution
\[
 2\bigl((-1)^{kj}\cos(m\Omega)-1\bigr)\ \le0 .
\]
This sign is true for every singular value and every pair. Removing only \(\mu_N^{kT}\) at this rare clock is essential; no comparable nonpositivity at arbitrary clocks is claimed. Singular values zero have \(\Omega\equiv\pm\phi\) and give zero, consistent with subtraction.

## 3. Actual isolated port and positive-density phases

The convention can be checked directly from the [fixed model](fixed_map_path_model.md). Write `T_N(l,b)` for the modular carrier, and `S=(3,4;2,3)`. Multiplying its exact kernel against the carrier shows `M_N T_N(l,b)=T_N(S(l,b)) M_N`: both exponent differences from the unchanged kernel are
\[
 -lj/4+(3l/4+b)k-3l^2/8-lb/2
\]
in the matrix entry `(j,k)` (all divisions are modular). In the split ket variables `u=-l-ρb, v=(l-ρb)/(-2ρ)`, with `ρ²=2`, the change has determinant −1 and intertwines `S` with `(u,v)↦(λu,λ^{-1}v)`. The sign −1 is required: the ket displacement/modulation convention is
\[
 D(u,v)e_x=e_N(v(x+u/2))e_{x+u},
\]
whose product phase is the negative of the symplectic determinant of its two labels divided by two. Thus it has the same Weyl relations as the modular carrier after this change of coordinates. The two generators of the resulting Weyl system have order N; the modulation eigenvectors are cycled by the displacement, so their simple eigenbasis gives a unitary intertwiner with the displayed ket representation. Exact covariance and irreducibility then make the bare operator a scalar times the dilation by λ.

Because `λ^5=1+41η+O(41²)`, with `η≡2 (mod 41)`, the order modulo `41^d` is exactly `5·41^{d-1}`. The unit-coordinate orbits at level n have length T and number 8. The nonunit annulus at valuation e≥1 has orbit length T/41^e, hence its bare eigenphase labels are multiples of 41; the origin is fixed. This is also the rank calculation in [TRACE-807, §2](physical_native_41_cayley_spectral_barriers.md), independent of the finite spectral-barrier inequalities proved there. In particular a primitive bare label selects only the eight unit-coordinate orbits.

Use the maintained split diagonalization \(D_y f(x)=f(y^{-1}x)\), \(\lambda=3+2\sqrt2\) with root \(17\bmod41\), and \(\eta=p^{-1}\log(\lambda^5)\equiv2\bmod p\). For any bare \(r\equiv31\bmod41\) and \(j\equiv1\bmod41\), both phases are primitive; their eight-dimensional bare spaces consist only of the eight unit-coordinate dilation cycles. For a raw ket shift and modulation \((u,v)\), the primitive stationary polynomial is
\[
 v x(x+u)+(j/\eta)x-ru/\eta=0\bmod41.
\]
Here is the arithmetic derivative explicitly. A unit orbit coordinate x has exponent \(\ell(x)\bmod T\), so \(x=a\lambda^{\ell(x)}\) with its fixed representative a. At even \(n=2h\), replacing x by \(x+p^h z\) in the same coset changes \(\ell\) modulo T by
\[
 5p^{h-1}z/\bigl(\eta x\bigr).
\]
Indeed the principal logarithm satisfies \(\log(1+p^hz/x)\equiv p^hz/x\pmod{p^{2h}}\); for every term of order d≥2, \(dh-v_p(d)\ge2h\). Division by \(\log(\lambda^5)=p\eta\), followed by multiplication by five, gives the exponent difference. Applying this to the two endpoints, the Weyl phase with coefficients of the orbital exponents \((r+j),-r\) has top-digit character
\[
 e_{p^h}\!\left(z\left[v+\frac{r+j}{\eta(x+u)}-\frac r{\eta x}\right]\right).
\]
After clearing the unit denominator \(x(x+u)\eta\), its zero derivative is exactly the displayed polynomial. A nonzero character on \(\mathbb Z/p^h\) sums to zero, including those with a nonunit slope. A simple root specifies its source and target Cartan cosets by \(x\) and \(x+u\bmod41\). Any higher stationary lift must project to a root of this polynomial. The exact mod-41 census: among **all** raw branches incident either to source coset \(1\) or target coset \(2\) (cosets indexed starting at 0, ordered by smallest positive representative), there is exactly one, at matrix port \((\mathrm{source}\ 1,\mathrm{target}\ 2)\). It has
\[
 (u,v)\equiv(38,11),\quad (4000c, x,x+u,\mathrm{disc})=(6-8i,32,29,25).
\]
Thus it is an isolated **both-row-and-column** one-entry singular block, not just a clean entry in an otherwise occupied row. The count excludes every raw stationary branch on these two ports, including discriminant-zero branches; source and target have no old annuli. This census uses the native amplitude conventions, not a pure leading-harmonic surrogate.

For even \(n=2h\), a nonstationary root contributes zero by the top-digit sum. At a simple root the stationary polynomial uniquely lifts mod \(p^h\); write spatial coordinate \(x=x_0+p^h z\). The log-character/Taylor phase is exactly linear in the top digits with the quadratic term already divisible by \(p^{2h}\); the derivative vanishes mod \(p^h\) at the lifted root. Its top-digit sum has magnitude \(p^h=\sqrt N\) exactly. The orbit Fourier basis contributes \(1/T\) and the raw amplitude modulus is \(1/400\). Therefore the **actual** block \(E_{r+j}A_NE_r\) has a singular value
\[
 \sigma=\frac{\sqrt N}{400\,T},\qquad
 a=\frac{\tau p}{400\cdot5}\,p^{n/2}.
\]
It is independent of \(r,j\) within these congruence classes. Normal/-OO exact replay independently checks the entire row/column port census and the top-digit phase histogram at \(N=41^2\): one stationary family, all 21 other families in this entry cancel as full \(p\)-th root sets.

## 4. Lacunary subsequence and parity pairing without equidistribution

Put \(n=2u\), so \(a/\pi=\alpha p^u\) with \(\alpha=\tau p/(400\cdot5\pi)\) irrational. There are infinitely many \(u\) with
\[
 \operatorname{dist}(a/\pi,\mathbb Z)\ge\delta:=\frac1{2(p+1)}.
\]
Otherwise for all sufficiently large \(u\) take the nearest integer and centered errors \(e_u\) with \(|e_u|<\delta\). The difference \(e_{u+1}-p e_u\) is an integer of absolute value \(<1\). Hence \(e_{u+1}=p e_u\), so boundedness forces exact zero eventually, contradicting irrationality. No positive density of this subsequence is claimed or needed.

For this preliminary pairing argument choose an integer L tending to infinity with L=o(√T). Use the same root set \(r\equiv31\bmod p,\ 0\le r<T-L\) for every \(1\le j\le L,\ j\equiv1\bmod p\), avoiding any cyclic wrap. On the chosen subsequence \(\lvert\sin a\rvert\ge\sin(\pi\delta)>0\). Since \(|\cos a\cos\phi|\le|\cos a|\), the mean-value bound on arccos gives, uniformly in those shifts,
\[
 m\,|\Omega_j-\Omega_0|\le \frac{k\pi^2L^2}{2T\sin(\pi\delta)}=o(1),
 \qquad \Omega_0=\arccos(\cos a).
\]
Pair consecutive positive shifts in the residue progression, \(j\) and \(j+41\), using the identical root \(r\) and its isolated singular port in each pair. Since \(k\) and 41 are odd the two factors \((-1)^{kj}\) and \((-1)^{k(j+41)}\) are opposite. Their oscillatory pieces therefore cancel to \(o(1)\) after comparison to the **same** \(m\Omega_0\), without needing any distribution of \(m a\). The two terms sum to \(-4+o(1)\) before normalization, and are \(\le-3\) for all sufficiently large such \(n\). The actual unordered energy pairs are disjoint as *labels of summation*: \(r\) is the smaller index, \(j\) the positive difference, with no wrap. Different shifts from one root need not give orthogonal subspaces; this is irrelevant because we have already isolated exact trace coefficients pair by pair. Every other singular-block contribution within this switching-only sector is nonpositive.

There are eventually at least \(L/(4p)\) disjoint consecutive shift pairs and \(T/(2p)\) roots in the chosen class. Hence their total contribution after division by \(N\) is at most \(-3LT/(8p^2N)=-3\cdot5\,L/(8p^3)\). The remaining physical Taylor classes include all bare words, paths containing any within-energy insertion, and switching-only paths visiting at least three bare energies. Their collective real sum must be at least \(3\cdot5\,L/(8p^3)-1\), since the real normalized full phase-unwound unitary trace is bounded by 1. This identifies a quantitatively nonperturbative cancellation requirement; it does not determine the full trace.

## 5. Stronger linear-in-N bounds on the same physical sector

The preceding direct pairing can already use \(L\) proportional to \(T\). On the good subsequence above, compare neighboring progression shifts directly rather than compare each to \(\Omega_0\):
\[
 m\,|\Omega_{j+p}-\Omega_j|
 \le \frac{k\pi^2 p(j+p)}{T\sin(\pi\delta)} .
\]
This follows from the same arccos derivative bound and \(\sup_{x\le \pi(j+p)/T}\sin x\le\pi(j+p)/T\). Take \(L=\lfloor c_k T\rfloor\), \(c_k=\sin(\pi\delta)/(16 k\pi^2p)\). For all large chosen \(n\), the right bound through \(j\le L\) is at most \(1/8\); every joined opposite-parity pair is still \(\le-3\) before normalization. The same counting gives a strictly negative linear-in-\(N\) upper bound, since \(T=(5/p)N\). This simpler strengthening uses only the mean-value estimate.

One can also take \(L=\lfloor T/4\rfloor\) and obtain the stronger selected-isolated-sector evaluation
\[
 -\frac{3\cdot5^2}{8p^4}\,N+O_k(\sqrt N)
\]
as an upper bound on the entire nonpositive selected sector. For this optional strengthening write \(j=1+pt\) and \(c=\cos a\), \(\phi=\pi j/T\), \(\Omega(\phi)=\arccos(c\cos\phi)\). Each of the two exponential terms in \((-1)^{kj}\cos(m\Omega)\) has phase of the form \(f(t)=\pi t\pm kT\Omega(\phi(t))\) up to a constant. On the good subsequence, \(1-c^2\ge\sin^2(\pi\delta)>0\) and
\[
 \Omega'(\phi)=\frac{c\sin\phi}{(1-c^2\cos^2\phi)^{1/2}},\qquad
 \Omega''(\phi)=\frac{c(1-c^2)\cos\phi}{(1-c^2\cos^2\phi)^{3/2}} .
\]
If \(|c|<1/(16kp)\) then increments \(f(t+1)-f(t)\) are monotone and stay within \(\pi/8\) of \(\pi\), so direct telescoping gives \(O(1)\). Otherwise on \(0\le\phi\le\pi/4+O(p/T)\) they are monotone, each successive increment differs by \(\gg_k1/T\), and their total range is \(O_k(1)\). Excise increments within \(T^{-1/2}\) of \(2\pi\mathbb Z\), at most \(O_k(\sqrt T)\) terms by this spacing. On each of the \(O_k(1)\) good intervals telescope \(e^{if(t)}=(e^{if(t+1)}-e^{if(t)})/(e^{i(f(t+1)-f(t))}-1)\); the reciprocal has variation \(O(\sqrt T)\) along the monotone increment interval (its varying imaginary part is a cotangent). Thus the signed progression sum is \(O_k(\sqrt T)\) uniformly; no phase independence is used. There are \(3T/(4p)+O(1)\) common source indices \(r<T-L\) in the selected class, and \(T/(4p)+O(1)\) retained shifts. The minus-one terms in each isolated singular block therefore contribute \(-2(3T/(4p))(T/(4p))/N+O_k(\sqrt N)\); all other blocks are still nonpositive. This is a linear divergence of the isolated part in the actual discrete map, not a bound on the complete trace.

## 6. A finite original-map sign reversal once onsite terms are included

Use \(p=41,N=41^{33},T=5p^{32},s=N10^{-80}\), the original \(U=e^{isA}M\), \(M^T=\gamma I\) under the maintained zero boundary phase. For a finite set \(S\) of bare indices write \(U_S=e^{is P_S A P_S} M_S\) on their actual direct sum. Define the **unnormalized** genuine pair quantity
\[
  W_{r,j}=\gamma^{-13}\!
    \left[\operatorname{Tr}U_{\{r,r+j\}}^{13T}
      -\operatorname{Tr}U_{\{r\}}^{13T}
      -\operatorname{Tr}U_{\{r+j\}}^{13T}\right].
\]
The two-level Möbius term in the original normalized trace expansion divides this by \(N\). The subtraction is exact from inserting bare level projections after every \(A\) in each kick and grouping paths by support (including the within-level insertions).

Select centered integer bare phases, relative to the exact split dilation scalar,
\[
 r=6775356705292806499869780210424537186478004583724803,\qquad j=4 .
\]
They have residues 15 and 19 mod41, so both phase blocks are primitive eight-dimensional, no old cycle enters. Exact certified values satisfy
\[
 .146900<\Re W_{r,4}<.146902,\qquad
 -.340552<\Im W_{r,4}<-.340550 .
\]
For the **same pair**, the switching-only trace sector (suppress the within-level \(A\) blocks and subtract bare as in the actual all-order selection) has Real in \((-.019808,-.019807)\). Thus within-level terms change the actual contextual real contribution by more than .166707 in this unnormalized 16-dimensional pair. In particular full pair nonpositivity is false even with exact original phases and literal \(\tau\). Since the normalized gain here is only \(O(1/N)\), it establishes no positive-density gain and no order-\(N\) total.

### 6.1. Exact native 16-dimensional certificate

All source and target phases in the three matrices are primitive. Write the physical split Weyl displacement/modulation as \((u,v)\), both units at \(p=41\). At precision \(p^{33}\), choose a spatial anchor \(x\) modulo \(p^{17}\) and write the remaining points \(x+p^{17}z\), \(z\bmod p^{16}\). On every unit residue the Weyl and Cartan-log phases are exactly linear in these top digits because order two and higher have valuation at least \(34\). The entire top-digit contribution is therefore zero unless
\[
  v x(x+u)+(j/\eta)x-ru/\eta=0\bmod p^{16},
  \qquad \eta=p^{-1}\log(\lambda^5),
\]
in which case the contribution equals \(p^{16}\) times the exact anchor phase. Use \(j=0\) for both onsite matrices. Lift **all** stationary roots of this polynomial modulo \(p^{16}\) by Hensel enumeration, then retain all 41 possible seventeenth digits for each root. Exclude only spatial anchors for which \(x\) or \(x+u\) is nonunit, as required by the specified primitive source and target. The replay uses no Gaussian branch shortcut, so degenerate roots and exact port phases need no additional assumption. It validates each exponent by powering \(\lambda\) back to its position, and checks the onsite conjugate-symmetry identities on exact exponent counts before arithmetic rounding. It constructs 1,312, 1,476 and 1,312 exact retained anchor terms, respectively, in the lower onsite, transition and upper onsite matrices.

Center \(M_{\{r,r+j\}}\) by its common scalar \(\mu e_T(r)\), writing \(\Gamma=2\pi j P_{r+j}\) on the 16-dimensional pair, and let \(V=sT A_{\{r,r+j\}}\). Each pair step is this common scalar times \(e^{iV/T}e^{i\Gamma/T}\). Since \(m=13T\), its scalar factor is exactly \(\gamma^{13}\). Unitary Lie comparison (integrate the two skew generators' commutator) and telescoping give the unnormalized trace discrepancy relative to \(e^{13i(V+\Gamma)}\) at most \(16\cdot13\cdot(2\pi j)\|V\|_{\rm op}/T\). The replay gives \(\|V\|_{\rm op}<60\), so this is \(<1.6\cdot 10^{-47}\). Singleton trace comparisons are exact, since within a bare phase its \(M\) is scalar. The identical bound holds for the switching-only pair. This local finite Lie bridge does not replace the **global** actual map by a finite static model.

The matrix exponential certificate uses integer fixed point scale \(10^{44}\), outward Machin \(\pi\), 80 complex Taylor terms for each root-of-unity factor, and exact rational scaling of the retained anchor terms. It forms the actual exact Hermitian matrices (with exact onsite Hermiticity checked before Hermitian symmetrization of rounding), scales \(13i(V+\Gamma)\) by \(2^{11}\) to norm \(<1/4\) via row and column sums, uses 26 Taylor terms, then 11 successive fixed-point squarings. Norm roundoff bounds, truncation tail and the unitary Lie error give total rectangle radius \(<8.51\cdot10^{-26}\) for the full Möbius value. State phases and matrix bases are exact; no floating output enters any acceptance. The exact replay gives:
\[
  W_{r,4}=.14690113425337128-.3405510231133228\,i
  \quad\text{(rounded display)},\qquad
  W^{\rm switch}_{r,4}=-.01980747927455074
  \quad\text{(rounded Real)}.
\]


### Scope of the compensation requirement

The real normalized full trace, after extraction of its bare scalar, is bounded by \(1\), so the complement of the negative selected sector supplies positive mass of order \(N\) on the subsequence in §5. All one-level paths including onsite insertions sum to the normalized trace of a direct sum of unitaries, again bounded by \(1\). It is open whether all paths visiting exactly two levels and allowing onsite insertions already supply the necessary compensation, or whether paths visiting at least three are required. The strict sign reversal above is only a single pair at one finite \(N\); its contribution to the normalized sum is divided by \(N\).

The finite \(N=41^{33}\) summed all-onsite tail is a separate result; no finite cutoff or sign-reversal argument here implies an asymptotic two-level value, an asymptotic full trace, or a CUE/BGS conclusion.
