# Uniform zero-free turns and the supercritical Pell spectrum

**BGS-TRACE-647**. Independently reviewed analytic source.

12 December 2026. **Analytic theorem for audit.** This is a varying-coupling theorem. It concerns the literal symbol and the actual deterministic operator, but the size-uniform regime requires a small **quantum** kick \(t=N\tau_N\), not \(\tau_N=10^{-80}\) as \(N\to\infty\). No comparison with the CUE scale is claimed. The half-lattice reduction in raw_clock_carry_turns applies exactly, with no polynomial truncation in this note.

## 1. Main statements

Take \(R\to\infty\) odd, \(N=h_R,\ (1+\sqrt2)^R=h_R+v_R\sqrt2,\ P=\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right),\ S=P^2,\ \lambda=3+2\sqrt2,\ M^R=\rho I\). Use the raw Weyl generator \(A=\sum a_uT(u)\) of the fixed model and \(U(t)=e^{itA}M\). Write \(p_m(t)=\operatorname{Tr}(U(t)^m)/N\), and for **every integer \(q\ge1\)** set
\[
 F_{q,R}(z)=\bar\rho^q p_{qR}(z/q),\qquad
 \sigma^2=1650797/4000000,\qquad \kappa_3=-141993/10^7.
\]
For all sufficiently large odd R, uniformly in q, the entire function \(F_{q,R}\) has **no zero on \(|z|\le10^{-6}\)**. Its analytic logarithm vanishing at zero satisfies
\[
 \boxed{\quad
 \frac1R\log F_{q,R}(z)
   =-\frac{\sigma^2}2 z^2-\frac{i\kappa_3}6 z^3
           +O(|z|^3/N+|z|^4),\qquad |z|\le 5\cdot10^{-7}.
 \quad}
\tag{Z1}
\]
In particular for real \(t\) and \(q|t|\le10^{-16}\), a conservative explicit choice,
\[
  \exp(-.3 R q^2t^2)\le |p_{qR}(t)|\le\exp(-.1 R q^2t^2).
\tag{Z2}
\]
These are relative signed logarithmic estimates for all turns in a small disk, **not** a claim of Gaussian relative accuracy for \(Rz^3\gg1\).

Let \(\nu_{R,t}\) be the empirical angular law of \(\bar\rho U(t)^R\) in radians, and \(G_s\) a wrapped centered Gaussian of variance \(\sigma^2s^2\) on that circle. Uniformly as \(t\to0\),
\[
 \sup_{\mathrm{arcs}\ I}|\nu_{R,t}(I)-G_{\sqrt R t}(I)|
                 =O(|t|+R^{-1/2}).
\tag{Z3}
\]
Consequently along **any \(t\to0\)** the folded spectral law tends to Haar **if and only if** \(\sqrt R|t|\to\infty\). In that supercritical case its arc discrepancy from Haar is
\[
 O(|t|+e^{-.1 Rt^2}).
\tag{Z4}
\]
The ordinary, unfolded-in-time empirical law of \(U(t)\) itself has arc discrepancy from Haar \(O((|t|+e^{-.1 Rt^2})/R)\) in this same supercritical regime. These conclusions go beyond the bounded \(\sqrt R |t|\) crossover of FM-002 and TRACE-384, but do not concern local eigenphase spacings.

There is a complete raw band consequence, uniform in **all integer starts** \(b\) and \(H\asymp N\), whenever \(0<|t|\le10^{-16}\):
\[
 \boxed{\quad
 \frac R H\sum_{m=b+1}^{b+H}|p_m(t)|^2
 \ \ll\ |t|+R^{-1/2}+\min\left(1,\frac{\sqrt R}{N|t|}\right).
 \quad}
\tag{Z5}
\]
Thus these bands vanish on the bare-resonance scale throughout
\(t\to0,\ N|t|/\sqrt R\to\infty\), **including unbounded** \(\sqrt R|t|\).
Conversely for \(b=N,\ H=N\) in the regime \(t\to0\), the band vanishes only if \(N|t|/\sqrt R\to\infty\), by the bounded-\(\kappa\) pinned Abel crossover (or the elementary argument in §6 below). The same equivalence holds for the canonical signed pair test scaled as \(R\Delta_{2,N}(b_*)/N\). No statement at the much finer \(O(N)\) typical squared-trace scale follows.

## 2. Folding all the labelled kick atoms

