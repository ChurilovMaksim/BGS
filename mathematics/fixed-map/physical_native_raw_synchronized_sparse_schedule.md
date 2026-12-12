# A polylogarithmic observation window suffices for the raw diagonal law

12 December 2026. **Working theorem for independent audit.** Use the physical model and notation of **raw_synchronized_analytic** (R), its squarefree transfer R2–R3, the escape estimate in **raw_synchronized_weyl_escape** (E), and the local probe argument D3–D4 of **raw_synchronized_diagonal** (D). This is at the original fixed \(\tau=10^{-80}\), \(N\to\infty\) odd, \(m\asymp N\). The observation is a genuine product weight; damping is not removed from the selected dates.

## P1. Sparse schedules

Choose physical masks satisfying R1 with common analytic bounds and damping constant, **only at dates \(j\in J\)**; at all other dates use the identity, with no penalty. Suppose \(s=|J|=o(N)\). Given a fixed bare Wiener test D, put
\[
 {\cal S}_J(D)=\sum_{X,Y\in Z_m}\beta(HX)\overline{\beta(HY)}D(X,Y)
          \prod_{j\in J}a_j(F^jHX,F^jHY).
\]
There is a fixed constant C depending only on the mask bounds and clock band such that **one contiguous window of \(\lceil C\log^2 N\rceil\) retained dates suffices**, anywhere on the clock. In particular J may consist of that window alone. Then
\[
 \boxed{\displaystyle
 {\cal S}_J(1)=1+O(s/N+N^{-2}),\qquad
 {\cal S}_J(D)\longrightarrow \int D(H^{-1}z,H^{-1}z)\,dz .}         \tag{P1}
\]
The distinct-primitive-orbit subtotal is \(o(1)\) in either statement, and the total on all unequal rooted pairs is \(o(1)\). The D assertion is uniform on compact subsets of the bare Wiener algebra. No real-valuedness or flat-gradient condition beyond R1 is needed. The main term is the literal coincident-root diagonal, not a new saddle contribution. For \(D=1\) the result is unchanged under any relative cyclic offset, with coincidence understood after that shift.

Here is a more general sufficient schedule. Put
\[
 \Lambda=\lambda e^{10^4\tau}<6,\qquad b=\lceil C_0\log N\rceil .
\]
Take B pairwise disjoint clock intervals, each of length between b and \(2b\) **steps**, whose first and last dates are retained and whose successive retained dates have gaps at most an integer \(L\ge1\). Assume
\[
                          B\ge C_1\Lambda^L\log N .                 \tag{P2}
\]
The same assertions hold. For example, a row of observations with gap \(L=\lceil a\log N\rceil\) for any fixed \(0<a<1/\log\Lambda\) can use \(O(\Lambda^L\log^2 N/L)\) observations in a window of length \(O(\Lambda^L\log^2 N)\); choose the endpoints of the blocks among observed dates. The single-window assertion follows by taking \(L=1\). Both conditions use only a vanishing fraction of all dates. For R3's strictly positive cosine mask the absolute mass has the **full undamped exponential rate** \(\exp(2Pm+o(m))\), by the pointwise lower factor \((1-2\epsilon)^s=\exp(-o(m))\) and I §1 of the global assignment notes, also on distinct primitive orbits. None of this estimates the unweighted residual.

## P2. Smoothed escape and exact chord growth

