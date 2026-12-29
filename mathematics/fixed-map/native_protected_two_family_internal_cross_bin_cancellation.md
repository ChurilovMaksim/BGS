# Protected two-family internal cancellation with polynomial saving

Retain unchanged the literal zero-character native map $F=C_\tau L,\ \tau=10^{-80}$, $N=41^n$, full actual W6 primitive traces $\beta_\gamma=\operatorname{Tr}T_{\gamma,N}$, and canonical squared tent $w$. Fix $k\ge2$ independent of dimension. This companion keeps exactly the protected two-family insertion construction of the protected fixed-$k$ negative-sector theorem and its complete-bin imbalance companion (including the same sufficiently large fixed $b$, eligibility and predetermined eight base ribbon bins). Its result is independent of every bound on the **complete** form factor $V_N$. It does not duplicate the all-$p$ insertion cancellation: the local factors have two different protected points and an extra date at a distinguished, cyclically first $q$-visit.

Use $p=(0,0),q=(0,1/2)$, their true unstable multipliers $\lambda_p,\lambda_q>5$, and
$$
r=\lceil\log N/\log\lambda_p\rceil+b,\quad
s=\lceil\log N/\log\lambda_q\rceil+b,\quad
d=m-r-(k-1)s-1.
$$
At actual canonical clock $m$, let $\mathcal H_d$ be the unchanged eligible primitive geometric sources and $\mathcal L_\eta$ their unchanged separated site libraries: one distinguished $p$-aperture visit and $k-1$ unordered $q$-aperture visits. The canonical band has $d\asymp N$. In allocation A insert $r+1$ dates at the $p$-visit and $s$ at each $q$-visit. In allocation B insert $r$ at the $p$-visit, $s+1$ at the first chosen $q$-visit in forward cyclic order after that $p$-visit, and $s$ at the other $q$-visits. All targets $\gamma_A(\eta,S),\gamma_B(\eta,S)$, as $\eta,S$ vary, are distinct and least-period $m$ by the earlier exact intrinsic p/q long-run markers. No new geometric exclusion is made.

Define the complete, *all-bin* within-source amplitude sums $Z_{\eta,A}=\sum_{S\in\mathcal L_\eta}\beta_{\gamma_A(\eta,S)}$ and $Z_{\eta,B}$ analogously. Define the signed same-source components at $m$ by
$$
\begin{split}
I_{AA}(m)&=\sum_{\eta\in\mathcal H_d}
 \left(|Z_{\eta,A}|^2-\sum_{S\in\mathcal L_\eta}|\beta_{\gamma_A(\eta,S)}|^2\right),\\
I_{BB}(m)&=\sum_{\eta\in\mathcal H_d}
 \left(|Z_{\eta,B}|^2-\sum_{S\in\mathcal L_\eta}|\beta_{\gamma_B(\eta,S)}|^2\right),\\
I_{AB}(m)&=2\operatorname{Re}\sum_{\eta\in\mathcal H_d}
                                  Z_{\eta,A}\overline{Z_{\eta,B}}.
\end{split}
$$
The cross component includes $S=T$, because the two allocations themselves are different targets. These are precisely the complete ordered distinct-target pair sums of their indicated species inside each common source, *without any bin selection*. Write $\mathcal I_X=N^{-2}\sum_m w(m/N)m^2 I_X(m)$, $X=AA,BB,AB$.

**Theorem.** There exists a fixed $\sigma>0$, depending on the literal chart/roof exponents, such that with
$$
e_N=(1+\log N)N^{-\sigma}+\sqrt{\log(2N)}\,N^{-1/3},
$$
one has
$$
\begin{split}
|\mathcal I_{AA}|+|\mathcal I_{BB}|+|\mathcal I_{AB}|
             &\le C_{k,\tau}\{N^k e_N^2+N^{k-2}+1\},\\
\mathcal I_{AA}+\mathcal I_{BB}+\mathcal I_{AB}&\ge-C_{k,\tau}.
\end{split}\tag{1}
$$
Thus every complete same-source species separately has a polynomial saving over $N^k$. For example, the bound is $O_{k,\tau,\delta}(N^{k-\delta})$ for any exponent $\delta$ strictly between zero and $\min(2\sigma,2/3)$.

Each same-bin selected sector of the protected construction has order $N^k$ with its stated sign (positive AA and BB, negative AB). By subtracting its exact same-bin sum from the corresponding complete $\mathcal I_X$, the actual complementary cross-bin pairs of that **same species inside the same source** cancel it at leading order. In particular the strictly positive, unequal-multiplier complete selected AA+BB+AB bin residual of the earlier companion, of order $\Theta_{k,\tau}(N^k)$, is canceled at leading order by the mixed cross-bin union inside those same source libraries. This cancellation does not require pairs from any other geometric sources. It neither evaluates any of these residuals at order one nor controls the complete canonical form factor.

