# Two short-lag encounters under true physical volume: a uniform fourth-power bound

**BGS-TRACE-593 (scoped).** Analytic proof, 12 December 2026. This is a geometric probability estimate for the actual classical map. It is not a statement about signed orbit products, a spectral discrepancy, or quantum BGS. The two starting points below are independent. Using this bound for two pieces of the same periodic orbit requires a separate decoupling argument.

## Statement and source contract

Let \(F=\Phi_g^{-\tau/(2\pi)}L\), \(L=S^{-1}\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(\tau=10^{-80}\). Use normalized area \(m_0\) on the torus. Fix
\(E=[(\sqrt2,1),(-\sqrt2,1)]\) as columns and use the quotient distance from \(\|E^{-1}v\|_\infty\). Any equivalent fixed flat metric changes only constants. Write \(x_i=F^i x,\ y_i=F^i y\), also for negative indices. For \(k,\ell\ge0\), put
\[
 A_{k,\ell}(\delta)=
 \{(x,y): d(x,y)\le\delta,\quad d(x_k,y_\ell)\le\delta\}.
\]
There are \(C,\delta_0>0\), independent of the two integer lags, such that for every \(0<\delta<\delta_0\):
\[
 (m_0\otimes m_0)(A_{k,\ell}(\delta))\le C\delta^4
 \qquad(k\ne\ell).
 \tag{1}
\]
For \(k=\ell\) the same bound holds after excluding
\[
 \{d(x_i,y_i)\le\delta\text{ for every }0\le i\le k\}
 \tag{2}
\]
in the displayed eigenbasis metric. In a different metric allow a fixed multiple of \(\delta\) in (2). The bound cannot hold for the full equal-lag event uniformly even at \(k=\ell=0\). The exponent 4 in (1) is optimal, for example at \(k=1,\ell=0\): take \(x\) in a sufficiently small constant times \(\delta\) ball about a fixed point and \(y\) within \(\delta/4\) of \(x\).

The map inputs are in the BGS repository: [the frozen symmetry theorem](fixed_model_symmetry_theorem.md) and [the physical edge estimate](physical_edge_sine_variance.md), §2, with the Cauchy estimate in [the pressure calculation](physical_exact_tripling_pressure_sign.md). In these coordinates the derivative of \(F^{-1}\) differs from \(\mathrm{diag}(\lambda,\lambda^{-1})\) by at most \(1.2\cdot10^6\tau\); inversion gives
\[
 \|DF-\mathrm{diag}(\lambda^{-1},\lambda)\|_\infty<10^{-70}.
\]
The only symbolic input is a fine, genuine Markov partition and the Gibbs property for the negative unstable potential, pushing to area. See [weighted periodic equidistribution](weighted_periodic_equidistribution.md), §§2–3, or [Bowen](https://link.springer.com/book/10.1007/978-3-540-77695-6) and [Parry–Pollicott](https://www.numdam.org/item/AST_1990__187-188__1_0/), chapters 1–3 and Appendix III. The special two-state bare Haar factor is not the coding used here. No quantitative theorem for a translated mixed-lag displacement is assumed. The proof does not identify \(F^\ell(F^{-k}z+u)-z\) with an ordinary displacement.

## 1. Uniform geometric and symbolic facts

Use the Hölder potential \(\phi=\log\|DF|_{E^u}\|\) in this flat eigenbasis norm. The unstable cone is \(|u|\ge|s|\), with the coordinates in the order \((s,u)\). Its nonzero vectors expand by at least 5 into the interior; stable vectors obey the reverse assertion under the inverse. The invariant line fields lie inside narrower cones of slope below \(1/10\). Consequently
\[
 h_-=\log5\le\phi\le\log6=h_+,\qquad 2h_->h_+.
 \tag{3}
\]
In this gauge the potential differs from any smooth-metric unstable log Jacobian by a bounded Hölder coboundary. Put \(S_j\phi(z)=\sum_{i=0}^{j-1}\phi(F^i z)\), taking the empty sum to be 0. For every tangent vector, not just unstable ones, one has
\[
 \|DF^j(z)\|\le C e^{S_j\phi(z)},\qquad
 \|DF^{-j}(z)\|\le C e^{S_j\phi(F^{-j}z)}.
 \tag{4}
\]
Indeed, the stable and unstable projections are uniformly bounded. The unstable factor is the stated exponential; the stable factor is its reciprocal times a bounded ratio of the two endpoint parallelogram areas, since area is preserved. Invert this decomposition for the second bound.

Choose a small fixed scale \(\rho\) so \(2(6+1)\rho\) is below the shortest nonzero lattice norm. If two orbit segments stay within \(2\rho\) for \(0\le i\le j\), their small difference lifts \(v_i\) satisfy \(v_{i+1}=A_i v_i\), with \(A_i\) the average of \(DF\) on the lifted joining segment. There is no lattice jump by the choice of \(\rho\). These average matrices and their inverses satisfy the same broad-cone estimates. At time \(i\) the difference is either in the unstable cone, hence expands forward to the right endpoint, or in the stable cone and expands backward to the left endpoint. Thus
\[
 |v_i|\le \max(5^{-i}|v_0|,\,5^{i-j}|v_j|).
 \tag{5}
\]
In particular, on every close interval and every subinterval of it, the difference between the two corresponding sums of \(\phi\) is bounded by an absolute constant \(C_{\rm dist}\): sum the Hölder variations using (5). This applies also to one-step intervals. Formula (5) with the actual endpoint distances explains the radius in (2).

The area of a length-\(j\) Bowen ball of radius at most \(\rho\), at times \(0,\dots,j-1\) around \(z\), is at most \(C e^{-S_j\phi(z)}\). For completeness, on that ball project each initial point to its initial stable-axis coordinate and its final unstable-axis coordinate, both in the small displacement lifts relative to the center orbit. This projection is injective: two points with identical first coordinate have initial difference in the unstable cone and cannot have identical final unstable coordinate unless equal. The absolute Jacobian is the final unstable component of \(DF^{j-1}\) applied to the initial unstable coordinate axis. This is \(\gtrsim e^{S_{j-1}\phi}\): the axis decomposes into the two invariant lines with unstable coefficient bounded below and stable coefficient of modulus less than \(1/5\) by the narrow cones, while the stable component decays. By (5) replace the evaluation point by \(z\) at constant cost. The image lies in a fixed bounded square. The change-of-variables estimate and one bounded final factor prove the bound, also for \(j=1\).

Write \(\pi\) for the two-sided Markov code to the physical torus, \(\sigma\) for its shift, and \(\mu\) for its stationary Gibbs measure with \(\pi_*\mu=m_0\). Use a partition of diameter \(<\rho/10\). For a word \(P\) of length \(u\),
\[
 \mu[P]\asymp e^{-S_u\phi(\pi Z)}\quad (Z\in[P]),
 \tag{6}
\]
because pressure is zero. Empty words have mass 1. The probability of any fixed number (here at most three) of specified words on disjoint time intervals is at most \(C\) times the product of their cylinder masses, with no restriction on the intervening gaps. Indeed a concatenated admissible cylinder, including any filling words, has mass bounded by a constant times the product of all the word masses by (6) on a common extension; summing the filling word masses costs at most 1 per gap.

Consequently any at most three geometric Bowen restrictions on disjoint time intervals of lengths \(j_i\), small radii \(<\rho/2\), and centers \(z_i\) have joint area at most
\[
 C\prod_i e^{-S_{j_i}\phi(z_i)}.
 \tag{7}
\]
For each interval, take all words of its length realized by points satisfying that restriction. The union of these cylinders projects into the Bowen ball enlarged by only the partition diameter. Its mass is bounded by the preceding geometric estimate because \(\pi_*\mu=m_0\). Sum the word upper bounds over the choices. No assertion about a bounded number of adjacent cylinders or uniqueness on Markov boundaries is needed.

Finally, for every \(n\ge1\),
\[
 \sum_{p\in\mathrm{Fix}F^n}e^{-S_n\phi(p)}\le C.
 \tag{8}
\]
Choose any coding of each \(p\); the initial words of length \(n\) are different for distinct roots, by periodicity and expansivity (also from (5)). Apply the lower bound in (6) and sum. There is no need for the chosen coding to be \(n\)-periodic.

## 2. Stopping times and the first-exit estimate

By symmetry take \(k\ge\ell\). Set \(n=k-\ell\), choose \(\eta>0\) small compared with \(\rho\), and choose \(c>0\) sufficiently small depending on \(\eta\). Let \(D=\log(c/\delta)>0\). All stopping times below are taken on **\(y\) alone**. Let \(a\) be the first length for which \(S_a\phi(y)\ge D\), and \(b_0\) the first length with \(S_{b_0}\phi(y_{-b_0})\ge D\). At \(y_\ell\), let \(a_1\) and \(b\) be the corresponding forward and backward lengths. Every overshoot is at most \(h_+\). Positivity gives
\[
 a\le\ell+a_1,\qquad b\le\ell+b_0.
 \tag{9}
\]
The encounter event implies
\[
 d(x_j,y_j)\le\eta\quad(-b_0\le j\le a),\qquad
 d(x_{n+j},y_j)\le\eta\quad(\ell-b\le j\le\ell+a_1).
 \tag{10}
\]

Here is the first-exit argument for the entire connecting segment. At time 0 take the short geodesic from \(y\) to \(x\), of length at most \(\delta\). If at some first time \(1\le i\le a\) a point of its image ceases to be \(\eta\)-close to \(y_i\), then for every initial point \(z\) on this geodesic its images through \(i-1\) are close. By (5), \(S_i\phi(z)\le S_i\phi(y)+C_{\rm dist}\), since this sum does not include time \(i\). By (4) the length of the image is at most \(C\delta e^{D+h_++C_{\rm dist}}<\eta\) for the fixed small \(c\), a contradiction. Backwards, for the first bad time \(-i\), the distortion comparison covers \(-i+1,\dots,-1\). Bound the remaining first term at \(-i\) by a constant using (3). The second inequality of (4) and the same small-\(c\) choice work. Repeat at \(y_\ell,x_k\). This proves (10) with no assumption that a geodesic is an invariant leaf.

If \(k\ge a+b\), condition on \(y\). The \(x\)-windows \([-b_0,a)\) and \([k-b,k+a_1)\) are disjoint, even at equality. Their centers are \(y_{-b_0}\) and \(y_{\ell-b}\). By (7) their joint cost is \(O(e^{-4D})=O(\delta^4)\). If \(k=\ell<a+b\), the two intervals in (10) cover all of \([0,k]\); (5) then forces (2). It remains to bound \(k>\ell\) with \(k<a+b\).

## 3. The overlapped case and its rooted periodic core

Set
\[
 s=\ell-b,\qquad t=\ell-a,\qquad r=a+b-\ell,
 \qquad u=b_0+s,\qquad v=a_1+t.
\]
Thus \(r>n\ge1\), \(r+s+t=\ell\), \(u,v\ge0\); either \(s\) or \(t\), or both, can be negative. By (10),
\(d(x_{s+j},x_{s+n+j})\le2\eta\) for \(0\le j\le r\).
Formula (5) improves this to
\[
 d(x_{s+j},x_{s+n+j})
 \le2\eta(5^{-j}+5^{j-r}).
 \tag{11}
\]

There is \(p\in\mathrm{Fix}F^n\) shadowing \(x_s,\dots,x_{s+n-1}\) within \(3\eta\). One direct proof uses the periodic linear inverse of \(\xi_{j+1}-L\xi_j\) on \(n\)-cycles, of sup norm at most \((1-\lambda^{-1})^{-1}\) by geometric summation along the two axes. The defect of this orbit segment as an \(n\)-cycle is confined to the last transition and is at most \(2\eta\). The nonlinear remainder for the perturbations in lifted coordinates has Lipschitz constant below \(10^{-70}\), so the inverse followed by the defect equation is a contraction with fixed point of norm below \(3\eta\). This gives a true periodic point, possibly of smaller primitive period.

For \(0\le j\le r+n\), compare \(x_{s+j}\) to \(x_{s+i}\) with \(0\le i<n\) and \(i=j\bmod n\) by telescoping the differences in (11) at indices \(i,i+n,\dots,j-n\). Their sum is bounded by \(4\eta/(1-1/5)\), independently of \(r/n\). Therefore \(x_{s+j}\) stays within \(8\eta\) of \(F^j p\) on this entire segment, and \(y_{s+j}\) within \(9\eta\) on \(0\le j\le r\). Take, for instance, \(10\eta<\rho/4\). In particular all comparisons below have uniformly bounded distortion.

Use any Markov coding of \(y\), and let \(P,Q\) be its words on \([-b_0,s)\) and \([a,\ell+a_1)\), of lengths \(u,v\). They may be empty. Fix **realizable** stopping indices, words and rooted \(p\). The restrictions on \(y\) comprise a copy of \(P\), a Bowen restriction around \(p\) of length \(r\), and a copy of \(Q\); those on \(x\) comprise the same outer words up to the tolerance of (10) and the core of length \(r+n\). For applying (7) to the outer words use arbitrary reference extensions; the tolerances are at most the partition diameter plus \(\eta\). The intervals abut but are disjoint when taken half-open. Put \(U(j)=S_j\phi(p)\). Independence of \(x,y\), (6), (7) and periodicity give the fixed-tuple bound
\[
 C(\mu[P]\mu[Q])^2 e^{-2U(r)-U(n)}.
\]
Since \([-b_0,a)\) has potential sum \(2D+O(1)\) on \(y\), and so does \([s,\ell+a_1)\), (5) and (6) imply
\[
 \mu[P]e^{-U(r)}\asymp e^{-2D},
 \qquad
 \mu[Q]e^{-U(r)}\asymp e^{-2D}.
\]
These two identities use the *same* core \([s,a)\). Hence the bound is at most
\[
 C\delta^4\,\mu[P]\mu[Q]e^{-U(n)}.
 \tag{12}
\]

## 4. Why summing lengths loses no logarithm

For fixed \(p\), take two independent stationary symbolic samples \(Z,W\) with law \(\mu\). For each candidate tuple, realize \(P\) as the suffix \(Z_{[-u,0)}\) and \(Q\) as the prefix \(W_{[0,v)}\). Then the sum of \(\mu[P]\mu[Q]\) over realizable tuples is exactly the expected number of compatible tuples for these two samples. This is just linearity of expectation on the finite set of possible lengths. It does not assert independence of words of different lengths of a given sample.

Fix \(Z,W,p\). For \(j\ge0\), put
\[
 L_Z(j)=S_j\phi(\pi\sigma^{-j} Z),\qquad R_W(j)=S_j\phi(\pi W),
 \qquad
 E_Z(s)=
 \begin{cases}
 L_Z(s)&s\ge0,\\
 -U(-s)&s<0.
 \end{cases}
\]
Every increment of each of \(L_Z,R_W,U,E_Z\) lies in \([h_-,h_+]\), including the join at zero. When the sampled words agree with those of a realizing \(y\), their potential sums on *all subintervals* agree up to \(O(1)\) by (5); the same is true within the shadow of \(p\).

The two \(2D\)-relations just used in (12) imply
\[
 L_Z(u)+U(r)=2D+O(1),\qquad
 R_W(v)+U(r)=2D+O(1).
 \tag{13}
\]
The forward \(D\)-sum on \([0,a)\) gives
\[
 E_Z(s)+U(r)=D+O(1).
 \tag{14}
\]
Indeed if \(s\ge0\) the extra part is a suffix of \(P\) of length \(s\), whereas if \(s<0\) the first \(-s\) core symbols must be removed. The backward \(D\)-sum on \([s,\ell)\) gives **two different equations**:
\[
 \begin{cases}
 U(r)+R_W(t)=D+O(1)&t\ge0,\\
 U(\ell-s)=D+O(1)&t<0.
 \end{cases}
 \tag{15}
\]
For \(t<0\), the entire interval lies in the core; in particular this is not obtained by blindly subtracting a fixed prefix at the wrong end.

For \(t<0\), strict increase with increments bounded below in (15) allows only \(O(1)\) choices of \(s\), hence by (14) only \(O(1)\) choices of \(r\), then \(t=\ell-r-s\) is fixed. For \(t\ge0\), compare any two realizations with \(r'=r+\Delta\), \(\Delta\ge0\). Equations (14) and (15) force
\[
 s-s'\ge (h_-/h_+)\Delta-O(1),
 \qquad t-t'\ge (h_-/h_+)\Delta-O(1).
\]
Since their sum is exactly \(\Delta\), the strict pinching \(2h_->h_+\) forces \(\Delta=O(1)\). For each such \(r\), (14) determines \(s\) up to \(O(1)\), and \(t\) follows. In both cases (13) bounds the remaining choices of \(u,v\) by a constant. Then \(b_0=u-s,\ a_1=v-t,\ a=\ell-t,\ b=\ell-s\) determine the stopping indices. Thus, for fixed \(Z,W,p\), there are at most \(C\) tuples, with no factor proportional to \(D\), \(k\), \(\ell\), or \(n\).

Taking the expectation over \(Z,W\) proves the asserted summability. Summing (12) over \(p\) now costs only the constant in (8). This proves (1).

## Scope and checks to retain in review

* The independence is between the two whole starting points in physical area. The two dates of one starting point have not been treated as independent.
* The claim uses a near-diagonal **two-dimensional, area-preserving** Anosov map. In particular (4) backwards, (5), and the pinching in (3) have explicit roles. No general result for all Anosov maps is asserted.
* In the equal-lag case the excluded event is a genuine close pass, not an assignment of opposite signs to two orbit descriptions. In the small metric chart this agrees with zero relative deck in the *linear label dynamics* for sufficiently small thresholds: continuity of the inverse conjugacy carries a close pass to small label lifts, which unwrap uniquely. Conversely, if the two endpoint label lifts are small and have zero relative deck then the linear interpolation stays small; continuity of the conjugacy and (5) recover the physical close pass. A bound on the same-shadow term is intentionally absent.
* The estimate is for a positive event. Applying it with cyclic marked weights requires a separate decoupling lemma and treatment of the event boundary. A positive enlargement with doubled endpoint radii preserves (1); if excluding an equal-lag exceptional set, retain a gap between the chosen close-pass tolerance and the larger threshold used to detect a genuine non-shadow.
* This proof is not Lean-formalized. The finite integer check below concerns only the pinching budget, not the analytic estimates. The essential audit points are the backwards endpoint in the first-exit proof, the choice of all four hitting lengths on \(y\), the fact that \(\mu[P]\mu[Q]\) in (12) is summed **only over realizable** words, and both sign branches of (15). No unresolved step in the stated classical bound is known to the author of this note.
