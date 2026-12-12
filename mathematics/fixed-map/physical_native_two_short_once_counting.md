# Once-counting unequal physical short links in the annular section

**BGS-TRACE-596.** 12 December 2026. The conclusion concerns a selected, explicitly weighted set of ordered primitive orbit pairs of the unchanged map, and two optional smaller hard subsets. In particular it is neither an unweighted full annulus computation nor the full form factor.

This is a supplement to [the mixed-lag signed kernel](physical_native_mixed_lag_signed_kernel.md) and [the absolute two-short-link bound](physical_native_two_short_links_absolute_bound.md). The former counts descriptions. The additional section below removes duplicate descriptions within a narrower annular family.

## 1. Restrict the family before counting

Use the original classical map \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), \(\tau=10^{-80}\), the original odd-\(N\) rooted amplitudes \(\beta\), \(a_*N\le m\le b_*N\), and the symplectic moving frames of the mixed-lag note. Write \(\ell^u_z(w)\) for the unstable component of the displacement \(w\) in the frame \(E_z\). It is linear in \(w\), uniformly bounded as a covector, and \(\gamma\)-Hölder in \(z\), with \(\gamma=1/4\). Its exact covariance is
\[
 \ell^u_{Fz}(DF(z)w)=r_1(z)\ell^u_z(w),\qquad r_1(z)\ge5.
\]
Use the adapted flat metric with \(B_0=\lambda+10^{-70}\) bounding both Lipschitz constants. Fix
\[
 0<c<\frac{\gamma}{2(1+\gamma)\log B_0}=\frac1{10\log B_0},
 \quad 0<\epsilon_*<1/2,\quad d_*>0 .
 \tag{1}
\]
The bound on \(c\) is stricter than that required for coarea. If only a smaller positive exponent is available for a chosen gauge, use it in the first expression of (1). The corresponding oriented unstable frames must retain the lower expansion 5.

Use cyclic source dates \(A<B<C<D<A+m\) with
\[
 k=B-A,\quad \ell=D-C,\quad 1\le\ell<k\le c\log N,\quad n=k-\ell,
 \quad C-B,\ A+m-D\ge\epsilon_*m .
\]
The strict inequality \(k>\ell\) is imposed **from the outset**. Do not separately count the cyclic relabeling by two cuts that exchanges \(k,\ell\). The source orbit is \(p\); use lower-case \(p_j\) for the point at source date \(j\). Set \(U=p_C-p_A,\ V=p_D-p_B\) in the small lifts, \(\sigma_N=\sqrt{2\pi N}\), and assume
\[
 |U|,|V|\le\delta=C_0\sqrt{\log N/N},\qquad
 X_u=\sigma_N\ell^u_{p_A}(U),\quad V_u=\sigma_N\ell^u_{p_B}(V),
 \quad d_*\le |X_u|,|V_u|\le2d_* .
 \tag{2}
\]
The fixed \(C_0\) includes the outer cutoff factor from the mixed-lag note. The annular lower bound at **both** transpositions is essential. The proof tolerates a uniform additive \(o(1)\) enlargement in the scaled annuli.

Let \(W=[A,B)\), \(X=[B,C)\), \(W'=[C,D)\), \(Z=[D,A+m)\). A description of a fixed ordered primitive pair consists of these cuts and a target root at which the nearby true periodic shadow of \(W Z W' X\) begins. The target is \(q\). The two-short-link shadow estimate gives a uniform \(C\delta\) error at every site. Put
\[
 \Delta=C_1\delta B_0^{\lfloor c\log N\rfloor}.
\]
Take \(C_1\) sufficiently large once and for all to absorb the tracking errors below. The strict condition (1) gives
\[
 \sigma_N\Delta^{1+\gamma}=o(1),\qquad \sigma_N\Delta^2=o(1).
 \tag{3}
\]

## 2. A good source costs arbitrarily little

Fix a small tracking tolerance \(\epsilon_0>0\) within the broad-cone scale. For a prescribed \(P>0\), set \(J=\lceil C_P\log N\rceil\), with \(C_P\) sufficiently large. A source is good if there are no two distinct offsets modulo \(m\) which are \(\epsilon_0\)-close for \(J\) consecutive dates anywhere on its cycle:
\[
 \nexists a\ne b\bmod m:\quad
 d(p_{a+i},p_{b+i})\le\epsilon_0\quad(0\le i<J).
 \tag{4}
\]
An imprimitive source is automatically bad. The \(|\beta|^2\) mass of bad roots is \(O(N^{-P})\), as follows.