Work with the entire expansion of each \(e^{i(z/q)A}\) into ordered lists of Weyl atoms \(u\) from the 32 labels, \(|u_1|\le1,\ |u_2|\le9,\ u\ne0,\ \sum |a_u|\le6/5\). An ordered list in one time slot of length k has coefficient \((iz/q)^k\prod a_u/k!\). After removing \(\rho^q\) the ordered slots are \((b,j)\), \(0\le b<q,\ 0\le j<R\), with b first, j second. Each atom there is \(T(S^j u)\) by exact Egorov. Collect slots **by j**, preserving order within each j. Moving two atoms through one another introduces a factor \(e_N(\pm\det(S^i u,S^j v))\) by the raw modular Weyl law. All these factors have modulus one and separate by unordered pairs of distinct sites. The other within-site phases have modulus one as well. Let \(n_i\) be the total number of atoms at site i over the q visits, \(w_i\) their vector sum. By (C6), a configuration has nonzero normalized trace if and only if there is a unique cyclic integer carry
\[
                 x_i-Sx_{i+1}=2 w_i .
\tag{Z6}
\]
The remaining ordered product of the grouped \(T(S^i w_i)\) has scalar phase equal to the product of **local** phases
\(e_N(\overline2\det(X_i,SX_{i+1}))\), \(X_i=\overline2 x_i\bmod N\). Indeed \(T(X_i)MT(-X_{i+1})\) is \(T(w_i)M\) times the inverse phase, and telescopes. This step accounts for the integer half-sign; no absolute error estimate replaces the local phases in the identity.

Call site i occupied when \(n_i>0\) or \(x_i\ne0\); an unoccupied site also has \(x_{i+1}=0\). A polymer is a maximal consecutive cyclic run of occupied sites, together with its atom lists and carries. A proper run has zero incoming and outgoing carries and can be extended by zeros on the complement. A full-circle run is represented once, with the ordinary labelled dates. Two distinct polymers with overlapping or adjacent supports are incompatible, assigned interaction factor zero. For all other pairs assign the product of the crossing phases between their atoms. Each single activity is the product of atomic coefficients, local phases and **internal** crossing factors. Equation (Z6), uniqueness of the carry and the observation about proper runs give exactly
\[
  F_{q,R}(z)=\sum_{\mathcal S}
       \prod_{P'\in\mathcal S} b_{P'}(z)
       \prod_{\{P',Q'\}\subset\mathcal S}(1+f_{P'Q'}),
\tag{Z7}
\]
over finite subsets of the countable polymer set including the empty subset, with \(|1+f|\le1\). Absolute convergence also follows directly from the exponential series at finite \(R,q\).

## 3. Bounds independent of the turn count

Write \(u^\pm=u_1\pm\sqrt2u_2\); \(|u^\pm|<14\) for every atom. Summing the two geometric inverses of (Z6) in \(\ell^1\), for a single polymer of n atoms (zero-extended when proper),
\[
 \sum_i(|x_i^+|+|x_i^-|)
      \le28\{(\lambda-1)^{-1}+(1-\lambda^{-1})^{-1}\}n<40 n.
\]
A nonzero integer carry contributes at least 2. The support length is therefore at most \(22 n\), and in fact **\(n\ge2\)**, since a single nonzero atom cannot close modulo N for large N.

