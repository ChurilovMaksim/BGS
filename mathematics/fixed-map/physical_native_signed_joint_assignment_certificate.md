# Joint signed soft certificate for near-optimal switch count and injective deficit

**BGS-TRACE-622.** 12 December 2026. **Conditional only on the separate positive-law inputs specified below for its mass statement.** The deterministic certificate and signed Fourier estimate themselves use no Gibbs typicality. This is a soft sufficient certificate for existence, not a weighted count of schedules. It avoids summing errors over schedules.

## 1. Statement

Use the map, root group, signed coefficients, Wiener convention, quantum radius \(\delta=R/\sqrt N\) and deficit exponent \(d_*\) of [the signed soft comparison](physical_native_signed_soft_assignment_variation.md). Let \(H=H_{1/2}=\mathfrak h/(1-D/2)\) in [the lossy communication theorem](physical_native_orbit_assignment_lossy_communication.md), and fix \(\eta>0\). Use
\[
  \ell=\lfloor\log m/(H+\eta/2)\rfloor,\quad
  M=\lfloor(m-\lfloor m/\log^2m\rfloor)/\ell\rfloor,\qquad
  r_0=m-M\ell .
\]
Work for sufficiently large \(m\), so \(\ell\ge1\). On both time lists take \(M\) prescribed disjoint successive cores of length \(\ell\) starting at 0, and a final reserve of \(r_0=O(m/\log^2m)\) dates. In the deterministic assertion for every pair we permit the **empty** partial assignment, with \(j=m\); the typical upper automatically gives a nonempty one. A switch of a full date bijection is a break in the forward shift relation at a date; \(n\) denotes their number. Let \(J_\delta\) be the unrestricted optimal injective deficit.

For fixed \(a,b>d_*\), \(3b+a<1/2\) (for example \(a=b=1/16\)), there are two explicit probability scores \(p_C,p_S\in[0,1]\) with the following properties. Put \(e_m=C m^{-b}\) with a sufficiently large fixed constant.

1. For **every** pair of roots one has \(p_S+e_m\ge J_\delta/m\), and there exists a partial assignment at the actual radius \(\delta\), with missing count \(j\) on each side, such that
\[
       j\le 4m(p_S+e_m),\qquad
       n\le M+r_0+4M\ell(p_C+e_m)
\tag{1}
\]
for **every** arbitrary extension of this assignment to the missing dates.
2. On the independent positive rooted law \(w\otimes w\) of the physical amplitudes, the positive inputs from §4 imply
\[
                p_C=O_{\Pr}(\log^{-4}m),\qquad
                p_S=m^{-d_*+o_{\Pr}(1)} .
\tag{2}
\]
In particular \(n\le(H+\eta)m/\log m\) and \(j\le m^{1-d_*+\epsilon}\) hold for this certificate with probability tending to one, for each fixed \(\epsilon>0\). The lower exponent and lower communication constant, if asserted, are the separate positive-law theorems; no sharp integer optimization is claimed.
3. Put \(t=\lceil m^a\rceil\), \(B_u(p)=\binom tu p^u(1-p)^{t-u}\). Define the exact signed bins
\[
  Z_{uv}=\sum_{X,Y\in G_m}\overline{\beta_X}\beta_Y
                        B_u(p_C(X,Y))B_v(p_S(X,Y)).
\]
Then \(\sum_{u,v}Z_{uv}=|\mathrm{Tr}\,U_N^m|^2\), and
\[
            \boxed{\quad\sum_{u,v}|Z_{uv}|
                 \le N^2\exp(C m^{1/2+3b+a}\log m)=e^{o(m)}
                       \text{ as an upper bound}. \quad}
\tag{3}
\]
The same bound with prefactor \((N+C)^2+O(m)\) holds after restricting to distinct primitive orbits in root convention, with the corresponding restricted sum replacing the trace square. The bins \(u/t\le\log^{-2}m,\ m^{a-d_*-\epsilon}\le v\le m^{a-d_*+\epsilon}\) carry a \(1-o(1)\) fraction of the full **absolute** mass \(\exp(2Pm+O(1))\) under (2), by Markov's inequality for the first bin and binomial variance for the second.

This is after summing physical phases within each **soft** bin. Bins can leak: an atypical hard pair need not have zero weight even in a typical bin. Nothing here gives (3) for the corresponding hard families or an \(o(N)\) bound.

## 2. Two deterministic record functions on assigned grid labels

Use the common dyadic square grid of VI, now with fine side \(s\asymp\delta\) chosen small enough that the distance between any points in one or two side-adjacent cells is \(<\delta/2\); a fixed factor of slack in cell size does not affect that proof. There are \(K\asymp m\) cells. First consider any particular assignment of one cell label at each date, provided the actual point is within \(m^{-30}\) of its cell. All equal-cell or side-adjacent date edges are then admissible at the true \(\delta\).

