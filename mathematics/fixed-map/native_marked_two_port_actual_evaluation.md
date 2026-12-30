# Actual marked two-port factorial influence on bounded physical Poisson-density cutoffs

**Native scope and boundary.** Work at the literal physical unitary in its exact generator eigenbasis along all odd dimensions, as in TRACE2462 (source `25f98511…`). The auxiliary phases are the previous exact Poisson ANOVA representation, not a phase-averaged substitute for the pin. Here the marker depends only on the physical origin and physical spectrum, so is independent of every auxiliary row phase. We evaluate the actual marked first influence and marked signed transmission at leading scale, and remove the bad-label diagonal-product error on bounded physical-density cutoffs by a pointwise conditional fourth moment estimate. This is not a proof of unweighted marked Ward or weak Sine₂. The remaining positive conditional density square is the true noisy observable, not assigned its Haar value.

Fix $0<a<b$, $r=e^{-a/N}$, $t=e^{-b/N}$, $h=1-t^2$, $R=a+b$. Write $G(V,z;s)=(I-e^{-s/N}zV)^{-1}$ and $X_s(V,z)=N^{-1}\operatorname{Tr}(G+G^*-I)$. Let $W=\operatorname{diag}(w_i)$ have independent $w_i\sim\nu_t$, and use the exact rational inner function $F_z(w)$ and ANOVA support weights $h_B(z)$ of TRACE2447/2462, before common-origin integration. For any marker $M_N(z)$ measurable in the physical origin, with $|M_N|\le C_M$, let $I_{k,M,N}=\int M_N(z)\sum_B (|B|)_k h_B(z) dz$ where the falling factorial uses ordered indices. All marks and widths may be fixed through the dimension limit; the conclusions below are uniform over marks with the indicated fixed bounds. Real marks suffice.

## 1. Exact marked one-port and signed transmission

With selected row reset to $t$, write its scalar first-return function $\mu=rz c_i(rz)$ and $G_{ii}^0=(1-t\mu)^{-1}$. The one-port terminal variance is
\[
 d_i=\frac{h}{t^2}[H_i^0-h|G_{ii}^0|^2],\quad H_i^0=2\Re G_{ii}^0-1.
\]
All fixed-date good labels have $1-|\mu|^2\ge(1-r^2)L$, where in the ordered limit $L\to\infty$ as in TRACE2462. On these, $|G_{ii}^0|^2\le H_i^0/[(1-r^2)L]$, because $H_i^0=(1-t^2|\mu|^2)|G_{ii}^0|^2$. On bad labels use $L=1$. The bad set for a label with its own phase reset is contained, under every full sample extension, in the sample-dependent exceptional labels enlarged by resetting-one stability, exactly the argument of TRACE2462 §2. More directly, TRACE2462's weighted one-port estimate follows from its full-boundary diagonal gap and Poisson-Jensen: $h^2\sum_i\int E|G_{ii}^0|^2\to0$. Indeed on the full sample $|G_{ii}|^2=H_i/(1-|\mu_i|^2)$; the same good Schur gap and $\int H_i=1$ for each fixed sample give $O_{a,b}(1/L+\varepsilon)$. The diagonal reset is a conditional analytic mean, so Jensen applies unconditionally. This estimate needs no mark restriction beyond boundedness.

The Poisson mean of each $H_i^0$ is the physical diagonal $H_i(U,z;R)$ by analyticity in the other phases. Hence the marked terminal first influence is
\[
 I_{1,M,N}=(hN/t^2)\int M_N X_R(U,z)dz+o(1).
\tag{A}
\]

Use the two-port notation of TRACE2462: $G_S^0=(I-tM_S)^{-1}$, $K=(hG_S^0-I)/t$, and $\delta=K_{ij}K_{ji}$. The already proved absolute estimate before the last analytic cancellation is
\[
 \sum_{i\ne j}\int E|\alpha\beta-1|\,|\delta| dz\to0.
\]
It survives an arbitrary bounded physical mark. At each fixed origin, the exact analytic Poisson mean over all other phases of $\delta=(h/t)^2G^0_{ij}G^0_{ji}$ equals $(h/t)^2 G(U,z;R)_{ij}G(U,z;R)_{ji}$. Therefore its summed mean is $(h/t)^2[\operatorname{Tr}G_R^2-\sum_i G_{R,ii}^2]$. Here the diagonal square error with $h^2$ prefactor vanishes by the same full-boundary estimate and analytic mean/Jensen (or directly by the physical fixed-date return gap at width R). The exact derivative is $\partial_R X_R=-2N^{-2}\Re\operatorname{Tr}(G_R^2-G_R)$. Moreover $\Re\operatorname{Tr}G_R=N(1+X_R)/2$ whose origin mean is $N$. Thus for real bounded $M_N$,
\[
 \sum_{i\ne j}\int M_N(z) E\Re(\alpha\beta\bar\delta)dz
 =-\frac{(hN/t)^2}{2}\int M_N(z)\partial_R X_R(U,z)dz+o(1).
\tag{B}
\]
This is the actual marked transmission: the unmarked cancellation of TRACE2462 is recovered by the exact $\int X_R=1$. It is generally not legitimate to delete this term for a nonconstant mark. The difference between $(hN/t)^2$ and $4b^2$ may also be taken outside at $o(1)$ cost: from the explicit resolvent spectral sum, $|\partial_R X_R|\le 2 e^{-R/N}/[N(1-e^{-2R/N})] X_R$, whose origin integral is uniformly bounded. All estimates are uniform for the bounded marks specified.