## 1. Four actual local factors, with common source phases only within each allocation

In the two fixed physical product charts $\Psi_\alpha(u,v)$, $\alpha=p,q$, use the unchanged two-sided apertures $B_\alpha$ of the protected theorem and their positive area densities $q_\alpha$. For any of the four durations $(\alpha,l)=(p,r),(p,r+1),(q,s),(q,s+1)$, put $x=\Psi_\alpha(u,v)$, $y_l=\Psi_\alpha(u/\lambda_\alpha^l,v)$ and set
$$
\begin{split}
D_{\alpha,l}(x)={}&
 \sum_{j<0}[\phi(F^j y_l)-\phi(F^j x)]
 +\sum_{j=0}^{l-1}[\phi(F^j y_l)-\phi(\alpha)]\\
 &+\sum_{j\ge0}[\phi(F^{j+l} y_l)-\phi(F^j x)],\qquad
 \phi=\log J^u F .
\end{split}
$$
This is exactly the local real unstable-log defect in the protected complete-bin companion. Put $a_{\alpha,l}=\exp(-D_{\alpha,l}/2)$, and let
$$
g_{\alpha,l,N}(x)
={\bf1}_{B_\alpha}(x)a_{\alpha,l}(x)e^{2\pi iN\Delta_{\alpha,l}(x)},\qquad
\Delta_{\alpha,l}(x)=\pm\int_{u/\lambda_\alpha^l}^{u}\int_0^v
                                  q_\alpha(z,t)\,dt\,dz .        \tag{2}
$$
The actual functions are extended by zero off their apertures.

The local amplitude estimates of the all-$p$ internal cross-bin theorem apply uniformly to both fixed charts and the four durations. More explicitly, in either chart the two tails in $D_{\alpha,l}$ decay geometrically in sup norm by Hölder roof tracking, and their fixed Hölder seminorms grow at most geometrically with the tail date by Lipschitz iteration. Splitting each tail difference at a sufficiently small fixed multiple of the logarithm of the input distance gives a common reduced positive Hölder exponent for the summed tail. The middle term is a sum of $l$ uniformly Hölder functions because $x\mapsto\Psi_\alpha(u\lambda_\alpha^{j-l},v\lambda_\alpha^{-j})$ has bounded Lipschitz norm. Its sup sum is bounded by geometric decay away from the two ends of the segment. Consequently $a_{\alpha,l}$ is uniformly bounded above and below by positive constants, and has common fixed Hölder norm $O(1+l)$. This argument needs no transverse foliation derivatives.

The precise log multiplier transfer of the protected complete-bin theorem is
$$
\log\Lambda_{\gamma_X}
 =\log\Lambda_\eta+\sum_{x\in S}\{l_x\log\lambda_{\alpha(x)}
   + D_{\alpha(x),l_x}(x)\}+O_{k,\tau}(m e^{-c_kd}),\qquad X=A,B .
$$
It uses the original separated collars and counts the source once. The same collar argument in the protected geometric proof gives the physical closed connection action $A_\eta+\sum_{x\in S}l_x A_{\alpha(x)}+\sum_{x\in S}\Delta_{\alpha(x),l_x}(x)+O_{k,\tau}(m e^{-c_kd})$. Here and below $l_x$ is the assigned *actual* duration in the given allocation. The physical W6 ground calibration and $I_h$ angular correction have a common per-source/per-allocation factor: the reference sum is $S_d I_h(\eta)+\sum_{x\in S}l_x I_h(\alpha(x))$, since the counts at each protected point are fixed separately within A and within B. The tracking correction to this sum is $O_{k,\tau}(h)$, $h=(2\pi N)^{-1}$, by the two geometric tails at each insertion. This uses the fixed Hölder norm $O(h)$ in TRACE629/1221, not differentiation of a varying coupling.

Combining the exact W6 modulus comparison $\exp(O(m/N^2))=1+O(N^{-1})$ relative to classical half-weight, the relative transverse error $O(.175^m)$, and the calibrated angular error, gives the **relative complex** formula
$$
\beta_{\gamma_X(\eta,S)}
 =\Omega_{\eta,X,N}\rho_\eta^{1/2}c_{X,N}
      \prod_{x\in S}g_{\alpha(x),l_x,N}(x)\,(1+O_{k,\tau}(N^{-1})),
 \qquad X=A,B ,                                                 \tag{3}