Let \(W_{P'}=\sup_{|z|\le a}|b_{P'}(z)|\), \(a=10^{-6}\). For a specified interval of l sites and n atoms, the sum of absolute activities is at most \((l a\cdot6/5)^n/n!\). Indeed removing all constraints except total degree and summing the \(ql\) slot factorials gives this bound, and each atom string admits at most one carry. For each site i,
\[
 A_*:=\sup_i\sum_{P'\ni i} n(P') e^{n(P')} W_{P'}
 \le253\sum_{n\ge2}n^3(200a)^n<10^{-4}.
\tag{Z8}
\]
Here \(\sum_{l\le22 n} l\le253 n^2\) bounds the choices including cyclic starts, and \(n!\ge(n/e)^n,\ 22e^2(6/5)<200\).

For distinct sites at cyclic distance d, use \(S^R=I\bmod N\) to take a signed lag with modulus d in each crossing. Since
\(|\det(u,S^{\pm d}v)|\le140\lambda^d\) by the two projections and \(N\ge\lambda^{R/2}/3\), each crossing factor differs from 1 by at most \(3000\lambda^{d-R/2}\). At a given site the sum of \(\lambda^{d-R/2}\) over all others is at most \(2\lambda^{-1/2}/(1-\lambda^{-1})=1\) since R is odd. Telescoping unit factors gives, for each polymer,
\[
 \sum_{Q'\ne P'} |f_{P'Q'}| W_{Q'} e^{n(Q')}
       \le (66+3000)n(P') A_* < \tfrac12 n(P').
\tag{Z9}
\]
Indeed incompatible supports touch the support or an immediate neighbor, costing at most \(3\cdot22 n(P') A_*\). For compatible supports sum over atom pairs, bounding each other-site atom count by its containing polymer's total. This estimate retains the non-negligible **antipodal** interactions rather than treating the sites as approximately commuting.

## 4. Zero-free induction and the first jets

Here is a deletion proof requiring no abstract cluster theorem. Restrict (Z7) to a finite universe T of polymers with arbitrary complex activities \(|b_i|\le W_i\). Inductively its partition sum \(Z_T\) is nonzero and \(|\partial_{b_i}\log Z_T|\le2e^{n_i}\), where \(n_i\) now denotes the **total** count in polymer i. The empty universe is immediate. To remove i, use
\[
 \frac{Z_T}{Z_{T\setminus i}}=
 1+b_i\,\frac{Z_{T\setminus i}((b_j(1+f_{ij}))_j)}
                 {Z_{T\setminus i}((b_j)_j)} .
\]
The quotient after \(b_i\) has modulus at most
\(\exp(2\sum_{j\ne i} e^{n_j} W_j |f_{ij}|)\le e^{n_i}\)
by integrating the previous logarithmic derivative bounds along the straight segment; all activities remain in the polydisc since \(|1+f|\le1\). Now \(W_i e^{n_i}<1/2\) by (Z8), giving nonvanishing and the claimed derivative bound. The log of the displayed ratio, based at zero activities, has modulus at most \(2W_i e^{n_i}\). Delete successively and sum: \(|\log Z_T|\le 2 R A_*<R/5000\). This uniform lower bound on the modulus survives the absolutely convergent exhaustion. The normalized analytic logarithms converge on the open disk (for instance integrate their derivatives from zero on each compact subdisk), giving the same bound for \(\log F_{q,R}\).

The linear coefficient vanishes. At degree two every closed pair lies on a single run of length at most 44 by (Z6)–(Z8); the Weyl product phase is exactly 1 in raw labels. At degree three there is also just one run of length at most 66. Recenter at one atom and lift the other positions to signed distances in \([-66,66]\). For all sufficiently large R the modular closure for such bounded lags is equivalent to closure in \(\mathbb Z^2\), by boundedness. Conversely every such integer tuple closes for each large R. For an ordered triple the scalar phase in **plane-midpoint** labels after this common recentering is \(1+O(1/N)\), since the lifted labels are fixed and bounded. More explicitly use the automorphism \(T(w)\mapsto T(S^{-j}w)\) to recenter, reduce lags modulo R in raw labels, and note \(S\equiv I\bmod2\), so the parity of each plane conversion is unchanged. The degree-two plane conversion is exact since opposite equal-parity labels have sign product one. Each chronological exponential coefficient of degree k can equivalently be summed over all **ordered labelled** k-tuples of slots and labels with weight \(1/(k!q^k)\) and then stably sorted chronologically; for ties within any slot, preserving their original tuple order reproduces the slot factorials. Thus the q choices per atom cancel in these leading terms. With \(g_u=(-1)^{u_1u_2}a_u\), the coefficients of \(z^2,z^3\) in \(R^{-1}\log F\) are respectively
\[
 -\tfrac12\sum_{u+S^jv=0}g_u g_v,\qquad
 -\tfrac i6\sum_{u+S^jv+S^kw=0}g_u g_v g_w+O(1/N),
\]
where each lag runs from \(-66\) to 66, and labels run over the 32 actual atoms. The companion exact integer replay gives the sums \(\sigma^2,\kappa_3\) in §1. Uniform Cauchy bounds now give (Z1). In particular even after retaining only the quadratic term the absolute error in \(R^{-1}\log F\) on \(|z|\le a/2\) is \(\le4\cdot10^{14}|z|^3\), by the geometric Taylor bound from \(1/5000\); hence (Z2).

## 5. Angular consequences

Use \(c_0=10^{-16}\), and for \(0<|t|\le c_0\) put \(Q=\lfloor c_0/|t|\rfloor\). The elementary exponential difference inequality along the straight segment between the two logarithms, (Z2), and the quadratic remainder give
\[
 |\widehat\nu_{R,t}(j)-e^{-\sigma^2 R t^2 j^2/2}|
        \le C R |jt|^3 e^{-.1 R t^2 j^2},\qquad 1\le j\le Q .
\]
Here angular coefficients use \(e^{ijx}\). Consequently the sum of these errors divided by j is \(O(R^{-1/2})\) since \(\sum_{j\ge1} j^2e^{-.1 s^2j^2}\ll s^{-3}\) for \(s>0\).

For clarity the elementary arc estimate used here is \(O(B/Q+\sum_{j\le Q}|\widehat\mu(j)-\widehat\nu(j)|/j)\) for arbitrary probability \(\mu\) relative to an angular law \(\nu\) with density bounded by B. To see it, take the supremum D of positive arc excesses (allow both endpoint choices and use complements). Enlarge a nearly maximizing arc by \(C/Q\) at each end. If it becomes the whole circle, \(D\ll B/Q\); otherwise all translates by distances \(\le C/Q\) have excess \(\ge D-O(B/Q)\) up to the supremum error. Other translates have excess \(\ge-D\). The normalized Fejér kernel of degree \(Q-1\) has mass at most \(1/4\) outside that distance for large fixed C by the bound \(O((Qx^2)^{-1})\). Integrating against this kernel and expanding the enlarged indicator by its finite convolution proves the estimate. The wrapped Gaussian has \(B\ll1+1/(\sqrt R|t|)\) by its periodized density. This proves (Z3); at \(t=0\) both laws are the same point mass. Comparing to Haar directly by (Z2) proves (Z4), and a bounded subsequence of \(\sqrt R|t|\) prevents Haar by the lower bound for \(q=1\).

For nonmultiples \(m\le QR\) one has
\[
                  |p_m|\le C N^{-3/5}.
 \tag{Z10}
\]
Indeed (C11) costs \(g_m/N\) with \(g_m=\gcd(N,a_m-1,b_m)\) for \(S^m=\left(\begin{smallmatrix}a_m&2b_m\\b_m&a_m\end{smallmatrix}\right)\), while the absolute exponential series costs \(e^{(6/5)|t|m}\). Since \(S^m=S^R=I\bmod g_m\), also \(S^{\gcd(m,R)}=I\bmod g_m\), and that odd divisor is at most \(R/3\). The odd-Pell identity at the divisor gives \(g_m\le 2h_{\gcd(m,R)}=O(N^{1/3})\), and \(e^{(6/5)c_0 R}\ll N^{1/15}\). For the ordinary spectrum in the supercritical regime apply the arc estimate to Haar with cutoff \(QR\): multiples contribute \(O(e^{-.1Rt^2}/R)\), nonmultiples cost \(O(N^{-3/5}\log(QR))\) by (Z10), negligible since \(Q=O(\sqrt R)\) there.

## 6. Every long band

Take \(Q'=\min(Q,\lfloor N/R\rfloor)\), \(L=Q'R\). For any integer start, the sum of \(|p_m|^2\) over at most L successive integers is bounded by \(2\sum_{|j|<L}|p_j|^2\): center a triangular Fejér window at a middle date, so each weight is \(\ge1/2\). Its sum equals \(\mathbb E e^{ib'(\theta-\theta')}K_L(\theta-\theta')\) for two independent uniform spectral slots and central date \(b'\), and is bounded by its centered-at-zero counterpart by \(K_L\ge0\). Split an arbitrary length H into \(\lceil H/L\rceil\) pieces. By (Z10) the nonmultiples contribute \(O(N^{-1/5})\) in the short sum, and (Z2) bounds the positive multiples by \(O(\min(Q',1/(\sqrt R|t|)))\). This gives
\[
 \frac R H\sum_{m=b+1}^{b+H}|p_m|^2
 \ll (Q')^{-1}\{1+\min(Q',1/(\sqrt R|t|))\}
\]
when \(H\asymp N\), which implies (Z5). Bounded canonical weights and the scaled \(O(R/N)\) CUE reference cost give the analogous vanishing for \(R\Delta/N\).

If \(\kappa=N|t|/\sqrt R\) stays bounded along a subsequence, every positive multiple \(jR\le2N\) has \(j|t|\le2\kappa/\sqrt R\) and \(|p_{jR}|\ge e^{-1.2\kappa^2}\) for all sufficiently large R by (Z2). Summing the multiples in \((N,2N]\), or in a compact positive interval of the canonical weight, proves the claimed converses. This last small-coupling regime is consistent with the prior pinned Abel theorem; the new estimates are uniform over all turns even across the unbounded broadening regime.