For each length-\(\ell\) word \(w\) of cell labels, let \(k_w,h_w\) be its multiplicities among the two lists of prescribed cores. Define the first score by
\[
                  C_0=M^{-1}\sum_w |k_w-h_w|/2 .
\]
An equal-word core matching pairs \(M(1-C_0)\) complete cores, tracking forward at every core date. Match as many as possible, in any tie order. This removes equal counts in every cell. Write \(X_c,Y_c\) for the **original** cell counts, \(a_c,b_c\) for reserve counts only, and \(d_c=X_c-Y_c\). Define the conservative capacities
\[
        u_c=\max(a_c,b_c+d_c),\qquad
        v_c=\max(b_c,a_c-d_c).
\tag{4}
\]
They satisfy \(u_c-v_c=d_c\). Whatever matched cores were removed, the residual counts \(X'_c,Y'_c\) obey \(X'_c\ge a_c,\ Y'_c\ge b_c,\ X'_c-Y'_c=d_c\). Thus \(u_c\le X'_c,\ v_c\le Y'_c\), and the capacities not reserved by (4) are **equal** at that cell. They match internally. This eliminates the need to substitute the first nonlocal score into the second polynomial approximation.

Take a dyadic integer \(l\asymp m^b\) dividing the dyadic grid side count. Group into \(l\times l\) blocks and average over the \(l^2\) possible shifts by grid steps. For a block \(A\), let \(T_A(u,v)\) be the maximum fractional flow from source to target cells, same or side-adjacent, with no edge leaving \(A\) and capacities from (4). Put
\[
  S_0=\frac1m\operatorname{avg}_{\rm shifts}
       \sum_A\left[\frac12\sum_{c\in A}(u_c+v_c)-T_A(u,v)\right].
\]
The local bracket is nonnegative, \(\sum_c u_c=\sum_c v_c\le m\), and \(0\le C_0,S_0\le1\). For the best shift, integral bipartite flow and filling the equal residual counts give a partial matching with \(j\le mS_0\), **in addition** to all the matched cores. Every extension therefore has at most \(M+r_0+M\ell C_0\) switches: only core ends and dates not in paired cores can be breaks. In particular \(J_\delta/m\le S_0\). Conversely, a full-grid flow on \(u,v\) of deficit \(j_0\) restricts to a block flow after dropping cut edges. Every side edge is cut for at most a \(1/l\) fraction of shifts, and the total mass moved is at most \(m\). Consequently
\[
                           S_0\le j_0/m+1/l .
\tag{5}
\]
These constructions and formulas define \(C_0,S_0\in[0,1]\) for *all* abstract label lists, whether physically admissible or not; only the interpretation as a \(\delta\)-matching requires admissibility.

## 3. Polynomial realization with low Wiener cost

Convolve physical cell indicators with a nonnegative smooth probability bump of radius \(m^{-30}\). The resulting partition gives true admissible label probabilities \(\rho_c\), with polynomial Lipschitz constant. Assign each of the \(2m\) dates its own independent tentative label in this construction, even at repeated points. This is only an averaging device defining the scores. Write \(\mathbb E_\rho\) for expectation. Apply the bare-coordinate positive Fejér operation in §2 of the base soft note to all \(\rho_c\circ\chi\) with common order and uniform per-cell error \(m^{-6}\), getting probabilities \(\widehat\rho_c\). They sum to one exactly and have polynomial Wiener norm after evaluating at any date. The two product laws on labels differ in total variation by \(O(mK m^{-6})=O(m^{-4})\), uniformly in \(X,Y\). This only compares **probability scores**; no error is discarded against the signed pair sum.

Take \(d=\lceil m^{1/2+b}\rceil\). Use the base note's positive Jackson approximation in each input capacity \(z\in[0,q]\), writing \(z=q(1-\cos\theta)/2\); here \(q=M\) for core counts and \(q=m\) for cell counts. The per-variable mean error is at most
\[
                       C(\sqrt{qz}/d+q/d^2).
\tag{6}
\]
The resulting replacement is an ordinary polynomial of degree at most \(2(d-1)\) per capacity, even in each angle before substitution.

* For \(C_0\) approximate \(f(k,h)=|k-h|/2\) for each word, subtracting its polynomial's value at \((0,0)\) to make it exactly zero there. This subtraction costs at most \(CM/d^2\) **per occupied word**. On a deterministic pair of label lists at most \(2M\) words are occupied. Their total counts are \(2M\). Hence Cauchy–Schwarz and (6) bound the error after division by \(M\) by \(C(\sqrt M/d+M/d^2)\le C m^{-b}\). This argument would fail if a nonzero constant were paid on all \(K^\ell\) possible words.
* For \(S_0\) approximate the whole bracket for \(A\) as a function of its \(4l^2\) raw counts \(X_c,Y_c,a_c,b_c\), **not** of already approximated capacities. On the full cube \([0,m]^{4l^2}\), including inconsistent count tuples, (4) is Lipschitz with absolute constant in the sum norm, by the maximum formula. The maximum flow is 1-Lipschitz in the sum norm by trimming at each cell losing capacity; use the reverse comparison for the other direction. The bracket is therefore Lipschitz with an absolute constant and bounded by \(Cml^2\). The total of the raw counts per shift is at most \(4m\), with \(4K\) variables counted over its blocks. By (6), summing errors over blocks and dividing by \(m\) costs \(O(\sqrt K/d+K/d^2)=O(m^{-b})\).

