# TRACE1017: strengthened complete balanced scalar inverse at literal finite levels

Use the original zero-character fixed map \(U=e^{iN10^{-80}A}M\),
\(N=41^n\), \(T=5N/41\), and the complete balanced scalar renewal
\(C=1+\int k_\theta\,d\nu\), \(H=1-C^{-1}\) and
\(\mathcal R=C-2+C^{-1}\) exactly as TRACE1017. All angles here are
radians unless stated as turns. The test is the full original squared
tent \(w(t)=(4-16|t-3/2|)_+^2\), with \(\Phi\) summing actual coefficient
dates m, including the complete first return and every angular contact.
This is rank-one balanced scalar compression, **not** an identification
with primitive crossed or position matrix renewal.

For n30 and n31 we prove the substantially improved complete absolute
first-return bounds
\[
|\Phi H|<1.773\,10^{-8},\qquad |\Phi H|<0.001428822.
\]
Using the recovered cycle35 raw lower bounds (21.74011,21.73752), this
gives complete multireturn \(\Phi\mathcal R>21.74010998,21.73609178\)
respectively, and the complete nonlinear increment containing at least
one true nonzero contact \(>19.66010998,19.65609178\).
No claim about individual signed contacts, primitive physical position
inverse, later n, uniform tower or BGS asymptotics is made.

## 1. Exact signed hybrid displacement and Taylor splitting

From cycle35's sharper application of TRACE997/813/980, a conjugate of
the original U is within normalized nuclear distance E/T of
\[
V'=\mu\exp(i(D+F_0)/T),\quad D=2\pi R,\quad [D,F_0]=0,\quad
\|F_0\|_2\le\gamma.
\]
The gauge proof retains exactly
\(F_0=-iT(W_0+Y_0)=TN\tau A_0-iTY_0\), where \(W=isA\),
\(s=N\tau\), A0 and Y0 are the zero Fourier modes under Ad_M, Y is the
original quadratic correction, and its mode bound is
\(\|Y_0\|_2\le180s^2/\sqrt L\). No extra terms from static cuts remain.
Here the one fixed seam does not affect the zero mode. The comparison
is a unitary conjugation plus a controlled one-step comparison, not
an operator equality.

Match the actual eigenvalues to V' via the trace-norm angular theorem
in turns, then to the bare labels via the exact block diagonal F0.
For each actual eigenlabel a, choose signed displacements in scaled
radians \(x_a=N(\theta_a-\bar\theta_a)\pmod{2\pi N}\) represented
exactly by \(x_a=u_a+v_a\), where u_a is the chosen signed shortest
actual-to-V' difference and v_a=(N/T)f_a is the signed full F0
eigenvalue shift (no wrap required in its definition).
Thus \(\theta_a=\bar\theta_a+x_a/N\pmod{2\pi}\), and
\[
N^{-1}\sum_a|u_a|\le \lambda E/4=:u,\qquad
N^{-1}\sum_a v_a^2\le(N/T)^2\gamma^2=:v_2,\qquad
\lambda=2\pi N/T=82\pi/5.
\]
All eigenlabels, including bare multiplicities, are included.
The common scalar mu cancels in paired gaps. We do not require
individual displacements to be pointwise small.

Set \(z=e^{-1/N}e^{i\alpha}\), so |z|=r=e^{-1/N}.
Use the exact real Taylor formula around the matched bare gap:
\[
k_{\bar\theta_a-\bar\theta_b+(x_a-x_b)/N}(z)
=k_{\bar\theta_a-\bar\theta_b}(z)
+\frac{x_a-x_b}{N}k_{\bar\theta_a-\bar\theta_b}'(z)+R_{ab}.
\]
The prime denotes angular derivative; no series approximation is made
by replacing the full actual inverse. The remainder is bounded below.

## 2. First-order cancellation from primitive Weyl marks

