# Two separated pulses: signed cancellation through every occupation histogram at quantum resolution

**BGS-TRACE-645**. Independently reviewed analytic source.

12 December 2026. **Working proof for independent audit** after I, IV, XIV, E = **bgs_20261212_dense_phase_certified_amplification.md**, F = [dense phase sharp information exponent](physical_native_dense_phase_sharp_information_exponent.md), G = **bgs_20261212_dense_phase_all_polynomial_harmonics.md**, N = [dense phase natural support](physical_native_dense_phase_natural_support.md), and the repository's **physical_homoclinic_weights.md** (W7). The result concerns the actual unselected grid-balanced perfect matchings and all discretized Hall constraints, **not** the entire sharp metric perfect-matching event.

## 1. Statement

Fix the actual odd dimensions \(N\to\infty\), \(m\asymp N,\ \tau=10^{-80}\) and all conventions of I. Write \(w=|\beta|/Z_m,\ \zeta=\beta/|\beta|\), and \(x,y\) independent under \(w\). Set \(L=\log m\). Let \(\mathcal Q\) be any translated regular grid of half-open standard squares of side
\[
                              v=m^{-1/2+o(1)}
\]
on the physical torus. Let \(n_Q(x)=\#\{i:F^i x\in Q\}\), and \(n(x)=(n_Q(x))_{Q\in\mathcal Q}\) be the entire occupation histogram. For every fixed \(A>0\), uniformly in integers \(1\le |k|\le N^A\),
\[
 \boxed{\quad
 \sum_{\mathbf n}\left|
       \sum_{x:n(x)=\mathbf n} w(x)\zeta(x)^k
                   \right|
                     \le \exp[-m^{1-o(1)}].
 \quad}
 \tag{O1}
\]
The \(o(1)\) may depend on the side-length sequence but not the grid translate. No Gaussian or continuum approximation of the phase is used. At \(|k|=1\) only F (F7) and the exact finite-\(h\) local sector formula E (E4) are needed, not G. In particular (O1) implies the same bound for the signed pair expectation with \(\zeta(x)^k\), against **any** bounded test of \(n(x),y\), and against tests of both histograms with any nontrivial joint polynomial harmonic.

Here are direct consequences at the true quantum radius \(\delta=m^{-1/2+o(1)}\). Take cell diameter \(\le\delta/10\). Let \(\mathcal B\) be any of:

1. the exact equal-occupation event \(n(x)=n(y)\), giving a genuine perfect matching by within-cell assignment;
2. the event that there is an assignment of all source dates to all target dates such that **every** point of an assigned source cell is within \(\delta\) of its assigned true target position;
3. perfect matching between the two lists at the level of cell counts for any relation on cell pairs, containing same-cell pairs and allowing only pairs with all point distances \(\le\delta\).

These are complete, unselected events. In 2 or 3 there is no restriction on the size of either side of a tested Hall cut. Write \(G_*=G_*(1/2)<1\) as in F. Then
\[
 \Pr(\mathcal B)=\exp[-m^{G_*+o(1)}],\qquad
 \boxed{
 \frac{|\sum_{\mathcal B}\beta(x)\overline{\beta(y)}|}
      {\sum_{\mathcal B}|\beta(x)\beta(y)|}
                          \le\exp[-m^{1-o(1)}].
 }
 \tag{O2}
\]
Indeed the upper probability bound is (XIV1); the lower follows from the equal-histogram event as proved in §5. The signed numerator divided by \(Z_m^2\) satisfies (O1), and the probability denominator is negligible in the exponent of this bound. The same comparison holds for the **outer** relation of cell pairs whose infimal distance is \(\le\delta\), or its one-sided analogue using actual targets: these events are contained in the true perfect-matching event at \(\delta+2\operatorname{diam}Q\), so that the positive upper bound is unchanged. One may take \(v/\delta\to0\) at any subpower rate, including \(e^{-\sqrt{\log m}}\). Thus the inner and outer tests can bracket the actual Hall decision at relative radius resolution \(m^{-o(1)}\to0\). Neither signed order nor an estimate on the shell between the tests is implied by the bracket. All results persist for distinct primitive orbits, by I §1.

The mechanism is that a **mixed** second difference of the real action is nonzero at exactly the distance where each row is insensitive, at grid resolution, to at least one of the two perturbations. Consequently **any** additive twist on the cell labels disappears from this mixed difference, even if each perturbation by itself changes many labels.

## 2. Two binary pulses and their mixed phase

Take the fixed word pair \(u,u'\) of F §3 about a central date, with common endpoints and inducing the bare translation \(d_m=(S^m-I)^{-1}k_0,\ k_0=(0,1)\). The bare direction is \(L_0=S^{-1}\), and \(\mathscr H L_0=F\mathscr H\). Put
\[
 a=L^{2/3}+10|\log(v\sqrt m)|=o(L),\qquad
 T=\left\lceil\frac{\log(|k|N)+4a}{\chi}\right\rceil .
\]
Use two disjoint slots for the two symbols \(u,u'\), now centered at dates 0 and \(T\) within a single long logarithmic cell. A starting word carrying \(u\) at both centers yields four choices \(x^{00},x^{10},x^{01},x^{11}\) of genuine periodic roots in the representative completion of E §3. The superscripts indicate which substitutions have been performed. All estimates here are uniform in this completion. Write \(z=x^{00}\). Call a starting word typical when
\[
 \big|S_I\phi(z)-|I|\chi\big|\le a/4
     \quad\text{for }I=[0,T),\ [0,\lfloor T/2\rfloor),\
                   [\lfloor T/2\rfloor,T).
 \tag{O3}
\]
Here \(S_I\phi\) denotes the sum over the indicated dates. Substitution at either or both centers changes such sums by \(O(1)\) only, by distortion on the remaining bounded number of common intervals. Under the stationary word law the probability of failure of (O3) for any extension tends to zero by the centered exponential moment estimate N §2, since \(a^2/L\to\infty\).

At date 0 the late pulse alone moves \(z\) by a displacement for which
\[
 |B_0(x^{01})-B_0(z)|_{\mathbb R/\mathbb Z}
                      \asymp e^{-S_T^+\phi(z)} .
 \tag{O4}
\]
Here \(B_0\) is precisely the physical homoclinic coordinate of F (F7). We give the lower bound, which is important. In the bare torus the late substitution moves the date-0 position by \(S^T d_m\). Modulo the lattice \(d_m=d_\infty+O(\lambda^{-m})\), \(d_\infty\equiv-P_s k_0\), where \(P_s\) is the stable projection for S. Thus the displacement differs from \(-\lambda^{-T}P_s k_0\) by \(O(\lambda^{T-m})\) before applying \(\mathscr H\). The induced error is exponentially small in m by Hölder conjugacy. The main displacement is along the bare unstable leaf of \(L_0\). For a fixed large integer \(D\), the entire straight segment joining the two bare points remains short through date \(T-D\) and in all negative time; choose D by uniform continuity of \(\mathscr H\) to put the physical images in local unstable plaques throughout. At date \(T-D\) its endpoints have separation bounded above and **below** by fixed positive constants, the latter by compactness and injectivity of the homeomorphism applied to a fixed nonzero translation \(-\lambda^{-D}P_s k_0\). The physical joining arc at date 0 is the unstable plaque segment between its endpoints, not a differentiated conjugacy. All its points have unstable expansion through \(T-D\) comparable to \(e^{S_{T-D}^+\phi(z)}\) by cone distortion, and plaque length and chord length are comparable in the small charts. Integrating along this arc proves the displacement has length comparable to \(e^{-S_T^+\phi(z)}\). The unstable plaque projects bi-Lipschitzly to the q-coordinate and \(\|B_0-q\|_{C^1}\le 10^{25}\cdot10^{-50}\) by (W7); exchanging the time direction just interchanges the two nonvertical bundles. These estimates also apply to the exponentially close true substitution, establishing (O4).

Write \(\Delta z_{ab}=z_{11}z_{00}/(z_{10}z_{01})\) for the mixed ratio of four unit phases. By (G11) applied to the **early** substitution in the two late backgrounds,
\[
 \Delta(\zeta(x^{ab})^k)
   =e\big(kN[B_0(x^{01})-B_0(z)]\big)
      \exp(i k[\Theta_{h_N}(x^{01})-\Theta_{h_N}(z)])
                                    (1+O(e^{-c m})).
 \tag{O5}
\]
The constant \(c_m\) cancels. The extra exponent is \(O(N^{-2+(A+1)\sigma})\) for \(0<\sigma<1/(A+1)\) by (G10), (O3) and the displacement bound, hence negligible here. For fixed k use (F7) instead: its proof gives \(O_k(L/N)\) error, also negligible. By (O3)–(O4) the magnitude of the argument of the first factor in (O5), before reduction, with the short lift, is between \(c e^{-4.25 a}\) and \(C e^{-3.75 a}\). In particular it is nonzero and eventually smaller than 1. We have
\[
             |1-\Delta(\zeta(x^{ab})^k)|\ \ge\ e^{-5a}.
 \tag{O6}
\]
No conditioning on a favorable value of an oscillating angle is needed.

## 3. Every row of the grid record misses at least one pulse

Use the lengths \(B=\lceil2000(A+1)L\rceil,\ r=\lceil10^5(A+1)L\rceil,\ M=\lfloor m/r\rfloor\) and the conditional positive law \(q_i\) of E, G §6 and N §3. Center the first pulse at the middle of a free \(B\)-word; the second, T dates later, is still deep inside that word since \(T=O((A+1)L)\). Let \(I_i\) denote the central interval obtained by omitting both guards of length \(\lceil20(A+1)L\rceil\). We work at the representative completion of cell \(C_i\). If (O3) holds, then
\[
 \begin{array}{ll}
 j\le\lfloor T/2\rfloor:\ &
 d(x^{a'0}_j,x^{a'1}_j)\le C (|k|N)^{-1/2}e^{-1.7a}
                       \quad (a'=0,1),\\
 j\ge\lfloor T/2\rfloor:\ &
 d(x^{0b'}_j,x^{1b'}_j)\le C (|k|N)^{-1/2}e^{-1.7a}
                       \quad (b'=0,1).
 \end{array}
 \tag{O7}
\]
Only dates in this cell are asserted. For the first bound use the common complementary word of the late substitution, from just after the previous copy of its changed word through just before the next copy at T. At date j the backward common part has length \(m-O_A(L)\), and the forward part has \(\phi\)-sum at least that of the last half interval in (O3) minus \(O(1)\); the estimate III (17) with unequal endpoints gives the bound. For the second use the first half interval and reverse the roles. The same argument applies in either background since the other substitution changes partial sums only by \(O(1)\).

Call \(\partial\mathcal Q\) the union of the grid edges. By IV (28), for \(0<w'\le v\)
\[
      \mu\{z:d(z,\partial\mathcal Q)\le w'\}
                               \le C (w'/v)^{d_--1}.
 \tag{O8}
\]
Indeed the boundary strips in each square are covered by \(O(v/w')\) balls of radius \(C w'\), each of mass \(\le C(w'/v)^{d_-}\mu(Q)\), by comparing at radius \(C'v\) at the same centers and using doubling. Sum over squares. Recall \(d_->1.999\).

At any fixed exterior, retain the starting words satisfying the two \(u\) conditions and (O3), and require that at **all four** completions the position in every row of \(I_i\) be at distance more than \(v e^{-a}\) from the grid edges. The \(q_i\)-mass of the original two-word condition is at least \(c>0\) uniformly, by stationary mixing on two fixed cylinders and bounded end bridges to the given exterior, with (E6). The typicality loss is \(o(1)\) by (O3), (E6) and distortion. The central boundary exclusion costs \(o(1)\) as well: the whole \(B\)-cylinder has positions within \(O(5^{-20(A+1)L})=o(ve^{-a})\) there, so (E6), (O8), stationarity and a union over \(O_A(L)\) dates bound the one-completion cost by \(C_A L e^{-(d_--1)a}=o(1)\). Each of the four substitutions on starting words is injective and changes \(q_i\) by at most a constant factor by (E6) and the bounded number of fixed-length edits.

For rows of \(C_i\setminus I_i\) remove fillings in which any such representative position is within \(m^{-12}\) of a grid edge. Call an exterior good at this cell if the removal costs \(q_i\)-mass at most \(1/L\). As in N §3, except with \(\mathbb P_0\)-probability \(O(e^{-c m})\), at least half the cells are good. In detail, the stationary conditional law of the filling given the exterior and cell halo is comparable to \(q_i\), and a bad representative forces a true position to lie within \(2 m^{-12}\) of an edge. By (O8), the union over \(O_A(L)\) rows and Markov, the per-cell failure probability is \(\le m^{-8}\). Apply the disjoint enlarged-cell bound in E §4. For a good exterior the removal on all four members costs only \(O(1/L)\). Hence the surviving starting words have \(q_i\)-mass at least a uniform constant.

The four grid records on \(C_i\) are each **certified at radius zero**: changing the other free words perturbs every position by \(O(5^{-\lfloor r/5\rfloor})\) or less, much smaller than both margins. Moreover on each row the grid index depends on at most one switch bit. Indeed on the first side of (O7) it is independent of the late bit, on the second side it is independent of the early bit, using
\[
        (|k|N)^{-1/2}e^{-1.7a}=o(ve^{-a}).
\]
At exterior rows the two shifts separately have size \(o(m^{-12})\) by the common symbols out to the pulse sites. This proves the asserted property on the whole cell.

## 4. Twists and summation

For arbitrary unit complex numbers \(z_Q\) one per grid square set
\[
              W_z(x)=\prod_{j=0}^{m-1} z_{Q(x_j)}
                     =\prod_Q z_Q^{n_Q(x)} .
\]
We claim the **uniform** bound
\[
      \sup_{|z_Q|=1}
      |\mathbb E_w\,\zeta(x)^k W_z(x)|
                   \le C_A\exp[-c_A (m/L)e^{-10a}].
 \tag{O9}
\]

Use the smooth local angles \(\vartheta_i\) of E (E5) and, as cell label, the vector of grid indices at the dates of \(C_i\). Define the minimal certification radius \(h_i\) for this label as in E §4. At each good cell the four disjointly paired choices of §3 (one quartet per surviving starting word) all have \(h_i=0\). Let \(w_{ab}\) denote the four unit phases \(e^{i\vartheta_i}\) times the cell product of \(z_Q\). The latter products have mixed ratio exactly one because on each row the square depends on at most one bit. The differences of local smooth angles agree with full periodic angle differences up to \(O((1+|k|N)m5^{-r/10})\) by (E4), since the changed symbols are deep in the cell and the outside representative completion is identical. Therefore (O6) implies
\[
              |1-\Delta(w_{ab})|\ge \tfrac12 e^{-5a}.
\]
At least one pair of the four phases has chord distance \(\ge e^{-5a}/4\) by the triangle inequality. All four masses are comparable. Applying the elementary two-term deficit inequality in N §4 to that pair, and paying the others absolutely, saves \(c e^{-10a}\) times the starting-word mass. The quartets are disjoint because the four fixed central choices are distinct and replacing them by \(u,u\) recovers the original word. Thus
\[
 \left|\mathbb E_{q_i}\left[
       e^{i\vartheta_i}\prod_{j\in C_i}z_{Q(x_j)}
                1_{\{h_i=0\}}\right]\right|
   \le (1-c_A e^{-10a})\,\Pr_{q_i}(h_i=0).
 \tag{O10}
\]
It is important to sum the twists *inside* this local expression. It is not a contraction against an arbitrary function of the ordered grid records.

Estimate (E10) still holds. A disagreement at radius \(s-1\) forces a grid-boundary approach at distance \(O(5^{-sr/5})\) by the same common-word argument. At the enlarged word event used in E §5, including the opposite-cell convention for even full cyclic coverage, the stationary probability is now bounded by \(C r(5^{-sr/5}/v)^{d_--1}\le e^{-.2sr}\) by (O8). The disjoint extraction and cyclic positive comparison are unchanged. Expand the smooth factors exactly as in E §6. At a fixed radius pattern and smooth correction choice the untapped good cells each contribute (O10), since the twist is a **product** over cells, and the remaining factors depend only on the touched union. This gives (E11) with \(c_1m^{-a}\) there replaced by \(c_A e^{-10a}\) here, again relative to the exact pattern probability. The summation of E §6 gives (O9).

## 5. Fourier inversion over the effective histograms

By XIV (XIV3), applied at the side length v, the heavy squares \(H=\{Q:\mu(Q)\ge1/m\}\) and the light region \(U=\bigcup_{Q\notin H}Q\) satisfy
\[
             \#H+m\mu(U)\le m^{G_*+o(1)}.
 \tag{O11}
\]
This uses \(v=m^{-1/2+o(1)}\). It is uniform in the translate by the square comparisons in IV (28). Put \(s_m=\lceil m e^{-14a}\rceil\). Except with probability \(\le e^{-c s_m}\), a sampled root has at most \(s_m\) dates in \(U\). To see this enlarge the membership test to the event on a centered radius-\(\lceil 2L\rceil\) word that **some** extension projects into a light square. Its stationary mass is \(\le C\mu(U)\) since the projected diameter of the word is \(o(v)\), and each constant enlargement of a square has mass comparable to its own. More than \(s_m\) such dates allow an extraction of \(j\asymp s_m/L\) disjoint cyclic windows. By the positive disjoint-word bound in E §4, a union bound costs at most
\[
      \binom mj C^{j+1} (C\mu(U))^j
                     \le e^{-c j L}\le e^{-c' s_m},
\]
since \(\log(m/j)=O(a+\log L)=o(L)\) and \(1-G_*>0\). Exponentially small boundary exceptions are harmless.

All remaining histograms number at most \(\exp[O((s_m+\#H)L)]\), by listing the light occupied cells and all the counts, since the entire grid has polynomial size. This log count is \(o((m/L)e^{-10a})\) by \(a\gg\log L,\ a=o(L)\) and (O11). For each individual histogram the restricted signed mass is a Fourier coefficient of the function in (O9), by integrating the independent grid phases with normalized Haar measure. Its modulus obeys the same bound. Sum over these histograms and bound the exceptional ones by their positive mass, proving (O1). No absolute mass was charged at the inversion step to an unbounded number of exceptional histograms.

For the positive lower bound in (O2), the expected number of light dates is \(\le C m\mu(U)\) by the periodic ball upper bound IV (25), so with probability at least \(1/2\) it is \(\le C' m^{G_*+o(1)}\). The number of resulting histograms is only \(\exp[m^{G_*+o(1)}]\) by the same encoding. Two independent roots have identical such histogram with probability at least \(\exp[-m^{G_*+o(1)}]\) by Cauchy–Schwarz. This finishes (O2). For the equal-occupation case the signed sum before taking its modulus is in fact nonnegative, being a sum of squared absolute values over the histogram classes. Nothing here is a bound of \(o(N)\) for the raw coherent contribution.