By the close-segment cone estimate, any such pair has midpoint separation \(\le C 5^{-J/2}\). Put the two midpoint dates in cyclic order with nonzero forward spacing \(h\le m/2\), pad their entire intervening span by \(J\) dates on both sides, and use the one-block periodic upper bound of the two-short-link note. The exterior gap is still macroscopic. Stationary samples matching these symbols incur only \(O(5^{-J})\) error at either midpoint. Their two positions have law \((z,F^h z)\) with \(z\) distributed by physical area. The actual one-lag displacement-density theorem, displacement_density_trace_bound.md §1, gives \(O(5^{-J})\) probability. This is a genuine single nonzero lag; no use of that theorem for a translated two-lag map is involved. The symbolic boundary error is exponentially small, and the actual squared amplitude differs from the geometric one by a relative \(1+O(N^{-1})\). Sum over at most \(m^2\) choices of the midpoint pair and increase \(C_P\).

Every product on (2) has absolute magnitude \(\le C|\beta(p)|^2\) by sparse shadowing. Even with all \(O(m^2(\log N)^2)\) cut choices and \(m\) target rotations, the discarded absolute mass is \(O(m^3(\log N)^2N^{-P})\), arbitrarily small with a suitable \(C_P\). The mixed-lag estimate also removes imprimitive targets by its fixed-schedule injectivity and count bound. A target rotation of a good source is impossible for unequal lags by the two distinct long offsets below.

## 3. Two exact clocks on the target circle

Compare descriptions using **one fixed rooting of each primitive orbit**. If the construction initially outputs a differently rooted shadow, record where it starts on the chosen target clock. Let \(Q\) be the target date of the start of \(W\) and \(T\) that of \(W'\). In target order the four strings are \(W,Z,W',X\). On integer lifts with \(Q<T<Q+m\),
\[
 T=Q+k+(A+m-D)=Q+A-C+n+m .
\]
A target-to-source offset \(d\) at time \(j\) means comparing \(q_j\) with \(p_{j+d}\). The long \(X,Z\) pieces have exact reference offsets
\[
 d_X=C-Q,\qquad d_Z=C-Q-n\pmod m.
\]
In particular
\[
 Q+d_X=C,\quad Q+d_Z=C-n,\qquad
 T+d_X=A+n,\quad T+d_Z=A\pmod m.
 \tag{5}
\]
Extend the reference offsets through the short pieces to obtain the following two **closed** circular intervals:
\[
 d(q_j,p_{j+d_Z})\le\Delta\quad(Q\le j\le T),\qquad
 d(q_j,p_{j+d_X})\le\Delta\quad(T\le j\le Q+m).
 \tag{6}
\]
Here and below the same letter \(d(\cdot,\cdot)\) is used for distance, while \(d_X,d_Z\) are integer offsets.

To check the first extension, \(q_{Q+i}\) shadows \(p_{A+i}\) on \(0\le i<k\), whereas the \(d_Z\)-prediction is \(p_{C-n+i}\). The endpoints at \(i=k\) are \(p_B,p_D\), within \(\delta\); backwards Lipschitz control gives discrepancy \(\le B_0^{k-i}\delta\) throughout. At \(j=T\), \(q_T\) shadows \(p_C\) and the \(d_Z\)-prediction is \(p_A\), also close. For the other extension, \(q_{T+i}\) shadows \(p_{C+i}\) on \(0\le i<\ell\), whereas the \(d_X\)-prediction is \(p_{A+n+i}\). Their endpoints at \(i=\ell\) are \(p_D,p_B\); use \(B_0^{\ell-i}\delta\). At \(Q+m\) compare \(p_A,p_C\). Thus **both** offset predictions are valid at **both** switches, including the case of a one-step slide. Both intervals have length \(\ge\epsilon_*m\) and the offsets differ by \(n\not\equiv0\pmod m\).

