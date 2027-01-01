# The full zero-twist form-factor measure from the uncompensated returns of one fixed position-phase state

**Scope.** The actual unheated $U_N=e^{iN10^{-80}A_N}M_N$, original modular Weyl midpoint, zero boundary character, $N=41^n$. No marker reweighting, no rerooting, no alternate boundary twist, no Haar rotation of $U_N$ and no Brownian dynamics. The statement concerns the *complete* physical unmeasured quadratic response, including all noncommon geometries and terminal terms of any exact W6 expansion. It uses no signed count for a selected subset. TRACE434 established a bounded local weak point-process test from one phase-only state. Its companion TRACE435, §“Central Heisenberg form factors in the original normalization”, already proved the exact expectation identity, its unconditional mean calibration for bounded clocks of width O(N), and a single-state smooth-band comparison *in probability* under a bounded microscopic pair count $P_1=O(1)$. The advance here is the removal of that unproved count bound: the actual complete energy itself pays only a square-root fluctuation, with fourth moments, sharp temporal masks, measure-norm convergence and one reusable scalar seed almost surely on the tower. We do not present either the original state preparation or the $1+\min(t,1)$ mean target as new. Here the probability describes only preparation of a probe; the object measured is the deterministic, unchanged map. We do not prove the BGS limit, the scalar $8/3$, or uniform control for a phase mask chosen adversarially after seeing the probe.

## Result

Choose **one** $s$ uniformly in $[0,1)$, once for the whole tower. In the actual position coordinates $j=0,\ldots,N-1$ prepare
\[
 v_{N,j}(s)=N^{-1/2}\exp(2\pi i\,17^j s).
\]
All components have exactly equal moduli. Neither eigenvectors nor eigenangles are needed for preparation. The single real seed need not be sampled in practice: the conclusions hold for every $s$ in a full-Lebesgue-measure set for the stated fixed experiment. No explicit distinguished numerical seed is asserted. An infinite i.i.d. list of uniform position phases, truncated at $N$, gives the same conclusions.

Let $I=[a,b]$ be fixed and bounded ($a<b$), $m_0=m_0(N)$ any predetermined integer, $u_m=(m-m_0)/N$, and $0\le h_{m,N}\le C$ deterministic weights supported on $u_m\in I$, with no temporal smoothness required. They may depend on $U_N$, not on $s$. Define physical, port, and universal measures on $I$:
\[
 \rho=N^{-2}\sum_m h_{m,N}|\operatorname{Tr}U_N^m|^2\delta_{u_m},\quad
 \nu_s=\sum_m h_{m,N}|\langle v_N,U_N^m v_N\rangle|^2\delta_{u_m},\quad
 \ell=N^{-1}\sum_m h_{m,N}\delta_{u_m}.
\]
Write $\|\sigma\|_{BL}=\sup_{\|f\|_\infty\le1,\operatorname{Lip}(f)\le1}|\int_I f\,d\sigma|$ for finite signed real measures. Then, with $T=\lfloor c\log N\rfloor$,
\[
 \left\|\,\|\nu_s-\rho-\ell\|_{BL}\,\right\|_{L^4(ds)}
 \le C_{I,C}\sqrt{(1+\rho(I))/T}.                                      \tag{1}
\]
Moreover, on the full $41$-tower,
\[
              \|\nu_s-\rho-\ell\|_{BL}=o_s(\sqrt{1+\rho(I)})            \tag{2}
\]
for almost every same seed, simultaneously for any prescribed countable list of such experiments. The result also works along other size sequences with $\sum_N (\log N)^{-2}<\infty$ when the native short-time bounds hold. In particular (2) needs **no prior upper bound on the true full energy**, no UI, no change of the map, and no spectral simplicity. If either energy family remains bounded then the error is additive $o(1)$ and the other is bounded. If $\rho(I)$ diverges along a subsequence then so does the port energy. For $h=w(m/N)$ the original tent-square, with $m_0=0$,
\[
 \sum_m w(m/N)|\langle v_N,U_N^m v_N\rangle|^2
    = V_N+\frac1N\sum_m w(m/N)+o_s(\sqrt{1+V_N}).                        \tag{3}
\]
Thus **the full physical canonical scalar equals its conjectured $8/3$ in the limit iff the return probabilities of this one frozen physical pure state give $16/3$**. With $h=1$ the same conclusion for the entire form-factor measure on a compact positive clock band reads $\rho\Rightarrow\min(t,1)dt$ iff $\nu_s\Rightarrow(1+\min(t,1))dt$ there ($m_0=0$). This statement is about the form factor, not a sufficient condition for all-order weak Sine$_2$. Exact selected-plus-unmatched W6 at the **zero physical twist** (TRACE2722 §§4–7) identifies the test of $V_N-8/3$ with that of the complete weighted unmatched remainder up to $o(1)$; the selected signed compensator has mass $-4/3$. Thus (3) does not quietly replace the terminal complement by the selected family. The physical same-clock return statistic is itself unevaluated.

