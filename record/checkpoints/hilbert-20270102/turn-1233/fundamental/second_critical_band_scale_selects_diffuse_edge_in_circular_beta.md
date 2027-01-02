# The critical temperature itself: an exact second rate and its logarithmically shifted transition

Use the positive finite band \(X_N=V_N/(Nb_N)\in[0,1]\), kernel \(h_N(y)=K_N(y)/b_N\), and circular-beta law of 3d63c5e4. Let \(L=\log N\), \(\ell=\log L\), and tilt the genuinely closed ensemble by \(\exp(t_NN^2 L X_N)\). For this second scale allow an additional log Gibbs weight of oscillation \(o(N^2\ell)\); this restriction is stronger than that in the first-scale theorem.

At the first critical value \(t_N=\beta/2\), \(X_N\) satisfies a **new full LDP** at speed \(N^2\ell\) with rate \((\beta/4)x\) on \([0,1]\), infinite off it. In particular it goes to zero in probability even at that value, not to an undetermined first-order mixture. For
\[
                  t_N=\beta/2+\sigma\ell/L,
\]
the normalized logarithm of the tilted partition ratio against the pure circular-beta law at speed \(N^2\ell\), with the additional Gibbs weight normalized or centered to oscillation scale, tends to \((\sigma-\beta/4)_+\); the tilted rate on \([0,1]\) is
\[
                 (\beta/4-\sigma)x+(\sigma-\beta/4)_+ .                 \tag{1}
\]
Below \(\sigma=\beta/4\) the limit is zero; above it the limit is one and all but a vanishing fraction of particles occupy one interval of vanishing unfolded length, in probability. No choice from the flat second rate is inferred when \(\sigma=\beta/4\). Zero band here means the normalized extreme observable, not microscopic Sine convergence.

**Proof.** Write \(d\) for a pair's shortest distance in turns, \(y=Nd\in[0,N/2]\). For pure tilt at \(t=\beta/2\) the compensated single-unordered-pair log weight, before multiplication by \(\beta\), is
\[
                     g_N(d)=\log|2\sin\pi d|+L h_N(Nd).
\]
The single diagonal tilt terms add just \((\beta/2)NL\). The true pure normalization has log \(O_\beta(N\log N)\), by the elementary Fourier Gram bounds in 61eebad7 §1 (or the classical circular beta normalization). Three uniform pointwise bounds suffice:
\[
      g_N(d)\le -\tfrac12\ell+C\quad(0<y\le L),\qquad
      g_N(d)\le C\quad(y>L).                                              \tag{2}
\]
Indeed for \(0<y\le\delta_0\) the positive band has a uniformly quadratic gap \(1-h_N(y)\ge c y^2\) (61eebad7, (8)). Consequently \(g_N\le C+\log y-c L y^2\), whose maximum is \(-\tfrac12\log L+O(1)\). On \(\delta_0<y\le L\) use the strict uniform gap \(h_N\le1-c_{\delta_0}\) and \(\log|2\sin\pi d|\le -L+\log(2\pi L)\), which is stronger. On \(y>L\), the inverse-square kernel bound makes \(L|h_N(Nd)|=O(1/L)\) and the chord is at most two.

As in 3d63c5e4, at least \(X_N-o(1)\) of all ordered-pair mass lies in \(y\le L\), counting distinct pairs and normalizing by \(N^2\): use \(h_N\le1\), its inverse-square tail, and remove at most \(N\) self terms. The full log density is bounded above by \(- (\beta/4) X_N N^2\ell+o(N^2\ell)\) uniformly. At the critical tilt the normalization relative to the base law costs only \(o(N^2\ell)\): (2) gives the upper bound with log \(O(N^2)\) before the additional weight, while the pure critical tilt is at least one since \(X_N\ge0\). Oscillation of the extra perturbation changes log probability bounds by \(o(N^2\ell)\). This proves the closed upper bound.

For the matching local lower bound fix \(x\in(0,1)\). As in 3d63c5e4 §2 put \(k=\lfloor\sqrt{x}N\rfloor\) labelled, evenly spaced disjoint boxes into a cluster of turn-width \(1/(N\sqrt L)\), and place the rest in disjoint boxes with positive unfolded minimum spacing in \([1/4,1/2]\). The uniform quadratic upper bound for \(1-h_N(y)\) gives \(h_N\ge1-O(1/L)\) on the cluster. Summing the cluster log-chord lower bounds, or using the earlier relative-spacing sum \(\sum_{j<k}\log(k/(k-j))=O(k)\) per row as an upper estimate, shows that the total cluster log weight is at least
\[
       -(\beta/4)k(k-1)\ell-O_\beta(N^2).
\]
Indeed the \(\log N\) part cancels pair by pair to \(O(1)\) except for the harmless relative row spacings; the remaining width contributes precisely \(-\tfrac12\ell\) per unordered pair before multiplication by \(\beta\). The background and cross raw logarithmic chord costs are at most \(O(N^2)\) in magnitude below by their separation and spacing. The absolute background kernel total is \(O(N)\) by the unit-bin envelope, and the separated cross kernel sum is \(O(1)\); multiplying these errors by \(L\) still costs \(o(N^2\ell)\). The log box volume is \(-O(N\log N)\); the normalized band throughout these configurations tends to \(x\). This proves the open-set lower, extending to neighborhoods of either endpoint by interior approximation. Finally multiplying the resulting law by \(\exp(\sigma N^2\ell X_N)\) is a bounded continuous linear tilt on the compact state space: direct finite interval estimates give (1). When \(X_N\to1\), the single-bunch conclusion follows from its deterministic uniform off-zero kernel gap by averaging over centers as in 3d63c5e4 §3.

This second scale describes a genuinely modified circular beta law, including genuine CUE at its base. It is not a thermal or Gibbs law assumed for the native BGS spectrum.