$$
where $\rho_\eta=\Lambda_\eta^{-1}$, $|\Omega_{\eta,X,N}|=1$,
$$
c_{A,N}=\lambda_p^{-(r+1)/2}\lambda_q^{-(k-1)s/2},\qquad
c_{B,N}=\lambda_p^{-r/2}\lambda_q^{-((k-1)s+1)/2}.
$$
Thus $c_{X,N}^2\asymp_{k,\tau}N^{-k}$. The aperture factors equal one on every allowed visit; the positive local magnitudes ensure relative accuracy there. In B, the extra $q$-date is assigned to the cyclically first selected $q$-visit, but the count at $q$ is fixed, so the common source phase remains independent of which visit receives the extra date. The exact local factor at that visit is $g_{q,s+1,N}$, not an approximation by $g_{q,s,N}$. This is why no control of their pointwise phase difference at the critical length beyond the actual formula is needed. The two common phases $\Omega_{\eta,A,N}$, $\Omega_{\eta,B,N}$ need not be equal.

## 2. Periodic block bound with a polynomially growing date grid

For each of the four marks the physical area mean is $O((1+\log N)N^{-\sigma})$ for some common fixed $\sigma>0$. Indeed $\partial_v\Delta_{\alpha,l}=\pm\int_{u/\lambda_\alpha^l}^{u}q_\alpha(z,v)dz$ has fixed sign and is bounded away from zero in absolute value on each signed aperture rectangle because $|u|$ is bounded away from zero. Change variable $t=\Delta_{\alpha,l}$ at fixed $u$; its inverse is uniformly Lipschitz, and the transformed density $a_{\alpha,l}q_\alpha/|\partial_v\Delta_{\alpha,l}|$ has sup norm bounded and fixed Hölder norm $O(1+l)$. Extend it by zero on the line. Translation by $1/(2N)$ reverses the harmonic and costs $O((1+l)N^{-\sigma}+N^{-1})$ in $L^1$, including the two boundary strips. Integrate in $u$. This is the actual physical local nonstationary phase, for $l$ exactly the listed critical durations.

Let $\nu_d$ be the normalized positive stability-weighted law of all actual rooted $F^d$-fixed points, with total unnormalized weight tending to one. The native pressure-zero periodic equidistribution and area Hölder mixing used in the all-$p$ internal theorem apply to the four marks. Smooth only the aperture cutoff in collar width $N^{-10}$, with positive majorant having area $O(N^{-10})$ and polynomial fixed Hölder norm. Smoothed marks are uniformly bounded, have polynomial $N$-Hölder norms, and differ from the original in $L^2(\nu_d)$ and area $L^2$ by $O(N^{-5})+e^{-c d}\operatorname{poly}(N)$. This follows by the positive periodic equidistribution estimate, and invariance gives the same error at each date. The smoothed centered area covariance at lag $j$ is bounded by $C\min(1,N^C e^{-cj})$, whose sum is $O(\log N)$.

Now divide the cyclic date circle into $J=\lfloor N^{1/3}\rfloor$ equal half-open intervals. Each interval's block $I$ of integer dates has length $B_d\asymp d/J\asymp N^{2/3}$. The true area mean-square of its centered block average, normalized by $B_d$, is $O(\log N/B_d)$ by the covariance sum. Its squared modulus is a Hölder test with norm at most $\operatorname{poly}(N)e^{C B_d}$ by finite iterate bounds. Since $B_d=o(d)$, actual exponential weighted periodic equidistribution transfers this block mean-square to $\nu_d$ with exponentially small error. Invariance allows every interval start. Return to the sharp marks by the $L^2$ triangle inequality; include the above area mean and multiply by $B_d/d$. Uniformly over these intervals and all four marks,
$$
\left\|d^{-1}\sum_{j\in I}g_{\alpha,l,N}(F^j x)\right\|_{L^2(\nu_d)}
 \le C J^{-1}e_N,\qquad
\left\|d^{-1}\sum_{j\in I}g_{\alpha,l,N}(F^j x)\right\|_\infty
 \le C J^{-1}.                                                  \tag{4}
$$
All constants are uniform on the canonical band; a finite common reduced exponent $\sigma$ suffices. This is the quantitative direct-block variant of the all-$p$ proof. It never uses an uncontrolled test of length comparable to the true source period.

## 3. Exact first-q ordering and the mixed product grid

For each rooted periodic source define the normalized library product sums
$$
E_X(x)=d^{-k}\sum_S\prod_{j\in S}g_{\alpha(j),l_j,N}(F^j x),
$$
with the actual geometric separation and cyclic allocation rule for $X=A,B$. For all rooted sources outside eligibility the same expression is defined by summing the same marked date configurations, allowing the marks to impose the apertures; no forbidden-run exclusion is needed here. Each expression is cyclically root-invariant.

