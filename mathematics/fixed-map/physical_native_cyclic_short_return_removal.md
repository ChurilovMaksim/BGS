# Ordered returns and cyclic low-rank pruning at physical Heisenberg times (BGS-TRACE-732 and BGS-TRACE-733)

14 Dec 2026. **Scoped analytic proof with independent audit.** Fixed physical odd-dimensional \(U=KM\) with \(\tau=10^{-80}\), zero character. Only the exact position expansion of the unmarked \(z_m=\tau_N(U^m)\) is used. It is not a relabelling of a geometric orbit pair in the translated complement. The main effect occurs at \(m\asymp N\), not at a polynomially short total clock. The unrestricted middle flights below are kept as actual powers of \(U\).

## 1. Scope, notation and inputs

Use \(I_N=[5N/4,7N/4]\cap\mathbb Z\), \(w_m=16(1-4|m/N-3/2|)_+^2\), \(V_N=\sum_{m\in I_N} w_m|z_m|^2\). Write \(\|B\|_\tau^2=\mathrm{Tr}(B^*B)/N\), \(\|z\|_w^2=\sum_m w_m|z_m|^2\), and \(\Lambda=\log N\). For any condition on a labelled cyclic position list \(x_0,\dots,x_{m-1}\), \(x_m=x_0\), its restricted amplitude is
\[
  N^{-1}\sum_{x\ {\rm satisfying\ condition}}\ \prod_{i=1}^{m} U_{x_i,x_{i-1}} .
\]
No positivity or path probability is being assumed. We use:

* The fixed-insertion sampling bound of the [focused paper](../../papers/nonlocal-heisenberg-cancellation/DRAFT.tex), equation labelled sampling (K13): for a matrix \(B\) fixed across the band, possibly depending on \(N\),
\[
 \|\tau_N(BU^{m})\|_w\le C\sqrt{N/\Lambda}\|B\|_\tau . \tag{H1}
\]
The bounded weights only change the constant. In particular \(\sqrt{V_N}\le C\sqrt{N/\Lambda}\). Right multiplication by \(U^{-d}\) preserves the normalized HS norm, so arbitrary **fixed** clock shifts are allowed. No new estimate is needed for them.
* [TRACE-443](physical_native_identified_path_kernel.md): an open length-\(d\) path kernel under fixed rank-\(j\) affine identifications has normalized HS norm \(\le C^dN^{-j/2}\). In particular \(|(U^r)_{xx}|\le C^r/\sqrt N\) for \(r\ge1\).
* [TRACE-444, equation (1)](physical_native_polynomial_contact_suppression.md): for \(E\) prescribed affine tests on a length-\(d\) open path, the exact-pattern kernels \(W_Y\) satisfy
\[
 \sum_{\mathrm{rank}(Y)\ge j}\|W_Y\|_\tau
       \le C^d e^{\beta}\beta^j/j!,\qquad \beta=2E/\sqrt N. \tag{H2}
\]
This bound already incorporates all equality and nonequality conditions by exact finite inversion. No Bell-number multiplication is needed. The disjoint-window packing argument in [TRACE-445, §2](physical_native_all_sliding_encounter_records.md) is adapted below to a **fixed small rank**, a cyclic time set and a clock-sampled trace. The polynomial-window threshold of TRACE-445 is not being substituted at a shorter length.

## 2. Two or more ordered first-return factors at a prescribed root (BGS-TRACE-732)

Let \(P_j=e_je_j^*\), \(Q_j=1-P_j\) and
\[
 b_r(j)=e_j^* U(Q_j U)^{r-1}e_j
       =\sum_k e_j^*U_k(Q_jU)^{r-1}e_j,\qquad r\ge1 .
\]
This is the actual all-ones arrival, not a projected column. First-return decomposition gives \(u_0(j)=1,\ u_r(j)=(U^r)_{jj}=\sum_{l=1}^r b_l(j)u_{r-l}(j)\). Invert by finite compositions of \(r\): each product of \(a\) positive-length \(u\)'s is at most \(C^rN^{-a/2}\) in modulus. There are \(2^{r-1}\) compositions, whence \(|b_r(j)|\le C_1^r/\sqrt N\). This estimate uses the actual initial vector \(e_j\) and short prescribed return segment; it does not turn the all-ones coupling into a bounded operator on arbitrary inputs. In particular \(|b_r b_s|/\mathfrak g_N\ll_\tau C_1^{r+s}N^{-1/2}\) by TRACE-730 for those specific vectors. The norm of the unrestricted all-ones matrix remains \(N\).