Use the anti-Wick frame of R throughout. We give details of the refinement of E needed to avoid a third logarithm in the general complex case. In E2's notation let \(H_0(\rho)=\log(1+r(\rho)^2)\), \(r^2=\rho_q^2+\rho_p^2/2\), \(u_\pm=\rho_q\pm\rho_p/\sqrt2\), and use the centered character-shifted representatives. Choose a Lipschitz angular cutoff equal to 0 when \(|u_+|\le |u_-|/2\), equal to 1 when \(|u_+|\ge3|u_-|/2\), and between 0 and 1 otherwise. One may interpolate linearly in \(|u_+|/(|u_+|+|u_-|)\) on the intervening sector. Multiply by a radial cutoff equal to 1 for \(|\rho|\le N/4\) and 0 for \(|\rho|\ge N/3\), linear in between. Denote the product by \(\chi\) and set
\[
 G=(2\chi-1)H_0,\qquad G(0)=0,\qquad E_G(v)=\langle v,Gv\rangle .
\]
The multiplier is periodic on the square frequency torus of side N because \(\chi\) vanishes near its boundary. It has local Lipschitz bound \(C\log(2+r)/(1+r)\), also across the seam, by the distance-to-lattice expression for r, the angular derivative \(O(1/r)\) and the radial cutoff. In particular for every frequency shift n taken modulo N,
\[
 |G(\rho+n)-G(\rho)|\le C |n|,
 \qquad
 |G(\rho+n)-G(\rho)|\le C |n|\log N/(1+|\rho|)                 \tag{P3}
\]
for nonzero integer n. Use the local bound for \(|n|<|\rho|/2\) and the trivial bound for larger shifts in the second inequality.