Let \(B_m=N^{-1}\sum_a e^{im\bar\theta_a}\) and
\(X_m=N^{-1}\sum_a x_a e^{im\bar\theta_a}\). The Fourier series of the
angular derivative is absolutely convergent at r<1. After summing all
ordered pairs, the linear difference is bounded by
\[
|\mathcal L(z)|\le \frac2N\sum_{m\ge1} m r^m |B_m||X_m|.
\]
Remove only the common bare phase (irrelevant in modulus). The exact
multiplicity census from TRACE807 gives
\[
|B_m|=\frac1N+\sum_{j=0}^{n-1}
(41^{-j}-41^{-(j+1)})1_{L_j\mid m},\qquad L_j=T/41^j .
\]
This follows either by geometric sum or by the valuation of m; all L_j
are multiples of 5. For \(a>0\),
\(\sum_{\ell\ge1}\ell e^{-a\ell}=1/(4\sinh^2(a/2))\le a^{-2}\).
Consequently
\[
\frac1N\sum_{m\ge1} m r^m|B_m|\le1+8n,
\]
because \(N(41^{-j}-41^{-(j+1)})/L_j=8\) for each j. On the restriction
\(5\nmid m\) the same sum is <=1, since \(|B_m|=1/N\).

The u part of X is bounded by u. The Y part of v is bounded by
\((N/T)180\kappa/\sqrt L=:Y_*\), \(\kappa=s^2T\).
The remaining A part is \(Ns\,{\rm tr}_N(A_0 M^m)/\mu^m
=Ns\,{\rm tr}_N(A M^m)/\mu^m\) by trace invariance of the exact
zero-mode averaging.

There is an exact stronger cancellation in this A part. All 32 raw
centered Weyl marks of the literal A are primitive mod 41 and have
total Wiener norm <1.151. If \(5\mid m\), then \(S^m-I\equiv0\bmod41\)
because the exact two split eigenvalues have order five modulo 41.
Every \(w\in41^{n-1}(\mathbb Z/N)^2\) is fixed by S^m. Exact Weyl
covariance implies \(W_w\) commutes with \(M^m\), while for any raw
primitive mark v one can choose such w with nontrivial Weyl conjugation
character on \(W_v\). Cyclic trace therefore gives
\({\rm tr}_N(W_v M^m)=0\). There is no constant centered mark.

If \(5\nmid m\), then \(I-S^m\) is invertible modulo 41 and hence modulo N.
Weyl conjugation of \(M^m\) by all w produces, up to unit phases,
\(W_{(I-S^m)w}M^m\), ranging over every Weyl label. All
\(|{\rm tr}_N(W_v M^m)|\) are equal. Normalized Hilbert-Schmidt
orthonormality of all N² Weyl matrices and unitary \(M^m\) give
their squared sum exactly one, so each modulus is 1/N.
Consequently the A part of X is zero at every 5-divisible date and
at most \(1.151s\) at every other date. This is not a bound on a random
or proxy map; it is exact covariance for the literal bare comparator.
Therefore the entire actual contact linear term has the upper
\[
D_{\rm lin}=2[(1+8n)(u+Y_*)+1.151s].
\]

## 3. Complete nonlinear Taylor remainder without a maximum displacement

Charge each unordered pair to its larger absolute x endpoint (ties
deterministically). For that endpoint fix \(h=2|x_a|\), so
\(|x_a-x_b|\le h\). A row of bare gap centers after the contour angle
shift has scaled principal-distance spacing lambda>51 and multiplicity
at most \(d_{\max}=8n+1\). Distances on the moving gap arc are at least
\((q-h)_+\), where q is the scaled original principal distance. The
source TRACE1017 chord/derivative guards hold at these enormous N:
\[
|\Delta k|/N\le\min(2.01,h/[.99+.4(q-h)_+^2]).
\]
For \(h\le\lambda/4\), the nearest center contributes at most h/.99,
and the two rays beyond it at most \(100h/\lambda^2\), by the integral
bound \(\sum_{j\ge1}(j-.75)^{-2}\le20\). For larger h the at most
\(2h/\lambda+3\) centers within h+lambda each cost 2.01, and the
remaining two rays cost at most \(10h/\lambda^2\). Both totals are
less than 1.05h; extending the positive rays to infinity is harmless
on the circle. Taking the small-h limit also bounds the initial
linear derivative row by 1.05h.

