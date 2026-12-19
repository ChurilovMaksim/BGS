# A branch-independent nonlinear local high-gradient Ward tag

Registered scope: **BGS-TRACE-878**.

This is a fixed-strength native two-copy local result. It improves the scale of a **phase-corrected** residual, not the alphabet of the bare integer recurrence, and does not control low-gradient contributions or the entire signed form factor. The mark is a function of positions, not of an auxiliary choice of one path branch.

Let the actual native kernels and phases be those of [the exact four-branch discrete construction](four_branch_parametrix.md). Fix any \(0<\zeta<1/2\), and put \(\epsilon_N=N^{-1/2+\zeta}\). Choose a smooth \(0\le\chi\le1\) compactly supported inside one fixed position chart; for a common-port-phase twisted \(U_\eta\), choose the chart strictly inside a single port or hidden strip. For the two center labels \(u,v\) in normalized coordinates, hold a circular difference \(u-v\) fixed, using common real lifts \(v=u-a/N\) with \(a\) the centered residue. At fixed four physical endpoint labels and fixed \(a\), consider, for each branch tuple \({\bf r}=(r_1,r_2,r_3,r_4)\), the actual two-edge paired phase
\[
  \varphi_{\bf r}(u)
   = S_{r_1}(x_+,u)+S_{r_2}(u,x_-)
       -S_{r_3}(y_+,v)-S_{r_4}(v,y_-).
\]
Here \(v\) moves with \(u\). Let \(b_\epsilon\) be a smooth 1-periodic function in \([0,1]\), zero if the distance to an integer is at most \(\epsilon\), one if it is at least \(2\epsilon\), and with \(j\)-th derivatives \(O_j(\epsilon^{-j})\). Use the actual coordinate-only tag
\[
       D_N(u,v)=\chi(u)\chi(v)\,
                \prod_{\bf r} b_{\epsilon_N}(\varphi_{\bf r}'(u)).
\]
It requires **all** finitely many local branch derivative aliases to be high; the derivatives for different branches are not assumed equal. This lets the tag multiply literal path amplitudes and keeps the usual positive rotation terms positive. Under changing a lift the branch phases are permuted and gain integer-affine gradients, by the exact identities
\(S_{r+4}-S_r=x-3y-3r-6\),
\(S_r(x+1,y)-S_{r-3}(x,y)=-2r-2y+3\) and
\(S_r(x,y+1)=S_{r+1}(x,y)\).
Thus the multiset of alias distances is unchanged. Use periodic cutoff copies and fixed real chart partitions for the compact sums; no remapping of \(v\) is done inside a fixed-\(a\) summation.

## Arbitrary fixed WKB order and the actual lattice estimate

The finite-shift transport from the four-branch construction extends to every fixed order \(J\). After factoring \(e(S/h)\), \(h=1/N\), let \(P_n\) denote the \(h^n\) operator in the finite-shift Taylor expansion. The exact HJ phase cancels the leading term. Set \(a_0(0)=1\), \(a_j(0)=0\) for \(j\ge1\) and successively solve
\[
  (\partial_t-iP_1)a_j
     =\sum_{n=2}^{j+1} iP_n a_{j+1-n}.
\]
All derivatives needed at fixed \(J\) are bounded uniformly on the fixed time interval containing the literal nonzero \(\tau\); transport uniqueness preserves the gluing rules because the symbol derivatives are periodic in shifted integer-affine gradients. The exact initial Gauss identity is unchanged. With \(a_0,\dots,a_J\) the residual is \(O(h^{J+3/2})\) entrywise including the kernel prefactor, hence \(O(h^{J+1/2})\) in operator norm. The exact unitary Duhamel estimate gives the same error at the fixed kick. This is a fixed-time expansion to arbitrary fixed order, not a long-time parametrix or a replacement of the actual symbol.

For each fixed difference and endpoint tuple, expand the four physical factors to order \(J\). The leading branch terms have \(N^{-2}\) in front of a compact supported sum in \(u\) on the **full step-\(1/N\) lattice** (the other label is determined by the difference). Thus the Poisson aliases are precisely integers for \(\varphi_{\bf r}'\), not quarter integers from a separate four-step shift convention. The amplitude at any order is smooth, with derivatives \(O_j(\epsilon_N^{-j})\) from the product tag. By Poisson,
\[
 N^{-1}\sum_{l\in\mathbb Z}a(l/N)e(N\varphi_{\bf r}(l/N))
       =\sum_{b\in\mathbb Z}\int a(u)
                  e\big(N(\varphi_{\bf r}(u)-bu)\big)\,du .
\]
On each bounded alias the phase derivative is separated from zero by \(\epsilon_N\) on support; compact cutoffs remove endpoint terms. Repeated integration by parts gives \((N\epsilon_N^2)^{-K}\) at every fixed order \(K\), using \(\partial_u^j(\varphi_{\bf r}'-b)^{-1}=O_j(\epsilon_N^{-j-1})\) there. Large aliases have divisors \(\gg 1+|b|\) and additionally summable \((1+|b|)^{-K}\). The WKB remainder after summing center labels and taking kernel norms can be made smaller than any prescribed power by increasing the fixed order independent of the IBP choices. Summing all differences and allowing polynomial matrix dimensions therefore gives
\[
  \|\text{tagged paired local two-step operator}\|_{S_1}
                            =O_A(N^{-A})\quad\text{for every }A>0 .
\]
For \(U_\eta\) the central row phases are constant on the chosen strip and the fixed endpoint phases are irrelevant to the estimate. The construction is uniform in those phases and includes the literal \(\eta=1\). Taking a smooth family of slight aperture cuts or polynomially many other trace factors preserves the conclusion when the factors outside are contractions up to the stated polynomial budget.

## Rotation diagnostic and its limitation

The first endpoint derivative of every alias condition with respect to the free earliest \(x_-\) is \(S_{r_2,xy}\), between \(1/5\) and \(1/3\) on these charts by the actual small fixed kick and bare value \(1/4\). With the other five variables fixed, a low-alias box thus permits only \(O(\epsilon_NN+1)\) choices for this endpoint per branch tuple; the possible integer aliases are a fixed finite set. In a separated positive Markov triple-box comparison, the conditional endpoint law is a row or column of the flat native position chain, so the discarded low-alias mass is \(O(\epsilon_N+N^{-1})\) for the union of branch tuples. The cutoff product has fixed positive mean on such paired independent boxes. With \(O(\log N)\) early disjoint windows and macroscopic nonzero cyclic shifts, long conditional bridges mix relatively as usual; roots whose early windows overlap up to \(O(\log^2 N)\) can be discarded. The soft union of these local marks catches the leading nontrivial positive rotation mass while its complete signed subtotal is superpolynomially small by contraction telescoping. The mark is determined by the actual local endpoints and centers, never by first identifying a rotation.

In the complement at least one branch derivative is close to an integer, and a corresponding free-coordinate count is now \(O(N^{1/2+\zeta})\); this concerns the corrected phase and depends on absolute common positions. It is not a two-offset successor rule of the small branching required by the existing sparse displacement estimate. The native bare-residual packet obstruction is thus not contradicted, and neither the low-gradient complement nor the full signed trace is bounded here.
