# Exponential positive mass and forced negative compensation in the same growing true transposition mask

**Registry:** BGS-TRACE-1498.

## Explicit large positive mass and its forced negative compensator inside the same growing invariant-area mask {#bgs-1498-nested-compensation-explicit-large-positive-mass-and-its-forced-negative-compensator-inside-the-same-growing-invariant-area-mask}

Use the independently established growing transposition long-track theorem on one actual primitive source orbit at the literal fixed-coupling zero-character map, with exact corrected coefficients and the canonical squared-tent energy. In that theorem the large aperture at each transposition has radial scale $$D_N^2=\frac{\lceil(\log N)^2\rceil}{N},\qquad
       D_N/\lambda_p<|u|\le D_N,\qquad |A_p(u,s)|\le D_N^2 .$$ Its complete weighted mask $W_N\in[0,1]$ on true ordered rooted primitive pairs (with cyclic slot weights $1/k$) has signed canonical subtotal $o(1)$. We now identify a strictly positive inner mask whose entire positive mass is compensated within this very same $W_N$, not by an unrelated comparison model.

#### 1. Subquantum inner aperture and its exact dominance {#bgs-1498-nested-compensation-subquantum-inner-aperture-and-its-exact-dominance}

Take $4\mid k\asymp N^{1/3}$, $k\le\lfloor N^{1/3}\rfloor$, and all allowed relative perfect-matchings of the source cut indices which give a single cyclic target. Require each source duration to be at least $d_*+2J+C$, for the same $d_*=\lceil N^{2/3}/4\rceil$, $J=\lceil\sqrt N\rceil$ and a sufficiently large fixed $C$. Choose the smaller current label as anchor as before. Use the smaller invariant-area aperture $$d_N^2=\frac{1}{32kN},\qquad
   d_N/\lambda_p<|u|\le d_N,\qquad |A_p(u,s)|\le d_N^2
                                                               \tag{1}$$ at every transposition, and the same good-source, distinct primitive target and cyclic-slot weighting. The resulting inner mask $P_N$ has weights in $[0,1]$, because the exact duplicate-presentation proof uses the unique radial last exit and is valid for this polynomial scale too.

In fact every ordered geometric pair having a presentation in (1) has weight one in the larger $W_N$. To see this in each of its $k$ cyclic label slots, change the anchor of any transposition required by that slot. The two normalized radial coordinates under changing anchor have uniformly bounded two-sided ratios, and the signed area is unchanged under anchor swap. One may if necessary take a bounded number of synchronized advances or retreats until its small radial exit is valid with the new anchor, as in the actual invariant-area anchor-swap proof. Now advance both actual source cut marks of that cycle until they satisfy the larger radial last exit. This requires at most $O(\log N)$ dates uniformly, since the current radial value is at least $c d_N$, radial expansion is at least $5$ per step, and $D_N/d_N=O(\sqrt{k}\log N)$. Throughout that passage the unstable sizes are at most $D_N$ and stable sizes only contract, so both true marks and comparison corners stay in the local chart. Their signed actual area remains the same, and $|A|\le d_N^2<D_N^2$.

These slides are performed independently for each relative transposition. They change the two neighboring source/target track durations by the same endpoint shifts, as required by the matched-cut chronology. On the changed date intervals the two alternative actual source forecasts differ by only $O(D_N)$ throughout the slide, so the resulting target pseudo-word shadows the same true target by expansivity; all other forecast dates are unchanged. The cuts are separated by $d_*\gg J$, so the adjusted intervals do not interfere. The duration buffer ensures every new duration remains at least $d_*$. Thus every cyclic slot has a valid large-aperture presentation, each unique for its fixed anchor. This proves $W_N=1$ on the support of $P_N$, and hence $$0\le P_N\le W_N\le1$$ on the actual rooted pair space. There is no transfer of a signed estimate by a mere positive mass comparison. If necessary use the symmetrized masks to make both canonical subtotals real; the same pointwise dominance holds.

#### 2. Positive phase and large mass {#bgs-1498-nested-compensation-positive-phase-and-large-mass}

For every admitted inner presentation the sum of all $k/2$ rectangle areas has $$N\sum_{\text{transpositions}} |A_p(u,s)|
                            \le Nk d_N^2/2=1/64 .$$ The complete corrected feedback phase difference is $O(k d_N^\beta/N)=o(1)$ for its fixed positive Hölder exponent $\beta$, and the finite-to-isolated ribbon and log-multiplier errors are exponentially small at $d_*$. The exact corrected pair coefficient therefore has real part at least $0.9$ times its modulus, uniformly for large $N$. This assertion uses the actual complete area and genuine corrected phases, not an affine area approximation. All source/target rotations retain the same product.

The exact positive mass of each independent two-mark aperture (1) is comparable to $d_N^2$, by the normalized area law, stable inverse slope $\asymp |u|$, and the radial logarithmic exit volume. The scale $d_N$ is polynomial, so the relative cyclic word transfer, exponential hard-collar control and self-goodness estimates of the growing transposition theorem still apply with negligible aggregate error. In particular every admitted fixed duration/permutation schedule has positive corrected mass at least $c^k(1/(kN))^{k/2}$.

There are at least $(cN/k)^{k-1}$ buffered duration vectors at each clock in a fixed canonical interior subband. The number of admitted target cycles is exactly $k!/[2^{k/2}(k/2)!(k/2+1)]$. Including the exact $m^2/k$ rooted-slot factor, the $N^{-2}$ normalization and $O(N)$ clocks of weight bounded below, the inner positive real subtotal is therefore bounded below by $$\begin{aligned}
 \operatorname{Re} S_N(P_N)
     &\ge \frac{cN}{k}\left(\frac{cN}{k}\right)^{k-1}
       \frac{k!}{2^{k/2}(k/2)!(k/2+1)}c'^k(kN)^{-k/2}\\
     &\ge k^{-C}\left(\frac{c''\sqrt N}{k}\right)^k\\
     &\ge \exp(c_1N^{1/3}\log N).
\end{aligned}$$ Here $S_N(H)$ denotes the complete corrected canonical signed pair sum weighted by mask $H$, and the final constant is positive for sufficiently large $N$. The lower bound grows despite making each individual area so small that the total phase has one fixed positive real sign.

#### 3. Forced compensating contribution {#bgs-1498-nested-compensation-forced-compensating-contribution}

The already established signed cancellation of $W_N$, combined with its exact pointwise dominance of $P_N$, gives $$\operatorname{Re} S_N(W_N-P_N)
        =\operatorname{Re} S_N(W_N)-\operatorname{Re} S_N(P_N)
        \le -\exp(c_2N^{1/3}\log N)$$ for a fixed $c_2>0$ and all sufficiently large $N$. The compensating mask $W_N-P_N$ is nonnegative, bounded by one, and is supported on actual true distinct primitive pairs of the unchanged original-map corrected trace. Thus within one rigorously identified relinking topology, at unbounded numbers of transposition encounters, there is a positive contribution of exponentially growing size and a forced negative complement of the same or greater magnitude. Their combined signed subtotal is $o(1)$.

This establishes exact compensation in this selected physical pair family, rather than a sign prediction for a general hard-trace sector. The additive complete corrected-to-native trace comparison still leaves the full canonical value $V_N$ open: no sign is asserted for all pairs outside $W_N$.
