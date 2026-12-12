# Entire resummation at all four break residues

Registry: **BGS-TRACE-653**. Independently checked internally; no external refereeing.

12 December 2026. Scoped project proof. Inputs: N = **bgs_20261212_dense_phase_natural_run_minimum.md**, R = **bgs_20261212_dense_phase_all_run_signs.md**, F = **bgs_20261212_dense_phase_all_run_fugacity.md**, and H = **bgs_20261212_dense_phase_analytic_run_law.md**. Use F's stopping-cluster proof and H §H2's chronological tilt (H4); the high-rank entropy interpolation H6–H9 is not needed. We give an explicit, nonoptimized factorial saving. No radius averaging, additional symbolic selection, lower bound on arc lengths, or restriction to a chosen permutation enters the observable.

## 1. Statements

Use the true rooted series, fixed literal map, odd \(N\to\infty\), \(m\asymp N\), incidence radius \(\delta=R/\sqrt N\) for **any fixed \(R>0\)**, and exact minimum \(b(E)\) as in N. Write \(U_k,T_k\) for the positive and signed sums on \(b(E)=k\) as in H. Then for \(\eta_0=10^{-8}\),
\[
 \boxed{\qquad U_k\le
            m(C\sqrt m)^k/(k!)^{\eta_0}\qquad (1\le k\le m).\qquad}
                       \tag{E1}
\]
Here and below constants may depend on R and the Heisenberg band. The same estimates are uniform over compact subintervals of \(0<R<\infty\).

For \(h\in\{0,1,2,3\}\) define the polynomial
\[
 \mathscr H_{h,N}(t)=\frac{N^{h/2}}m
        \sum_{\substack{0\le k\le m\\ k\equiv -h\bmod4}}
                 T_k\left(\frac{t\sqrt N}{m}\right)^k.
\]
Thus pairs admitting no perfect matching are excluded. With \(P_z(s)=(1-s)^z-(-s)^z\), and \(F_z(R)\) the affine oriented staircase constants N11 at that radius (replace \(A_a,c_a\) by \(R^2 A_a,R^2 c_a\)), the limiting functions are
\[
 \boxed{\quad
 \mathscr H_h(t)=[v^h]\int_0^1
      \exp\left(\sum_{z=2}^5
               \frac{F_z(R)}z\,P_z(s)\,t^z v^{z-2}\right)ds .
 \quad}                                                        \tag{E2}
\]
Convergence is locally uniform on the **whole complex plane**, hence also for every fixed derivative. In fact for some \(c>0\),
\[
 \sup_{|t|\le c\sqrt{\log m}}
          |\mathscr H_{h,N}(t)-\mathscr H_h(t)|=o(1).
                       \tag{E3}
\]
With distinct primitive orbits omit 1 from \(\mathscr H_0\). With positive instead of signed weights, replace each \(F_z(R)\) by its positive cell volume, i.e. set the oscillatory integrand to one. No nonvanishing of a signed coefficient is needed.

In particular with \(w=F_2(R)t^2/2\), \(S_j(w)=\int_0^1 u^{j-1}\cosh(wu)\,du\), the h=0,1 limits are \(\sinh(w)/w\) and \((F_3(R)t^3/12)(S_1(w)+3S_3(w))\), respectively. Formula (E2) includes the two higher profiles, not just the dominant even contribution. Entire convergence does **not** mean evaluation of the weight-one sum: that requires \(t=m/\sqrt N\), far outside (E3). No statement is made about the remaining unselected trace.

## 2. Small ranks and the two one-sided expansion costs

Put \(L=\log m\) and \(\Phi_i=S_{\ell_i}\phi(x_{a_i})\) on each maximal matched string. We take unions over actual alignments with k strings; all upper bounds can overcount, except where we explicitly count distinct target roots. By F3, \(|\beta(x)\beta(y)|\le C^k e^{-S_m\phi(x)}\), even for large k.

