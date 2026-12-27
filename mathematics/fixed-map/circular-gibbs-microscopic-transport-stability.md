# Deterministic stability of the full circular Gibbs Laplace residual under mean microscopic transport

**Registry:** BGS-TRACE-1773. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope.** This is a general finite circular-array theorem, for every fixed β>0. It compares two deterministic arrays with the same integer length N and N unfolded labels, including arbitrary multiplicities, using an actual matching of their positions. The full particle-count-preserving circular Gibbs resampler retains the entire exterior in each array and uses the true chord density. No local or global second moment, spacing, rigidity, pointwise density, or uniform conditional mixing assumption is used. Convergence of average **unfolded** transport cost to zero is sufficient to transfer exactly the bounded Laplace resampling residual appearing in the original deterministic native BGS reduction. This is stronger than transferring weak point-process laws and is independent of the prior finite-panel Gibbs witness. It does not show that the native score has small transport to a Gibbs model, or that its residual vanishes.

## 1. Statement

On the circle \(\mathbb R/N\mathbb Z\) with N integer, match two multisets \(\{x_i\}_{i=1}^N,\{x'_i\}_{i=1}^N\), labels including multiplicities. Choose shortest circular arc of length \(d_i\le N/2\) for each pair (tie arbitrary), and put
\[
                            W=N^{-1}\sum_{i=1}^N d_i.                    \tag{1}
\]
Use a common uniform origin \(s\in[0,N)\), writing P_N,P′_N for the corresponding stationary locally finite processes on the line (periodic extension of the respective circles). Let I=[−A,A] with A>0 fixed, N sufficiently large, and \(K_{I,N}^{\mathrm{circ},\beta}\) the exact count-preserving full-circle Gibbs heat bath: retain every exterior label and the original count n in I; resample the n labelled interior positions with normalized density in \(I^n\) proportional to
\[
    \prod_{a<b}|e_N(y_a)-e_N(y_b)|^\beta
             \prod_{a=1}^n\prod_{u\,\mathrm{exterior}}|e_N(y_a)-e_N(u)|^\beta,
                        \qquad e_N(z)=e^{2\pi iz/N}.                      \tag{2}
\]
For n=0 it is the identity. All periodic representatives of a replaced label are replaced consistently, and all other labels unchanged. Changing original labels at an endpoint is immaterial for uniform origin. Let \(F_\phi(\xi)=\exp(-\langle\phi,\xi\rangle)\) with fixed \(\phi\in C_c(\mathbb R),\phi\ge0\), and write the full bounded circular residual
\[
       \mathcal R_N(P;I,\phi)=P_N(F_\phi-K_{I,N}^{\mathrm{circ},\beta}F_\phi).
\]
If W_N→0 for the coupled deterministic sequences, then
\[
                  |\mathcal R_N(P;I,\phi)-\mathcal R_N(P';I,\phi)|\to0.    \tag{3}
\]
In fact if φ is absolutely continuous compactly supported with \(\|\phi'\|_{L^1}<\infty\), for 0<W≤1 and all sufficiently large N relative only to I and the compact support of φ,
\[
 |\mathcal R_N(P;I,\phi)-\mathcal R_N(P';I,\phi)|
           \le C_{A,\beta} W^{1/3}+2\|\phi'\|_{L^1} W.                  \tag{4}
\]
The constants need not depend on either array, any gap or local count. (The result also holds for a fixed translated interval by shifting the uniform origin.) Minimizing W over all matchings gives the ordinary normalized circular W_1 cost in **unfolded length units**; no phase rotation needs to be estimated since the uniform-origin process and its residual are invariant under a common rotation of the entire array. If W=0, arrays coincide as multisets and the conclusion is immediate.

## 2. Coupled origins and a deterministic phase-transport bound

For each pair follow the chosen shortest circular path \(z_i(t),0\le t\le d_i\), parametrized by unit speed. It is fixed before sampling s. Write \(\bar z_i(t)=z_i(t)-s\bmod N\); for any fixed i,t its law in s is uniform on the physical circle. In particular P_N,P′_N each have exact intensity one: expected number of labels in any arc of length ℓ≤N equals ℓ. For a test φ periodize it as \(\phi_N(u)=\sum_{k\in\mathbb Z}\phi(u+kN)\), so the true point-process Laplace exponent is \(\sum_i\phi_N(x_i-s)\). For Lipschitz or absolutely continuous compact φ, following the path and integrating in s gives
\[
 \mathbb E_s\sum_i|\phi_N(x_i-s)-\phi_N(x'_i-s)|
 \le\sum_i\int_0^{d_i}\frac1N\int_0^N|\phi_N'(u)|du\,dt
 \le W\|\phi'\|_{L^1}.                                                  \tag{5}
\]
All functions may be differentiated a.e.; the inequality follows by absolute continuity and the translation invariance of arc length on the circle. General nonnegative continuous compact φ is handled by nonnegative compact absolutely continuous ψ approximating in L¹. Replacing φ by ψ in both endpoints costs at most \(2\|\phi-\psi\|_{L^1}\) in the left side by exact intensity one, and (5) for ψ supplies a term tending to zero as W→0. This proves an o(1) bound for general φ without any derivative assumption. Since for nonnegative exponents \(|e^{-a}-e^{-b}|\le|a-b|\), (5) also compares the original unresampled Laplace expectations. The same pointwise label sum bounds the difference of the retained exterior Laplace factors whenever the corresponding paired label sets are both exterior.

## 3. Good coupled origins lock the exterior labels and preserve the count

Fix a positive exterior margin d≤1 with N>2A+2d. Call an origin bad if **any** shifted path \(\bar z_i([0,d_i])\) meets the circular d-neighborhood of either endpoint of I. For a deterministic arc of length d_i and one such boundary point, the set of shifted origins that causes this event has circular measure at most d_i+2d (or the full circle if smaller); this follows by translating the d-neighborhood along the entire arc. Sum over the N paths and both endpoints; the union bound gives
\[
                      \mathbb P_s(\mathrm{bad})\le2W+4d.                 \tag{6}
\]
Importantly, this estimate uses **mean** transport, not a maximum displacement or a separation property of labels. On the good event, every paired path is wholly in I or wholly in its complement, since it is connected and avoids the two boundary strips. The interior count n is thus the same for the two arrays, exterior labels correspond exactly, and all their transported paths remain at circular distance at least d from I. In particular a pair that travels a long distance around the circle cannot silently cross an endpoint: such an origin was included in (6). The count tail of either array satisfies
\[
               \mathbb P_s(n>B)\le2A/B\quad (B>0)                         \tag{7}
\]
by exact intensity one and Markov. When restricting to good origins, the common count has the same tail bound. There is no uniform bound on the actual count assumed, nor any estimate of its second moment.

## 4. Exterior potential difference controlled by mean transported arc length

For a single exterior label u, define its normalized log-chord contribution on I by
\[
       L_N(y,u)=\log|e_N(y)-e_N(u)|-\log|1-e_N(u)|,\qquad y\in I .         \tag{8}
\]
The normalizing reference point 0 is inside I; since a good exterior arc stays outside, both terms are finite. The constant subtracted from each factor cancels in the normalized conditional density. The derivative in u is a difference of cotangents, and the difference of cotangents is bounded by the supremum of its derivative between y=0 and the trial y. Put \(D_I(u)=\operatorname{dist}_{\rm circ}(u,I)\). For exterior u at positive distance,
\[
 \begin{split}
 |\partial_u L_N(y,u)|
 &\le (\pi/N)^2 |y|\sup_{v\in I}|\csc(\pi(u-v)/N)|^2\\
 &\le\frac{\pi^2 A}{4D_I(u)^2}.                                        \tag{9}
 \end{split}
\]
Indeed \(|\sin(\pi z/N)|\ge2\operatorname{dist}_{\rm circ}(z,0)/N\) using shortest arc distance ≤N/2. All calculations are periodic and therefore include arcs crossing the circular coordinate seam. The subtraction at zero is essential: it improves the exterior derivative from 1/distance to 1/distance², and makes its spatial integral uniformly finite away from the boundary.

Define the nonnegative random variable
\[
      Z_d(s)=\frac{\pi^2A}{4}\sum_i\int_0^{d_i}
               \frac{\mathbf1_{\{D_I(\bar z_i(t))\ge d\}}}{D_I(\bar z_i(t))^2}\,dt,
                                                                            \tag{10}
\]
with zero contribution when the indicator vanishes. The exterior distance level integration on the circle gives
\[
   \int_0^N\frac{\mathbf1_{\{D_I(u)\ge d\}}}{D_I(u)^2}\,du
       \le 2\int_d^\infty t^{-2}dt=2/d .                                \tag{11}
\]
Indeed on the complement of I the distance is the minimum of the two arc distances to its endpoints; each positive distance below the halfway point occurs on at most two arcs of unit slope. Fubini, uniformity of each transported time point, and the sum of all d_i now give
\[
                      \mathbb E_s Z_d(s)\le \frac{\pi^2A}{2}\,W/d.        \tag{12}
\]
On a good origin, apply the fundamental theorem of calculus (9) along each exterior matched path (all of it has D_I≥d). The sum of its normalized exterior potential differences, uniformly over the entire trial interval, is therefore bounded by Z_d(s):
\[
  \sup_{y\in I}\left|\sum_{u\,\rm ext} L_N(y,u)
                      -\sum_{u'\,\rm ext'}L_N(y,u')\right|\le Z_d(s).   \tag{13}
\]
This estimate treats the entire exterior, including arbitrarily distant labels with multiplicity or concentration. It does not require approximate Poisson smoothing, a hidden slope estimate, a local-gap bound, or a spatial second moment. It is valid although normalized potentials can be individually large.

## 5. Compare the full Gibbs heat baths and optimize

On a good origin, the two heat baths in (2) are distributions on **the same** \(I^n\). Their interior-interior chord factor is identical and the sole position-dependent difference is in the exterior factors. Constants depending only on the exterior may be removed by (8). Accordingly (13) bounds the difference of the log unnormalized trial densities by \(\beta n Z_d(s)\). This statement holds a.e.; the common internal collision hyperplanes have zero Lebesgue measure, and good exterior labels are separated from I. Both partition functions are finite, positive, and have ratio between the same two positive multiplicative bounds. Therefore the normalized density ratio is between \(e^{-2\beta n Z_d(s)}\) and \(e^{2\beta n Z_d(s)}\). For every common measurable trial observable of modulus ≤1, its two conditional expectation values have difference at most
\[
                         \min(2,e^{2\beta n Z_d(s)}-1).                   \tag{14}
\]
Although this could be bounded by a constant for large n, on the good event with n≤B it is at most \(6\beta B Z_d(s)\): for z≥0, \(\min(2,e^z-1)\le3z\) by the mean value theorem when z≤log3 and the constant two otherwise. No exponential moment of the exterior or the count is needed.

The resampled Laplace functional is the product of the retained exterior factor and the common trial-position factor \(\exp(-\sum_{a=1}^n\phi_N(y_a))\), both bounded by one. On good origins the difference of the former factors is bounded by the corresponding nonnegative paired exterior sum in (5), which is at most the full paired label sum. The latter factor's conditional expectation difference is controlled by (14). On bad origins or n>B bound the whole Laplace difference by one, since it lies in [0,1] under each law. Equations (5)–(7),(12),(14) therefore yield
\[
 \begin{split}
 |P_N K_{I,N}^{\mathrm{circ},\beta}F_\phi-P'_N K_{I,N}^{\mathrm{circ},\beta}F_\phi|
  &\le \|\phi'\|_1 W+2W+4d+2A/B
                          +3\beta \pi^2 A B W/d .                      \tag{15}
 \end{split}
\]
For general φ replace the first term by \(2\|\phi-\psi\|_1+W\|\psi'\|_1\) as in §2. For n=0 the same result holds trivially; no density is required in that branch. The original, unresampled expectations have difference bounded by the first term in (15) alone. Subtracting these expectation differences proves a uniform residual bound
\[
 |\mathcal R_N(P;I,\phi)-\mathcal R_N(P';I,\phi)|
    \le 2\|\phi'\|_1 W+2W+4d+2A/B+3\beta\pi^2 A B W/d.                 \tag{16}
\]
When 0<W≤1, choose \(d=W^{1/3}, B=W^{-1/3}\) (B need not be an integer; use n≤B). Then d, B^{-1} and B W/d are each W^{1/3}; W≤W^{1/3}. This proves (4), for example with constant \(6+2A+3\beta\pi^2 A\). For general φ the approximation term in (16) gives at most \(4\|\phi-\psi\|_1\) after taking W→0; then take ψ to φ in L¹. This proves (3). A single W1→0 comparison transfers all the fixed-window residual limit tests simultaneously (for each fixed probe, no uniformity across probes claimed), exactly as required in the original bounded Laplace-residual condition.

## 6. Consequence for calibrated one-step native inverse and its limits

The fixed-physical-coupling calibrated score inverse shows that within its common bounded fixed-support class at small literal |τ|, approximate equality of four complete one-step conditional balanced moments to error ε_N→0 first selects the correct y=0 lane using the independent parity calibration. The earlier finite-four-atom bound then gives \(\|\mathrm{Ad}(B'(0)) - \mathrm{Ad}(B(0))\|\le C\epsilon_N^{1/4}\). As proved there, this implies \(\|B'(0)-c_N B(0)\|_{\rm op}\le C\epsilon_N^{1/4}\) for a scalar unit c_N. We may absorb this phase by shifting the uniform origin, so seek an angular spectrum matching of the two unitaries U,V after this phase shift.

For clarity, the following elementary geodesic argument supplies the needed matching bound. If \(\|U-V\|_{\rm op}=\delta<2\), choose the principal Hermitian log H of U^*V, so \(V=Ue^{iH}\) and \(\|H\|\le2\arcsin(\delta/2)\). Follow the continuous unitary path U_t=Ue^{itH}, \(0\le t\le1\). Its eigenvalues, repeated with multiplicity, admit continuous angle lifts on this interval: locally choose a cut avoiding the finite spectrum and order the arguments; local orderings agree with a relabeling on overlaps, including through coincident eigenvalues, and can be patched along the parameter interval. At any fixed t and for an angle branch θ_i(t), normal-matrix spectral inclusion gives distance of each eigenvalue of U_{t+h} to the spectrum of U_t at most \(\|U_{t+h}-U_t\|\le|h|\|H\|\). By continuity of the branch, for sufficiently small |h| the nearest spectral value at t is the very cluster θ_i(t) (the other distinct values have positive finite separation from it). Hence
\[
              \limsup_{h\to0}\frac{|\theta_i(t+h)-\theta_i(t)|}{|h|}
                                      \le\|H\| .
\]
The chord-to-angle conversion has asymptotic ratio one for angles with small difference. This local Dini derivative bound implies a global Lipschitz bound on the lifted branch over the parameter interval by the standard elementary Dini mean-value inequality (apply it to θ_i and −θ_i with any larger slope constant). Consequently the eigenangles can be paired at the endpoints with circular angular distances at most \(2\arcsin(\delta/2)\). The normal spectral inclusion itself follows directly by diagonalizing the normal U_t: outside its spectrum the resolvent norm is the reciprocal of distance, so a closer perturbation preserves invertibility by a Neumann series. This does not assume simple eigenvalues. The finite-N matching constants are independent of dimension.

The unfolded mean cost W_N is therefore \(O(N\delta)=O(N\epsilon_N^{1/4})\). Hence the sufficient calibrated one-step precision \(\epsilon_N=o(N^{-4})\) gives (3) and transfers the **full circular Gibbs residual**, not just the local weak law, at the literal physical coupling. The earlier inverse's calibration is necessary to select the original pin rather than another half-character, but the metric transfer itself is invariant under common scalar phase. This is an implication contingent on having a comparison sequence with the stated same-support, bounded, calibrated one-step closeness and vanishing residual. The already proved long-clock conditional Haar/tensor estimates give no such one-step closeness. Nor does finite W1 cost <1/4 on the first 33 native levels imply W_N→0; the present theorem requires a genuine vanishing microscopic transport bound. As in the original Gibbs reduction, passing from vanishing residual to unit-intensity Sine₂ may additionally require one of the previously justified density selectors; this continuity theorem does not impose that selection.

## 7. Source and validation boundary

The full circular resampler and bounded Laplace residual are precisely TRACE-1555 eq.(13), TRACE-1584 condition(C) and the independently proved finite-panel/one-site Gibbs reductions. The new transport estimate is a direct elementary argument: mean path length controls probability of boundary encounter and the integrable differentiated exterior potential, even with arbitrarily many near pairs elsewhere. It is not a truncation of the exterior, an inference from pair correlation alone, or a claim that one array is random. The proof uses only exact intensity one under uniform origin and first-moment count tails. Suggested finite independent guards: circular shortest-arc sweep including seam, d_I(u) distance integration, exterior logarithmic derivative on all exterior arcs, trial density ratios and Laplace factor comparison on synthetic exact full Gibbs fixtures; narrow Lean arithmetic for the balancing exponents and linearization of the bounded density difference. These finite checks are not a full formalization of the continuous Gibbs analysis.
