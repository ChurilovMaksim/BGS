# One shared Gaussian erasure time at separated critical clocks

**BGS-TRACE-431 (scoped).**

Use the true physical map, continuous area labels, and one actual nearest-grid tent copy from [the one-clock prediction theorem](physical_edge_predictive_gaussian_cutoff.md). All times are chosen before the experiment. Fix a **finite** \(k\) and fixed distinct reals \(t_1<\cdots<t_k\); put \(b=\tfrac12\log N,\ j_0=b/h,\ w=(\sigma/h)\sqrt{j_0}\), and \(j_i=\lfloor j_0+t_iw\rfloor\). The literal physical \(\sigma>0\) is fixed first. Consequently every pair of distinct chosen clocks separates by a number of discrete physical iterates tending to infinity. Write \(Y_i=F^{j_i}x\).

For any fixed finite deterministic Borel partition \(B_{i,a}\) at clock \(i\), with all masses \(s_{i,a}>0\), the conditional quantum experiments given the target word \(\mathbf a=(a_i)\) are asymptotically equivalent in **both directions** to this one classical experiment:
1. Draw \(Z\sim N(0,1)\) independently of the input word.
2. Output the true label \(a_i\) for each \(t_i<Z\), and \(\perp\) for every \(t_i\ge Z\).

Thus the erasure decisions are nested, not independent. The word prior tends to the product \(\prod_i s_{i,a_i}\). The equivalence is in trace norm/total variation for each input of this fixed finite alphabet, with channels independent of the actual unknown word. It proves neither a path-space process theorem for all times nor a law for a repeated invasive Floquet measurement. In particular at coincident or boundedly separated physical times independent target draws would in general be wrong.

## 1. One early-coded normal variable controls every clock

Use \(\phi=\log J^u_F,\ S_j=\sum_{v<j}\phi\circ F^v\), and the mixing Gibbs code \((\Sigma,\mathfrak m,\pi)\) of the one-clock proof. Below integrate \(x=\pi\omega\) under this code. Define \(a=j_0^{1/4}\), \(\ell=\lfloor\sqrt a\rfloor,\ n=\lfloor\ell/3\rfloor,\ m_i=j_i-\ell\), and \(r_0=\lceil K\log N\rceil\) with \(\kappa K>2\) in the cylinder estimate (5) there. Take the first score \(S_{m_1}\) at one representative of each \([-r_0,m_1]\)-cylinder, and set
\[
  Z_N=-\{S_{m_1}^{\rm rep}-hm_1\}/(\sigma\sqrt{j_0}).
\]
Its difference from using the true score is uniformly \(O(1)/(\sigma\sqrt{j_0})\) by bounded Bowen variation. Hence \(Z_N\Rightarrow N(0,1)\). Simultaneously for all the finitely many \(i\),
\[
 \frac{S_{j_i}-b}{\sigma\sqrt{j_0}}=t_i-Z_N+o_{\mathbb P}(1),\qquad
 \frac{S_{m_i}-b}{\sigma\sqrt{j_0}}=t_i-Z_N+o_{\mathbb P}(1).                 \tag{1}
\]
Indeed the intervening length after \(m_1\) is \(O(\sqrt{j_0})\). Stationarity and exponential correlation decay of the fixed Hölder stretch give
\(\mathrm{Var}(S_d)\le C(d+1)\); Chebyshev makes its centered increment \(o_{\mathbb P}(\sqrt{j_0})\), without an independence assumption. The mean shifts \(h\ell\) and floor errors are negligible on that scale. This is not a functional CLT.

Set \(t_0=-\infty,\ t_{k+1}=+\infty\), \(G_r=\{t_{r-1}<Z_N\le t_r\}\) for \(r=1,\ldots,k+1\), and \(p_r=\mathcal N(t_r)-\mathcal N(t_{r-1})\). Branch \(r\) means that \(r\) is the first lost clock (branch \(k+1\) loses none). The sets partition the code, are all measurable on \([-r_0,m_1]\), and have masses tending to \(p_r\). In measure, on each such branch all \(i<r\) satisfy \(S_{j_i}\le b-3a\) and all \(i\ge r\) satisfy \(S_{j_i}\ge b+a\), up to a total \(o(1)\) error. This follows from (1), \(a=o(\sqrt{j_0})\), and the continuous Gaussian law at the finite thresholds.