For \(k\le m^{.4}\), F4 gives the bound
\[
 \frac{U_k}{m m^{k/2}}\le
 C^k\sum_{t,r}\frac{(kL)^t}{r!}
       m^{-\max(k/2-r,t/2)}+O(e^{-c'm}).
                       \tag{E4}
\]
Here r denotes cycle count and t the number of gaps shorter than \(C_0 L\). The proof of F4 holds unchanged up to this range, since \(kL\ll m\), the layouts still number \(\exp(o(m))\), and the positive area comparison needs no growing additive error. In particular, use
\(\max(k/2-r,t/2)\ge (k/2-r)/10+.45t\).
The t sum is bounded for large m. When \(r<k/4\) the power costs at most \(m^{-k/40}\), and otherwise keep \(1/\lfloor k/4\rfloor!\). This proves (E1) here. We will also use the stronger
\[
 \frac{U_k}{m m^{k/2}}\le C^k/\lfloor k/2\rfloor!
                  \qquad (1\le k\le m^{1/4}).                 \tag{E5}
\]
Indeed \(1/r!\le k^{k/2-r}/\lfloor k/2\rfloor!\); the new powers satisfy
\(k^{k/2-r+t}\le m^{(3/4)\max(k/2-r,t/2)}\).
The extra \(L^t\) is absorbed, and the sum of polynomially many index terms costs at most \(C^k\).

Henceforth \(k\ge m^{.4}\). Write
\[
 \alpha=\log k/L,\quad
 D_-=\sum_i(L/2-\Phi_i)_+,\qquad
 D_+=\sum_i(\min(L,\Phi_i)-L/2)_+.
\]
First, for any fixed \(a>0\), alignments with \(D_-\ge a kL\) cost at most
\[
                      m(C\sqrt m)^k m^{-a k/4}.              \tag{E6}
\]
Indeed in F use the threshold \(R_0=L/2\), with any fixed factors in the physical radius absorbed by the stopping margins and the constants. The target slack of F5 then satisfies
\(\sum_i b'_i\ge D_--Ck\)
by (F3) and the floor definitions, since \(D_-\) is entirely on the short arcs. From the slack \(e^{-\sum b'_i/2}\) of F6 extract \(e^{-D_-/4+Ck}\); the remaining quarter still sums as two geometric products via (F5). All other factors in F10 are unchanged. If no string is long, the same gain is immediate from the total expansion bound and F3.4. One may always choose a witness having the indicated deficit for pairs in this subunion.

Second, put \(B=\#\{i:\Phi_i\ge L\}\), \(s=k-B\). For each fixed choice of the counts, with \(D_-\le a kL,\ D_+\ge u\), the positive sum satisfies
\[
 \frac{U_{\rm part}}{m m^{k/2}}
 \le m^C C^k L^k
       m^{-(1-\alpha)s+(1-\alpha)k/2+ak}\,e^{-u}.
                       \tag{E7}
\]
Indeed there are at most \(C^k m^C (CL)^s m^B/B!\) layouts: specify the s shorter time lengths, each \(O(L)\), and compose the remaining lengths, allowing arbitrary positions of the shorter ones. At r cycles there are at most \(2^k k!/r!\) permutations. Apply H4 at \(T=L\), using
\(\sum\min(L,\Phi_i)=kL/2+D_+-D_-\).
Now \(k!/B!\le k^s,\ m^r/r!\le e^k(m/k)^r,\ r\le k/2\). Include the target origin and sum over r. This yields (E7) and does not require fixing the exact \(\Phi_i\)'s on an orbit. In particular one can always take \(u=BL/2\).

Fix
\[
                       a=10^{-7},\qquad e=10^{-6}.
\]
By (E6) assume \(D_-<a kL\). If \(.4\le\alpha\le1-e\), take \(u=BL/2\) in (E7). The resulting exponent of m apart from \(ak\) is
\[
                  -\alpha B/2-(1-\alpha)s/2\le -e k/2 .
\]
The polynomial and \(L^k\) factors are \(m^{o(k)}\). If \(1-e<\alpha\le1\) and \(D_+\ge2e kL\), (E7) also saves at least \(m^{-e k}\) for large m after these costs. It remains to treat
\[
 \alpha>1-e,\qquad D_-<a kL,\qquad D_+<2e kL.                 \tag{E8}
\]


## 3. The dense-rank endpoint: a source degree certificate

In (E8), fewer than \(10^{-6}k\) strings have \(\Phi_i<.2L\), by \(D_-<akL\). All other starting dates are pairwise separated in cyclic time by at least \(.2L/\log6>.11L\), since each such starting date supplies its own following interval.

Call a source date crowded when more than \(m^{.3}\) source dates (including itself) are within distance \(m^{-.4}\) of it. Call x exceptional at k when **some** collection of at least \(.1k\) pairwise \(.11L\)-separated source dates are crowded. This is defined independently of every cut layout and target. Then
\[
          \sum_{x\ \mathrm{exceptional}}e^{-S_m\phi(x)}
                                 \le m^{-8\cdot10^{-5}k}.       \tag{E9}
\]
To prove this, partition the torus in ordinary coordinates into comparable half-open squares of side \(\asymp m^{-.4}\). A crowding ball meets a bounded number of squares; one must have occupancy \(\ge c m^{.3}\). Thus every crowded date belongs to a union of at most \(C m^{.7}\) squares, namely those with that occupancy and their bounded neighbors. The number of possible unions is \(\exp(O(m^{.7}L))\). For each fixed union the area, even after an enlargement by \(O(m^{-.4})\), is at most \(C m^{-.1}\).

Of the \(.1k\) separated dates retain \(j=\lfloor k/1000\rfloor\) whose centered word windows of radius \(\lceil2L\rceil\) are disjoint. Greedy selection works since an arc of length \(8L+O(1)\) contains at most 80 of these dates for large m. By F3.1 each such word admitting a projection in the union has its entire projected center set inside the enlargement: \(O(5^{-2L})\ll m^{-.4}\). Summing all these stationary word probabilities costs at most \(C m^{-.1}\) by the area pushforward. Use F3.3 for the j disjoint intervals with a seam between windows, paying at most \(m C^{j+1}\); this handles every periodic boundary code with no additive error. The number of candidate j-sets of times is at most
\(\binom mj\le\exp((e L+O(1))j)\)
because \(k\ge m^{1-e}\) (here e denotes the small constant in §2). Summing gives a log bound
\[
             -(.1-e+o(1))jL\le -8\cdot10^{-5}kL,
\]
proving (E9).

For every nonexceptional x and any layout satisfying (E8), at most \(.101k\) of its starting dates are crowded. By H3 a cut can be sent by the cut permutation only to a position at distance \(\le C/\sqrt m<m^{-.4}\). Thus the number of candidate permutations for any cut set is at most \(m^{.101k+.3k}\), by ignoring injectivity and charging m choices per crowded date and \(m^{.3}\) per other. The cut sets cost at most \(\binom mk\le m^{(e+o(1))k}\). There are m target origins and at most one y per completed alignment. The total number of targets is therefore at most \(m^{.41k}\) per source. Use F3 and the bounded total source area weight, proving more than required.

For exceptional sources do **not** count cut permutations. By (E8) the number B of strings with \(\Phi_i\ge L\) is at most \(4e k\). Describe only these very long strings by their source and target starts and their temporal lengths, with at most \(m^{3B}\) choices for an ordered list, allowing overcounting. On all their target dates positions are prescribed to tolerance \(\delta\). The uncovered target times split into at most \(B+1\) ordinary intervals, splitting at the period seam if needed. Their **total** expansion satisfies
\[
       \sum_{\rm uncovered}\phi(y_j)
          \le \sum_{i:\Phi_i<L}\Phi_i+Ck\delta
          \le (.5+2e)kL+Ck .
\]
This uses the aligned expansion bound F3 even though these remaining strings have not been specified. Record the integer parts of the expansion totals on those intervals at cost \((Cm)^{B+1}\). For each list respecting the total bound, encode the remaining intervals independently by small Markov words. By F3.4 there are at most \(C^{k+1}\exp((.5+2e)kL)\) choices, including the unit rounding losses. At every target time the prescription is now within a fixed expansivity tolerance, so a code determines at most one periodic y. This argument also works at \(B=0\) with just one full-period word. Including the long-string lists and summing B gives at most
\[
                       m^{(.5+18e+o(1))k}
\]
distinct targets per exceptional source. Here \(18e=2e+4(4e)\). The loss is absorbed by (E9), which saves \(80e\) in this exponent even before \(C^k\). This proves (E1): the smallest power saving for \(k\ge m^{.4}\) above was \(a/4>10^{-8}\), and \(k!\le m^k\). The argument uses neither an adaptive summation over short gap lengths in H4 nor any regular-target assumption.

## 4. Additive low-rank control, and the growing disk

For clarity, use the **additive** content of N and R before dividing by a nonzero signed leading coefficient. Let \(k\ge3,\ h\equiv-k\bmod4\) with \(0\le h\le3\), \(d=(k-h)/2\), and
\[
 B_{d,h}(R)=
 \sum_{\sum n_z=d,\ \sum(z-2)n_z=h}
  \left(\prod_{z=2}^5\frac{(F_z(R)/z)^{n_z}}{n_z!}\right)
                   \int_0^1 \prod_{z=2}^5 P_z(s)^{n_z}\,ds .
\]
For \(3\le k\le c_0L\) those estimates give
\[
 \left|
      \frac{N^{h/2}}{m}\left(\frac{\sqrt N}{m}\right)^k T_k
          -\frac{(m)_k}{m^k} B_{d,h}(R)
 \right|\le \frac{C^k L^C}{\lfloor k/2\rfloor!\sqrt m}.          \tag{E10}
\]
Indeed take the comparison scale \(m\binom mk P_d^\# m^{-(k-d)}\) of R §2 with \(P_d^\#=(2d)!/(2^d d!)\), **not** the potentially vanishing signed coefficient. N8 costs at most \(C^k(k+L+1)^{C(1+D)}m^{-D}\) times this scale for each defect \(D\ge1\); these sum to at most \(C^k L^C/m\). N9 uses \(m^{10}\) instead of \(m^6\) and arbitrarily large fixed collar constant. All retained profiles have cycle sizes at most 5 and count at most \((k+1)^C P_d^\#\). The \(O(k^2 L/m)\) lost spanning layouts and the \(O(C^k k/\sqrt m)\) local integration errors (N12–N13) therefore have the indicated additive size. The same arguments use any fixed R: scale the coordinates by \(\delta=R/\sqrt N\) in the same chart, giving \(R^2 c_a\) in the Jacobian coefficient and \(R^2 A_a\) in the phase. Wall widths and cubic phase errors are still \(O_R(m^{-1/2})\); no estimate depends on the signs of the resulting integrals. R §2's minimality and the N10 canonical rule use the actual radius. For positive weights discard the phase in N12, retaining the same modulus and wall estimates. All exponentially small coding and primitive exceptions are harmless in this range.

Finally \(k-d=(k+h)/2\). Multiplying the comparison scale by \(N^{(k+h)/2}m^{-k-1}\) gives at most \(C^k/\lfloor k/2\rfloor!\), since \(P_d^\#/k!\le 1/d!\) and \(\lfloor k/2\rfloor-d\le1\). This proves (E10). The connected permutation count of R §2 supplies exactly the factor \(B_{d,h}\) displayed. Also
\[
 |B_{d,h}(R)|\le C^k/\lfloor k/2\rfloor!,\qquad
  1-(m)_k/m^k=O(k^2/m)
\]
by the same profile bound. At \(k=0\) the normalized error is \(O(m^{-1})+O(e^{-c'm})\) by area pressure and G (5), using \(m\asymp N\), or zero on restricting to distinct primitive orbits; \(k=1,2\) are impossible.

The power series of (E2) now has exactly the required coefficients. The integral vanishes if there are an odd number of even z-cycles by \(s\mapsto1-s\); having an even number is equivalent to \(k+h=2\sum_z(z-1)n_z\equiv0\bmod4\). The coefficients for k=1,2 are zero also in (E2). Up to \(c_0 L\) the sum of the additive errors at t is at most
\[
                  m^{-1/2}L^{C'}(1+|t|)\exp(C'|t|^2).
\]
For \(c_0L< k\le m^{1/4}\), (E5) bounds the individual terms even after projection by \(m^{3/2} C^{k+1}|t|^k/\lfloor k/2\rfloor!\), up to a fixed factor; the limiting series obeys this bound without \(m^{3/2}\). For \(|t|\le c\sqrt L\), Stirling bounds make this tail \(O(m^{-2})\) by taking c small relative to \(c_0\) and C. For \(k>m^{1/4}\) use (E1): \((k!)^{\eta_0/k}\gg m^{\eta_0/4}\) dominates every fixed power of L, giving smaller tails. This proves (E3), and for \(|t|\le o(\sqrt L)\) the absolute approximation error is \(O(m^{-1/2+o(1)})\). Cauchy on a smaller disk gives the same bound for each fixed derivative. These estimates do not take any limit in the perturbation strength.