On one labelled cycle specify forward from date zero the first \(p_f\) successive return gaps to \(x_0\), and backward from zero the first \(p_b\) successive gaps. Their combined list is \(\mathbf r\), count \(p=p_f+p_b\), length \(d=\sum r_i<m\). The interiors of the two arcs are disjoint. The backward conditions on the labelled list correspond to chronological forward excursions in reverse *list order* ending at date zero, with the original forward amplitude; no reversed dynamical rule is used. Each excursion starts and ends at the same \(j=x_0\), so the scalar factors commute. The middle length \(m-d\) is arbitrary from \(j\) to \(j\). Thus the exact restricted amplitude is
\[
 z_{m,\mathbf r}=\tau_N(D_{\mathbf r}U^{m-d}),\quad
 D_{\mathbf r}=\mathrm{diag}_j\prod_i b_{r_i}(j),\quad
 \|D_{\mathbf r}\|_\tau\le C_1^d N^{-p/2}. \tag{H3}
\]
The empty list gives the identity. Apply independently on the conjugate and ordinary shores with total counts \(p,q\) and lengths \(d_-,d_+\). Cauchy and (H1) prove
\[
 \sum_{m\in I_N}w_m|\overline{z_{m,\mathbf r^-}}z_{m,\mathbf r^+}|
 \le C C_1^{d_-+d_+}\frac{N^{1-(p+q)/2}}{\Lambda}. \tag{H4}
\]
This is a signed sum **inside each exact gap bin**, even after summing the absolute values over clocks and gaps. With at most four ordered directions, all lists of combined length \(d\) have count at most \(\binom{d+3}3 2^d\), by breaking \(d\) into the four nonnegative lengths and composing each one. Thus all bins with \(p+q\ge2,\ d_-+d_+\le c\log\log N\) together cost \(o(1)\); for \(p+q\ge3\) one may take \(d_-+d_+\le c\log N\) for a sufficiently small fixed \(c\), with power saving. No histogram cut is needed.

**Rooted unions without accidental overcounting.** In each of the four directions let \(n_i\) be the number of returns at positive distances through \(H\) from its root. The event \(\sum_i n_i\ge k\), \(k=2,3\) fixed, is a union over the finitely many nonnegative tuples \(\sum_i a_i=k\) of the requirements \(n_i\ge a_i\). Any nonempty intersection replaces \(a_i\) by their componentwise maxima. Each resulting requirement is a disjoint sum over first-gap lists in those directions, with total length \(\le4H\) and total number \(\ge k\). Inclusion–exclusion and (H4) apply for \(H=c\log\log N\) when \(k=2\), \(H=c\log N\) when \(k=3\), reducing \(c\) if necessary. There are no extra time choices. This holds for any fixed labelled roots on the two cycles by cyclic invariance; it is **not** a deletion over all possible locations.

## 3. A different, unrooted restriction on every sliding cyclic window (BGS-TRACE-733)

For integers \(J=3,4,5\), let \(r\ge J\), and declare a labelled window \([i,i+r]\bmod m\) bad if the \(r+1\) dates have rank at least \(J\), meaning \(r+1\) minus the number of distinct position labels. Let \(e_m^{(J)}\) be the restricted normalized trace amplitude of the union of **all** such bad windows, and \(z_m^{(<J)}=z_m-e_m^{(J)}\). Thus the latter trace is defined directly by paths having at most \(J-1\) repeat dates per window. For some sufficiently small fixed \(c>0\):

* \(r=\lfloor c\log\log N\rfloor,\ J=3\): \(\|e^{(3)}\|_w=o(1)\). Hence
\[
  \left|\sqrt{V_N}-\|z^{(<3)}\|_w\right|=o(1). \tag{H5}
\]
For every finite nonnegative target, including \(8/3\), convergence of either squared energy is equivalent to convergence of the other to the same target. This alone does not give absolute \(o(1)\) error of the squared energies without boundedness.
* With the same \(r,\ J=4\), \(\|e^{(4)}\|_w\le C N^{-1/2}\Lambda^{-1/4}\), and
\[
 \sum_m w_m\left||z_m|^2-|z_m^{(<4)}|^2\right|=o(1). \tag{H6}
\]
* \(r=\lfloor c\log N\rfloor,\ J=5\): the left side in (H6) with 5 in place of 4 is \(O(N^{-1/4})\).