## 2. Pointwise positive martingale bound for auxiliary phase noise

This ingredient is finite and universal for any fixed unitary, not a new random-spectrum assumption. Set $X=X_a(WU,z)$ for a fixed origin $z$ and $x_0=X_R(U,z)$. Reveal phases in order and set $Y_i=E[X\mid w_1,\ldots,w_i]$, $Y_0=x_0$. By analytic Poisson mean these are the real positive Poisson traces at contractions with unrevealed rows set to $t$. Positivity follows from the Hermitian identity $G+G^*-I=G^*(I-T^*T)G\succeq0$ for the contraction $T=rz\widetilde W U$ (equivalently directly by conditional expectations). Define $H_i^{\rm full}=2\Re G(WU,z;a)_{ii}-1\ge0$, with $\sum_i H_i^{\rm full}=NX$.

Hold the other rows fixed, including hidden rows at $t$. Schur complement and the trace log-derivative give the section of the normalized analytic trace
\[
 H(w_i)=c_0+\frac{z\mu'(z)}{N}\frac{w_i}{1-w_i\mu(z)},\quad |\mu(z)|\le r,
\]
with the other rows allowed to be contractions. Schwarz--Pick for $v\mapsto v c_i(v)$ gives $|z\mu'|\le r(1-|\mu|^2)/(1-r^2)$ on the origin circle. The disk automorphism identity
\[
 B_\mu(w)-B_\mu(t)=\frac{(1-|\mu|^2)(w-t)}{(1-\mu w)(1-\mu t)},\quad B_\mu(w)=\frac{w-\bar\mu}{1-\mu w}
\]
shows $|H(w)-H(t)|\le2r/[N(1-r^2)]$. Thus the real martingale increments $\Delta_i=Y_i-Y_{i-1}$ are bounded by $C_a$ uniformly for all large N. Exact geometric-series Poisson variance for the section gives, with $v_i=E[\Delta_i^2\mid\mathcal F_{i-1}]$,
\[
 v_i\le \frac{4r^2h}{N^2(1-r^2)^2}\frac{1-|\mu|^2}{|1-t\mu|^2}
 \le C_a h\, E[H_i^{\rm full}\mid\mathcal F_{i-1}].
\tag{C}
\]
The final inequality uses the positive diagonal resolvent at the reset, $(1-t^2|\mu|^2)/|1-t\mu|^2$, which is precisely the conditional analytic mean of $H_i^{\rm full}$. In particular $E X^2=x_0^2+\sum E v_i\le x_0^2+C_a hN x_0\le x_0^2+C_{a,b}x_0$. This recovers a pointwise version of the coarse variance bound, not just its origin integral.

For fixed N possible large constants cause no integrability problem since each $Y_i$ is bounded by the finite spectral resolvent norm. Expand $(Y_{i-1}+\Delta_i)^4$, condition on $\mathcal F_{i-1}$ and use the centered increments and $|\Delta_i|\le C_a$. This yields
\[
 E X^4\le x_0^4+C_a'\sum_i E[(1+Y_{i-1}^2)v_i]
 \le x_0^4+C_{a,b}'E[(1+Y_*^2)X],\quad Y_*=\max_{i\le N}Y_i.
\]
The second inequality follows by (C), pulling out the predictable factor and summing $H_i^{\rm full}$, with $hN$ bounded. The elementary martingale maximal inequality $\|Y_*\|_4\le(4/3)\|X\|_4$ follows by stopping at the first time $Y_i\ge u$, giving $u\Pr(Y_*\ge u)\le E[X1_{Y_*\ge u}]$, then integration against $4u^2du$ and Hölder. Therefore
\[
 E X^4\le x_0^4+C_{a,b}'x_0+C_{a,b}''(E X^4)^{1/2}(x_0^2+C_{a,b}x_0)^{1/2}.
\]
Solving this scalar quadratic inequality in $(E X^4)^{1/2}$ proves
\[
 \sup_{N\text{ large},z:x_0\le K} E_w X_a(WU,z)^4\le C_{a,b,K}.
\tag{D}
\]
This estimate is pointwise in the original origin. No bound on the unmarked physical pair or cube is imposed. The same induction can extend to fixed integer powers, but fourth is sufficient here and we make no further claim.

## 3. Complete marked second ANOVA at a bounded physical cutoff

Assume now $|M_N(z)|\le C_M$ and $M_N(z)=0$ whenever $X_R(U,z)>K$. We use (D) to remove a previously retained error, **only on this physical cutoff**. Write J for the exact terminal pair interaction of TRACE2462. The signed cross term is evaluated in (B), and the quartic correction in the formula for J has already been proved negligible in absolute sum, hence under the bounded mark as well. It remains to compare $d_i d_j$ with $(h/t^2)^2 H_i^0H_j^0$.

For all pairs $0\le d_i\le(h/t^2)H_i^0$. On a good pair as in TRACE2462 §2 the matrix gap $\gamma=(1-r^2)L$ gives $|G^0_{ii}|^2\le H_i^0/(t^2\gamma)$, so
\[
 0\le (h/t^2)^2H_i^0H_j^0-d_id_j
 \le 2 h/(t^2\gamma)\,(h/t^2)^2 H_i^0H_j^0.
\]
Use TRACE2462's absolute conditional covariance estimate to replace the summed marked $h^2 H_i^0H_j^0$ by the full-boundary $h^2 H_i H_j$ expression, also with a good/bad pair indicator because it is measurable in the other phases. The full marked product sum is bounded by $(hN)^2\int |M_N| E X^2$ and the pointwise second moment following (C), since the physical mark vanishes for $x_0>K$. Thus good-pair loss has ordered limsup $O(1/L)$.

For bad pairs, use the same conditional covariance replacement and full-boundary positivity. The actual sample-dependent bad set $B(W)$ of TRACE2462 has $\limsup E|B(W)|/N\le\varepsilon$ for a fixed regular slab and return cutoff, and every bad pair touches it under every full extension. Let $Z_B=N^{-1}\sum_{i\in B(W)} H_i$. For each fixed sample $W$, origin integration gives $\int Z_B=|B(W)|/N$ since the set may depend on W but not on the origin. Hence $0\le Z_B\le X$ and, for $Q>0$,
\[
 \int E |M_N| Z_B X\le C_M Q E|B(W)|/N+ C_M Q^{-2}C_{a,b,K}
\]
by (D), splitting $X\le Q$ and $X>Q$. The bad marked product sum has limsup bounded by twice this quantity times $(hN)^2$. Take $N\to\infty$ at fixed cutoff lengths, then $\varepsilon\downarrow0$, $Q\to\infty$, and the good-gap parameters to $L\to\infty$ as in TRACE2462. No unmarked higher moment is invoked. This proves lossless replacement at the stated marked scale. The full-boundary diagonal self term $h^2\sum_i\int E H_i^2\to0$ already proved in TRACE2462 also holds with the bounded mark.

Combining these with (B), the exact signed pair formula of TRACE2462 gives the concrete **actual marked equality**
\[
 \boxed{I_{2,M,N}=(hN/t^2)^2\int M_N(z)E_w X_a(WU,z)^2dz +(hN/t)^2\int M_N(z)\partial_R X_R(U,z)dz +o(1).}
\tag{E}
\]
It is uniform over bounded physical cutoffs just described. In particular coefficients can be replaced by $4b^2$ here, since (C) bounds the marked square and the derivative has bounded origin L1. The equality retains the actual marked conditional positive square, and the term $\partial_R X_R$ is the surviving real transmission, with the sign fixed by the exact two-port algebra. The pointwise mark independence from auxiliary phases is essential throughout this argument. For unmarked M=1 the diagonal-product replacement has not been justified because $x_0$ need not be bounded and fourth moments are not known.

## Boundary relative to the actual Ward calculation

These are native marked ANOVA evaluations, not estimates of the complete unweighted screened Dyson residual. In particular (E) is consistent with the leading second Taylor coefficient of the scalar radial-mask formula and cannot be interpreted as a differentiation of its dimension limit. The actual Gram discrepancy contains **same generator label** products $N\sum_i\langle e_i,u(U)e_i\rangle\langle e_i,v(U)e_i\rangle$ at fixed micro-probes, with mean Haar scale. TRACE2462 removes cross-port covariance at $h^2\sim N^{-2}$ times the sum; it only gives $N^{-2}\sum_i\int E H_i^2=o(1)$, not the $N^{-1}$-scaled same-label limits required by weighted-to-unweighted Ward. Also the Poisson phase semigroup generator on the row torus is $-N^{-1}\sum_i |D_i|$, so its second derivative is $N^{-2}[-\sum_i\partial_{d_i}^2+\sum_{i\ne j}|D_i||D_j|]$. The Brownian part of a smooth spectral gradient-field Ward lies at order $1/N$ when $C$ is of Haar order; knowing the cross correction at order $o(1)$ does not isolate it. TRACE2383 establishes symmetric stability but not that same-label variance/score combination or the needed subleading signed cross error. We do not infer unweighted Ward, a projected unmatched upper, or the canonical pair limit from (A)--(E).