For \(h\le1\) use the exact derivative
\(k''_\theta=-ze^{i\theta}(1+ze^{i\theta})/(1-ze^{i\theta})^3\)
and the integral Taylor remainder. Dividing by N, the remainder
at a single center is bounded by
\[
h^2/[.99+.4(q-h)_+^2]^{3/2}.
\]
The nearest center is at most \(.99^{-3/2}h^2\), and the two
rays cost at most
\(2(72)h^2/(.4^{3/2}51^3)\), since
\(\sum_{j\ge1}(j-.75)^{-3}\le64+8=72\).
The resulting small-displacement row is <1.1h².
For h>=1 combine the full difference and initial derivative rows,
giving <=2.1h. Hence **all** displacement sizes give a uniform
row remainder bound \(2.1N\min(h,h^2)\) before multiplicities.

The function \(\phi(t)=\min(t,t^2)\) for t>=0 is 2-Lipschitz and
at most t². Because \(h=2|u_a+v_a|\),
\[
\phi(h)\le4|u_a|+4v_a^2.
\]
Multiply the row cost by dmax; restore BOTH ordered orientations,
and divide by N² for actual normalized gap probability. This proves
\[
D_{\rm rem}\le16.8\,d_{\max}(u+v_2),\qquad
\sup_{|z|=r}|C-C_B|\le D_*=D_{\rm lin}+D_{\rm rem}.
\]
No omission of rare large displacements occurs. The linear cancellation
is performed on the full double sum, whereas remainder estimates
use assigned unordered pairs only; these are compatible exact stages.

## 4. Full inverse, original clock and numerical closure

The exact bare spectrum has \(C_B=(1+P)/(1-z^T)\),
\(\|P\|_{A}<1/41\). TRACE1017 gives \(|G_B|\le97/50\) and
\(|\Phi H_B|<10^{-13}\). For \(D_*(97/50)<1\), the exact resolvent identity
gives
\[
|H-H_B|\le D_*|G_B|^2/(1-(97/50)D_*).
\]
Use the compensated original circle pairing; no tested date is changed.
The separately re-executed rational quadrature of the TRACE1017 whole
circle multiplier uses step 1/100 on [0,50], exact exponential and
sine bounds, the source envelope for the original finite compensated
clock, and the original two integrations-by-parts tail bound.
It gives \(J<123.460438\), better than the prior 124.417.
Thus \(|\Phi H|\le D_*J/(1-(97/50)D_*)+10^{-13}\).
The exact rational script gives the stated n30/31 bounds, using the
recovered cycle35 exact E, gamma and original raw V lower.
This is complete actual balanced first-return, not only a selected
sector; all positive contact lengths and angles enter the resolvent.

The stationary-only nonlinear expansion cost remains the TRACE1017
strict bound 2.08. Subtract the entire first-return upper from the
complete raw lower; subtract 2.08 once to obtain the nonlinear
increment containing at least one true nonzero angular contact.
These are finite balanced scalar statements and do not close BGS.

## Integration

Suggested independent claim dependency list:
FM001, TRACE807, TRACE813, TRACE980, TRACE997, recovered cycle35
refinement, TRACE1005, TRACE1013, TRACE1017. Keep original statements
and evidence. Add a precise scoped proposition after TRACE1017,
with the two displayed first-return and multireturn thresholds
and all proof identities above.

## 5. Separate complete n32 signed and absolute refinement

At n32 use the original TRACE1017 proof's two disjoint domains,
not the small-inverse perturbative estimate (which is not asserted
at n32). The improved hybrid tiny count gives actual scaled gap mass
\(\mu(|N\theta|\le .1)>7.6105\), including the exact stationary mass 1.
Here \(\mu=N\nu\). Express hybrid distances in T grid widths, with
\(U_*=\mathbb E|u_a|\le E/4\) and
\(V_*=\mathbb E v_a^2\le(\gamma/(2\pi))^2\).
Use the same complete symmetric actual gap measure.

