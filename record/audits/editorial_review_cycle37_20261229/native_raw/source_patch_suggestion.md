# Complete finite unmarked raw trace-energy enclosure at the literal coupling

All claims concern the original centered zero-character map
\(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\),
\(T=5N/41\), at the three literal levels \(n=30,31,32\).
The full unweighted canonical raw observable is
\[
 V_N=\sum_{m\ge1} w(m/N)|{\rm tr}_N U_N^m|^2,\qquad
 w(t)=(4-16|t-3/2|)_+^2,\quad {\rm tr}_N=N^{-1}{\rm Tr}.
\]
It is not a selected angular aperture, projected terminal, or a
balanced scalar nonlinear subtotal. The following **complete** finite
two-sided enclosures hold:
\[
\begin{array}{c|c|c}
 n& V_N\text{ lower}&V_N\text{ upper}\\\hline
 30&21.740141044801&21.740141045242\\
 31&21.740140428751&21.740175765459\\
 32&21.714780514765&24.844021283391
\end{array}
\]
Every displayed inequality is strict. The lower uses a nonnegative
subset of exact native trace clocks; the upper includes all tested
clocks and all actual ordered gap pairs. This is not numerical
diagonalization of matrices of dimension \(41^n\), nor an assertion
of proximity to the bare spectrum on an infinite tower.

## 1. Exact hybrid signed transport and full raw kernel

Use the complete one-step comparison of recovered cycle35,
constructed from TRACE997/813/980: a conjugate of U is within
normalized nuclear distance E/T of
\[
 V'=\mu\exp(i(D+F_0)/T),\quad D=2\pi R,\quad [D,F_0]=0,
 \quad \|F_0\|_2\le\gamma.
\]
Here \(R\) is the same integer-energy bare lift at the selected fixed
seam and \(\mu^T I=M^T\). The complete zero mode is
\(F_0=TsA_0-iTY_0\), \(s=N\tau\), where \(A_0,Y_0\) are the exact
zero modes under bare Ad_M and \(\|Y_0\|_2\le180s^2/\sqrt L\).
All dynamic correction and static cut budgets remain in E.
Write \(Y_s=180s^2T/\sqrt L\).