For any fixed collection of Borel bin labels, their functions on the code can be replaced in \(L^1\) by conditional expectations on \([-n,n]\). They lie in \([0,1]\), and the same error holds after any time shift; products cost at most the sum of errors. The uniform past/future separation (6) of the one-clock proof applied to the early \(G_r\) and the entire later product, then iteratively between its separated target blocks, gives
\[
  \mathbb P\{G_r,\ Y_i\in B_{i,a_i}\ (1\le i\le k)\}
                  =p_r\prod_i s_{i,a_i}+o(1).                                \tag{2}
\]
The gap from \(m_1\) to \(j_1-n\) tends to infinity, as do the gaps between consecutive \(j_i\pm n\). The future tests may have very long total support; the bound is independent of block length. Eq. (2) also holds for fixed bounded measurable product tests by rescaling/linearity (or \(L^1\) approximation). Thus the shared flag decouples from all targets, not just from the last one.

## 2. The erased suffix gives no information even conditional on the revealed prefix

For \(r\le k\), refine \(G_r\) to the union \(A_r\) of its \([-r_0,m_r]\)-subcylinders where the representative \(S_{m_r}^{\rm rep}\ge b+a\). By (1), bounded Bowen variation, and continuity at \(t_r\), \(\mathfrak m(G_r\setminus A_r)=o(1)\). Cylinder diameters on \(A_r\) are \(O(N^{-1/2}e^{-a}+N^{-2})\). For any Hermitian contraction \(D\), the lower symbol \(g_D(x)=\operatorname{Tr}(P_{q_N(x)}D)\) is within \(C/\sqrt N\) of a \(C\sqrt N\)-Lipschitz function. Therefore \({\bf1}_{A_r}g_D(x)\) is uniformly \(o(1)\)-close to an \([-r_0,m_r]\)-cylinder function of norm \(\le1\), **uniformly in \(D\)**.

Write \(L_{\mathbf a,r}=\prod_{i<r}\mathbf1_{B_{i,a_i}}(Y_i)\) and \(H_{\mathbf a,r}=\prod_{i\ge r}\mathbf1_{B_{i,a_i}}(Y_i)\). The \([-n,n]\)-approximants for every target in \(L_{\mathbf a,r}\) end at times \(\le j_{r-1}+n<m_r\) for large \(N\) (empty prefix is allowed). Their product can thus be included in the initial cylinder test at no regularity cost. The entire approximated suffix starts at \(j_r-n=m_r+\ell-n\). Uniform Gibbs separation gives
\[
 \left\|\int_{G_r} L_{\mathbf a,r}H_{\mathbf a,r}P_{q_N(x)}\,d\mathfrak m
        - \left(\prod_{i\ge r}s_{i,a_i}\right)
                        \int_{G_r} L_{\mathbf a,r}P_{q_N(x)}\,d\mathfrak m
 \right\|_1 \longrightarrow0 .                                               \tag{3}
\]
In detail, replace \(G_r\) by \(A_r\) at cost \(o(1)\) in trace norm, replace each bounded target factor by its cylinder approximation at \(L^1\) cost \(o(1)\), and apply (6) to the initial test with \(g_D\) and the suffix across gap \(\ell-n-1\). Its unconditional mean tends to \(\prod_{i\ge r}s_{i,a_i}\) by the separated-block argument in §1. Supremum over \(D\) proves (3). For \(r=k+1\) the suffix is empty and (3) is an identity. This is a true **joint suffix** trace norm after conditioning on fixed earlier labels; separate scalar independence would not be enough.

## 3. Simulation both ways