## 1. Two distinct short-time inputs and cluster estimates

For $1\le |r|\le T$, the actual open-chain estimate and TRACE434, Eq.(0) and its proof, give $\max_j |(U_N^r)_{jj}|\le C_0^r/\sqrt N\le N^{-\eta}$ for fixed small $c>0$; for negative powers use adjoints. Hence $|\operatorname{Tr}U_N^r|/N\le N^{-\eta}$. Write $U_N u_i=e^{2\pi i\theta_i}u_i$, and $D_{ij}=\langle u_i,e_j\rangle$, $P_{ij}=|D_{ij}|^2$. Both the normalized spectral counting measure $\mu=N^{-1}\sum_i\delta_{\theta_i}$ and **each** true position spectral measure $\mu_j=\sum_i P_{ij}\delta_{\theta_i}$ have nonzero $|r|\le T$ Fourier coefficients bounded by $N^{-\eta}$. On an arc of length $1/(2T)$ centered at $x$, the nonnegative order-$T$ Fejér kernel centered there is at least $c_1 T$. Its integral against any of those probability measures is at most $1+2T N^{-\eta}$. Thus the mass of *every* arc of length $1/N$ in each measure is $O(1/T)$ for all large $N$. The bound for $\mu$ does not imply the bound for $\mu_j$ for arbitrary nonnative choices of position basis.

