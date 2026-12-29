# All-or-nothing deletion of genuine geometric primitive pairs: multiple alignments, exact quotient fibers, and the half-clock threshold

**Registry:** BGS-TRACE-1872. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


This companion has a different object from a fractional mask on rooted pairs. It uses the actual signed clustered theorem and carry-entropy/pressure refinement TRACE1870. It does not replace genuine ground phases, or put an arbitrary pair-dependent mask inside a signed root sum.

Let \(G_m=\ker(L^m-I)\) on the torus, \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), at the unchanged fixed physical tower \(N=41^n,\tau=10^{-80}\). Let \(\Gamma_m\) be the actual primitive geometric orbits of least period \(m\) and \(\alpha_\gamma\) their actual W6 ground scalars, including winding and phase. The scalar is identical at all \(m\) rooted representatives, by the true cyclic monodromy and TRACE1208, as recorded in TRACE1868, §§1,5. The genuine one-copy moment at this clock is \(\left|\sum_{\gamma\in\Gamma_m}\alpha_\gamma\right|^2\). Write \(\eta_*=10^{-68}\). All geometric pairs below are ordered and distinct; a reflection-symmetric test can be obtained by including the reflected offset family as described below.

Set \(K=\lfloor e m\rfloor\), \(q=\lfloor m/(\log(2N)\log\log(3N))\rfloor\). If \(q=0\), set the selected families empty. Otherwise \(S_m^{(1)}\) consists of all nonzero actual displacements in \(G_m\) whose centered word has a single cyclic zero interval of length at least \(m-K\); \(S_m^{(q)}\) permits a union of at most \(q\) cyclic zero intervals of that total length. No digit restriction is imposed in the remaining dates. Either \(S\) is invariant under the actual permutation \(L\) on \(G_m\).

Define a geometric pair \((\gamma,\eta)\) to be selected **in full** if at least one of its \(m^2\) rooted pairs \((x,y)\in\gamma\times\eta\) has offset \(a=y-x\in S\). From each selected pair choose *one* of its eligible displacement orbits \(O\in S/\langle L\rangle\); any such choice is allowed. Write \(Z_m(O)\) for the signed sum \(\sum\alpha_\eta\overline{\alpha_\gamma}\) over the geometric pairs assigned to that \(O\), with coefficient **one**, not their qualifying fraction. Then for fixed \(e\) in the following ranges there are \(c,C>0\) such that
\[
 \sum_{\substack{1\le m\le5N\\ m\text{ eligible}}}\sum_{O\in S/\langle L\rangle}|Z_m(O)|
 \le C\exp[-c\log(2N)\log\log(3N)] .                             \tag{1}
\]
* **One active cluster and all rotations, all clocks:** \(S=S_m^{(1)}\), \(0<e<1/2-\eta_*/H\).
* **Arbitrarily many allowed clusters at the true loglog schedule:** \(S=S_m^{(q)}\), on all clocks whose smallest prime divisor is \(\ge P\), any fixed integer \(P\ge2\), whenever \(0<e<(1-1/P)/2-\eta_*/H\). In particular all clocks allow \(e<1/4-\eta_*/H\); all odd clocks allow \(e<1/3-\eta_*/H\); on prime clocks every fixed \(e<1/2-\eta_*/H\) works after ignoring finitely many primes (whose masks are empty at large \(N\)). \(m=1\) always has an empty mask.

At every macroscopic clock in these ranges the actual sum of the **absolute** geometric products over the same selected pairs is at least \(c m^{-1}\exp[(H-\eta_*)K]\). On these ordered pairs the sign cancellation in (1) is therefore genuine. Against an arbitrary unit-bounded weight on the chosen **displacement-orbit labels** the signed bound still holds. An independent arbitrary weight for each individual geometric pair is *not* allowed. The associated entire selected subtotal of the true primitive square moment, including any nonincreasing bounded radial weight at a clock, is controlled directly by (1), with no extra \(m^{-2}\) needed. Nothing is proved here about the sign of the complementary geometric interference.

## 1. Exact incidence and conversion of rooted to unweighted geometric data

