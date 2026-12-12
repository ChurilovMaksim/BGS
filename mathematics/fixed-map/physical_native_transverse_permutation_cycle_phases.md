# Cycle thresholds for Gaussian-windowed permutation phases

**BGS-TRACE-635**. Independently reviewed analytic source.

12 December 2026. **Analytic model, not an unmasked orbit trace.**
Let \(0<t<1\). Take the Gaussian-windowed bilinear integral of the
critical-flags theorem with common exponent \(t\), and phase matrix
\(A=P-I\) for any permutation matrix \(P\). The integral factors over
the cycles of \(P\). For a cycle with length \(\ell\), the exact power
and log degree are
\[
 {\cal I}_{P_\ell-I,t}(K)\asymp
 \begin{cases}
 K^{-(\ell-1)}, & 0<t<1/\ell,\\
 K^{-(\ell-1)}(\log K)^2, & t=1/\ell,\\
 K^{-\ell(1-t)}\log K, & 1/\ell<t<1 .
 \end{cases}                                                     \tag{PC1}
\]
A fixed point is the first case, with power zero and a constant
integral. There is one positive leading coefficient in every case
by the rectangular weighted leading-coefficient theorem. The full
permutation has the product coefficients and sums the displayed
powers and log degrees. In particular at the critical value the
new logarithm is squared, rather than a single logarithmic
correction between the two powers.

## Defect classification

Index row forms by edges of the directed cycle; each form is
\(u_{\pi(i)}-u_i\). Let \(C\) be the selected coordinate marks and
\(R\) the selected row edges. If \(R\) is not the whole cycle,
its graph is a forest of paths (isolated vertices included).
The row rank is \(|R|\). Adding coordinate marks increases it
by one for each component containing at least one mark, because
the row nullspace is the space of functions constant on
components. A component with \(n\) vertices and \(c\) marks
therefore contributes
\[
 \Delta_{\rm component}
 = t(n-1-c)+{\bf1}_{c>0}.
\]
It is nonnegative, and if \(c>0\) it is at least \(1-t>0\).
Thus the only zero-defect non-full-row choice is completely
empty.

For \(R\) the whole cycle, if \(C\) is empty the rank is
\(\ell-1\), giving defect \(\ell t-1\). If at least one
coordinate is marked the rank is \(\ell\), giving defect
\(t(\ell-|C|)\), zero exactly on the whole union of rows and
coordinates. These descriptions also hold on the length-one
zero loop using rank zero for its lone row. Hence the minimum
defect is \(\min(0,\ell t-1)\), and a longest minimizing flag
has one member below threshold, three at equality (empty,
rows only, all), and two above. Substitution in the general
rank-penalty theorem gives PC1. This is a fixed \(\ell,t\)
statement; no bound uniform in their joint growth is used.

## Interpretation for encounter calculations

The phase of a cyclic reconnection is often organized by
first removing or retaining one additive neutral direction.
PC1 describes precisely the singular **model retaining**
that direction in its product cutoff. It cannot be substituted
for actual source-square weights (which can use the area tilt),
nor does it assert that an arbitrary physical relink has this
uncut phase matrix or carries independent singular transverse
coordinates. It provides exact power counting and threshold
diagnostics for those product-window models for which the
matrix \(P-I\) has actually been derived.