The radius \(r\) is fixed over the band. The proof also allows the same prespecified list of affine gain tests on the \(r+1\) relative window positions in **every** window, with a bounded number of gains per time pair, replacing repeat count by their graphic rank; no time-dependent tests are needed.

### 3.1 Proper cyclic clumps

Expand the union by inclusion–exclusion over nonempty subsets of labelled starts. Consecutive selected starts at cyclic distance at most \(r\) belong to the same clump, and distances \(>r\) separate clumps. First take subsets with a separating gap. A clump is described by its first start and a shape of relative starts with minimum zero, maximum \(d-r\), successive gaps at most \(r\). Its span is an open path of \(d\) edges with \(r\le d\le m-1\). There are at most \(2^d\) shapes at given \(d\). In the case \(d=m-1\) the endpoints are distinct date vertices and the closing gap is a free edge, so the same open kernel times \(U\) under the trace applies. Distinct clumps have disjoint vertex sets. Their exact kernels are multiplied in cyclic order with intervening unrestricted powers of \(U\).

Let \(H_S\) be the length-\(d\) kernel requiring all selected windows of a shape \(S\) to be bad, imposing no other restrictions. Greedily choose its earliest remaining window, deleting all starts through its right endpoint, and iterate. Each chosen window and the deleted windows it represents have span at most \(2r\). Their union covers the entire clump, so the number chosen is at least \(h=\lceil d/(2r)\rceil\). These chosen windows are vertex-disjoint. The rank on the union of tests must therefore be at least \(Jh\). In the whole clump there are at most \(C_0 dr\) distinct tests, since every edge of the encounter graph joins dates at distance at most \(r\); bounded gain lists at relative positions with variable relative starts can instead cost \(C_0dr^2\), which we allow throughout. By (H2),
\[
 \|H_S\|_\tau\le C^d\exp(C_0dr^2/\sqrt N)
       \left(\frac{e C_0dr^2}{Jh\sqrt N}\right)^{Jh}. \tag{H7}
\]
Absorb numerical constants into \(C_0\). This bound is valid for large \(d\) because the *full* identified path input is uniform in \(d\). If the rank is impossible the kernel is zero. Summing over \(2r(h-1)<d\le2rh\), including all shapes at those lengths, gives
\[
 \sum_{S:\,\lceil d/(2r)\rceil=h}\|H_S\|_\tau
       \le (A_r N^{-J/2})^h,\qquad A_r=C_2^{\,r}, \tag{H8}
\]
where \(C_2>1\) is fixed, chosen uniformly in \(J=3,4,5\). Indeed \(d/h\le2r\), so all factors per \(h\) are bounded by \(2r(2C)^{2r}\exp(O(r^3/\sqrt N))(C' r^3)^J\), at most \(C_2^r\) for these \(r\). The sum of the normalized HS costs of all single clump shapes, without first-location choice, is thus \(\le 2A_r N^{-J/2}\) for large \(N\).

### 3.2 One clump: use the clock gain, not the triangle inequality over clocks

For each shape, every allowed clock \(m\) with \(d<m\) has exactly \(m\) such singly clumped subsets with that shape, by the unique gap \(>r\). Each gives the same normalized trace by cyclicity. Its contribution including the signs is therefore
\[
  \pm m\,1_{\{d<m\}}\tau_N(H_SU^{-d}U^m).
\]
Here \(H_S\) is independent of \(m\), including for a clump passing through the original date zero. In (H1) a bounded restriction of the clock set is harmless before taking the norm, and \(m\le 2N\) outside it. Thus Minkowski, (H1), and (H8) give total weighted \(\ell^2\) norm for all single proper clumps at most
\[
 C A_r N^{(3-J)/2}/\sqrt\Lambda . \tag{H9}
\]
This is the critical improvement for rank three and rank four. It uses no global phase averaging assumption.

### 3.3 Multiple proper clumps

For \(t\ge2\) clumps choose their first starts as an unordered \(t\)-element subset of the \(m\) labelled dates. Assign a shape to each in increasing order of these labels. Each selected start subset has a unique such description, also when a clump straddles the chosen origin. Dropping compatibility of the assigned shapes only enlarges the bound on the **sum of costs**; no additional \(t!\) is used. In a cyclic trace with unitary gaps bound two kernels in normalized HS and the rest in operator norm by \(\sqrt N\) times normalized HS. This follows by normalized trace Cauchy after splitting the circle into two factors, with one HS kernel on each side. At each clock the resulting sum of absolute contributions from all \(t\ge2\) is at most
\[
 \sum_{t\ge2}\binom mt N^{(t-2)/2}(2A_r N^{-J/2})^t
 \le N^{-1}(e^{x_N}-1-x_N),\qquad x_N=4A_r N^{(3-J)/2}. \tag{H10}
\]
In particular even for \(J=3\) the cost is \(N^{-1+o(1)}\) per clock when \(A_r\le\Lambda^{1/4}\); its weighted \(\ell^2\) norm is \(N^{-1/2+o(1)}\). For \(J=4,5\) use the quadratic remainder in (H10).

### 3.4 Subsets covering the entire circle

If no separating gap exists, every cyclic gap is \(\le r\). Open the circle at date zero and select the starts in \([0,m-r-1]\), ignoring only crossing windows for **rank counting**, not dropping their conditions. The first such start is at most \(r-1\) and the last is at least \(m-2r\) for sufficiently large \(m/r\). The proper segment covered has length at least \(m-2r\). Greedy packing gives at least \(m/(4r)\) disjoint windows there. Consequently any contributing pattern on the \(m\)-step open path has rank \(\ge s=\lfloor Jm/(4r)\rfloor\) even if the remaining selected tests are included via cyclic labels \(0,\ldots,m-1\). All tests, including those crossing zero, are affine relations on these open-path coordinates. To count the actual cyclic contribution take the normalized trace of the open kernel to impose \(x_m=x_0\). This adds no norm factor since \(|\tau_N B|\le\|B\|_\tau\). There are at most \(C_0mr^2\) tests even at the seam (use the corresponding signed gain for reversed index order). By (H2) the cost after the crude \(2^m\) possible subsets is bounded by
\[
  (2C)^m e^{C_0mr^2/\sqrt N}
      \left(\frac{e C_0mr^2}{s\sqrt N}\right)^s. \tag{H11}
\]
Its logarithm is at most \(m\log(2C)+o(m)-c_1m\Lambda/r\), since \(s\gg m/r\) and \(r=O(\Lambda)\). This is \(\le-m\) by taking the coefficient of \(\log N\) small in the logarithmic-window case; it is smaller still for \(\log\log N\).

### 3.5 Conclusion and relation to the signed complement

Choose \(c\) small enough that \(A_r\le\Lambda^{1/4}\) for the double logarithmic length and \(A_r\le N^{1/8}\) for the logarithmic one, also meeting (H11). Combining (H9)–(H11) gives respectively
\[
 \|e^{(3)}\|_w\ll \Lambda^{-1/4},\qquad
 \|e^{(4)}\|_w\ll N^{-1/2}\Lambda^{-1/4},\qquad
 \|e^{(5)}\|_w\ll N^{-7/8}\Lambda^{-1/2}.
\]
The squared-energy difference in absolute clock sum is at most \(\|e\|_w(2\sqrt{V_N}+\|e\|_w)\), proving the claims by (H1). If \(J=3\), the same estimate gives the precise bound \(O(\Lambda^{-1/4}\sqrt{V_N}+\Lambda^{-1/2})\); (H5) does not assume \(V_N=O(1)\). Terms on which both shores have a rank-three bad window therefore have total signed cost \(O(\Lambda^{-1/2})\).

By the exact centered identity and TRACE-718, the actual weighted geometric remainder with the retained smooth graph-union mask is \(\|z^{(<4)}\|_w^2-8\gamma+o(1)\) unconditionally, and likewise for the rank-five logarithmic-window replacement. This is a scalar comparison, **not** an assertion that the deleted position words are particular geometric pairs in \(\mathcal C_k\). The rank-three replacement gives finite target equivalence only. None of these bounds evaluates \(V_N\), proves a negative compensating sign, or controls unrooted two-return contributions without the stronger rank requirement. The column Gram is not being applied to the unrestricted coupling as an operator.

## 4. General fixed-rank threshold for growing affine displacement lists

Fix \(0\le\delta<1/2\), \(C_0<\infty\), and a fixed positive integer \(J\). Write \(\theta=1/2-\delta>0\) and \(B=\theta J\). For each relative time pair in a window of \(r+1\) dates, fix a list of at most \(C_0N^\delta\) allowed modular displacements. The lists may depend on the pair and \(N\) but are translated identically to every cyclic window and are independent of \(m\). A window is bad if the graph of all its actual hits has rank at least \(J\). Define the restricted trace as in §3.

* If \(B\ge3/2\), at \(r=\lfloor c\log\log N\rfloor\) the discarded trace has \(\|e\|_w\ll N^{3/2-B}\Lambda^{-1/4}\). Thus the square-root equivalence (H5) holds.
* If \(B\ge2\), at this same length the absolute clock sum of the signed squared-energy errors is \(O(N^{2-B}\Lambda^{-3/4})=o(1)\).
* If \(B>2\), at \(r=\lfloor c\log N\rfloor\) the corresponding additive error is \(O(N^{-(B-2)/2})\).

Here \(c>0\) may be taken sufficiently small for the fixed \(\delta,C_0,J\) and map. For example, physical position distances at most \(N^{-1/2-\epsilon}\) on the circle, \(0<\epsilon<1/2\), are allowed by setting \(\delta=1/2-\epsilon\) and listing all centered integer displacements of size \(\le N^{1/2-\epsilon}\). Take \(J\ge\lceil2/\epsilon\rceil\) for the double logarithmic additive conclusion and \(J>2/\epsilon\) for the logarithmic one. The rank counts independent graph connections, not pair incidence multiplicity. There is no conclusion at \(\epsilon=0\).

**Proof.** Each span-\(d\) clump has at most \(C dr^2N^\delta\) tests even if an individual time pair has different lists in overlapping windows: at most \(r+1\) relative placements occur. Apply (H2) with \(\beta\le C dr^2N^{-\theta}\). The packing is unchanged. For \(h=\lceil d/(2r)\rceil\), \(\beta/(Jh)\le C' r^3 N^{-\theta}\) and \(e^\beta\le\exp(O(h r^3 N^{-\theta}))\). Hence (H8) holds with \((A_r N^{-B})^h\), \(A_r=C_2^r\) with constants depending on the fixed data. The exponent in (H11) is at most \(m\log(2C)+o(m)-c_1m\theta\Lambda/r\), since \(s\gg_J m/r\). The same free-edge, multiplicity and sampling arguments therefore give
\[
 \|e\|_w\le C A_r N^{3/2-B}/\sqrt\Lambda
       +C N^{-1/2}(e^{x_N}-1-x_N)+O(e^{-c'N}),\qquad
 x_N=4A_r N^{3/2-B}.
\]
At \(B=3/2\), choose \(A_r\le\Lambda^{1/4}\); then the second term is \(N^{-1/2+o(1)}\). For \(B>3/2\) it is \(O(N^{-1/2} x_N^2)\) for these double logarithmic lengths and is negligible relative to the first. At the logarithmic length with \(B>2\), require \(A_r\le N^{(B-2)/2}\) as well as (H11)'s smallness condition. Then \(x_N=O(N^{(1-B)/2})\) and the quadratic remainder is again negligible. Apply (H1) and the last bound of §3.5. This proves all three assertions. The stationarity in window placement and independence of the clock are used in §3.2 and cannot be dropped from this proof.

## 5. Replay record

The registered exact cyclic replay was checked under Python -OO using an exact nonsymmetric integer multiple of an orthogonal matrix. It verifies 2,303 rooted forward/backward first-gap bins, 84 joint directional count cells, 1,559 single-clump and 222 multi-clump direct convolution identities (712 single-free-edge cases), 2,684 fully covering subsets in the exact inclusion–exclusion reconstruction, and separate combinatorial sweeps of 74,782 proper shapes and 11,458 full-cut packings. The registered literal high-precision replay was run at 140 decimal digits on the actual literal matrices at \((N,m)=(3,5),(5,7)\). Exhaustive direct sums over 243 and 78,125 cyclic words were compared with 48 and 256 rooted bins and 2 and 3 all-equal-window unions, respectively. The maximum absolute discrepancies were \(2.63\cdot10^{-141}\) and \(2.70\cdot10^{-140}\) or smaller as observed. These are arithmetic and numerical controls of the identities, not interval certificates or empirical estimates of the asymptotic threshold. The growing gain-list extension uses the already proved affine inversion (H2), not a numerical experiment.