The decoder measures the one native covariant tent POVM at time zero and obtains an initial grid estimate \(y\). Use one common stopping rule: the first \(d\) at which \(S_d(y)\ge b-a\). At clocks strictly before this stop, reconstruct the point \(F^{j_i}y\); at or after the stop output erasure. By the uniform localization (3) and first-escape distortion estimate in §4 of the one-clock proof, on \(G_r\) the stop falls between the desired prefix and suffix with joint probability \(1-o(1)\). On its revealed prefix, every distance \(d(F^{j_i}y,Y_i)=o(1)\) in probability simultaneously. For arbitrary fixed Borel target partitions, choose finitely many disjoint compact cores per clock covering all but \(\epsilon\) area per clock, and classify by the nearest core. Their positive mutual separations justify all revealed labels except on a set of joint probability \(\le k\epsilon+o(1)\); a slow diagonal \(\epsilon\downarrow0\) gives one sequence of admissible readouts. By (2), conditional on any fixed input word the resulting distribution of the branch tends in total variation to \((p_1,\ldots,p_{k+1})\), with correct output prefix. The prior probability of every fixed word stays bounded away from zero.

For the other direction, define the positive subnormalized prefix state
\[
         Q^r_{\mathbf a_{<r}}=\int_{G_r}L_{\mathbf a,r}P_{q_N(x)}\,d\mathfrak m .
\]
On a classical output prefix \(\mathbf a_{<r}\) with erasures starting at \(r\), prepare \(Q^r_{\mathbf a_{<r}}/\operatorname{Tr}Q^r_{\mathbf a_{<r}}\) (arbitrary state for any zero-probability exceptional input). By (2) its trace tends to \(p_r\prod_{i<r}s_{i,a_i}>0\). Summing (3) over branches gives the true subnormalized input-word state within \(o(1)\) trace norm of \(\sum_r(\prod_{i\ge r}s_{i,a_i})Q^r_{\mathbf a_{<r}}\). Replacing its positive coefficients by the ideal word prior \(\prod_i s_{i,a_i}\) times \(p_r/\operatorname{Tr}Q^r_{\mathbf a_{<r}}\) changes trace norm by \(o(1)\). Normalize using the true word prior from (2). The reverse channel is allowed to depend on the known partition, times, \(N\), and dynamics, but never on the erased labels. The finite prior-weighted assertion and per-word version follow. No state is prepared by access to the true continuous input at decoding time.

## 4. A common-measurement mixed-moment signature

For a fixed clock \(i\), write \(T_{i,f}=N\int f(Y_i)P_{q_N(x)}dx\). The exact finite optimal-risk identity in [the one-erasure predictor note](physical_edge_predictor_erasure_experiment.md) and simultaneous prefix decoder imply, for its single analysis isometry \(V\),
\(\|VT_{i,f}-M_{\widehat f_i}V\|_{2,N}\to0\), where \(\widehat f_i\) applies \(f\) to a reconstructed point or takes \(\langle f\rangle\) after erasure. This holds for continuous real \(f\); bounded Borel extension for the matrices follows by the \(L^2\)-to-Hilbert–Schmidt contraction. For a finite ordered word of these matrices (allowing more than one score at the same clock), normalized trace tends to the corresponding commutative moment of
\[
          \mathcal T_{i,f}={\bf1}_{\{t_i<Z\}} f(X_i)
                        +{\bf1}_{\{t_i\ge Z\}}\langle f\rangle ,
\]
where the \(X_i\) are independent area samples independent of \(Z\), and **the same \(X_i\)** is used when a clock repeats. Indeed telescope the common isometry through the product and apply (2) and the stopping reconstruction to the resulting multiplication variables. For two distinct clocks, centered \(f,g\) give the diagnostic
\[
 \lim \mathrm{tr}_N(T_{i,f}^2 T_{l,g}^2)
      =[1-\mathcal N(\max(t_i,t_l))]\,\langle f^2\rangle\langle g^2\rangle .
\]
Independent erasure flags would erroneously multiply the two survival probabilities. This concerns the jittered predictor matrices, not noncommuting repeated Floquet endpoint eigenmeasurements.