Fix a nonnegative $C_c^2$ majorant $g\ge C$ on $I$. The positive Hermitian Gram kernel on the eigenangle labels associated to any $0\le h'\le h$ is $K_{ik}=N^{-1}\sum_m h'_{m}e^{2\pi i m(\theta_i-\theta_k)}$; let $H=\Re K$ (real symmetric PSD on real vectors), $W=N^{-1}\sum h'_m$, and $V=N^{-2}\sum h'_m|p_m|^2$. Write $H_g$ for the smooth larger pulse $g((m-m_0)/N)$. Then $0\le H\le H_g$, ${\rm tr}H=NW=O(N)$, ${\bf1}^TH{\bf1}=NV\le N\rho(I)$. Twice taking finite differences provides the kernel bound $|K_g(\theta,\phi)|\le C_g/(1+N^2\|\theta-\phi\|_{\mathbb T}^2)$: remove the $m_0$ phase, use $\sum |\Delta^2 g(k/N)|=O_g(1/N)$ and the trivial $O(1)$ bound after normalization. By $1/N$-shells and $\mu$, the maximum absolute row sum is $O(N/T)$; so $\|H\|\le C N/T$ and $\|H\|_F^2\le\|H\|{\rm tr}H=O(N^2/T)$. Using the *position* measures instead gives the genuinely needed bias bound
\[
 0\le D(h')=N^{-2}\sum_m h'_m\sum_j |(U_N^m)_{jj}|^2
 \le D(g)=N^{-1}\sum_j\iint K_g(\theta,\phi)d\mu_j(\theta)d\mu_j(\phi)=O(1/T).    \tag{4}
\]
Here smooth domination is only on a positive sum of squares; no decay of the sharp cutoff's own Fourier kernel was assumed. All bounds are uniform in translations $m_0$, magnitude $C$, and the deterministic mask $h'$.

## 2. Same-port bias and fourth-order fluctuations

First let the phases $\xi_j$ be independent Steinhaus. Set $z=D\xi$, $X_i=|z_i|^2$, $r_i=X_i-1$. Direct matching of independent angle exponents (subtract the double-counted coincident index) gives
\[
 \mathbb E r_i=0,\qquad \mathbb E r_i r_k=\delta_{ik}-(PP^T)_{ik},\qquad 0\le\operatorname{Cov}r\le I.
\]
Thus for the port statistic $Y$ with mask $h'$,
\[
 Y=N^{-1}X^THX=V+2N^{-1}{\bf1}^THr+N^{-1}r^THr,
 \qquad \mathbb EY=V+W-D(h').                                         \tag{5}
\]
Indeed $N^{-1}{\rm tr}(HPP^T)=D(h')$. The linear part has variance $\le4\|H{\bf1}\|^2/N^2\le4\|H\|V/N=O(V/T)$.

For the quadratic part $Q=N^{-1}r^THr$, the Poincaré inequality on a product of uniform circles in radian coordinates is $\operatorname{Var}Q\le\mathbb E\sum_j|\partial_{\theta_j}Q|^2$ by Fourier Parseval ($\sum k_j^2\ge1$ off zero). The exact derivative uses $\partial_j r_i=2\Re(iD_{ij}\xi_j\overline{z_i})$. Since $D$ is unitary and $Hr$ is real,
\[
 \sum_j|\partial_j Q|^2\le16N^{-2}\sum_i |z_i|^2 |(Hr)_i|^2 .
\]
Each $z_i$ has fourth moment at most $2$. The centered quadratic trigonometric polynomial $(Hr)_i$ has $L^4$ norm at most a fixed constant times its $L^2$ norm by the elementary finite-degree lemma below, and $\|(Hr)_i\|_2^2\le\sum_k H_{ik}^2$ by the covariance identity. Hence $\operatorname{Var}Q\le C N^{-2}\|H\|_F^2=O(1/T)$. Finally $Y-\mathbb EY$ is of trigonometric degree at most four, giving
\[
 \|Y-V-W\|_4\le C\sqrt{(1+V)/T} .                                   \tag{6}
\]
This is not independent exponential marking of all $N$ labels, which would violate their exact sum; the same-state quadratic fluctuation and positional diagonality bias were both kept.

**Elementary moment lemma.** For independent unit phases, any trigonometric polynomial $P(\xi)$ of total Fourier degree at most fixed $d$ satisfies $\|P\|_{2q}\le C_d q^{d/2}\|P\|_2$ for integer $q\ge1$. Group its monomials by ordered nonzero exponents on the increasing list of coordinates in their support. There are finitely many exponent patterns depending only on $d$. For one pattern with $r\le d$ entries, independently color every index uniformly in $r$ colors, retaining a monomial only when its $k$th coordinate has color $k$. Its mean is $r^{-r}$ times the original pattern. For fixed colors, sum successively across the independent groups. For a fixed exponent on a group its powered phases are independent uniform phases; multinomial expansion gives $\|\sum a_j\xi_j\|_{2q}\le(q!)^{1/(2q)}(\sum|a_j|^2)^{1/2}$. Minkowski in $L^q$ for the sum of squares at each step bounds the multilinear polynomial by $q^{r/2}$ times its coefficient $\ell^2$ norm. Now average the colors, multiplying by $r^r$, sum patterns and use Parseval. The constant term is immediate. No dimension-dependent norm loss or independence of the transformed $r_i$ was used.

## 3. A single reusable scalar seed, uniform Lipschitz tests, and an adverse control

The scalar seed has the same fourth moment of $Y-V-W$ as independent input phases. Indeed every Laurent monomial in its fourth power has integer exponents $|a_j|\le8$: each copy of $Y$ uses at most two positive and two negative factors. Integrating over $s$ kills the monomial unless $\sum_j a_j17^j=0$. Repeated reduction modulo $17$ forces all $a_j=0$ in this range. Its expectation therefore has exactly the same fourth power as in (6). The same holds for second and first moments. No independence of the scalar seed's different entries is asserted.

Write $\sigma=\nu_s-\rho-\ell$. Apply (6) to each cumulative mask $h'_m=h_{m,N}{\bf1}_{u_m\le t}$, uniformly in $t$, and to the total mass. For a bounded 1-Lipschitz real $f$, integration by parts on $I$ gives $|\int f\,d\sigma|\le |\sigma(I)|+\int_a^b |\sigma([a,t])|\,dt$, including endpoint atoms. Taking $L^4$ using Minkowski yields (1), a simultaneous dual-norm statement rather than a union bound over masks. Since on the tower $T\asymp n$, Markov and $\sum n^{-2}<\infty$ with Borel–Cantelli prove (2), even for arbitrarily coupled preparations with the stated levelwise moment law. Finally (3) follows by testing the constant one; $N^{-1}\sum w(m/N)\to8/3$, and boundedness of the observed mass forces boundedness of $V_N$ by (2). The same boundedness argument for measures proves the two-way statement on any one compact band.

**Adverse test.** On a clock spectrum diagonal in the chosen preparation basis the phase-only state has uniform spectral weights *exactly*. Then $D(h)=W$ and $Y=V$ at every date: subtracting $W$ gives a wrong order-one answer despite perfectly equidistributed eigenangles. The original matrix avoids this obstruction by the *physical position* short-return estimate, not by using a random eigenbasis. The difference between clocks in the bulk and exact recurrent dates is also real: no concentration assertion on the relative signal at one selected date after scaling the mask by an unbounded factor follows. Nor is the deterministic port energy value in (3) calculated here; proving its convergence, not proving another selected subset, would close the scalar native question.