The first lobe \(\pi/3\le |N\theta|\le\pi\) forces same-center
pair \(q_a+q_b\ge a=5/246\); cross-center has bare distance
\(D\le2q_a+b\), \(b=5/82\), after charging larger q endpoint.
For same-center pairs, split \(a=a_1+a_2\). Each pair has
\(u_a+u_b\ge a_1\) or \((v_a^2+v_b^2)\ge a_2^2/2\).
Within a center of multiplicity d, a budget of displacement
(first absolute or squared, respectively) for E ordered pairs
must be at least \(E c/[2(d-1)]\), with c=a1 or a2²/2.
Relax to fractional allocation by descending d, applying each
budget separately, at most d(d-1) pairs per center per budget.
This overcounts allowable pairs, so is an upper bound independent
of a feasible joint optimizer. The exact degree groups in the
TRACE1017 appendix are used. Minimize over the 99 fixed rational
splits a1/a=j/100; best at 51/100. For cross-center pairs,
\(q_a\ge(1-b)/2\) and \(q_a1_{q_a\ge c}\le2u_a+v_a^2/c\)
on the charged endpoint. Thus their normalized count is at most
\(8d_{\max}(2U_*+2V_* /(1-b))/(1-b)\).
Adding the separate budgets proves a lobe upper <.041736913,
versus the source .174282. No mass from the actual stationary atom
is assigned to the lobe.

For all true far angles beyond pi, the same-center weighted mass
\(\int |N\theta|^{-2}d\mu\) is at most the same fractional pair
relaxation with threshold b, divided by pi² (best split 61/100),
giving <.000702790. Collapsed different-center pairs have
\(|N\theta|<\lambda D/2\), so q>D/4>=1/4 at the charged endpoint.
The original eligible count is at most 8q centers; both ordered
orientations give 16dmax times the tail first moment, and
\(|N\theta|>\pi\) supplies the division by pi². The hybrid tail
bound replaces the original c_n by \(2U_*+4V_*\), giving <.003115367.
All remaining cross-center pairs obey the original Cauchy
signed-offset bound <.043; the all-angle tail beyond 1e6 is unchanged.
These are three disjoint covering classes, not an omitted angular band.

On the exact original signed arc I=[1.05,2.8], keep the source
cotangent and far-kernel estimates, replacing the core upper
by \(-.999(7.6105)/y\), far coefficient .124 by the outward rounded
sum .0038182, and the first-lobe bad length by the new lobe mass
divided by 2(.7). The latter is the exact positive-residue
Boole length identity on the positive lobe, with reflection.
Integrate the clipped clock-phase deficit on 1/1000-cells using
the same two endpoint maximization (g(r)>2 before l=2.1,
otherwise 3l/2>pi) and Lipschitz bound. Exact degree-32 Taylor
with remainder gives the inner improvement >2.2850076.

On the complement of ±I inside the radial test, keep the same
source s=7/2, M=133/50, Y=1000, relative Poisson error 1e-4.
The improved core gives
\(C(\rho)\ge1/2+7.6105s(1-s/N)/(s^2+.01)\), hence the exact
lower \(H(\rho)\ge1-1/C_{\rm lower}\).
Deduct .0053 (ideal phase), both .00223 tail costs and .0002
relative comparison. The on-I mismatch upper is integrated with
left P and upper cosine error; the on-I denominator subtraction
is a lower integral of the SAME positive majorant, not of the
actual denominator. In the source normalization these give
outside improvement >.2508499. This is disjoint from the signed
arc gain just above. Therefore the complete signed upper at n32 is
\(\Phi H<13.464143\); using the entire radial mismatch separately
gives \(|\Phi H|<14.469093\). The latter is not added to the
signed arc gain. All calculations are directed and retain the
complete gap law and complete first-return function.

Combining the recovered cycle35 complete raw lower >21.45230
with the signed upper gives the complete balanced multireturn
>7.988157 and true-nonzero-contact nonlinear increment >5.908157.
No assertion is made for marked individual angular subsets,
the physical position inverse, n>=33, or the canonical limit.
