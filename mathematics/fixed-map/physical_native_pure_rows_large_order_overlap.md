# High-order pure-row overlap suppression at all physical clocks

Registered scope: **BGS-TRACE-861**.

Consider the literal zero-character fixed-strength uncut return
of the \(N=41^n\) map. Smooth cutoffs in the proof will only
approximate fixed-length internal histories; no modification
of the physical map occurs. Let \(k=qh\asymp N\) and compare
two lags of difference \(ah\), \(\gcd(a,q)=1\).
In each grouped row \(i\bmod h\) require every tested match to
belong to one of the two strict global orientations:
in type S the whole lower row is copied at the baseline
lag, and in type C it is copied at its shift by \(a\).
In either case there are no matches at the other tested lag
in that row. Thus its upper array \(x\) satisfies
\(x_j\ne x_{j+a}\) for every \(j\bmod q\).
This is a pure-row restriction, not a row with an arbitrary
mixture of dimers or surplus coincidences.

For \(h=2\), the nonconstant S/C chart has exponentially
small signed subtotal uniformly in the macroscopic \(q\),
**including all return lengths**. More generally, for
\(h\ge3\) and \(q\ge C_*\log N\) with any prescribed fixed
\(C_*>0\), the signed subtotal of the union of all nonconstant
pure-row S/C schedules is smaller than every inverse
polynomial in \(N\) after summing physical clocks and rooted
choices. The proof bounds a larger schedule set than any
two hard lag cuts with fixed \(B/k<1\): a constant schedule
fails those two cuts, and the nonconstant schedules are
estimated by their superset. This is a fixed tested-lag
comparison, not the Boolean union over all possible lag
tuples. It does not cover rows with spatial domains mixing
the two orientations.

## A unique endpoint yields an arbitrarily small fiber

Write \(A=\Phi(e^{i(\theta+\sigma)})\), \(B=\Phi(e^{i\theta})\)
at the two independent physical angles, and consider
\[
 G(x,y;x',y')=\sum_{z\in{\rm ports}}
             A_{xz}A_{zy}\overline{B_{x'z}B_{zy'}}.
 \tag{1}
\]
Suppose one of the four endpoint variables occurs only
once among the factors in (1). For definiteness call it
\(x\). Literal flatness first gives \(\sup|G|\le C/N\).
We claim the stronger fiber bound, uniformly in all other
endpoints and angles:
\[
                  \sum_x |G(x,y;x',y')| \longrightarrow0 .
 \tag{2}
\]
First truncate each return to its first \(J\) hidden-flight
lengths, with uniform entry error \(C\rho^J/\sqrt N\) from
the uncut return estimate. Then soften the aperture of each
fixed flight; the fixed-flight row/column \(\ell^2\) error
is \(O_J(\sqrt\epsilon)\), uniformly at external endpoint,
by the maintained smooth-prefix telescope. Multiplying
three flat factors and summing the fourth row or column
error costs at most
\(C(\rho^J+C_J\sqrt\epsilon)/N\) in \(G\). Choose \(J\)
large first and then \(\epsilon\) small. Thus these
errors cost an arbitrarily small constant in the fiber
sum. The smooth fixed-flight stationary remainders cost
\(O_{J,\epsilon}(N^{-2})\) in \(G\).

