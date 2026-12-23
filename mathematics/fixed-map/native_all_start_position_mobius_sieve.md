# A bounded-order signed sieve for circular word coincidences

**BGS-TRACE-1018.** This is a deterministic truncation of a signed
Boolean sum, not an evaluation of the canonical form factor.

## The signed sieve

Let \(U_N=\sum_{v\in A_N}\kappa_vF_v\) on \(\mathbb C^N\), with
\(U_N\) and each \(F_v\) contractions. Suppose
\[
 |A_N|\le N^a,\qquad \sum_v|\kappa_v|^2=1,\qquad
 p_*=\max_v|\kappa_v|^2\le C N^{-\beta}
\]
for fixed \(a,C,\beta>0\). Fix \(0<\alpha<1\), let \(m\asymp N\)
in a fixed positive band, and set \(L=\lceil\alpha m\rceil\).
Expand \(|\operatorname{Tr}U_N^m|^2\) into an ordered pair of cyclic
words. A mark at two starts requires equality of their \(L\) forward
labels and inequality of their predecessors. Let \(E\) be the event
that at least one mark is present.

For every fixed \(D>0\) there is a fixed \(R\) such that the signed
mass of \(E\) differs by \(O(N^{-D})\) from the ordinary
inclusion–exclusion sum over nonempty mark sets in which every pair
has overlap \(<R\) on both words. Overlap is measured on the \(L\)
matching positions, not the predecessors. For all sufficiently large
\(N\) the retained order is at most \(\lfloor1/\alpha\rfloor\).
Both starts vary; the estimate does not require phase averaging.

## Proof

Let \(\ell=L+1\), including the predecessor. For a subset \(T\) of
positions on both circles let \(H(T)\) be the difference of the
indicator of the union of marks supported in \(T\) and the bounded
overlap inclusion–exclusion restricted to \(T\). The starts of any
good family are separated on each shore by at least \(L-R\);
hence its order is at most \(\lfloor1/\alpha\rfloor\) for sufficiently
large \(N\). In particular \(|H(T)|\) is polynomially bounded in \(m\),
with exponent independent of \(R\).

Write the position Möbius expansion over supports \(S\). Its
coefficient is
\[
 f(S)=\sum_{T\subseteq S}(-1)^{|S\setminus T|} H(T).
\]
The function \(H(T)\) only sees the cyclic runs of \(T\) of length at
least \(\ell\). There are polynomially many possible records of such
runs, since their number on each circle is at most \(m/\ell\).
For a fixed record, forced inclusions and exclusions leave linear
intervals on which selected runs must have length less than
\(\ell\). Their alternating sums \(A_n\) satisfy
\[
 A_0=1,\quad A_1=\cdots=A_{\ell-1}=0,\quad
 A_\ell=(-1)^{\ell-1},\quad
 A_n=(-1)^{\ell-1}A_{n-\ell-1}\quad(n\ge\ell+1).
\]
This follows by splitting at the first unselected position. Each
linear factor has modulus at most one. For a full free circle and
empty long-run record, fix the first absent position and the terminal
selected tail, leaving the same linear problem with only polynomially
many choices. Therefore \(f(S)\) is polynomially bounded, still with
exponent independent of \(R\).

A nonzero \(f(S)\) requires a realized bad pair in \(S\). Moreover
every position of \(S\) belongs to some realized mark supported in
\(S\); otherwise toggling that position cancels its two Möbius terms.
Thus \(S\) is a union of supports of length \(\ell\), with only
polynomially many possible such unions. A minimal interval cover on
each shore uses \(O(1/\alpha)\) witnesses: the sum of two consecutive
distances between starts exceeds \(\ell\), or the middle interval is
redundant. For a proper union cut at an absent position and treat its
components separately; the full circle uses the cyclic inequality.
Choose a bounded witness cover and one bad pair, with polynomially
many choices and exponent independent of \(R\).

For each fixed \(S\), sum grades outside \(S\) coherently into
\(U_N\) before taking absolute values. All witnessed equality
components on \(S\) of size \(s\ge2\) cost at most
\(\sum_v|\kappa_v|^s\le p_*^{(s-2)/2}\). The only possible isolated
positions are witness predecessors, numbering \(O(1/\alpha)\), and
each costs at most \(\sum_v|\kappa_v|\le N^{a/2}\).
Two overlapping realized marks cannot have the same shift:
the later matching run would have an equal predecessor. This argument
applies along whichever overlapping cyclic orientation puts one
predecessor inside the other run. A bad pair therefore supplies a
simple bipartite graph of degree at most two and at least \(R\)
vertices of degree two on an overlapping shore. A path component
with \(s\) vertices has at most \(s-2\) internal vertices; a cycle
component of size \(s\ge4\) has at most \(s/2\le s-2\) vertices on that
shore. These components give a penalty at least \(p_*^{R/2}\), and
adding further witness edges never decreases the exponent.
Dropping the inequality constraints in this absolute bound is valid
after outside-\(S\) completion. Trace norms cost at most \(N^2\).
The resulting error is \(N^{O(1)}p_*^{R/2}\) with a polynomial
exponent independent of \(R\), which is \(O(N^{-D})\) on choosing
\(R\) sufficiently large.

## Application and provenance

For the [literal fixed map](fixed_model_symmetry_theorem.md), use the
exact [Weyl deck expansion](physical_full_deck_weyl_matrix_20261208.md)
and the [coefficient bound](physical_native_weyl_column_morse.md).
For \(\alpha=7/100\) the theorem retains orders at most \(14\) at the
canonical clocks. Unlike the
[prior two prescribed windows](physical_native_two_window_boolean_certificate.md),
both starting positions can vary. For starts \((0,0)\) and
\((L-R,3L)\), the upper overlap is exactly \(R\), the lower intervals
are disjoint, and the two unequal predecessors are compatible.
The equality graph gives exponent \(R/2\), not a penalty of order \(L\).

The theorem uses familiar inclusion–exclusion and interval Möbius
ideas; it makes no priority claim for either. It does not assign the
mass of exact rotations, evaluate any surviving cycle coefficient,
or provide a local spectral limit.