With \(P_s\) selecting \(|\rho|<1/4\), the escape inequality becomes
\[
 E_G({\cal V}v)-E_G(v)
 \ge .02\|(I-P_s)v\|^2-10^{-67}\|v\|^2
          -10\log N\,\|P_{|\rho|>N/50}v\|^2 .                      \tag{P4}
\]
Indeed compare the kick input to the hard inner cone \(U'=\{|u_+|\ge2|u_-|,\ |\rho|\le N/5\}\) as in E2. The output region \(U_1=\{|u_+|\ge3|u_-|/2,\ |\rho|\le N/4\}\) lies in \(\{\chi=1\}\). A path of k shifts between \(x\in U'\) and \(U_1^c\) has \(k\ge r(x)/200\): otherwise total displacement is below \(r(x)/20\), smaller than both margins, since \(|u_+|-1.5|u_-|\ge\sqrt{8/5}\,r(x)/4\) there. Thus E5 holds with \(U^c\) replaced by \(U_1^c\), the summands bounded by \(400k(6\cdot10^5\tau)^k\). Use \(G\ge(2P_{U_1}-I)H_0\) for the kick output. For the bare step an input \(|\rho|\le N/50\) with \(\chi>0\) expands r by at least \(\lambda/\sqrt5\) and maps to \(U'\). If the output is outside \(U'\), r contracts by at least the inverse factor and the input has \(\chi=0\). The remaining case has \(\chi=0\) and maps into \(U'\). These are the three sign cases of E2 with the same .02 margin.

Measure chord size by \(M(v)=\|r v\|/N\). One has the exact two-sided growth bounds
\[
            M({\cal V}v)\le\Lambda M(v),\qquad
            M({\cal V}^{-1}v)\le\Lambda M(v) .                     \tag{P5}
\]
For the bare step use its eigenforms \(u_\pm\) and the fact that reducing the output modulo N cannot increase r. For the kick generator D including time, the absolute multiplier in E3 is at most \(2\pi\tau |g_n|\,|n|\,\sqrt2\min(r,r')\) for a shift from \(\rho\) to \(\rho'\); the same bound using the output follows by skew-Hermiticity or directly by the sine formula. Since \(|r'-r|\le10\), multiplying by \(|r'^2-r^2|\) bounds the absolute commutator entry with \(r^2\) by \(2\pi\tau |g_n|\cdot10\sqrt2\cdot20\,rr'\). Cauchy–Schwarz on each shift and \(\sum|g_n|\le6/5\) give
\(\left|\partial_t\|r e^{tD}v\|^2\right|\le10^4\tau\|r e^{tD}v\|^2\)
for \(|t|\le1\). Integration proves (P5), including at a zero-frequency component.

## P3. A fixed deficit for complex masks

For a retained two-copy test put \(A=A_j,\ \ell=\|v\|^2-\|Av\|^2\), \(\|v\|\le1\). R12–R13 give \(M(v)^2+M(Av)^2+\|(I-A)v\|^2\le C\ell\). The smoothed escape improves the mask cost to
\[
          E_G(Av)-E_G(v)\ge -C\log N\,\ell-C\log N/N .             \tag{P6}
\]
For the real part, \(0\le1-\Re a\le C V_0\), since its maximum is on the diagonal and second derivatives are uniformly bounded. The frame Cauchy–Schwarz argument of E3 applies because the diagonal test in R12 commutes with G. The squared norm of the defect is already \(O(\ell)\). The imaginary part of the cross term is bounded by the commutator norm \(\|[G,A(\Im a)]\|\).

To bound this commutator, a Fourier pair \(n,p\) in the mask acts as \(W_n(\cdot)W_p\) with R5's smoothing, sending \(\rho\to\rho+n+p\). The reduction to the window has a unit factor depending on \(\rho\) and \(n+p\) only. Before that reduction the phase times the smoothing differs from 1 by at most
\[
      C(1+|n|+|p|)^2(1+|\rho|)/N
\]
by the Weyl bracket. At each fixed total shift the coefficients with these phases and smoothing replaced by 1 sum to zero since \(\Im a(z,z)=0\). Multiply the difference by (P3) and sum the bounded weighted Fourier tails. Each shift, with arbitrary bounded multipliers, has norm at most the multiplier supremum. This proves the \(O(\log N/N)\) commutator and (P6) uniformly at unequal characters.

We also require a single-root version. Here v is a one-copy vector, \(\ell=\|v\|^2-\|A v\|^2\), \(w=vv^*,\ \widetilde w=(Av)(Av)^*\). Use one-root tests \(a(z,y)\) or their reversed slices, so the mask equals 1 at y. As in E4,
\[
 M(w)^2+M(\widetilde w)^2+\|\widetilde w-w\|^2\le C\ell .
\]
On the equal-fibre Hilbert–Schmidt space, \(\widetilde w\) is the image of w under the tensor frame mask \(a(z,y)\overline{a(z',y)}\). Its real part differs from 1 by at most \(C(V_0(z,y)+V_0(z',y))\) since it attains its maximum 1 at \((y,y)\). Denote the frame quantization of this last sum by T. Then \(\langle w,Tw\rangle\le C\ell\) and
\[
              \langle Gw,TGw\rangle^{1/2}
                    \le C\log N\sqrt\ell+C .
\]
Indeed T is a bounded positive linear combination of the identity and squares \((I-\zeta W_n)^*(I-\zeta W_n)\) acting on either copy, with \(|\zeta|=1,\ n\) a unit coordinate frequency (or their conjugate counterparts). This follows by writing each cosine in \(V_0\) using the smoothed Fourier mode and retaining the nonnegative constant correction. These unit shifts have bounded commutator with G by the first part of (P3). Apply the triangle inequality to the vector of square-root factors of T. The real cross term in the energy change therefore costs \(C(\log N\,\ell+\sqrt\ell)\) by frame Cauchy–Schwarz.

For the imaginary part let U be the operator of the imaginary part of that tensor mask. In the equal-character basis each coefficient of w has modulus \(\le1/\sqrt N\), since it is \(N^{-1/2}\langle v,W_\rho^*v\rangle\). Its norm below \(|\rho|\le N^{1/4}\) is thus \(O(N^{-1/4})\); \([G,U]\) has uniformly bounded norm there by the first part of (P3) and the Fourier tails. On the remaining input use the second part of (P3) directly to bound this commutator by \(O(N^{-1/4}\log N)\). Consequently
\[
 E_G(\widetilde w)-E_G(w)
       \ge -C(\log N\,\ell+\sqrt\ell+N^{-1/4}\log N).                \tag{P7}
\]
All one-copy estimates concern these slices with their specified unit value, as suffices for primitive-orbit deletion.

## P4. Gapped blocks

Use a b- to \(2b\)-step block of (P2). Suppose two orthonormal input vectors span a subspace transported with minimum singular ratio at least \(1-\delta\) in two copies, or one unit input has final norm at least \(1-\delta\) in one copy. Let \(w_j\) denote the actual pre-mask state in the first argument, or the doubled state \(v_jv_j^*\) in the second; let \(\widetilde w_j\) denote the corresponding post-mask state (identical if absent). The total loss \(\sum_{j\in J}\ell_j\) is at most \(2\delta\) per trajectory in either convention, using the one-copy loss before doubling. The post-mask mass outside \(P_s\), summed over the two trajectories in the first case or taken for the pure state in the second, is \(\ge.9\) for every date if \(\delta\) is sufficiently small and N large, exactly as in E3–E4.

Between consecutive retained dates \(t<t'\), the dynamics is unitary. Thus (P5) gives for \(t<j<t'\)
\[
 M(w_j)^2\le C\min\{\Lambda^{2(j-t)}\ell_t,\,
                       \Lambda^{2(t'-j)}\ell_{t'}\}.
\]
Sum the first bound to the midpoint and the second after it. Including the retained dates themselves gives
\[
       \sum_j \|P_{|\rho|>N/50}\widetilde w_j\|^2
                  \le C\sum_j M(\widetilde w_j)^2
                  \le C\Lambda^L\delta                         \tag{P8}
\]
per trajectory. The first and last dates were required retained precisely to avoid any uncontrolled end. Summing (P4) on the post-mask vectors, with (P6) or (P7) at retained dates, now forces
\[
            12\log N \ge .01 b-C\log N\,\Lambda^L\delta
                                 -C\sqrt{b\delta}-o(1).
\]
Choose \(C_0\) sufficiently large, then \(c>0\) sufficiently small. Taking \(\delta=c\Lambda^{-L}\) gives a contradiction. Thus the second singular value for two copies and the first for a single slice are at most \(1-c\Lambda^{-L}\). This also yields \(1-c'\) in a fully retained logarithmic block, **for complex masks**.

## P5. Few retained dates make the squarefree correction small

In the squarefree construction R3 include variables only at the s retained dates. Then at any fixed norm weight \(t>1\),
\[
             \|{\cal M}^{-1}-1\|_t\le C_t(sh+e^{-c m}),\qquad
                          h=(2\pi N)^{-1}.                         \tag{P9}
\]
For clarity, in this section \(s=|J|\), not R's \(\sqrt h\). Compare R3's normalized cyclic line sections \(E'_j(\varepsilon)\) and \(E'_j(0)\). In the sequence norm \(\sum_j\|\cdot\|_t\) their difference costs \(O_t(s\sqrt h)\). Indeed the linear recurrence inverse is uniformly bounded also in this sequence norm by summability of the consecutive complement products. Subtracting the two graph recurrences, the remainder is Lipschitz \(O_t(\sqrt h)\) in the sections on their common small ball, and the direct operator perturbations cost \(O_t(\sqrt h)\) only at retained dates. Apply the inverse and absorb the Lipschitz term. In the scalar recurrence the direct term costs \(O_t(h)\) at retained dates by reflection oddness and the \(O_t(\sqrt h)\) section perturbation from the unperturbed line. The section-difference cost at each date is bounded by \(C_t\sqrt h\|E'_j(\varepsilon)-E'_j(0)\|_t\), since the unperturbed left line kills the complement. Thus the total log-scalar difference costs \(O_t(sh)\); both trace residuals cost \(O_t(e^{-cm})\) by R3. Exponentiation proves (P9). This proof uses no classification of the second-order defects.

With at most \(B/2\) deleted tests, at least \(B/2\) of the prescribed blocks remain intact. Thus the first singular value of a one-root retained product and the second singular value of a two-root product are bounded by \(e^{-c B\Lambda^{-L}}\), by P4, contraction on all other factors and the second exterior norm argument of E5. In particular for any character pair the two-copy trace is bounded by \(1+N^2e^{-cB\Lambda^{-L}}\). Increasing \(C_1\) in (P2) makes \(N^2e^{-cB\Lambda^{-L}}\) and the tail \(N^2 2^{-B/2}\) at most \(N^{-A}\) for any prescribed fixed A, with room for any **fixed** number of extra omissions. Thus R11, with S restricted to subsets of J, gives a uniform \(C\|D\|_{\mathcal A_m}\) bound on the physical two-root sum. In fact by (P9)
\[
 \left|{\cal S}_J(D)-\sum B_J D\right|
                    \le C\|D\|_{\mathcal A_m}(s/N+N^{-2}),          \tag{P10}
\]
taking \(A\ge3\); here \(B_J\) is the exact anti-Wick inserted coefficient of R6. The same boundedness argument permits removing up to \(B/4\) masks from the physical product by reserving \(B/4\) for inversion, with the trivial \(CN^2\) bound if more dates are removed. In one copy the entire sum against arbitrary Wiener tests costs \(O(N^{-A})\) with \(C_1\) chosen accordingly.

## P6. Evaluating the surviving line

At zero character \(e_0=I/\sqrt N\) is fixed by the unmasked two-copy step. Both \(A_j e_0-e_0\) and \(A_j^* e_0-e_0\) have norm \(O(1/N)\) by the Fourier formula and \(a_j(z,z)=1\), since the Weyl product phase and R5 smoothing differ from 1 by \(O((1+|n|+|p|)^2/N)\). Thus for the full product T, \(T e_0=e_0+O(s/N)\), also for \(T^*\). Together with \(s_2(T)\le e^{-cB\Lambda^{-L}}\), this gives
\[
           \|T-|e_0\rangle\langle e_0|\|_1
                    \le C(s/N+N^2e^{-cB\Lambda^{-L}}).
\]
Indeed in the block decomposition along \(e_0\) both off-diagonal blocks have norm \(O(s/N)\); deleting them changes singular values by at most that amount. Since the scalar entry has modulus near one, the complementary block has operator norm \(O(s/N+s_2(T))\). Drop all but the top singular value in trace norm and bound the remaining rank-at-most-two difference by operator norm. Equations R6 and (P10) now give the first assertion of (P1).

The same line estimate holds on the complementary arc outside a fixed probe window, since a fixed number of missing dates can destroy only a fixed number of the disjoint blocks. Thus D3–D4 apply to a fixed bare Wiener test at any chosen date: first insert fixed physical trigonometric probes in a bounded window at cost \(o(1)\), then replace the complementary arc by the rank-one line, giving the indicated diagonal integral. In D7's squarefree error bound use the \(B/4\) omission allowance from P5 in place of \(m/(5b)\); the additional tail still costs at most \(C N^2 2^{-B/4}=o(1)\) by increasing \(C_1\). The fixed-probe density argument in D4 is independent of the mask schedule. This proves the D assertion of (P1), including compact-family uniformity.

For removal of imprimitive pairs use the one-root bound in P5 on both slices and the bounded absolute mass of the other imprimitive population. For the intersection use E5's disjoint-window proof at half period, now choosing observation dates only from J. A subset of size at least \(s/2\) survives projection to the half clock; keep one representative per projected date. Greedy fixed-length selection leaves \(\gg s\) disjoint tests, with the same stationary probability and Gibbs concatenation estimates. For unequal primitive rotations use R7's paired-window proof restricted to J, again with \(\gg s\) disjoint tests uniformly in the nonzero shift. Since \(s\gg B b/L\gg\log^2 N\), the resulting \(O(m e^{-c s})\) tends to zero. The diagonal itself agrees with the right side of (P1) up to \(o(1)\) by D7. This proves the claimed restrictions.
