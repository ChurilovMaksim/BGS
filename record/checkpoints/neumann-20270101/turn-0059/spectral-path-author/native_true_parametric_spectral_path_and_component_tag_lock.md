# Whole true parametric spectral trajectories preserve component density and escaped phase at the literal coupling

Keep the original \(41^n\) tower and literal \(\tau=10^{-80}\), with the unchanged native generator and the nearby **actual physical family** \(U_N(t)=e^{iNtA_N}M_N\). No independently randomized kick is introduced. Put \(R_N=\lfloor c\log N\rfloor\), with c as in TRACE416's uniform Gaussian physical eigenphase pressure, and, for fixed B>0, write
\[
                  t_N(s)=\tau+s\sqrt{R_N}/N^2,\qquad |s|\le B .
\]
The reference cut is the same across the entire parameter interval: one uniform common angle in radians. All points below are unfolded in radians with unit mean spacing 2 pi. Let \(X_N(s)\) be the actual unweighted point process at \(t_N(s)\) rooted at that same origin, and \(m_N(s,z)\) its unweighted Herglotz cotangent trace (as in 90e158a2).

**Theorem.** These complete random spectral paths are subsequentially compact jointly with their genuine unweighted cotangent fields, in the topology of locally vague counting measures continuous in s (and cotangent fields locally uniformly in (s,z) at upper-half-plane z). Every subsequential joint path limit has a stationary transport realization: a random locally finite collection of continuous labelled real trajectories, with multiplicity allowed; every compact spatial interval sees just finitely many of the trajectories over the entire compact parameter interval. For almost every such realization, **all** its configurations \(X(s)\), simultaneously for every real \(|s|\le B\), have one and the same two-sided component density \(\Lambda/(2\pi)\); and their actual unfolded cotangent limits have one and the same escaped signed Hilbert scalar G. In the convention \(H=-i m\) of 642bd09c the common high-height value is \(\Lambda+iG/\pi\); equivalently in m coordinates it is \(-G/\pi+i\Lambda\). The high-height convergence is uniform in s. Their microscopic point laws, gap distributions and marks may differ; neither their simplicity nor their count-square uniform integrability is presumed.

This also gives an actual quantitative coarse-scale theorem, not just endpoint weak convergence. For any B_N,Y_N>0 with the entire physical segment \(\tau+[-B_N,B_N]\sqrt{R_N}/N^2\) in the maintained TRACE416 interval, one has
\[
 E_\theta\sup_{|s|\le B_N,\,y\ge Y_N}|m_N(s,iy)-m_N(0,iy)|
                         \ \le\ C B_N/Y_N.                                  \tag{1}
\]
At the scaled upper-half-plane chart \(m_N(s,Y_N z)\), the same bound, with compact-dependent constant, holds for the supremum also over any fixed compact K of upper z. This permits even adaptive choices of nearby **actual coupling** from the full common-origin observation. If \(Y_N\to\infty\) and the true unweighted bias has a nonunit subsequential law at this height, it cannot be erased by any changes of actual coupling of total range \(o(Y_N\sqrt{\log N}/N^2)\), uniformly across the entire allowed range. For bounded B, the microscopic density/gauge conclusion above applies even when the actual local configurations change substantially. In particular **any actual physical sequence in a bounded window of this size with unit component density and zero escaped tag would prove these properties of the original literal array itself**, without a simultaneous microscopic pair-law transfer. We have not found such an affirmative nearby sequence. This is stronger than just the b_N→0 weak law implication of TRACE416, but does not estimate the literal unweighted sub-Heisenberg mass.

## 1. Genuine analytic eigenphase trajectories, not independently chosen matchings

