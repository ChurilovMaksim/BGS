# Position itinerary reductions at the classical entropy scale

**BGS-TRACE-553 (scoped).**

For the fixed physical \(U_N=e^{iN\tau A_N}M_N\),
\(\tau=10^{-80}\), put \(\lambda=3+2\sqrt2\). Given any \(\eta>0\),
any fixed \(B>0\) and any \(A>0\), there is a *fixed* finite schedule
of seven smooth position readings (one partition of unity per time
in a block) with this property: uniformly for \(1\le m\le N^B\),
the unnormalized trace \(\operatorname{Tr}U_N^m\) equals, up to
\(O_{\eta,A,B}(N^{-A})\), a sum over at most
\[
                        C_\eta e^{(\log\lambda+\eta)m}                 \tag{1}
\]
position itineraries. The summands are the exact signed native
operator products with those readings. There is no claim of
absolute suppression of their constituent coordinate paths or of
oscillatory cancellation in the remaining sum.

The \(h\) partitions, each with seven arcs, can be chosen arbitrarily close to the seven
native interval cuts. They may depend on the *position within a
fixed block*, not only on position alone. The result uses smooth
readings at this modified choice of cut locations. It does not assert
that the sharp original fixed-cut labels satisfy (1) with the same
all-order clock error. The input is the all-order fixed-window
argument in [the smooth forbidden itinerary note](physical_native_smooth_chain_forbidden_itineraries_20261211.md);
the new ingredient is an entropy-scale count of all allowed words,
not the removal of one fixed finite menu.

## Exact intersection count for any two boundary times

Use the native backward classical map \(F=\Phi_g^{-\tau/(2\pi)}\circ L\),
\(L=S^{-1}=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\). The original
small analytic kick makes every derivative of \(F\) uniformly
\(O(\tau)\)-close to \(L\) in the \(C^1\) norm of the map (here only
the first derivative is needed). For clarity, the standard flow
differential equation gives
\(\|D\Phi_g^{-t}-I\|\le e^{|t|\sup\|DX_g\|}-1\);
the maintained native derivative bounds make this \(<1/10\) after
multiplication by \(L\). Thus with \(D=\operatorname{diag}(1,-1)\)
the matrices \(D\,DF(z)\,D\) have every entry strictly positive.
The same is true of products along any orbit, with no smallness
requirement on their length. In particular \(\partial_p q(F^d(q,p))<0\)
in every lifted vertical coordinate line for every integer \(d\ge1\).

