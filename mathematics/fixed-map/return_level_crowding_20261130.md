# A smoothing-free return bound for level-centered crowding

The [folded chord-cost comparison for voids](density_one_empty_spectrum_20261130.md) also bounds gaps after a uniformly sampled eigenlevel. The key is to use the capped count, not the indicator of a hit. Compared with the [earlier capped-window estimate](successor_crowding_20261129.md), the geometric radius correction replaces the additive Fourier-smoothing error and yields a bound for the truncated gap itself.

Let \(U\) be any \(N\)-dimensional unitary, \(\rho\) any unit scalar, \(r\ge1\) an integer and \(R=r/N\). Unfold on the circle of length \(N\), with multiplicities. For a uniformly sampled index, let \(G_k\) be its forward distance to the \(k\)-th indexed successor, \(1\le k<N\), with a fixed cyclic ordering at ties. For \(0<w\le N\) and integer \(s\ge1\), put
\[
 M_{k,w}=\mathbb E\min\{1,G_k/w\},\qquad
 \Delta_{2s}=\frac1N\operatorname{Tr}\bigl|\rho^{-1}U^r-I\bigr|^{2s},
 \qquad b=\left(\frac{w}{k}M_{k,w}-wR\right)_+.
\]
Then the deterministic inequality is
\[
 2^{2s+1}\int_0^{b/2}\sin^{2s}(\pi u)\,du
 \ \le\ \frac{w}{k}\Delta_{2s}.
\]
In particular,
\[
 \Pr(G_k\ge w)\le M_{k,w}
 \le \min\left\{1,\ kR+
   \left(\frac{2s+1}{2^{2s}}\,
             \left(\frac{k}{w}\right)^{2s}\Delta_{2s}\right)^{1/(2s+1)}\right\}.
\]

## Count windows, then rearrange their capacity

For a uniformly translated window of length \(w\), let \(C_w\) be its count. In each window the number of ordered blocks of \(k+1\) consecutive indices wholly within it is \((C_w-k)_+\). Each such cyclic block with forward span \(G_k\) is admitted for an arc of origins of length \((w-G_k)_+\). Counting by the initial index and using \(\mathbb E C_w=w\) gives
\[
 \mathbb E\min(C_w,k)=w M_{k,w}.
\]
This also treats tied levels and seam crossings; window endpoints have zero origin measure. Write \(f=\min(C_w,k)/k\), so \(0\le f\le1\) and its mean is \(p=w M_{k,w}/k\).

The folded distance of the center to the scalar phase has density 2 on \([0,1/2]\). Every level in the window has folded distance to that scalar at least \((d-wR/2)_+\) when the center distance is \(d\). Its order-\(2s\) chord cost is at least \(2^{2s}\sin^{2s}(\pi(d-wR/2)_+)\). As \(C_w\ge k f\), integration over centers bounds \(w\Delta_{2s}\) below by \(k\) times the integral of that lower cost against \(f\). This integral is minimized by setting \(f=1\) on the lowest-cost set of measure \(p\) and zero outside: subtract the cost at cutoff \(p/2\) to see that the two deviations have the same sign. Thus the minimum is \(2^{2s+1}\int_0^{b/2}\sin^{2s}(\pi u)\,du\). The simpler estimate follows from \(\sin(\pi u)\ge2u\) on \([0,1/2]\). For \(s=1\), the exact left side is \(2(b-\sin(\pi b)/\pi)\).

## An increasing number of neighbors in a shrinking window

Take \(s=1\) and write \(\delta=\Delta_2^{1/2}\). The inequalities show that if \(kR\to0\) and \(k\delta/w\to0\), then the first \(k\) successors of a uniform eigenlevel lie within distance \(w\) with probability tending to one. The same forward bound applies to the backward ordering by reversing orientation (or by shift-invariance of a uniformly sampled index). It does not require simplicity of the spectrum.

In the [density-one shrinking-coupling theorem](density_one_empty_spectrum_20261130.md), let \(C>C_*\) be its fixed margin parameter. For any \(A>0\), \(B\ge0\) with \(A+B<(C-C_*)/2\), take \(k_N=\lfloor(\log N)^A\rfloor\) and \(w_N=(\log N)^{-B}\). The theorem bounds \(R\) faster than every fixed inverse log-power and \(\delta=O((\log N)^{-(C-C_*-\eta)/2})\) for any fixed small slack \(\eta\) on a relative-density-one set. Thus, with probability tending to one, a level-centered window contains at least \(k_N\) further levels on each side, even though a window of the same length sampled at a uniform origin is empty with probability tending to one. This is a conclusion about the original deterministic eigenphases at shrinking coupling, not the unresolved limit at fixed nonzero \(\tau\).