Let \(C^p_m(a)\) be the true ground correlation \(\sum_{y-x=a}\alpha_{[y]}\overline{\alpha_{[x]}}\) restricted to roots of distinct least-period-\(m\) orbits. By the input source, in each relevant range
\[
 \sum_{a\in S}|C^p_m(a)|\le C(e^{-c m}+e^{-c' N})
                                                               \tag{2}
\]
at each nonempty clock, uniformly through \(5N\); also \(|S|\le e^{HK+o(m)}\) and \(|\alpha_{[y]}\alpha_{[x]}|\le C e^{-(H-3\cdot10^{10}\tau)m}\). The last assertion follows directly from TRACE1249/1312 true periodic pressure and \(m\le5N\); the \(O(m/N^2)\) cost is uniformly bounded. These bounds also hold on the union of the chosen family and its negative: cardinality costs at most two, and \(C_m^p(-a)=\overline{C_m^p(a)}\). Throughout the proof separate early empty clocks before using an exponential short-mode estimate.

For a fixed ordered primitive pair, simultaneous cyclic rotation acts freely on its \(m^2\) rooted representatives, giving \(m\) relative alignments with \(m\) representatives each. Define \(r_O(\gamma,\eta)\) as the number of these alignments with offset orbit \(O\); let \(r=\sum_O r_O\). This remains valid even when the offset itself has period strictly dividing \(m\). Classifying the *whole orbit of the offset*, not dividing by its own length, gives the exact identity
\[
 m^{-1}\sum_{a\in O} C^p_m(a)
 =\sum_{\gamma\ne\eta} r_O(\gamma,\eta)\alpha_\eta\overline{\alpha_\gamma}.          \tag{3}
\]
Indeed one relative alignment contributes \(m\) actual rooted products, not \(m^2\). For any allowed assignment, subtracting its indicator on the right leaves nonnegative integer multiplicities of total \((r-1)_+\) on that pair. The triangle inequality and then (3) yield
\[
 \sum_O|Z_m(O)|\le m^{-1}\sum_{a\in S}|C^p_m(a)|+E_m,
 \qquad E_m=\sum_{\gamma\ne\eta}(r-1)_+|\alpha_\eta\alpha_\gamma|.                    \tag{4}
\]
This is the only operation selecting whole geometric pairs; without a new estimate on \(E_m\), the unweighted estimate (1) does not follow from a fractional rooted bound.

Choose two *different* eligible alignments and give them a common first root \(x\in\gamma\). Their second roots are \(y,L^j y\in\eta\) with unique \(0<j<m\). Their offsets \(a=y-x\), \(b=L^j y-x\) satisfy \((L^j-I)y=b-a\) in \(G_m\), and then \(x=y-a\). Every ordered pair of different alignments has exactly \(m\) choices of the common first root. Writing \(g=\gcd(j,m)\), the last equation has either zero or \(|G_g|\le C\lambda^g\) possible \(y\), since the common fixed subgroup of \(L^j,L^m\) is exactly \(G_g\). Therefore, putting
\[
 T_{m,j}=\#\{(a,b)\in S^2:b-a\in(L^j-I)G_m\},
\]
\[
 E_m\leq \frac1m\sum_{\gamma\ne\eta}m r(r-1)|\alpha_\eta\alpha_\gamma|
 \le \frac{C}{m}e^{-(H-3\cdot10^{10}\tau)m}\sum_{j=1}^{m-1}\lambda^{\gcd(j,m)}T_{m,j}.     \tag{5}
\]
For (5) dropping least-period or any compatibility restriction only *increases an absolute count*. In particular the kernel bound does not presume minimal period for the offset itself. No conditional independence, dephasing, or unproved control of a newly marked inner root sum is used. For the many-cluster case use \(T_{m,j}\le |S|^2\) and \(g\le m/P\). In the stipulated range the exponent becomes at most \([2eH+H/P-H+3\cdot10^{10}\tau+o(1)]m<-cm\). This proves its per-clock bound. The companion quotient-entropy argument below sharpens the many-arc threshold; the one-arc case uses a different estimate.

## 2. Quotient concentration for one active arc

The naive bound \(T_{m,j}\le |S|^2\) is too weak near the half clock at even \(m\). A precise eigen-coordinate strip counting argument removes the large-kernel penalty there, without asserting a uniform distribution of offsets in quotient classes. Label a torus fixed point \(a\) by
\[
 v_m(a)=(L^m-I)\tilde a\quad\pmod{(L^m-I)\mathbb Z^2},
\]
with any real lift. For \(g\mid m\) its reduction modulo \(\mathcal T_g=(L^g-I)\mathbb Z^2\) is well-defined since \((L^m-I)\mathbb Z^2\subseteq\mathcal T_g\). It commutes with \(L\). If \(b-a=(L^j-I)y\) on the torus then, multiplying by \(L^m-I\) on lifts and reducing modulo \(\mathcal T_g\),
\[
 v_m(b)\equiv v_m(a)+(L^j-I)v_m(y)\equiv v_m(a)\pmod{\mathcal T_g}.                \tag{6}
\]
Here \(g\mid j\); (6) is only a necessary condition, all that is needed.

In the one-cluster set, first fix a zero interval of length \(m-K\) beginning at date zero. For the centered lift \(\tilde b\), all real \(L^t\tilde b,\ 0\le t\le m-K\) lie in the principal centered square of the structural torus. Its initial stable coordinate is bounded by a fixed constant and its unstable one by \(C\lambda^{-(m-K)}\) from the terminal square. Consequently the *integer representative* \(v=(L^m-I)\tilde b\) lies in \(|v_s|\le C, |v_u|\le C\lambda^K\). The map from these centered starts to these integer representatives is injective. For any one fixed coset of \(\mathcal T_g\), if nonempty, subtract a fixed member \(v_0\) of that coset in the strip. Each other member differs by \((L^g-I)n\), \(n\in\mathbb Z^2\), with \(|n_s|\le C'\) and \(|n_u|\le C'\lambda^{K-g}\) because \(1-\lambda^{-g}\) is bounded away from zero. A strip rectangle of these two widths has at most \(C''(1+\lambda^{K-g})\) integer points: cover it by \(O(1+\lambda^{K-g})\) fixed-size real Euclidean balls. The constants are independent of \(m,g,K\) and of the chosen coset. Every other starting date of the zero block is a rotation by some \(L^t\), which permutes quotient cosets; taking their union (and optionally also its negative) costs at most \(2m\). We have proved
\[
 T_{m,j}\le C m |S|\,(1+\lambda^{K-g}).                                      \tag{7}
\]
For this one-arc family also \(|S|\le C m\lambda^K\), by either its fixed-orientation strip size or the sharp language bound. Substitution of (7) in (5) bounds \(E_m\) by a polynomial in \(m\) times
\[
 \exp\{H[K+\max(K,m/2)-m]+3\cdot10^{10}\tau m\},                           \tag{8}
\]
since \(g\le m/2\). This is \(Ce^{-cm}\) for \(K\le e m\), \(e<1/2-\eta_*/H\); the strict gap absorbs the polynomial. This is a true uniform quotient-fiber estimate at the actual large-divisor clocks, not a prime-clock extrapolation.

Combining (2), (4) and (5)/(8) gives exponentially small geometric labeled \(\ell^1\) at every nonempty selected clock. Nonempty clocks have \(m\ge\log(2N)\log\log(3N)\); summing proves (1). For positive mass, the exact absolute version of (3) with all labels counts \(r\) times the geometric product. By the input's one-block result, true pre-signed rooted positive mass is at least \(c\exp[(H-\eta_*)K]\), even restricting to more than \(K/4\) actual carries before removal of exponentially small improper/same-orbit mass. Thus all selected rooted primitive-ground mass divided by \(m\) is at least \(c m^{-1}\exp[(H-\eta_*)K]\); selecting each geometric pair just once loses at most \(E_m\). This yields the stated matching large absolute mass for both families. The proof never infers absolute signed suppression with arbitrary marks on individual geometric pairs. The open full unmonitored pinned sum and the generic distributed distinct geometric pairs remain open.