For A use an ordered $k$-tuple, coordinate zero distinguished as the $p$-date, coordinates $1,\ldots,k-1$ the $q$-dates, and divide by $(k-1)!$. Its mask is exactly all cyclic pair distances at least $\ell=\lfloor\kappa_k d\rfloor$. For B use coordinate zero as the $p$-date, coordinate one as the distinguished first $q$-visit, and the other coordinates as the remaining $q$-visits, and divide by $(k-2)!$. In addition to the identical separation mask, the B mask requires the forward cyclic distance from coordinate zero to coordinate one to be strictly smaller than that to every other $q$-coordinate. This selects exactly the first chosen $q$-visit after the $p$-visit; separation prevents ties. For $k=2$ the extra mask is automatic.

Consider the product of the $J$-cell cyclic date grid in these $k$ coordinates. A cell meeting both permitted and forbidden tuples has to meet a cyclic pair separation threshold $\ell/d$, or a boundary of the cyclic ordering condition. The latter boundaries lie on pair-coordinate coincidences modulo one: to change the order along the directed circle relative to coordinate zero, either two $q$-coordinates coincide or one crosses coordinate zero. Away from such coincidences the order is locally constant. The finitely many cyclic pair equality/threshold surfaces and their $O(1/J)$ collars therefore contain all ambiguous product cells. For each such pair, choosing one coordinate's interval and all other intervals except its partner leaves $O(1)$ choices for that partner. Consequently there are $O_k(J^{k-1})$ ambiguous cells, even with $\ell/d$ depending on $d$. Their total contribution to the normalized product sum is $O_k(J^{k-1}(d/J+1)^k/d^k)=O_k(J^{-1})$ in sup norm. Since $\ell/d\to\kappa_k>0$, sufficiently fine cells do not create an unaccounted equality-diagonal ambiguity.

On every fully permitted product cell the exact tuple sum factors into $k$ normalized block averages of the assigned four possible marks, with the correct special-$q$ factor in B. Bound one factor in $L^2(\nu_d)$ and all the others in sup norm using (4). The norm of one product is at most $C_k J^{-k}e_N$. Summing at most $J^k$ cells, including the combinatorial constant from ordering, and adding the ambiguous error gives
$$
                \|E_A\|_{L^2(\nu_d)}+\|E_B\|_{L^2(\nu_d)}
                        \le C_k e_N .                           \tag{5}
$$
In particular the growing grid costs no exponent depending on the fixed $k$.

## 4. Return to actual complete same-source sums

For every eligible source the lifted expressions $E_X$ are exactly its original site libraries. Since they are root-invariant, positivity of the $\nu_d$-weighted squared norm gives
$$
          \sum_{\eta\in\mathcal H_d}\rho_\eta|E_X(\eta)|^2
                      \le C d^{-1}e_N^2 .
$$
Each geometric primitive source has exactly $d$ root copies of equal weight. The eligibility restrictions remove entire source orbits, so no bias estimate for their signed effect is used.

Sum (3) over each eligible source's library. The main term has $d^k E_X(\eta)$; its uniform relative error costs at most $C_k d^k/N$ in the source's local product sum since the four marks are uniformly bounded. Since $\sum_{\eta\in\mathcal H_d}\rho_\eta=O(d^{-1})$, we obtain
$$
\sum_{\eta\in\mathcal H_d}|Z_{\eta,X}|^2
 \le C c_{X,N}^2 d^{2k-1}(e_N^2+N^{-2})
 \le C N^{k-1}(e_N^2+N^{-2}),\qquad X=A,B .
$$
The single-target diagonals cost at most $C c_{X,N}^2 d^k/d=O(N^{-1})$ per canonical clock by the same positive source law. The exact cross term is bounded by twice Cauchy--Schwarz between the two nonnegative grouped square sums; the different physical source phase between A and B cannot increase this upper. Combining with the exact identities defining $I_X$ proves
$$
|I_{AA}(m)|+|I_{BB}(m)|+|I_{AB}(m)|
   \le C_{k,\tau}\{N^{k-1}(e_N^2+N^{-2})+N^{-1}\}.
$$
The sum of all three components is a complete grouped square minus its single-target diagonal and hence bounded below by $-C/N$ per clock. Multiply by $m^2w(m/N)/N^2$ and sum over $O(N)$ clocks to obtain (1). The same-bin and cross-bin parts are exact set partitions of those same-source pair sets, so subtraction gives the asserted compensation including the protected unequal multiplier residual.

**Boundary to the complete native question.** The proof controls squared library sums separately at each true source and the cross-allocation inner product within that source. It does not bound the fully coherent sum over *different* geometric sources: their unmatched $\Omega_{\eta,X,N}$ carry genuine actions, and absolute Cauchy over exponentially many sources loses the critical exponential scale. The full trace, canonical signed complement, or complete spectral angular response is not a sum of the positive source-side squares evaluated here. No decorrelation of those unmatched source phases, no growing-$k$ assertion and no BGS conclusion is asserted.
