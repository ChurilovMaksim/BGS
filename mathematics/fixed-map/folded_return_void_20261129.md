# A return-phase rearrangement for finite spectral voids

Let \(U\) be an \(N\)-dimensional unitary and \(T\ge1\) an integer.
At a uniform origin on the unfolded circle of length \(N\), let \(C_b\)
count its eigenphases in the forward window of length \(0<b\le N\),
with multiplicity. Put \(p_b=\Pr(C_b>0)\) and
\(\operatorname{sinc}(z)=\sin(z)/z\), with the value one at zero.
Then
\[
 p_b-\frac{\sin(\pi p_b)}{\pi}
 \le b\!\left(1-
       \left|\operatorname{sinc}(\pi bT/N)\operatorname{tr}_N(U^T)\right|
       \right).
\]
The normalized trace is denoted by \(\operatorname{tr}_N\).
There is no simplicity or asymptotic assumption.

To see this, for any phase \(\eta\), the folded midpoint
\(\phi(x)=2\pi T(x+b/2)/N-\eta\) is uniform modulo \(2\pi\).
A fixed eigenphase contributes on an interval of origins of length \(b\).
Integrating there, then summing eigenphases, gives
\[
 \mathbb E[C_b(1-\cos\phi)]
 = b\!\left(1-\operatorname{sinc}(\pi bT/N)
    \Re(e^{-i\eta}\operatorname{tr}_N U^T)\right).
\]
The count is at least one on its occupied set. Of all sets of that same
mass, the sublevel set \(|\phi|\le\pi p_b\) (modulo \(2\pi\))
minimizes the integral of \(1-\cos\phi\). This follows by comparing
the value with its boundary value on exchanged parts of the sets.
The integral over that sublevel set is \(p_b-\sin(\pi p_b)/\pi\).
Choose \(\eta\) to maximize the real term, including the sign of the
sinc. This proves the bound. Its left side is strictly increasing
for \(0<p_b\le1\). In particular, if the right side tends to zero
for every fixed \(b\), the uniform-origin process converges locally
in probability to empty; this is a criterion, not such a claim
for the fixed literal coupling.

## Existing finite certificates, sharpened without new return estimates

For a scalar bare period \(M_N^T=\rho I\), put \(V=\rho^{-1}U^T\).
A normalized Hilbert–Schmidt bound \(\|V-I\|_2<d\) gives
\(\Re\operatorname{tr}_N V>1-d^2/2\). For \(b=1\) the sinc is
greater than \(1-10^{-8}\) at every size below; use
\(1-\operatorname{sinc}(z)\le z^2/6\).
A proposed void lower bound \(v\) is then valid if
\[
 (1-v)-\sin(\pi(1-v))/\pi > d^2/2+10^{-8}.
\]
The [exact replay](../../computations/verification/return_void_rounding_replay.py)
and the [Lean rational comparisons](../../formalization/Bgs/ReturnVoidRounding.lean)
check the terminal inequalities, not the preceding spectral argument.
The lower sine-cost bound uses the alternating upper sine polynomial
through degree nine, with a certified rational enclosure for \(\pi\).

| Spectral model | Dimension | Physical coupling | Return input \(d\) | Strict void lower bound |
|---|---:|---:|---:|---:|
| Original literal kick | \(2u_{203}\) | \(10^{-80}\) | \(0.161\) | \(0.79969\) |
| Original literal kick | \(2u_{205}\) | \(10^{-80}\) | \(0.564\) | \(0.5235\) |
| Full transformed double cover \(g(2p,q)\) | \(2u_{205}\) | \(-5\cdot10^{-81}\) | \(0.2746\) | \(0.7120\) |
| Full transformed index-seven cover \(g_B\) | \(7u_{205}\) | \(10^{-80}/7\) | \(0.442\) | \(0.5994\) |

The respective return proofs are the [first even certificate](even_pell_return_void_certificate_20261129.md),
[even grouped return](even_pell_r205_grouped_return_20261129.md),
[double-cover return](full_index_two_cover_and_companion_20261129.md)
and [index-seven return](index_seven_pell_void_20261129.md).
The last proof also gives the same input at the opposite sign of
its cover coupling. The same-size [finite Haar CUE comparison](finite_cue_unit_window_enclosure_20261129.md)
is below \(0.170217426\) in all four rows. Neither a transformed-symbol
comparison nor a finite-size obstruction proves failure of the
original fixed-coupling limit.