Write \(\Gamma_{j,c}=F^{-j}\{q=c\}\) for a boundary curve at time
\(j\). It is one embedded circle, and distinct values \(c\) at the
same time give disjoint curves. For \(i<j\), their intersection is
carried by \(F^i\) to the intersection of \(\{q=c\}\) with
\(F^{-(j-i)}\{q=c'\}\). On the vertical line take a lift of the circle
map \(p\mapsto q(F^{j-i}(c,p))\) to the real line. Its derivative never
vanishes, and when \(p\) increases by one, the lift changes by exactly
\((L^{j-i})_{12}\), the homological degree. Thus every target
\(c'\bmod1\) has exactly
\[
   B_{j-i}:=\big|(L^{j-i})_{12}\big|
   =4\,\frac{\lambda^{j-i}-\lambda^{-(j-i)}}{\lambda-\lambda^{-1}}
                                                                    \tag{2}
\]
preimages, all transverse. This counts intersections for the
actual \(F\), not intersections of unperturbed straight lines
substituted for the true curves. The proof applies to any \(C^1\)
torus diffeomorphism isotopic to \(L\) preserving the indicated
strict derivative sign pattern.

## Avoid triple intersections and count closed itineraries

Fix a block length \(h\) and let \(j=0,\ldots,h-1\).
At each time choose seven distinct boundary levels, each from
a small disjoint open neighborhood of its original level.
Inductively, after the earlier time families have been chosen,
their pair intersections are a finite set. Do not choose the
new levels from the finitely many \(q(F^j(z))\) of those points.
Thus no three distinct boundary curves meet. Two of one time family
could never meet, so this rules out every triple. Levels can be
chosen rational at each stage if desired, without requiring the
earlier intersections to be algebraic.

With seven boundaries per time there are
\[
       V_h=49\sum_{d=1}^{h-1}(h-d)B_d \le C\lambda^h                  \tag{3}
\]
distinct crossing vertices, by (2). The number of open curve pieces
between crossings is at most \(2V_h+7h\), counting a circle with no
vertices as one piece. The complement regions number at most
\(1+V_h+7h\): insert circles in sequence, each with \(t\) previous
crossings adding at most \(\max(1,t)\) regions. The same bound holds
without requiring regions to be disks. The last assertion follows
by inserting each arc between previous crossings one at a time,
each of which can split at most one existing connected region.
On an open region there is one position word of closed interval
labels, on a curve piece there are at most two, and at a vertex at
most four, since at most two different times are on boundaries.
All these labels are constant along each connected stratum.
Consequently the number of \(h\)-words attained by any true \(F\)
orbit with membership in the *closed* arcs is
\[
                         \#\mathcal A_h\le C_0\lambda^h.            \tag{4}
\]
The constant is uniform in \(h\) and in the generic boundary levels.
Counting closed words is essential: a coincident boundary at many
times could otherwise introduce extra choices, even from a
measure-zero orbit.

For each word not in the finite set \(\mathcal A_h\), the intersection
of its pulled-back closed arcs is empty. By compactness, there exists
a common positive padding for this fixed schedule \(h\), small enough
that **every** excluded word still has empty intersection of padded
closed arcs. Choose nonnegative smooth partitions of unity
\((\chi_{j,k})_{k=0}^6\) subordinate to those padded arcs, for each
\(j\). The padding may be arbitrarily small and can depend on \(h\);
all derivatives are fixed before letting N grow. These are functions
of position only, so on the native grid they give exact diagonal
operators satisfying \(\sum_k \chi_{j,k}=I\) and \(\|\chi_{j,k}\|\le1\).
The sign convention is consistent: the product in the Heisenberg
frame for a path reads \(\chi_{j,k}\circ F^j\), with the inverse of
the forward-conjugation Egorov convention, and therefore its
common support is precisely the allowed cylinder above.

## Eliminate every bad complete block

In one complete block the unrestricted summed kernel is exactly
\(U_N^{h-1}\). Every omitted \(h\)-word has operator norm \(O_M(N^{-M})\)
for arbitrary fixed \(M\), by the all-order smooth fixed-window
calculus: each transported symbol coefficient remains supported
in its corresponding padded cylinder, and a product with empty
common support has each asymptotic coefficient zero. This argument
uses only \(h-1\) steps at fixed \(h\), not Egorov at the final clock.
There are at most \(7^h\) words, so retaining only \(\mathcal A_h\)
changes the full block by \(O_{h,M}(N^{-M})\), and gives a replacement
block norm at most \(1+O_{h,M}(N^{-M})\).

Partition the specified \(m\)-cycle into consecutive blocks of
\(h\) vertices and one shorter remainder, with the physical unitary
edge between blocks unchanged. There are exactly \(m\) physical edges.
The remaining short block may be unrestricted, or be expanded by
summing all its readings. Telescoping the block replacements, with the
factor \(N\) from converting the operator norm into a trace bound,
costs \(O_{h,M}(N^{B+1-M})\) for any sufficiently large \(M\).
The exact modified signed expression has at most
\(|\mathcal A_h|^{\lfloor m/h\rfloor}7^{h-1}\) words.
Choose \(h\) so large that \((\log C_0)/h<\eta\) in (4), then pick
\(M>A+B+1\). This proves (1) and the uniform error. Small \(m<h\)
is absorbed in \(C_\eta\).

This is a microlocal coding reduction in the exact pinned original
trace, with classical entropy as an upper complexity exponent,
without a periodic-orbit amplitude evaluation. In particular it
does not estimate the coherent sum at order \(\sqrt N\) or its
factorial correlation hierarchy.

[Finite controls](../../computations/verification/replay_native_entropy_position_codes.py)
reconstruct the exact linear boundary-crossing count for four block
lengths with rational generic endpoints, and check the integer growth
recurrence. The Lean guard checks the recurrence and stratum arithmetic
only. The true nonlinear intersection count follows analytically from
the strict native derivative cone and exact homological degree.
