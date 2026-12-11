# Soft native position readings: remove every forbidden occurrence, including overlaps

**BGS-TRACE-552 (scoped).**

This is a distinct corollary for the **actual unmodified operator U**, with
smooth position readings; it does not upgrade the sharp seven-chain theorem
or claim arbitrary-order Egorov for the cut propagator. Use a fixed
nonnegative smooth partition of unity \((\chi_k)_{k\in\mathbb Z/7}\)
subordinate to the *open* inflated cells \(|7q-k|_{7\mathbb Z}<51/100\).
Such a partition exists because these seven cells cover the circle.
A position word is now resolved by inserting \(\chi_k\) (not an
orthogonal projector) at each distinct time. Their sum is exactly I.
Use the same 98 [invalid seven-letter words](physical_native_sharp_chain_forbidden_itineraries_20261211.md)
and all sliding starts; let \(S_{m,r}\) be the original signed operator
with smooth readings, grouped by the exact number of occurrences.
For \(m\le bN\), every \(A>0\), and all sufficiently large odd N,
\[
                    \sum_{r\ge1}\|S_{m,r}\|_1=O_{A,b}(N^{-A}).
\]
Thus even one forbidden occurrence can be deleted here. For cyclic
traces with at least seven distinct time vertices the same bound holds with absolute values of traces and cyclic
counts. This is a genuine soft partition of the actual signed trace; an
arbitrary reweighting inside a count sector is not asserted.

**Single window.** At any fixed number of steps the ordinary Weyl
composition and the quantum Hamiltonian flow admit smooth symbol
expansions to every fixed order. Here is why the stronger native input
holds for U. Taylor-expand the exact Weyl-character multiplication phase
to the desired order. Fourier absolute summability with all polynomial
weights bounds the resulting remainder in op norm. For the kick,
the commutator \(iN[\mathrm{Op}(g),\mathrm{Op}(a)]\) gives as leading
term Hamiltonian transport, with subsequent even powers of \(1/N\)
times bidifferential operators. Solve the transport first and solve the
successive driven transport equations by Duhamel; all coefficients are
smooth at the fixed kick time. Their supports lie in the same classical
pullback of \(\operatorname{supp}a\), by induction: differentiating
a lower-order coefficient does not enlarge support and subsequent
transport moves it along the same flow. The quantum remainder is
bounded by another Duhamel integral, with exact unitary conjugations.
The native metaplectic ordinary Weyl transport is exact. Iterating
through only six steps gives all-order Egorov with that support
property. As the seven transported closed supports have empty common
intersection, all terms of the multiple Weyl product vanish, including
the derivatives. Every bad soft word kernel has op norm
\(\le C_M N^{-M}\) for each fixed M, uniformly over the finite menu.

**All sliding slots.** Expand the polynomial fugacity as a product of
\(1+(z-1){\bf1}_{\rm bad}\). For k prescribed flagged starts, fix and
sum the labels only in their windows; at most \(7^{7k}\) choices,
with incompatible assignments naturally absent. In each consistent
assignment the true soft factor at a shared time occurs only once.
At least k/13 mutually disjoint seven-vertex windows can be selected
greedily since a start meets at most twelve others, also in a circle.
Their bad kernels supply \((C_M N^{-M})^{k/13}\), for N large, and
all other factors have norm at most one; unspecified labels sum to an
unrestricted propagator. For a cyclic trace with a flagged window one
may rotate to an edge between the selected disjoint windows before
this bound, and take a final factor N for the trace. There are at most
m+1 starts. Thus on \(|z|\le2\) the entire weighted kernel differs from
the unweighted one by at most
\[
 (1+3\,7^7 C_M^{1/13}N^{-M/13})^{m+1}-1 .
\]
For the linear path this is an op bound; multiply by N for its nuclear
version. Pick M sufficiently large compared with A, and apply Cauchy
on \(|z|=2\) to sum the positive-degree coefficient bounds. The
cyclic trace argument gives the same conclusion. The statement only
needs polynomial horizons, and the same proof with a larger M handles
any fixed polynomial horizon. In particular every disjoint-slot version
follows, without requiring the negative kernel obtained by deleting a
sector to be unitary. None of this identifies the spectral statistics
of the smooth-admissible remainder.
