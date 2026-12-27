# Fixed-physical versus shrinking-time first-moment obstruction in the actual native score family

This is a concise corollary of the exact uniformly scaled two-Weyl-probe estimates in native-fixed-physical-coupling-calibrated-inverse.md. It provides a direct **first** complete one-step moment separation between fixed \(\tau\) and vanishing physical kick, even when the dimensionless strengths differ vastly. It does not assert separation at a Heisenberg return or a failure of a limiting BGS law.

Let \(A(x)=\sum_{v\in S}g_v e(v\cdot x)W_v\) be the actual centered score on the fixed finite support, \(|S|=32,\ \|v\|_1\le L=10,\ \sum|g_v|\le M=10,\ C=7L^2=700\), with nonzero distinct carriers mod \(N=41^n\ge41\). Let \(H=(\tfrac12\mathbb Z/\mathbb Z)^2\) be the exact h=0,m=1 fibre. Define the complete one-step degree-one channel at real physical time t
\[
  \mathcal M_N(t)=\frac14\sum_{y\in H}
                         \operatorname{Ad}(e^{iNt A(y)}M_N).
\]
Put \(g_{\rm ev}=(g_v)_{v\in S\cap(2\mathbb Z)^2}\), \(b=\|g_{\rm ev}\|_2\). The actual Fourier table gives \(b\ge1/40>0\): the horizontal even carrier \(v=(6,0)\) has real coefficient \(r_6/10=-1/40\) from \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\); all other contributions to this carrier are purely imaginary or absent. The phase convention for the horizontal ordinary Weyl gives the same absolute lower bound. Let
\[
 \eta_0=\min\{(2CM)^{-1},\, b/(4\sqrt2 C^2M^2)\}.
\]
For every pair of real physical times \(|t|,|t'|\le\eta_0\),
\[
 \boxed{\quad\|\mathcal M_N(t)-\mathcal M_N(t')\|_{2\to2}
                  \ge\sqrt2\,b\,|t-t'|.\quad}
\tag{1}
\]
In particular at the literal \(\tau=10^{-80}<\eta_0\), for every sequence \(t_N\to0\) (and all sufficiently large N so \(|t_N|\le\tau/2\)),
\[
 \|\mathcal M_N(\tau)-\mathcal M_N(t_N)\|_{2\to2}
                  \ge \tau/(40\sqrt2)>0 .
\tag{2}
\]
Thus triangular shrinking physical times cannot approximate the fixed literal family even in the first complete conditional **one-step** operator moment with \(o(1)\) error. This obstructs a naive one-step continuity/calibration bridge from the previously proved triangular weak-strength estimates.

**Proof.** Cancel the common unitary \(\operatorname{Ad}(M_N)\) on the right, which preserves op distance. Let \(D_y=iN[A(y),\cdot]\). For each coordinate probe \(P_j=W_{e_j}\), \(\|P_j\|_2=1\), the exact factorial bound of the fixed-physical inverse proof gives \(\|D_y^rP_j\|_2\le C^r r!M^r\), uniformly over y and N: scaled Weyl commutator magnitude \(\le2\pi L(1+(r-1)L)\le Cr\) at the rth slot. Even if labels wrap, every integer Weyl has norm one. The series \(e^{tD_y}\) is exact at finite N. Write \(\eta=\max(|t|,|t'|)\), \(x=CM\eta\le1/2\). Since \(|t^r-t'^r|\le r\eta^{r-1}|t-t'|\), the difference of terms of degree ≥2 on each probe has norm at most
\[
 |t-t'|\,CM\sum_{r\ge2}r x^{r-1}
 \le 8 C^2 M^2\eta |t-t'|.
\]
This bound also holds after averaging the four y. It is controlled by the **time difference**, not by two separate fixed errors.

The leading direct-sum difference on the two probes is \((t-t') (D_{\rm ev}P_1,D_{\rm ev}P_2)\) where \(D_{\rm ev}=iN[A_{\rm ev},\cdot]\) and \(A_{\rm ev}=\frac14\sum_{y\in H}A(y)\) retains precisely the even-even carriers. By the same exact shifted-carrier Weyl orthogonality and sine chord lower bound of the inverse theorem, \(\sum_j\|D_{\rm ev}P_j\|_2^2\ge16b^2\), because the support excludes zero. The aggregate remainder is at most \(8\sqrt2 C^2 M^2\eta |t-t'|\le 2 b |t-t'|\) by definition of \(\eta_0\). Thus the actual direct-sum norm is ≥\(2b|t-t'|\). It is also ≤\(\sqrt2\|\mathcal M_N(t)-\mathcal M_N(t')\|\), proving (1). For \(|t_N|\le\tau/2\), \(|\tau-t_N|\ge\tau/2\), \(b\ge1/40\), giving (2). The native constants make \((2CM)^{-1}\gtrsim10^{-5}\) and \(b/(4\sqrt2 C^2M^2)>10^{-11}\), far above the literal \(\tau\). No asymptotic Egorov remainder or algebraic noncollision bound enters.

**Boundary.** The result is a fixed-dimensional-operator estimate uniform over the tower and directly distinguishes the time-strength families by the known short score response. Long-time channels may converge to the same limit even though this one-step observable stays separated. The result cannot be applied as a lower distance bound between Heisenberg compatible laws or pinned eigenvalue processes.
