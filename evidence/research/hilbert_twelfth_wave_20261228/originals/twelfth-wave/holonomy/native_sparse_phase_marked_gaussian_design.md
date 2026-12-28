# Sparse native coordinate-phase marks suffice for every fixed Gaussian mixed trace moment

**Separate consequence of the actual fixed-order balanced and unbalanced exact total-hop norm-gap theorems.** The literal \(U_N\) and fixed \(\tau=10^{-80}\) are unchanged at every chronological step; the auxiliary experiment inserts independent coordinate phase marks at a vanishing fraction of clocks. This is still a marked-product theorem, not the original unmarked BGS assertion.

## 1. Softening a true two-step orthogonal-monitor gap

Let V be a unitary on a Hilbert space, P an orthogonal projector, R=I-P, and let \(A=P V P\) on ran P. Assume a reducing fixed subspace \(\mathscr I\subset\operatorname{ran}P\) (possibly zero), on which V is identity and on whose orthogonal complement the hard compression satisfies
\[
             \|A^2|_{\operatorname{ran}P\cap\mathscr I^\perp}\|^2
                            \le 1-\Delta,\qquad 0<\Delta\le1.
\]
Let \(0<\varepsilon\le1\), \(s=1-\varepsilon\), \(F=(P+sR)V\), \(\eta=1-s^2=2\varepsilon-\varepsilon^2\ge\varepsilon\). Then
\[
                 \boxed{\quad\|F^3|_{\mathscr I^\perp}\|^2
                                \le1-\eta\Delta/6.\quad}                   \tag{1}
\]
This estimate is linear in both the hard squared-norm gap and the soft mark probability and does not invoke a perturbation whose relative error loses another power of the hard gap.

Indeed for unit \(X\in\mathscr I^\perp\) put \(u_j=F^j X\), \(r_j=R V u_{j-1}\), \(j=1,2,3\) and \(L=1-\|u_3\|^2\). Exact weighted Pythagoras at each step gives
\[
                        L=\eta\sum_{j=1}^3\|r_j\|^2.
\]
Set \(Y=P V X=u_1-sr_1\) in the hard range and still in the reducing complement. Thus \(\|Y\|^2=1-\|r_1\|^2\ge1-L/\eta\). The first hard loss obeys
\[
          \|R VY\|\le\|r_2\|+s\|r_1\|.
\]
Furthermore \(u_2-A Y=s P V r_1+s r_2\), with the two terms in orthogonal P and R ranges. In particular \(\|u_2-A Y\|\le\|r_1\|+\|r_2\|\). The second hard loss is at most \(\|R V A Y\|\le\|r_3\|+\|r_1\|+\|r_2\|\). Squaring these two loss estimates and adding gives
\[
      \|Y\|^2-\|A^2 Y\|^2
          =\|R VY\|^2+\|R V A Y\|^2
          \le 5\sum_{j=1}^3\|r_j\|^2=5L/\eta .
\]
The assumed hard gap makes the left side at least \(\Delta\|Y\|^2\ge\Delta(1-L/\eta)\). Rearranging yields \(L\ge\eta\Delta/(5+\Delta)\ge\eta\Delta/6\), proving (1). The argument holds also when Y is zero, since the same rearrangement uses the valid lower bound even if \(1-L/\eta\le0\). Taking square roots and iterating gives
\[
                       \|F^d|_{\mathscr I^\perp}\|
                         \le e^{-(\varepsilon\Delta/12)\lfloor d/3\rfloor}.
                                                                            \tag{2}
\]
For \(\varepsilon=1\) this is a coarser version of the already available true hard-monitor norm estimate.

## 2. Actual rare independent coordinate marks