Take the expectations of both polynomial replacements under the **Fejér** law. Each is within \(C_1m^{-b}\) of its true admissible expectation, uniformly. Apply \(z\mapsto(z+C_1m^{-b})/(1+2C_1m^{-b})\) to obtain the probability scores \(p_C,p_S\). They satisfy
\[
       |p_C-\mathbb E_\rho C_0|+|p_S-\mathbb E_\rho S_0|
                                     \le e_m .
\tag{7}
\]
It follows deterministically that there is a *common* admissible label assignment with both \(C_0\le4(p_C+e_m)\) and \(S_0\le4(p_S+e_m)\), by Markov's inequality and a union bound under \(\rho\). Section 2 yields (1) with the lower bound on \(p_S\) as well.

**Norm accounting.** A Jackson polynomial of \(q_0\) variables bounded initially by \(B_0\) has at most \((4d)^{q_0}\) angular frequencies, each Fourier coefficient bounded by \(B_0\). Combining opposite signs into cosines does not increase total absolute coefficients. After converting \(\cos(j\theta)\) to \(T_j(1-2z/q)\), the absolute coefficient sum in the raw count variables is at most \(B_0\exp(O(q_0d\log(2d)))\) by the Chebyshev recurrence. Each count monomial of total degree \(k\) expands into at most \(m^k\) products of label indicators. A product mentioning the same date with conflicting labels is zero; identical repeated indicators collapse to one. The expectation of each remaining product under the independent Fejér assignments factors into at most \(k\) date probabilities for cell counts, and at most \(k\ell\) for core-word counts. Each has polynomial Wiener norm, even at the last date. Thus
\[
 \log(1+2\|p_C\|_A)=O(d\ell\log m+\ell\log K)=O(m^{1/2+b}\log^2m),
 \qquad
 \log(1+2\|p_S\|_A)=O(l^2d\log m)=O(m^{1/2+3b}\log m).
\]
Here the first estimate actually permits summing over **all** \(K^\ell\) words, and the second sums over polynomially many blocks and shifts. Applying (4)–(5) of the base note with the product of the two binomial factors proves (3). There are no independent masks on the quantum map itself.

## 4. Positive typicality

The following lists exactly the required inputs from the independent geometric results. The fixed grid translation of global_assignment_III §4 and VI §3 can simultaneously be chosen with negligible pressure mass within \(2m^{-30}\) of the finest seams: average the extra seam criterion over translations, or use the larger seam neighborhood already chosen for the core words. For the actual periodic law a word of length \(C\log m\) has projected diameter \(<m^{-30}\) for sufficiently large \(C\); the one-observation outer cylinder comparison and a union bound over the \(2m\) dates then give no such near-seam visits with probability \(1-o(1)\). Equivalently include this periodic seam probability among the preselected translation bounds by Fubini: averaged over translations it is \(O(m\,m^{-30}/s)=o(1)\). Thus under the true admissible labels \(\rho\), for the typical pairs below the label lists coincide deterministically with the hard-grid lists.

1. The prescribed cores have all but \(O(m/\log^4m)\) **core dates** paired in equal words. Hence \(C_0=O(\log^{-4}m)\). This uses the equal-label construction, not an arbitrary existence statement for close cores.
2. The selective relay of VI §3 applied to the full discrepancy \(d_c\) routes a retained field using at most the reserve counts \(a_c,b_c\) as outgoing and incoming capacity, respectively, and the residual discrepancy has half sum of absolute values \(\le m^{1-d_*+\epsilon}\) with probability tending to one for any fixed \(\epsilon>0\). This suffices verbatim for \(u,v\): the discrepancy is identical and the reserve lower bounds hold by (4). Route the retained field, then fill internally; its deficit is at most the stated half sum. By (5), \(S_0\le m^{-d_*+\epsilon}+1/l\) on that event.
3. The unrestricted \(J_\delta\ge m^{1-d_*-\epsilon}\) with probability tending to one by the separate lower result. Together with (1), (7) and \(b>d_*\), this proves (2).

The communication theorem is used only through these explicit positive inputs. There is no estimate conditioned on a particular schedule and no signed inference by deleting a set of small positive probability.