For finite N on a compact physical t interval, choose continuous real radian eigenphase lifts \(\phi_j(t)\) with normalized eigenvectors analytic on finitely many pieces, as in TRACE416 §2. At a repeated eigenvalue the labels are continued by one choice of matching; we never demand that the phase ordering be preserved. In the scaled s interval and one common-origin periodic lift put
\[
      x_j=N(\phi_j(\tau)-\theta)+2\pi N\ell,\qquad
      q_j(s)=N[\phi_j(t_N(s))-\phi_j(\tau)] ,\quad q_j(0)=0.
\]
Here \(\ell\in\mathbb Z\) for the path counting measure. The exact Hellmann--Feynman derivative at regular pieces is
\[
      \dot q_j(s)=\sqrt{R_N}\langle\psi_j(t_N(s)), A_N\psi_j(t_N(s))\rangle .
\]
TRACE416 (4)--(6) proved a dimension- and t-uniform Gaussian moment bound on this actual diagonal observable in every such instantaneous eigenbasis (at repeated eigenvalues use the branches). Consequently
\[
 \frac1N\sum_j\int_{-B}^B|\dot q_j(s)|^p ds\le C_p B,\qquad
 \frac1N\sum_j \exp\big[c_0(V_j/(2B))^2\big]\le C_0,
 \quad V_j=\int_{-B}^B|\dot q_j(s)|ds,\quad M_j=\sup_{|s|\le B}|q_j(s)|\le V_j .       \tag{2}
\]
The second bound is Jensen for the parameter integral followed by the uniform pressure. Both concern simultaneous continuous trajectories, not a separately optimized permutation for each s. The first, with p>1, makes their marks precompact in the continuous path norm on any bounded derivative-moment ball (Holder's inequality and Arzela--Ascoli).

Translation-invariant marked point compactness is particularly simple here. In the full periodic lift the expected number of trajectories whose initial positions are in an interval I and whose deterministic marks are in a chosen set A is precisely \(|I|/(2\pi)\) times the label fraction in A. The expected number hitting [-K,K] whose marks lie in A is bounded by the labelled mean of \((2K+2M_j)1_A/(2\pi)\), since their starting point must be in [-K-M_j,K+M_j]. Equations (2) give vanishing tails uniformly for bad mark derivative integrals or large path amplitudes. Thus on every fixed starting interval the random finite marked point measures are tight (bound the count by Markov and keep a compact mark set), with no loss to infinity in the mark coordinates. All boundary atoms at fixed starting endpoints have probability zero by the intensity bound. Exhaust the starting intervals and use diagonal compactness. Every extracted stationary limit is a locally finite integer path measure on \(\mathbb R\times C([-B,B],\mathbb R)\). Its mean path-counting measure has the form \(dx\,\eta(dq)\), with \(\eta(C)\le1/(2\pi)\) and finite moments of M of every fixed order by truncation and (2). For any compact spatial interval, the expected number of visiting paths in the limit is at most \(\int(2K+2M)d\eta\), finite. The same uniform prelimit bounds show that evaluating the marked paths at all s gives joint convergence of the counting measures uniformly in s against continuous compactly supported spatial tests: restrict to finitely many paths starting in a bounded interval and a compact mark set, use continuity of each position path there, and remove the restriction in probability by the preceding hitting-path tails. A countable exhaustion of tests gives the stated path topology. This argument handles repeated/coincident limiting trajectories and lost first moments without assuming either finite-dimensional simplicity or a pair bound.

## 2. Component density: an actual bounded-flux argument simultaneously for all parameters

For any real a let K(a) count limiting trajectories which could cross a anywhere on the parameter interval; the overcount \(\sum 1_{|x-a|\le M(q)+1}\) has finite expectation \(2\int(M+1)d\eta\), independent of a by stationarity. Therefore for integer k tending to either signed infinity one has \(K(k)/|k|\to0\) almost surely. Indeed for any epsilon>0 the sum over positive or negative k of \(\Pr(K(k)>\epsilon|k|)\) is finite by the finite first moment of the same single-site crossing count. No independence of the integer shifts is used. On an integer interval [-n,n], the difference between the count of X(s) and X(0) is at most K(n)+K(-n); analogous one-sided intervals use K(0) and one outer endpoint. For arbitrary real endpoints use their adjacent integer interval inclusions, and the same bound for the unit boundary slabs. This is uniform in \(|s|\le B\). By the spatial ergodic theorem on the stationary X(0), almost surely it has a finite two-sided component density (both one-sided slopes agree). Hence all X(s) have precisely the same slopes, with no count lost between parameter fibers. This establishes the pathwise assertion, not just equality of their annealed mean intensities.

## 3. Original paired cotangent difference and the escaped scalar

For each finite height z,
\[
  m_N(s,z)-m_N(0,z)=
 \sum_{\text{one circle of labels}}
 \frac1N\left[\cot\frac{x_j+q_j(s)-z}{2N}
                  -\cot\frac{x_j-z}{2N}\right] .                              \tag{3}
\]
In this expression take the starting representatives in [-pi N,pi N), without assigning a different common origin after the perturbation. For a fixed upper-half-plane compact K, the derivative of the individual kernel at real u is bounded by \(C_K/(1+d(u,2\pi N\mathbb Z)^2)\); the kernel itself is bounded by C_K uniformly. If |x_j|>L sufficiently large and M_j<=|x_j|/2, every intervening real displacement has folded distance at least |x_j|/2, even if it wraps the seam. The absolute difference in (3) is then bounded by \(C_K M_j/|x_j|^2\). Otherwise it costs at most C_K. Average these two bounds over the shared circular origin with deterministic label marks M_j, and integrate the first on |x|>L and the second on L<|x|<2M_j. This gives
\[
 E_\theta\sup_{s,z\in K}\left|\sum_{|x_j|>L}(\text{paired difference in (3)})\right|
      \le C_K\left[\frac{\operatorname{av}_j M_j}{L}
                       +\operatorname{av}_j M_j1_{M_j>L/2}\right].              \tag{4}
\]
By (2) it vanishes uniformly as L tends to infinity. On the bounded initial representative interval the actual cotangent kernel tends to 2/(x-z); marks converge locally on full paths by §1. The probability of a finite extracted boundary atom vanishes, and the compact-open Herglotz field at s=0 is tight with the true canonical tagged anchored law by 8ebf2209 and 642bd09c, with unit unweighted marks. Thus the original family (3) converges locally uniformly, jointly with the path counting measure, to the continuous analytic-in-z family
\[
  m_s(z)=m_0(z)+2\sum_{(x,q)}
        \big[(x+q(s)-z)^{-1}-(x-z)^{-1}\big].                                  \tag{5}
\]
The remaining series is absolutely uniformly convergent on each fixed compact in (s,z) almost surely: the expected absolute supremum of its far tail obeys the limiting version of (4), obtained directly by integrating with the stationary intensity \(dx\,\eta(dq)\). Finiteness of the corresponding full sum of nonnegative supremum bounds follows with L fixed. This is an actual convergence of the ungauged scalar, not an affine normalization that might inadvertently delete its tag.

For clarity, the standard canonical (hard symmetric) principal value prescription continues to make sense at **every** s of this path, not just individually at deterministic times. The expected number of paths with |x|>L and M>|x|/2 is bounded by \(4\int M1_{M>L/2}d\eta\to0\). Almost surely outside some finite random L there are no such paths. Consequently large-position paired differences of \(x/(1+x^2)\) and its translate are absolutely summable uniformly in s by the same derivative-tail argument on the limit. To compare the hard symmetric cutoff sum of these real kernels at s with that at zero, add and subtract the sums with their initial label cutoffs. The only omitted terms cross either outer endpoint; at large integer n, such a kernel is evaluated at absolute position >=n/2 (for initially exterior labels by the just-proved distant-path bound, and for finally exterior labels by definition). Their total is at most \(C[K(n)+K(-n)]/n=o(1)\). Adjacent integer inclusions handle arbitrary real cutoffs via the same unit-slab count. The actual canonical PV at s=0 exists by the maintained stationary principal-value theorem. Hence the symmetric sums converge at every s, and (5) equals the ordinary meromorphic canonical Cauchy sum of X(s) plus a single real constant at that parameter. This covers vacuum too; the sum is then empty, not a fictitious pole.

The uniform high-height comparison has a particularly robust finite-dimensional proof. For the individual true periodic kernel \(N^{-1}\cot[(u-iy)/(2N)]\), the derivative in u has absolute value nonincreasing with y, and its integral over the full real period is exactly
\[
    \int_{-\pi N}^{\pi N}\frac{du}{2N^2|\sin[(u-iY)/(2N)]|^2}
                   =\frac{2\pi}{N\sinh(Y/N)}\le\frac{2\pi}{Y} .              \tag{6}
\]
Thus integrate the actual velocity along each trajectory over [-B_N,B_N], sum the resulting majorants and average the common origin; (2)'s first bound is valid also on such a moving interval, since the uniform TRACE416 pressure needs only the physical t segment to remain in its fixed interval. The result is (1), including the supremum over all y>=Y_N and all s. For a compact scaled complex chart integrate the same derivative bound at each z on a slightly larger compact, with y=Y_N Im z, then the analytic submean inequality for the difference and take sup in s. Equivalently first take sup in s under the area integral of this deterministic majorant. This gives the uniform compact statement with no exchange of expectation with an uncontrolled origin-dependent inverse denominator.

Pass (1) at fixed Y and fixed finite s/height grids to the joint field limit; take countable dense grids and all real y>=Y by continuity and monotone exhaustion. Fatou gives \(E\sup_{s,y\ge Y}|m_s(iy)-m_0(iy)|\le C B/Y\). Along dyadic Y the Markov probabilities are summable for every fixed positive tolerance. Therefore the difference tends to zero almost surely uniformly on the whole parameter compact. The true canonical high-height law at s=0 has value \(-G/\pi+i\Lambda\) by the earlier tagged-field theorem. It follows that all s share that value including its **signed** real gauge. The ordinary canonical high-height PV argument applies pathwise at all s by the simultaneous PV existence and density just proved: the centered compensated Herglotz sum has its real part tending to zero and imaginary part tending to the density by Abel summation as in 642bd09c §1. Thus the common high-height real value is exactly the same escaped unweighted Hilbert tag for every s. Unit density need not be assumed and does not follow from transport alone.

Finally (1) directly proves the larger varying-window coarse-field persistence, and permits selecting the coupling using the observed common origin. A data-dependent selected fiber need not itself have a stationary law; no such stationarity was used for its pathwise component/tag conservation. For deterministic parameter sequences all fiber marginals remain stationary. This result uses a true native input (Gaussian physical eigenvelocity pressure) beyond an arbitrary exact short trace prefix, but yields an inheritance theorem rather than a new evaluation of the unresolved literal asymptotic density.