Consider a second representation of the same ordered pair, using primes. Work for large \(N\) so \(2\Delta<\epsilon_0\), each of the four long intervals has length \(>20J\), and \(0<n,n'<m/3\). On any common run of \(J\) consecutive integer dates carrying one chosen offset in each representation, those offsets must coincide modulo \(m\), or (4) fails.

Every switch of the first representation has a switch of the second at circular distance \(\le J\): otherwise, at a switch \(S\) the two length-\(J\) runs \([S-J,S-1]\) and \([S,S+J-1]\) would have a single common second offset, forcing it equal to two distinct first offsets. The nearest matching switch is unique since successive switches are \(>20J\) apart, and the two matches are different. On \([S+J+1,S+2J]\) the outgoing offsets at matched switches agree by the same good-source test, and similarly for the incoming offsets. If \(Q\) matched \(T'\) and \(T\) matched \(Q'\), then \(d_Z=d'_X\) and \(d_X=d'_Z\); hence \(n+n'\equiv0\bmod m\), impossible. Therefore
\[
 d_X=d'_X,\quad d_Z=d'_Z,\quad n=n',\qquad
 b=Q'-Q=C'-C,\quad a=T'-T=A'-A
 \tag{7}
\]
where the last two differences use consistent small lifts in \([-J,J]\). Equations (5) justify the source equalities modulo the period. There is no assumption here that \(a=b\).

If \(b>0\), the inclusive strip from \(Q\) through \(Q'\) uses the first outgoing \(d_Z\) and the second incoming \(d_X\). If \(b<0\), interchange which representation supplies the incoming and outgoing offsets. Formula (6) thus gives
\[
 d(p_{C-n+i},p_{C+i})\le2\Delta
 \quad\bigl(\min(0,b)\le i\le\max(0,b)\bigr).
 \tag{8}
\]
Exactly the same argument at \(T,T'\) gives
\[
 d(p_{A+i},p_{A+n+i})\le2\Delta
 \quad\bigl(\min(0,a)\le i\le\max(0,a)\bigr).
 \tag{9}
\]
The inclusion of the endpoints is important: for a slide of length one there need be no interior integer date.

## 4. The two unstable return sections remove both slides

The following two scaled self-gaps are measured along the actual source:
\[
 H_A=\sigma_N\ell^u_{p_A}(p_{A+n}-p_A),\qquad
 H_C=\sigma_N\ell^u_{p_{C-n}}(p_C-p_{C-n}).
\]
They satisfy
\[
 H_A=X_u-\frac{V_u}{r_\ell(p_{A+n})}+o(1),\qquad
 H_C=X_u-\frac{V_u}{r_k(p_A)}+o(1).
 \tag{10}
\]
For the first identity track \(w_j=p_{C+j}-p_{A+n+j}\) for \(0\le j\le\ell\), so \(w_\ell=V\) and \(|w_j|\le B_0^{\ell-j}\delta\). Taylor expansion at each reference point in the moving frames gives
\[
 \ell^u_{p_{A+n+j+1}}(w_{j+1})
  =r_1(p_{A+n+j})\ell^u_{p_{A+n+j}}(w_j)+O(\Delta^2).
\]
Solving backwards costs \(O(\Delta^2)\), not \(O(\ell\Delta^2)\), by the geometric contraction \(1/5\). At the initial date \(w_0=U-(p_{A+n}-p_A)\), and replacing the covector at \(p_{A+n}\) by that at \(p_A\) costs \(O(\Delta^{1+\gamma})\). The triangle of differences closes in the small lift. This proves the first assertion by (3). For the second, track \(p_{C-n+j}-p_{A+j}\) for \(0\le j\le k\), which also ends at \(V\). Subtract its initial value from \(U\) and change the covector to \(p_{C-n}\) at the same cost. This proves (10).

Because both lags are positive and \(r_j\ge5^j\), (2) and (10) imply
\[
 0.6d_*-o(1)\le |H_A|,\ |H_C|\le2.4d_*+o(1)
 \tag{11}
\]
and the same bounds at the primed dates. The ratio \(2.4/0.6=4\) is strictly below 5. On each inclusive strip (8) or (9), the corresponding scaled unstable gap satisfies
\[
 |H_{j+1}|\ge5|H_j|-O(\sigma_N\Delta^2)=5|H_j|-o(1).
 \tag{12}
\]
The Taylor expansion here is legitimate since the two physical points stay within \(2\Delta\) and their small lifts unwrap over each step. If a strip had positive length, start at its earlier endpoint. The first step already exceeds \(2.4d_*+o(1)\) by a fixed margin, and all later steps increase the absolute value. This contradicts the later endpoint bound, regardless of the signs in (7). Thus \(a=b=0\) and \(A'=A,\ C'=C,\ Q'=Q,\ T'=T\).

Finally \(n=n'\) implies \(k'-k=\ell'-\ell\). If this common slide were positive, start with \(p_B,p_D\) and iterate by that many steps to \(p_{B'},p_{D'}\); these pairs remain within \(B_0^{\lfloor c\log N\rfloor}\delta\) throughout by forward Lipschitz control. The same recurrence (12), now between endpoints with absolute scaled gaps in \([d_*,2d_*]\), is impossible. A negative common slide is excluded by reversing the two representations. This proves injectivity for the fixed rooted clocks, including the location of the target string.

## 5. What follows for the signed weighted annulus

Let \(\mathcal E_N\) be the set of **ordered**, distinct, primitive unrooted pairs admitting the restricted description with good source. For each such pair define \(w_N(P,Q_{\rm orb})\) as the nonnegative Gaussian times annulus mask of the mixed-lag note evaluated on that unique description, including the smooth outer cutoff. Here \(P,Q_{\rm orb}\) denote orbits, not dates. Take either a fixed even nonnegative Lipschitz annular \(g\) nontrivial on positive area or the indicated sharp annulus, with \(R d_*\ge2\). The weight is independent of root clocks: shifting a chosen source or target origin shifts the corresponding dates and preserves all physical points in their roles. Because the two orbits are primitive, summing over the \(m\) source roots and \(m\) target rotations counts exactly \(m^2\) ordinary rooted pairs per ordered orbit pair. There is no separate factor from the number of schedules.

Thus the real part of the signed rigidly sectioned sum
\[
 m^2\sum_{(P,Q_{\rm orb})\in\mathcal E_N}
 \overline{\beta(P)}\,\beta(Q_{\rm orb})\,w_N(P,Q_{\rm orb})
 \tag{13}
\]
is \(\asymp N(\log N)^2\), by the signed analytic kernel in the mixed-lag note. Here \(\beta(P)\) denotes the coefficient at any one root of \(P\), not the sum over its roots. Indeed for each \(1\le\ell<k\le c\log N\) there are \(\asymp m^2\) schedules with the two exterior bounds; each has the strictly positive, uniformly bounded-below scaled real coefficient in that note, with factor \(N^{-2}\) before scaling. Sum over \(m\) target rotations, use \(m\asymp N\), and subtract the arbitrarily small discarded absolute mass of §2. There are \(\asymp(\log N)^2\) allowed ordered lag pairs even with \(k>\ell\). The same estimate in absolute magnitude follows from the positive upper bound and the real-part lower bound.

The number in (13) is **weighted** and concerns a selected subset. Dropping its mask on the entire annulus would require a separate calculation. A pair could have other descriptions outside this family; the definition includes it at most once regardless. Nothing is subtracted from or added to the complementary physical sum here. In particular (13) does not give a lower bound for \(|\mathrm{Tr}\,U_N^m|^2\).

## 6. Optional genuinely hard subpatches

There is a separate elementary observation, not an unmasking of (13). In scaled coordinates \((x,y,v,t)=\sigma_N(E_{p_A}^{-1}U,E_{p_B}^{-1}V)\), select either of the following **smaller** fixed hard boxes within (2), and **do not** multiply by a Gaussian:
\[
 \begin{array}{ll}
 \mathcal B_+:&d_*\le |x|,|v|\le2d_*,\quad |y|,|t|\le1/(16d_*),\\
 \mathcal B_-:&d_*\le x,v\le1.05d_*,\quad
 1.1\pi/d_*\le y\le1.15\pi/d_*,\quad |t|\le0.025\pi/d_*.
 \end{array}
\]
These prescriptions use the coordinates, not the measured product phase. In the actual phase expansion (6) of the mixed-lag note the quadratic is \(-xy-vt+hvy\) with \(0<h\le2/5\). On \(\mathcal B_+\) its absolute value is at most \(4.8/16=0.3\). On \(\mathcal B_-\),
\[
 0.61175\pi\le(x-hv)y+vt\le1.23375\pi.
\]
Thus the real part is uniformly positive on the first patch and uniformly negative on the second, with a fixed margin absorbing the \(o(1)\) errors. For example \(\cos(0.3)>0.9\) and on the second interval the cosine is \(<-1/4\). The two boxes have positive volume with fixed interior subboxes.

For each schedule their actual squared-source mass is separately \(\asymp N^{-2}\). For the lower bound choose a strictly smaller subbox and use (11) in the mixed-lag note: after changing physical variables the scaled components in moving versus frozen frames differ by \(o(1)\) uniformly, so the smaller frozen box lies in the true one for large \(N\) on each coarea branch. The symplectic frame Jacobians give the volume factor \((2\pi N)^{-2}\) and \(\sum W_n\) is uniformly bounded below. For an upper bound use a fixed larger box. Transfer the interior lower and exterior upper by padding the two arc words: their projected errors can be made \(O(N^{-P})\) uniformly at every date, giving \(o(1)\) scaled-coordinate error by Hölder continuity of the frames. Use the same relative cyclic upper and lower bounds as in the mixed-lag proof. The good-source and target exclusions cost less than the main scale as before.

Consequently, on the **two separately defined hard subsets**, the unweighted real parts of the ordered rooted sums are respectively positive and negative with absolute sizes \(\asymp N(\log N)^2\). Injectivity above applies to both. This observation gives neither the sign on the whole hard annulus nor any estimate for cancellation between these patches and the complement.

## Checks and boundaries

A standalone exact-integer and rational test ran over 45,277 allowed schedules at \(16\le m\le86\), checking 2,778,947 tracked sites and 666,213 small integer changes of the two switch locations. It also checked 9,216 rational fixtures for the four wedge signs and the annular return range. These checks cover combinatorial and arithmetic interfaces, not the nonlinear dynamics or spectral asymptotics. [Exact replays](../../evidence/executions/20261212/native-once-hard-cancellation/README.md) are kept with the execution record. Neither the geometric argument nor the signed kernel has been Lean-formalized or independently refereed. Do not remove the two annular lower bounds, alter the orientation convention or infer a whole-form-factor discrepancy from these selected sums.
