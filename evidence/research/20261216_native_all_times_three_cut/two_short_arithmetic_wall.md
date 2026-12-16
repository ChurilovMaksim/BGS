# Two logarithmic short loops in the original three-port relinking

This is a positive absolute deletion of the two-short timing wall for the pure three-cut reverse order on the original pinned map. It does not evaluate the signed whole three-port band or the full form factor.

Use the literal odd-dimensional zero-character \(F=C_\tau L,\ \tau=10^{-80}\), its actual coherent/comb coefficients \(\beta_{N,m}\), and the canonical band \(N^{-2}\sum_m w(m/N)\), \(w(t)=16(1-4|t-3/2|)_+^2\), \(5N/4<m<7N/4\). Use either \(\delta=C_{\rm ap}N^{-49/100}\) with a fixed positive dilation, or the smaller \(\delta=(\log N)^A/\sqrt N\) with a fixed \(A\ge0\). Consider the relinking of three consecutive source strings \(A_1,A_2,Z\) of lengths \(h,k,l=m-h-k\) to \(A_2,A_1,Z\), whose three cut positions are mutually \(O(\delta)\)-close in the physical torus. Assume \(1\le h,k\le C'\log N\) for any fixed \(C'>0\). Use the genuine close periodic shadow and both actual roots. The total **absolute** canonical weight of the resulting different-primitive pairs is
\[
 O_{A,C'}\!\left(N(\log N)^2\delta^{\,2+1/8}\right)+o(1)=o(1).
 \tag{D1}
\]
Any additional timing, shape, orientation or goodness restriction can only reduce this absolute bound. No uniqueness across presentations or other selections is used.

## 1. Two returns phased at their shared boundary

Write \(a,b=F^h a,c=F^k b\) for the source cut points. The absolute \(O(\delta)\) closure defects at the two short clips give points \(p\in\operatorname{Fix}F^h\) and \(q\in\operatorname{Fix}F^k\) by the uniform cyclic inverse of TRACE-594 §5. Each centre follows its original short clip throughout within \(O(\delta)\), uniquely at that precision by periodic expansivity. At the shared boundary \(b\), the **first** centre is \(F^h p=p\), and the **second** centre is \(q\). In particular \(\operatorname{dist}(p,q)\le C\delta\).

If \(p=q\) at this common phase, each of \(h,k\) is a period of that same point. Thus the two short original words, after any of their two orders, track exactly the same centre itinerary \(F^j p\) on every combined date \(0\le j<h+k\): the phase at the new join is again \(p\) because the preceding short length is a period. With the true roots aligned at the long word \(Z\), the original and reordered references agree exactly on \(Z\) and are \(O(\delta)\)-close at every short date. Their true period-\(m\) orbits then agree by expansivity. This excludes the genuine zero difference \(p=q\) for different-primitive pairs. It does not exclude two distinct phases of a single centre orbit.

Let \(\Lambda_h(p)\), \(\Lambda_k(q)\) be the actual expanding period multipliers. At the shared boundary \(b\) the first clip is at **exit**, so the stable coordinate in the \(p\)-chart has magnitude \(\le C\delta/\Lambda_h(p)\). The second clip is at **entrance**, so the unstable coordinate in the \(q\)-chart has magnitude \(\le C\delta/\Lambda_k(q)\). These are exact reciprocal scalings in the normalized product charts, along the two true centre orbits; all intermediate vertices are inside these charts because the cyclic inverse follows the entire short clip. No unstable error growing like \(6^{h+k}\delta\) is used. Both other coordinate bounds are \(O(\delta)\).

The two local charts contain these points in a common product patch. Their local coordinate transition is separated (a change of the stable-leaf label and, independently, of the unstable-leaf label); both derivatives have uniform upper and positive lower bounds. Pull the \(q\)-chart unstable interval back to the \(p\)-chart and keep the \(p\)-chart stable interval. The normalized physical area of the intersection at fixed centres is therefore bounded by
\[
 C\delta^2\,\Lambda_h(p)^{-1}\Lambda_k(q)^{-1}.
 \tag{D2}
\]
This bound still holds with constant-factor coordinate halos in the two widths and the \(O(\delta)\) location bounds.

## 2. Uniform weighted close-centre count

Write \(\rho_j(v)=\Lambda_j(v)^{-1}\) for a period-\(j\) centre, equivalently the pressure-zero unstable weight. Their total weights are uniformly bounded by the periodic area estimate. We prove, uniformly in the two positive periods,
\[
 \sum_{\substack{p\in\operatorname{Fix}F^h,\ q\in\operatorname{Fix}F^k\\
                  p\ne q,\ d(p,q)\le C\delta}}
       \rho_h(p)\rho_k(q)=O(\delta^{1/8}).
 \tag{D3}
\]

**Longer-period centre bound.** In fact for each period \(j\),
\[
 \sum_{\substack{p\in\operatorname{Fix}F^j\\d(p,z)\le s}}\rho_j(p)
 \ll (s+C5^{-j/2})^2.                                                   \tag{D4}
\]
Use a fine fixed Markov coding of the actual area Gibbs state for \(-\phi\). For each geometric periodic point choose an arbitrary lift, without requiring that lift to have period \(j\). Take its cylinder of length \(j+2r_0\), centered at date zero, with fixed padding \(r_0\). The cylinders of distinct geometric \(j\)-periodic points are disjoint: agreement through a full period of dates with the padding implies expansivity after repeating the period. The Gibbs lower bound on each cylinder dominates its \(\rho_j\) weight up to a fixed factor, since the central \(j\) terms give the periodic sum and only \(2r_0\) bounded extra terms enter. This is the padded-cylinder argument of weighted periodic equidistribution, §5, now centered; it includes boundary codes. Every projection in a cylinder follows its centre in the same small Markov rectangles over that two-sided interval. The broad cones give center separation \(O(5^{-j/2})\) (adjust the constant for half-integer ends). Thus all these cylinders for centres in \(B_s(z)\) project into \(B_{s+C5^{-j/2}}(z)\). Sum their Gibbs masses and use geometric pushforward area to prove (D4).

If the longer of \(h,k\) is at least \(j_0=\lceil4\log(1/\delta)/\log 5\rceil\), apply (D4) with \(s=C\delta\) on that side, and sum the bounded total other weight. This gives \(O(\delta^2)\), even without deleting equal centres.

**Short-period centre arithmetic.** For \(h,k<j_0\), use the structural conjugacy \(F=H L H^{-1}\). The inverse is Hölder with exponent at least \(\alpha=1/4\): two points at distance \(d\) retain fixed-small separation over \(|u|\le c\log(1/d)\) by \(\operatorname{Lip}(F^{\pm1})<6\) (one can take \(c\) arbitrarily close to \(1/\log 6\)); uniform continuity of \(H^{-1}\) then makes their bare orbits close over that same interval, and the exact bare hyperbolic lift gives the exponentially smaller center bound. Thus distinct centres within \(C\delta\) map to distinct bare centres within \(C'\delta^\alpha\). Each bare group \(G_j=\ker(L^j-I\bmod\mathbb Z^2)\) has size \(|\det(L^j-I)|\le\lambda^j\), \(\lambda=3+2\sqrt2\). For independent uniform choices in \(G_h,G_k\), their difference is uniform on \(G_h+G_k\), each difference having exactly \(|G_h\cap G_k|\) representations: a single solution is translated by every common subgroup element, and any two solutions differ by such a translation. This also holds when the periods share divisors.

For any finite subgroup \(G\subset\mathbb T^2\), the fraction of its **nonzero** elements in a sup ball of radius \(u\) about \(0\) is \(\le16u\). If there is none, this is immediate. Otherwise use a centered lift \(v\) of a nonzero such element, \(0<|v|_\infty\le u\). Choose an integer \(a\) so \(3u\le|av|_\infty\le4u\), and translate the entire ball by \(j av\) for \(0\le j\le\lfloor1/(16u)\rfloor\). The centers are in \(G\), have differences of lifted norm at most \(1/4\), and are spaced by at least \(3u\), so even the closed balls are disjoint on the torus. Each translate contains the same number of subgroup points. This bounds the total fraction in the ball whenever it has a nonzero member, hence proves the stated nonzero bound without imposing any independence or squarefree condition.

In the native unstable gauge, the maintained derivative/cone bounds of TRACE-599 §2 imply \(|\log\lambda_v-\log\lambda|\le\epsilon\) with \(\epsilon=10^{-60}\) at the literal kick. Indeed the actual derivative differs from the bare one by \(<10^{-70}\) in its adapted eigenbasis and the first unstable coordinate is one. Hence \(\rho_j(v)\le \lambda^{-j}e^{\epsilon j}\). Subgroup packing and the exact centre count now give \(C\delta^\alpha e^{\epsilon(h+k)}\) for the left side of (D3). Below \(j_0\), \(h+k\le8\log(1/\delta)/\log5+2\), so \(8\epsilon/\log5<\alpha/2\) proves the stated \(\delta^{1/8}\) bound. The longer-period branch of (D4) avoids any hidden upper constraint on the fixed coefficient \(C'\) in the logarithmic timing range.

## 3. Physical band transfer and counting

Combining (D2) and (D3) gives positive area \(O(\delta^{2+1/8})\) for the union of the allowed two-clip intersections in the shared \(b\) variable. For each actual timing/root proposal use a single centered code cylinder at \(b\), of length \(O_{C'}(\log N)\). Choose precision finer than both anisotropic widths \(\delta/\Lambda_h,\delta/\Lambda_k\), which are only polynomially small since \(h,k\le C'\log N\). For a cylinder realized by a selected source root, the equivariant chart bounds put its whole geometric image inside the doubled intersection belonging to that **same** witness \(p,q\); no periodic-center count multiplies a boundary error, even if other realizations use other witnesses. Relative one-block Gibbs comparison from TRACE-594 §3 with a macroscopic complementary gap transfers its union to \(\rho_m\)-weighted periodic mass \(\ll\delta^{2+1/8}+O(e^{-cm})\). This uses only enlargements and positivity. The geometric code boundary loss is exponentially small at the long period \(m\), independently of the short-period ball estimate.

The true target of the relinked word, as in TRACE-768 §1, is uniformly \(O(\delta)\)-close by the cyclic inverse. Along the single long arc the comparison of unstable potentials costs only the geometric tails. On both short arcs it costs at most \(O((h+k)\delta^\gamma)\) for a fixed Hölder exponent, which tends to zero for all fixed \(C'\). The physical coefficient formulas thus give \(|\beta_{N,m}(x)\beta_{N,m}(y)|\le C\rho_m(x)\). The same estimate holds for the corrected representation. In particular none of the cubic phase or quantum scalar errors enters the absolute bound.

There are at most \(O((\log N)^2)\) short length pairs, two root-clock anchors of size \(m\), and a bounded choice of cyclic phase label. Summing over \(O(N)\) band clocks and dividing by \(N^2\) gives (D1), counting presentations only for an upper bound. For \(\delta=C_{\rm ap}N^{-49/100}\) the displayed order is \(O((\log N)^2N^{-33/800})+o(1)\). For \(R=\log N\), \(\delta=R/\sqrt N\), the displayed order is \(O(N^{-1/16}(\log N)^{33/8})+o(1)\). The deletion applies to the genuine double-log timing margin left by the separated one-short and all-long constructions, including any overlap with other presentations, because it bounds absolute weight of the set admitting a double-log description. It supplies no separate signed evaluation of the hard spatial boundaries of the all-long class.