For each clock independently let \(B_j\) be Bernoulli of parameter \(\varepsilon_N\in(0,1]\), and \(m_j\) uniform on \(\{0,\ldots,N-1\}\) independent of all choices. Use
\[
          Y_{N,d}^{(\varepsilon)}
            =(Z^{B_{d-1}m_{d-1}} U_N)\cdots(Z^{B_0m_0}U_N),
       \qquad \mathcal Z_{N,d}^{(\varepsilon)}=\operatorname{Tr}Y_{N,d}^{(\varepsilon)}.
\]
The factor is exactly the original U_N whenever \(B_j=0\). For any fixed \(p,q\) with \(p+q\ge1\), the actual representation \(R_{p,q}(Y)=Y^{\otimes p}\otimes\bar Y^{\otimes q}\) has exact uniform coordinate mark projector \(P=P_{p,q}=N^{-1}\sum_{m=0}^{N-1}R_{p,q}(Z)^m\). Thus independent averaging gives the mixed trace moment exactly as the full trace of \(F^d\), where
\[
               F=((1-\varepsilon_N)I+\varepsilon_N P) R_{p,q}(U_N)
                   =(P+(1-\varepsilon_N)(I-P))R_{p,q}(U_N).
\]
No projection onto the hard range after the first step is asserted here. For \(p=q=r\), the fixed space \(\mathscr I\) is the permutation span of dimension \(r!\), with exact identity action and reduction, as in the actual all-fixed-order balanced theorem; the hard squared-loss gap has \(\Delta\ge c_r/(\log N)^2\) for large N. For \(p\ne q\), use the actual unbalanced hard compression theorem with \(\mathscr I=0\) and \(\Delta\ge c_{p,q}>0\). In both cases the projector and fixed space meet the hypotheses of (1). Hence
\[
 \left|\mathbb E(\mathcal Z_{N,d}^{(\varepsilon)})^p
                        \overline{(\mathcal Z_{N,d}^{(\varepsilon)})}^{\,q}
                          -\mathbf 1_{p=q}\,p!\right|
 \le N^{p+q}
       \begin{cases}
           \exp[-c_{p,q}\varepsilon_N \lfloor d/3\rfloor/(\log N)^2],
                       &p=q,\\
           \exp[-c_{p,q}\varepsilon_N \lfloor d/3\rfloor],
                       &p\ne q .
       \end{cases}                                                         \tag{3}
\]
For p=q=0 the equality is exact. The dimension factor is now the full representation dimension, since the softened transfer need not map into ran P. No worse dimension factor arises.

Consequently whenever \(d\,\varepsilon_N/(\log N)^3\to\infty\), all fixed mixed moments converge to those of a standard circular complex Gaussian. Tightness, higher-moment uniform integrability, and normal moment determinacy are exactly as in the already proved unbalanced/marked Gaussian theorem. In particular at Heisenberg clocks \(aN\le d\le bN\), choose \(\varepsilon_N=(\log N)^4/N\) for all sufficiently large N. Then marked factors occur only on a vanishing fraction of steps, with expected count \(d\varepsilon_N=O((\log N)^4)\), yet the trace law is asymptotically standard complex Gaussian throughout the band. If desired, restricting the experiment to at most \(C(\log N)^4\) Bernoulli-selected clocks with any sufficiently large fixed \(C>b\) changes none of the limiting fixed moments: the excluded binomial upper tail is \(e^{-c(\log N)^4}\) by exponential Markov (the mean is at most \(b(\log N)^4\)), and every mixed moment magnitude is bounded by \(N^{p+q}\). Normalization of the conditioned law is \(1+o(1)\). A selected mark may itself equal the identity; this only decreases the actual number of altered factors.

## 3. A consecutive randomized window

There is also a deterministic-placement version. Prescribe any consecutive window of \(\ell=\ell_N\) clocks, independently mark every factor in that window uniformly by \(Z^{m_j}\), and leave every other chronological factor equal to \(U_N\). If \(\ell/(\log N)^3\to\infty\), the exact representation average is a product of the unmarked unitaries on either side of the window and \((P V)^\ell\) inside it. Balanced unmarked collective unitaries fix the Haar permutation span exactly and preserve its complement; the analogous unbalanced representation factors are norm-one unitaries. Thus their insertion does not enlarge the balanced moment error or the unbalanced norm bound from the hard-monitor theorems. Multiplication by the full dimension and taking traces gives (5) of the marked Gaussian theorem also for this experiment, uniformly over window placement, with \(\ell\) in place of d in the error. In particular \(\ell=(\log N)^4=o(N)\) consecutive randomized steps suffice at arbitrary fixed positive Heisenberg clocks. This separate statement need not randomize a positive fraction of the full history and uses no soft-gap estimate.

Both rare-mark results keep the true literal fixed \(U_N\) at every unmarked factor and use only the explicit coordinate-Weyl phase marks at marked factors. They do not assert continuity of trace from a sparse random perturbation to the all-unmarked word, and do not evaluate the original fixed-map canonical statistic or static exterior trace. In particular the unmarked choice itself can remain atypical even in this sparse-mark distribution.
