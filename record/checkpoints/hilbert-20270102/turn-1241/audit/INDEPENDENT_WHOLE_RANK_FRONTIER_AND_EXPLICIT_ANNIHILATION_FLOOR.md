# Independent review and explicit rank floor: the full bare rank-response frontier

**Reviewed exact source:** spectral/full_native_rank_port_band_frontier_and_exact_bare_clock_synthesis.md, SHA-256 9ade9d4e9b8b79a350f4377e42c4c76266c32111c20ede76571bf6d0e1005671. **Scientific decision: PASS at the stated scope.** Bare \(N=41^n\) and fixed-rank transported comparisons are distinct from the original fixed-strength cofinal limit. No canonical claim ID assigned.

### Whole-spectrum checks
With \(T=5\,41^{n-1}\), \(L_j=T/41^j\), the dimension identity is \(1+8\sum L_j=N\). The source's exact cyclic optimum is the oscillation of prefix discrepancies, not a sum over blocks. Its aligned full clock has prefix difference \(8n-\lfloor t+8\sum\{L_jt\}\rfloor\) including the origin; at zero it has value \(8n\), on a terminal interval it has value zero, with no intermediate overshoot. The old central eigenspace has dimension \(8n+1\), so any orientation and any simple output requires at least \(8n\); this settles the optimum for an exact clock, not the optimum for a scalar zero. Smoothing the first \(k\) layers into a single clock of size \(N(1-41^{-k})\) kills its whole band since its first two multiples straddle the band. Its prefix cost is bounded by the maximum arc discrepancy \(8k+1\). The remaining square-count bound on the coarse grid has **one** density factor \(41^{-k}\), not its square: the per-site excess geometric multiplicities have bounded second moment conditionally on that grid, singleton included. This gives the asserted exponential upper bound.

For large amplification, freezing the other tracks conserves their common phase at every active Fourier frequency. On the chosen one track, collapsing the \(s\) consecutive rows of each group onto its first row incurs common prefix oscillation precisely \(s-1\). Thus every frequency multiple of \(T/s\) contributes at least \(D^{-2}w(m/N)\): no independently adjustable signs appear. Conversely \(S_b\le r+\sqrt{S_a S_b}\), where \(S_a,S_b\) are the original/new mean squared unit-bin counts, bounds the complete positive Fourier energy by \(O(r+1)\), even for nontoral eigenvectors.

For any rank-\(r\) output, each original \(m\)-fold site retains \((m-r)_+\) labels, and subtracting these dark atoms from the output leaves at most \(2r\) points in **every translated unit interval**, by cyclic interlacing. Counting the residual as a bounded-density part in the short/long transport split is valid uniformly in orientation. For long destinations with \(k\) arrivals the new part contributes at most \(2r(2+2\alpha k)\) in the enlarged source bin. Choose \(\alpha\) small and then the large-\(k\) cutoff relative to \(r\); the bound on fine nested layers and this contribution can together be made at most \(k/4\). The deep-source square tail and the single-coarse-site pigeonhole argument are unaffected.

Indeed there is no \(\pi/2\) loss in the particular *aligned* two-sided comparison (the advertised larger bound remains valid). Pair the eigenvalues optimally in one basis, let \(H\) be their diagonal signed shortest angular discrepancies and write \(X=M'e^{iH}\). For each \(W\) join \(WM'\) to \(WX\) by \(WM'e^{itH}\). At a simple eigenphase its absolute velocity is at most \(\langle v,|H|v\rangle\); at a multiple phase the outgoing derivatives are the spectrum of the compression of \(H\), so the sum of absolute velocities is bounded by the corresponding trace of \(|H|\). Equivalently first take simple generic paths with approximation and then pass to continuous matching costs. Integration bounds the total arc movement by \(\operatorname{Tr}|H|\). In the input's mean unfolded units the output matching thus costs at most the original \(\epsilon_N\). Apply the mixed-class deterministic Fourier-vector bound from 048f4722, not a generic continuity assumption for all spectra.

### Explicit independent sharpening, including a dimension-dependent rank veto
Let \(a=1/10\), \(D=41/5\). For periodized \(g(x)=e^{3\pi ix}\operatorname{sinc}^2(x/4)\) take \(\operatorname{sinc}(u)=\sin(\pi u)/(\pi u)\). On \(|y|\le a\), all \(N\ge41\),
\[
 |g_N(y)|\ge (1-(\pi a/4)^2/6)^2
    -\frac{32\zeta(2)}{\pi^2N^2(1-a/N)^2}>0.99.
\]
Use the lifted line for absolute errors; counting the diffuse output cloud in the two central unit bins and the two bins at each absolute distance at least \(j\ge1\) bounds its entire contribution by
\[
 4r+(64/\pi^2)\zeta(2)r=(44/3)r.
\]
For \(Q=41^{k-1}\), average over all \(Q\)-divisible old tooth indices. At any lifted nonzero index \(j\not\equiv0\bmod T\), the mean multiplicity of the *other* tooth is at most \(8(1+\log|j|/\log41)+8/40+1\): divisibility by \(41^t\) for \(t<k\) is deterministic, and the sum of conditional frequencies for \(t\ge k\) is at most \(1/40\); the singleton costs at most one. Exclude all \(T\)-multiples, since those lifts belong to the self packet already retained. Summing inverse-square envelopes through both signs, the mean absolute other-site contribution at each \(y\in[-a,a]\) is bounded by
\[
 \frac{32}{\pi^2(D-a)^2}\left[\frac{46}{5}\zeta(2)+
 \frac8{\log41}\sum_{j\ge1}\frac{\log j}{j^2}\right]<1.3.
\]
For example \(\log41>3,\ \pi>3.14,\ \zeta(2)<2,\ \sum_{j\ge1}\log(j)/j^2<2\), the latter by integral comparison beyond \(2\). This estimate does not bound every individual deep-neighbour configuration.

If \(n\ge 2r+1\), set \(k=2r+1\). The selected deep sites retain at least \(8k-r=15r+8\) labels. The mean modulus in the selected intervals is at least \(0.99(15r+8)-(44/3)r-1.3>6\). Their uniform-origin probability is exactly \(2a/(D\,41^{2r})\). Jensen for the square on this positive-probability event and the original full-band packet identity give the explicit bound
\[
             \min\mathcal R_r(M_N)\ge {7.2\over 8.2\,41^{2r}}>
                       0.87\,41^{-2r}.
\]
Thus exact cancellation of the bare band requires \(r\ge\lceil n/2\rceil\). This does **not** make \(8n\) the necessary rank for band cancellation. Neither a fixed-\(\tau\) asymptotic nor a growing-rank uniform transport modulus follows.

**Independent checks:** verify_peer_whole_rank_frontier.py 60a63a8e436e45548d10d2e062ae1afe540438b73ffd796d81caf90500ef74c1, result b6c2b5830ff1e533cfe158514c75cf7f44140db8c7f2f2a4afe38bd4ec7e836e (82,326 checks, including all actual merged prefix events for n=1,2,3, conditional arithmetic averages, complete finite-band energies, genuine dense unitary multipliers and arbitrary translated residual windows; optimized Python byte-identical). Independent bounded arithmetic Lean companion DeepToothExplicitPortFloor.lean 074d2b06c64ddc6e0f75028dd84a7bf8437f22a0dc45a51fe351ad4ea7a29100, log 317c909f9c62dbeb477c2a627d922e49f0b107bdc60f4e2b95075a6e7e973cc8 (five declarations, no warnings). These tests and kernels do not formalize the analytical proof.