By the exact angular comparison in turns and equal-weight
permutation matching, choose signed actual-to-static and static-to-bare
displacements in scaled radians \(u_a,v_a\) such that
\(\theta_a=\bar\theta_a+(u_a+v_a)/N\pmod{2\pi}\).
The static contribution is the full real F0 eigenvalue shift inside
each bare eigenspace; it need not be a principal circular difference.
With \(\lambda=2\pi N/T=82\pi/5\) and \(x_a=u_a+v_a\),
\[
 N^{-1}\sum_a |u_a|\le\lambda E/4=:u,\qquad
 N^{-1}\sum_a v_a^2\le (N\gamma/T)^2=:v_2.
\]
Using the original centered even ordered gap law, define the
**real** periodic raw clock kernel of period \(2\pi N\):
\[
 K_N(y)=N^{-1}\sum_m w(m/N)\cos(my/N).
\]
Then exact identities give
\(V_N=N^{-1}\sum_{a,b}K_N(N(\theta_a-\theta_b))\)
and the analogous complete bare energy \(V_B\). Real pairing is
essential: \(K_N'(0)=0\) exactly, including all same-bare-center
pairs. The bare differences are exact integer multiples of
\(\lambda\), not arbitrary contour-shifted points.

Taylor-expand each pair around the matched bare difference with
signed increment \(x_a-x_b\), retaining the exact remainder. With
\(B_m=N^{-1}\sum_a e^{im\bar\theta_a}\),
\(X_m=N^{-1}\sum_a x_a e^{im\bar\theta_a}\), the linear term in the
complete raw difference has absolute bound
\[
 |\mathcal L|\le 2\sum_m (m/N)w(m/N)|B_m||X_m|.
\]
This follows by expanding the *complex* Fourier derivative and
taking the real part; the two ordered orientations produce the
factor two. There is no normalization by a second clock factor.

The exact primitive Weyl linear cancellation proved in cycle36
applies here without a resolvent: all centered raw marks are
primitive mod 41 and the split multiplier has order five.
At \(5\mid m\), choose a fixed Weyl shift
\(w\in41^{n-1}(\mathbb Z/N)^2\) commuting with \(M^m\) but acting
on a primitive \(W_v\) by nontrivial character. Cyclic trace gives
\({\rm tr}_N(W_v M^m)=0\).
At \(5\nmid m\), \(I-S^m\) is invertible mod 41 and hence mod N;
conjugating \(M^m\) by Weyl shifts reaches all Weyl labels up to phases.
Weyl Parseval for a unitary forces each
\(|{\rm tr}_N(W_v M^m)|=1/N\).
The A0 component has the same trace against \(M^m\) as A itself by
exact averaging and covariance. Thus
\[
 |X_m|\le u+(N/T)Y_s+1.151s\,\mathbf1_{5\nmid m}.
\]
The common bare scalar cancels in the pair derivative and absolute
values. Consequently the entire raw linear bound is
\[
 2\{S[u+(N/T)Y_s]+1.151s S_{\not5}\},\quad
 S=\sum_m(m/N)w(m/N)|B_m|,\quad
 S_{\not5}=\sum_{5\nmid m}(m/N)w(m/N)|B_m|.
\]
No derivative cancellation is assumed for the actual-to-static
error or quadratic Y0 mode.

## 2. Exact finite clock derivative envelope

For r=0,1,2 set \(g_r(t)=t^r w(t)\), compactly supported on
[5/4,7/4]. On either open half of the support,
\(w=256(t-5/4)^2\) or \(256(7/4-t)^2\).
The functions g_r are continuous, with zero derivative at the
outer endpoints. Their second derivatives are nonnegative on
each smooth half: for r=0,1 this follows directly; for r=2 on
the right put \(a=7/4-t\le1/4\), \(t\ge3/2\), and check
\(g_2''=512(t^2-4ta+a^2)>0\).
The only derivative jump is at the center, of magnitude
\(256(3/2)^r\). Thus the exact total variation of \(g'_r\) on
the real line is \(512(3/2)^r\).

For every lattice spacing \(h=1/N\), the second finite-difference
absolute sum is at most \(h\,{\rm Var}(g'_r)\). Indeed the second
difference is the convolution of the distribution \(dg'_r\)
with the triangular kernel \((h-|t|)_+\), and lattice translates
of this kernel sum exactly to h. Twice summation by parts
then gives
\[
 |K_N^{(r)}(y)|\le \frac{{\rm Var}(g'_r)}
 {N^2|1-e^{iy/N}|^2}
\]
for nonzero circular scaled distance y, using the complex
exponential before taking its real part. The elementary sine
bound yields \(N|1-e^{iy/N}|\ge .999 |y|\) for \(|y|\le10^4\)
at these dimensions, and the global chord bound is
\(N|1-e^{iy/N}|\ge2|y|/\pi\) for \(|y|\le\pi N\).
The exact positive sample sums give height bounds
\[
 (A_0,A_1,A_2)=(2.667,4.001,6.017)
\]
for r=0,1,2. Directed local denominator constants
\(B_r^{loc}=(514,770,1155)\), and global constants
\(B_r^{glob}=(1265,1897,2845)\) suffice. All exceed the exact
variations divided by the squared chord constants.
Do not confuse the scalar height A0 here with the operator zero mode.

## 3. Complete row remainder, including rare large displacements

Assign each unordered pair to the larger \(|x_a|\) (ties fixed).
For its charged endpoint put \(h=2|x_a|\), so the signed gap
increment has magnitude <=h. For each bare row the recipient
centers have scaled distances \(j\lambda\) on the two signed rays,
with at most \(d_{\max}=8n+1\) labels at any center.
We first bound the remainder in a unit-multiplicity row.

For \(h\le3\), the real initial linear derivative at the equal
center is zero, and Taylor at that center costs at most
\(A_2h^2/2\). At the other centers the distance along the
path is at least \(j\lambda-h\). Use local derivative
constants for the first 100 centers on each ray, and global
constants thereafter; the first 100 arguments have magnitude
<5214 whenever \(h\le\lambda/4\), since \(51.5<\lambda<52\).
For \(c<1\) define the tail majorant
\[
 P_r(c)=\frac{1}{51.5^2}\left[
 B_r^{loc}\sum_{j=1}^{100}(j-c)^{-2}
 +\frac{B_r^{glob}}{100-c}\right].
\]
The last term follows from the decreasing positive integral
test on the infinite ray; extending the finite circular ray
only enlarges our estimate. The small h Taylor row is
\(\le [A_2/2+P_2(3/51.5)]h^2<4h^2\).
The initial **real** derivative row is at most \(2P_1(0)\)
(no same-center term).

For \(h\ge 6.4/4=1.6\) and \(h\le\lambda/4\), bound the
complete difference by 2A0 at the equal center and by the
integrated derivative on all other centers. Adding back the
linear derivative row costs at most
\([2A_0/1.6+2P_1(1/4)+2P_1(0)]h<6.4h\).
For \(h\ge\lambda/4\) there are at most \(2h/\lambda+3\)
centers of distance at most h+lambda, each costing <=2A0.
Outside this set, the global envelope bounds both endpoint
kernel magnitudes by \(B_0^{glob}/(j\lambda-h)^2\).
On both remaining rays their total is less than
\(8B_0^{glob}/\lambda^2\), using \(\sum_{j\ge1}j^{-2}<2\).
Divide by h>=lambda/4 and add the initial derivative row.
The result is
\([28A_0/51.5+32B_0^{glob}/51.5^3+2P_1(0)]h<6.4h\).
If h exceeds the circle diameter the same center count upper
still holds; a distance inequality uses shortest circular
distance and only improves on reaching the entire circle.

Thus the remainder for every possible displacement is bounded
by the single common function
\[
 \phi(h)=\min(4h^2,6.4h).
\]
Here the small quadratic regime reaches past the crossover 1.6
and the linear regime starts exactly at it, so there is no
uncontrolled intermediate h. The function is 12.8-Lipschitz
on the nonnegative axis and at most \(4h^2\), hence
\[
 \phi(2|u_a+v_a|)
 \le25.6|u_a|+16v_a^2.
\]
Restore multiplicities, both ordered orientations, and the
original raw \(N^{-1}\) prefactor. This gives
\[
 |\mathcal R|\le8d_{\max}(6.4u+4v_2),\qquad
 |V_N-V_B|\le|\mathcal L|+|\mathcal R|.
\]
This is a full upper for the actual unmarked V_N. No selected
sector has been omitted and no pointwise upper bound on the
individual displacements has been assumed.

## 4. Exact bare energy and all-layer second-order native lower

The bare label multiplicity formula of TRACE807 gives
\[
 |B_m|=\frac1N+\sum_{j=0}^{n-1}
 (41^{-j}-41^{-(j+1)})1_{L_j\mid m},\quad
 L_j=T/41^j .
\]
Squaring this nested indicator profile telescopes to the
same formula with \(N^{-2}\) and \(41^{-2j}-41^{-2j-2}\).
Using all these terms, including the no-layer constant,
evaluates the exact bare energy and linear S.
For step H define
\(W_r(H)=\sum_{k\ge1}(kH/N)^r w(kH/N)\).
The test is a polynomial on each of its two halves, and
its integer support is
\(5N/(4H)<k<7N/(4H)\), split at 3N/(2H).
These sums use exact Faulhaber or Newton difference formulas,
never sampling a huge clock layer. In particular
\[
 V_B=N^{-2}W_0(1)+\sum_{j=0}^{n-1}
 (41^{-2j}-41^{-2j-2})W_0(L_j),
\]
and S uses \(W_1\) with the unsquared weights.
\(S_{\not5}=(W_1(1)-W_1(5))/N\).
All three bare values lie within the same directed interval
(21.740141044813714982,21.740141044813714983).
This does not assert equality across distinct N.
The finite raw upper follows by adding the exact guarded
linear and remainder estimates to V_B.

For the stronger lower use the entire second-order static trace
comparison at all \(5\mid m\), not only the exact full Pell returns.
Because the primitive A0 trace against \(M^m\) vanishes,
\[
 |{\rm tr}_N U^m|\ge
 (|B_m|-(m/T)(E+Y_s)-(m/T)^2\gamma^2/2)_+ .
\]
This uses \(e^{i(m/T)F_0}=I+i(m/T)F_0+\) remainder of
normalized trace norm at most \((m/T)^2\|F_0\|_2^2/2\), followed
by multiplication by the unitary bare factor and trace telescope.
For m=kT one can remove Y_s: the exact real phase-unwound
bound is \(1-kE-k^2\gamma^2/2\) by \(1-\cos t\le t^2/2\).
On layer j put \(m=kL_j\), \(41\nmid k\) when j>0.
Then bare modulus \(41^{-j}\) and \(m/T=k/41^j\).
The resulting lower is a decreasing quadratic q(k),
clipped at zero. Its square is summed against the original
two-half tent, only where q(k)>0, and excluding multiples
of 41 exactly once. Disjointness follows from the valuations
\(n-1-j\) for j>0 and at least n-1 for j=0.
The binary cutoff uses exact rational positive and next
nonpositive guards, not a rounded square-root proposal.
Each retained interval gives a degree-six polynomial sum.
The n30 proof retains complete or partially positive layers
j=0..8, n31 j=0..5, n32 j=0..2. The largest layer contains
31,939,700,916,484 positive native-clock bounds, summed exactly
by polynomial identities rather than enumerated.
Omitted clocks are nonnegative and may only improve V_N.
No actual trace value is substituted by the bare value.

The two independent numerical implementations use exact
Faulhaber sums versus Newton forward differences/hockey-stick
sums and independently directed Arb gauge constants. All main
guard endpoints and layer counts/energy sums agree at the
declared scale. The full actual eigenangles are not computed.
The exact mathematical comparison proves the enclosure.

## 5. Separate downstream balanced scalar and selected assertions

Use the cycle36 complete balanced first-return bounds
\(|\Phi H|<1.773\cdot10^{-8},0.001428822\) at n30,31 and
signed \(\Phi H<13.464143\) at n32. Retain the source TRACE1017
stationary-only nonlinear bound <2.08. Combining with the new
full raw lower gives complete balanced multireturn lower
\(>21.7401410270,21.7387116067,8.2506375147\), and the complete
true-nonzero-contact nonlinear increment lower
\(>19.6601410270,19.6587116067,6.1706375147\).
These refer to the rank-one balanced scalar renewal, not a
primitive physical matrix inverse nor the raw observable itself.
The selected TRACE1013 radius \(10^6/N\) can be separately
strengthened by the same raw lower with its unchanged far and
tent error transfer; no interpolation in radius is made.
See downstream output for its exact endpoints.

## Integration and limits

Suggested new finite proposition after TRACE1017, with dependencies
FM001/TRACE807/813/980/997/1005/1013/1017 and recovered cycle35/36
explicitly linked. Use the table above in the manuscript and
the complete proof identities, keeping all historical statements.
The full raw finite V_N two-sided enclosure is not a full
signed-residual estimate, microscopic limit, rate, infinite
subsequence or test of the BGS limit as n tends to infinity.
No Lean formalization is claimed. No repository files changed.