## 5. The local stretching deadline itself is measurable to a tight number of clocks

Let \(K_b(x)=\min\{d\ge0:S_d(x)\ge b\}\), finite by uniform hyperbolicity. The native initial tent POVM output \(y\) used above satisfies, for model constants \(C,c>0\),
\[
       \sup_x\mathbb P\{|K_b(y)-K_b(x)|>s\mid x\}\le C e^{-cs}
                        \quad(s\ge0,\ b=\tfrac12\log N).                      \tag{4}
\]
To see this set \(k'=e^b d(x,y)\), and \(A=C_0+\log(1+k')\). If \(b>A\), follow the orbit of \(y\) until its first crossing \(d\) of \(b-A\). Before and at \(d\), \(d(x,y)e^{\max_{i\le d}S_i(y)}\le e^{-C_0+\|\phi\|_\infty}\). Choose \(C_0\) sufficiently large so the arcs stay in a fixed local plaque, as in the one-clock first-escape argument; then \(|S_i(y)-S_i(x)|\le C_1\) through \(d\). Enlarge \(C_0\) above \(C_1+\|\phi\|_\infty\) (the distortion bound depends only on the fixed plaque). Neither orbit crossed \(b\) prematurely. At \(d\) both sums are at least \(b-A-C_1\), so the lower increment bound \(S_{d+u}-S_d\ge\kappa u-C_2\) puts both crossings in \([d,d+C_3(A+1)]\). If \(b\le A\), both are already between 0 and \(C_4(A+1)\). When the initial pair is outside the chosen local product radius the latter case applies by increasing \(C_0\), since \(A\ge b+\log d(x,y)+C_0\). Thus \(|K_b(y)-K_b(x)|\le C(1+\log(1+k'))\) deterministically. Bound \(\mathbb P(k'>u\mid x)\le C/u^2\) by the native tent localization; this proves (4). The asserted tolerance is in **integer physical iterates**, not in units of \(\sqrt{\log N}\).

The true and measured normalized clocks \((K_b-j_0)/w\) both converge to \(N(0,1)\). Indeed \(\{S_j<b-C_2\}\subset\{K_b>j\}\subset\{S_j<b\}\), and the Gibbs CLT gives the inverse threshold distribution; (4) makes the normalized error negligible. A tight estimate of the stretching deadline does not reconstruct the subsequent physical trajectory.

There is also a measured moderate-deviation statement, not an asserted full large-deviation equivalence. If \(c_N\to\infty,\ c_N=o(\sqrt{j_0})\), then \((K_b(y)-j_0)/(w c_N)\) obeys the Gaussian moderate-deviation principle with speed \(c_N^2\) and rate \(u^2/2\). For clarity, the Gibbs cylinder partition comparison gives \(\log\mathbb E e^{v(S_j-jh)}=j(\sigma^2v^2/2+O(v^3))+O(1)\) for small real \(v\), uniformly on a fixed neighborhood (analytic geometric pressure, uniformly bounded Gibbs distortion). At \(v=z c_N/(\sigma\sqrt j)\) the scaled log-mgf tends to \(z^2/2\); the differentiable quadratic limiting log-mgf gives the usual moderate-deviation upper and lower tails. Apply the two hitting inequalities at \(j=\lfloor j_0+u w c_N\rfloor\); the constant threshold, floor, and \(j/j_0\to1\) do not change the rate. Tail estimates at all fixed \(u>0\) on both sides give the scalar principle and exponential tightness. Finally (4) makes the probability of an error \(>\epsilon w c_N\) superexponentially small on speed \(c_N^2\), since \(w/c_N\to\infty\) at fixed literal \(\sigma>0\). This result concerns a classical number computed from the actual quantum measurement output, and not a spectral observable of \(U_N\).