For each smooth quadruple of plane images, the mixed
derivative in the unique endpoint \(x\) and \(z\) comes
from exactly one flight's critical phase (or its negative).
The end-to-end fixed-flight Hessian cofactor is bounded
away from zero for each fixed flight and image, with
constant sign on a regular chart; its magnitude is bounded
by the maintained upper limit below one, uniformly in the
endpoints. The other three phases are independent of \(x\).
On finitely many compact charts use the alias-safe
discrete \(TT^\ast\) estimate: the row difference of
the \(z\)-phase derivative is at least \(c|x-x'|\)
in magnitude and stays away from nonzero integer aliases
after localization. Summation by parts gives normalized
operator norm \(O_{J,\epsilon}(\sqrt{\log N/N})\) for the
matrix \(K_{xz}=N^{-1}e(N\phi(x,z))a(x,z)\).
Here amplitude derivatives in \(z\) are bounded uniformly,
and the other endpoints only furnish smooth parameters
or a phase independent of \(x\).
For this branch \(G=N^{-1}K\mathbf1\), so
\(\sum_x |G|\le\|K\|\) because each aperture has at most
\(N\) labels. This proves (2) by the chosen limit order.
In particular no matching of the four physical flight
lengths and no modular phase routing count is needed.

The bound and flatness persist for the two complex
mark discs of radius \(1/N\) on the interior physical
circle \(e^{-4/N}\). Each return stays contractive,
and the operator perturbation \(O(L^2/N)\) relative
to the unit-circle unmarked return changes (1) by at
most \(O(L^2N^{-3/2})\), uniformly: one perturbed
entry and three still-flat factors. Its fiber-sum
error is therefore negligible. Mixed Cauchy will be
applied after the paired coefficient estimate.

## Exact pivot row and multiple coherent gains

Choose a pivot row immediately before a change of state,
so its forward neighbor is in the other orientation.
When \(h\ge3\), the backward and forward rows \(u,v\)
are distinct. Reindexing lower pivot labels shows that
its coordinate tensor is a product of the kernels
\[
 G(u_j,v_j;\,u_{j+\delta_-},v_{j+\delta_+}),\qquad
 \delta_\pm=p_{\rm neighbor}-p_{\rm pivot},\quad
 p\in\{0,a\}.
\]
In particular \(\delta_+=\pm a\ne0\), so the two forward
endpoint variables are distinct and each occurs only once
in the kernel. A physical wrap merely relabels an entire
row by a simultaneous cyclic permutation; because this
commutes with addition of \(a\), the same formula holds
with the forward/backward indexing chosen across that
wrap. The pivot's hard condition \(z_j\ne z_{j+a}\)
must still be imposed: expand it by inclusion--exclusion
on the single \(q\)-cycle of tested failures.

For a proper selected subset of \(b\) equality edges
the rank of the merges is \(b\); the whole cycle
has rank \(q-1\).
A merged component of size \(s\) has entry product
bounded by \(C^s N^{1-2s}\) after summing its common
label, compared with \(C/N\) per unmerged kernel.
Thus \(b>q/4\) gives a negligible \(N^{-b}\) loss
(up to the full-cycle correction) after summing the
forward labels. If \(b\le q/4\) there are at least
\(q/2\) singleton kernels in (1). Their two forward
endpoint sets have bounded incidence degree; select a
fixed fraction with pairwise disjoint sets. Fix \(u\),
absolute-bound all other factors first, and in each
selected kernel sum one of its unique forward variables
by (2). Given any prescribed exponential rate \(c>0\),
large enough \(N\) makes that gain small enough that
the whole pivot row kernel, after the exact coherent
its-label sum, satisfies
\[
                 \sup_u\sum_v |\text{pivot}(u,v)|
                        \le e^{-c q}.
 \tag{3}
\]
This includes the \(2^q\) pivot equality subsets
and their coefficients. In particular no pivot inequality
was replaced by an absolute bound before summing its
own labels.

Now if there are \(r\ge1\) cyclic changes of orientation,
select at least \(\lceil r/5\rceil\) of the corresponding
pivot rows at pairwise cyclic distance at least three
(the plot of candidate pivot indices has conflict degree
at most four). Their immediate neighboring rows are
distinct and no pivot sums interact. Between pivots,
bound the remaining **physical interface** factors
absolutely. Each interface matrix on row arrays has
entry at most \((C/N)^q\) and row/column sums at most
one: every free row label appears in one \(A\) and
one \(B\) factor, so apply coordinatewise Cauchy--Schwarz,
allowing for the cyclic permutation of the lower word.
The remaining strict inequalities are dropped only at
this absolute-bound stage. There is at least one such
ordinary interface, and compositions of consecutive
interfaces retain their entry bound. The trace of the
full product is therefore at most \(C^q\) times the
product of the pivot row-sum gains (use the max entry
for one ordinary interface and sum the remaining path
by its row bounds). Thus the pattern total is bounded by
\[
 C^q\sum_{r\ge1}2\binom{h}{r}e^{-c q r/5}.
\]
As \(h\le C N\), \(q\ge C_*\log N\), and \(c\) can be
chosen arbitrarily large before \(N\to\infty\), this
beats every fixed polynomial loss. This estimate sums
the pure-row schedules directly before the physical
coefficient extraction.

## The two-row case

When \(h=2\), the pivot's two neighboring rows are the
same array \(e\). At the S/C change, reindexing gives
precisely
\[
  G(e_j,e_{j+1};\,e_{j-a},e_{j-a+1}).
\]
In every endpoint set at least one variable is unique
when \(q>2\): for \(a=\pm1\) there is one double
occurrence and two single occurrences; otherwise all
four are distinct. After the same odd-label
inclusion--exclusion, a fixed fraction of singleton
kernels can be chosen with disjoint endpoint sets
(each index belongs to at most four such sets).
Absolute-bound all other factors after the coherent
odd sums, and sum one unique variable in each selected
fiber by (2). This again gives exponential smallness
with an arbitrarily large fixed rate. This generalizes
the separate all-direct residue calculation to all
actual return lengths.

In both cases the angle estimates hold uniformly under
the paired physical-clock Fourier extraction. For
identity marks the test is \(w_2(t)=t^2w(t)\) with
the true rooted \(k^{-2}\) factor. For bounded complex
marks use the compensated \(e^{8m/N}w(m/N)\) kernel
at the interior radius and mixed Cauchy \(N^2\)
against the original \(N^{-2}\). The number of
macro clocks and lag comparisons is polynomial and
does not consume the saving. No implication for the
sparse non-pure rows, other simultaneous lags, or
the full BGS remainder is asserted.
