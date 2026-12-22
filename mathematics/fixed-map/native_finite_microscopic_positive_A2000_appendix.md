# Actual finite nonlinear positive word subtotal at the fixed micro radius 2000/N

**Technical appendix to:** [BGS-TRACE-1013](native_finite_microscopic_count_and_selected_near_through32.md).

Throughout this appendix, use the original literal zero-character \(U=e^{iN10^{-80}A_N}M_N\) at \(N=41^{30},41^{31},41^{32}\), with the original unweighted squared tent and no contact-length cutoff. In the actual primitive one-arm crossed contact, the complete **signed multiple-return band with at least one true nonzero phase contact in \(0<|\theta|<2000/N\) radians** is strictly \(>.61,>.61,>.03\), respectively. This is a fixed microscopic radius five hundred times smaller than the earlier \(10^6/N\) argument. It does not sign the microscopic \(.1/N\) sparse band or give a result at another N, arbitrary cutoff, or along the tower.

## 1. Two-sided true scalar mass at the useful scale

Use the audited TRACE-997 W1 in turns against the actual common-phase bare grid (\(T=5N/41\), \(c_n=T W_{1,\mathrm{turns}}\le 965/10^7\)) and TRACE-807 exact bare multiplicities. An optimal coupling on labeled atoms is a permutation; let \(q_a\) be its individual circular displacement in bare-grid units, so \(\sum q_a\le c_nN\). Put \(d_{\max}\le257\), \(D_{ab}\) the cyclic distance in bare indices, \(s_x=5x/(82\pi)\), and let \(F(x)=\nu\{N|\theta|\le x\}\) for the actual scalar normalized ordered gap measure (it includes the \(1/N\) diagonal). The true primitive crossed compressed measure has this scalar trace, with weight \(1/N^2\) per ordered label, independent of eigenvectors; TRACE-1005 identifies its exact stationary weight \(1/N\).

For a true pair in this ball, \(D_{ab}\le q_a+q_b+s_x\). If \(D_{ab}\le J=\lceil s_x\rceil\), the bare count for each shift is at most \(\sum_j d_j^2=(42/5)N-37/5<8.4N\), by exact same-center count and Cauchy. There are at most \(2J+1\le 2s_x+3\) centers shifts, with possible repetition only an overcount. If \(D_{ab}>J\), assign the unordered pair to its larger displaced endpoint. For fixed endpoint at most \(2(\lfloor 2q_a+s_x\rfloor-J)_+\le4q_a\) additional distinct centers are possible; each has at most \(d_{\max}\) labels. Restoring order gives an excess at most \(8d_{\max}c_n N\le .198404 N\), with ties arbitrary and no seam assumption. Thus
\[
  F(x)\le(25.4+.327x)/N .
\]
This holds for all \(x\ge0\), using \(\pi>157/50\) for the slope and noting that when \(x\ge\pi N\) the displayed RHS is already \(>1\).

For the specific cutoff \(A=2000\) a genuine **strict** lower is available too. Take \(J_0=\lfloor s_A-1\rfloor\) and select all bare pairs with cyclic shift in \([-J_0,J_0]\); the shifts are distinct since \(J_0<T/2\). For each shift there are at least \(8N\) ordered bare pairs, by \(d_{j+l}\ge8\). Drop all pairs with any label \(q>1/4\). There are at most \(4c_nN\) such labels, and their deleted ordered incidence is at most \(8c_nN\,d_{\max}(2J_0+1)\), even if all bad labels are concentrated. Good shifted pairs have actual gap in grid units at most \(J_0+1/2<s_A\). Therefore
\[
 F(A^-)\ge (8-8c_nd_{\max})(2J_0+1)/N
      \ge (.302A-24)/N .
\]
Use \(8-8c_nd_{\max}\ge7.8\), \(2J_0+1\ge 2s_A-3\), and \(\pi<22/7\) for the last directed guard. This strict CDF bound includes the actual diagonal on both sides; no extra \(1/N\) factor is lost when subtracting it.

Write \(\Delta=A/N,\ I_\Delta=\int_{|\theta|\ge\Delta} |\theta|^{-2}\,d\nu\). Layer cake for scaled distances x gives
\[
  I_\Delta/N=2N\int_A^\infty \frac{F(t)-F(A^-)}{t^3}\,dt
   \le 49.4/A^2+.352/A=:J_A=.00018835 .
\]
At another larger scale Y when no strict lower is used the same proof gives \(I_{Y/N}/N\le25.4/Y^2+.654/Y\). This improves the \(\Delta^{-2}\) calculation from the one-sided dyadic CDF bound; it uses actual transported pairs and preserves any true atom at the cutoff in the far part.

## 2. Original canonical nonlinear formulation and static endpoint

For the true primitive crossed sensor P of rank d, put \(M(d\theta)=P E_V(d\theta)P\), \(B=M(\{0\})\), far \(M_f\) on \(|\theta|\ge\Delta\), and near \(M_n\) on \(0<|\theta|<\Delta\). The actual contact C, far-retaining contact \(C_f\), and static endpoint are
\[
 C=I+\int k_\theta M,\quad C_f=I+k_0B+\int_f k_\theta M,\quad
 C_e=\mathsf A+k_0B,\quad \mathsf A=I+\int_f k_\theta(1)M,\qquad
 k_\theta(z)=ze^{i\theta}/(1-ze^{i\theta}).
\]
Since \(\mathsf A+\mathsf A^\ast-B=I+M_n(\mathbb T)\), all three are accretive by \(I/2\) for \(|z|<1\). Their inverse norms are at most two and \(H_\bullet=I-C_\bullet^{-1}\) is Schur. The static \(H_e\) can have a constant coefficient, which does not contribute in the tested band. The full and genuinely far-filtered endpoint \(H,H_f\) have constant coefficient zero. Thus
\[
 Q_{\mathrm{near}}=\mathcal L_N \operatorname{tr}_d[C-2I+C^{-1}-(C_f-2I+C_f^{-1})]
\]
is an exact inclusion of all words with at least two returns and at least one true nonzero near contact, not a few-return truncation.

For \(F_N(\alpha)=\sum_m w(m/N)e^{-im\alpha}\), the exact unweighted normalized \(L^1\) bound is \(\|F_N\|_1<16\). For completeness \(N=4h+1\), center \(3N/2\) is half-integral and centered coefficients at \(\pm(j+1/2)\) are \(a_j=(16/N)^2(h-j-1/4)^2\) for \(0\le j<h\), zero after. They decompose by nonnegative convex second differences into paired triangle products of Dirichlet sums of lengths \(\ell,\ell+1\), whose half-integer-centered coefficients are \(\ell-j\) for \(0\le j<\ell\). By Parseval/Cauchy each product has normalized \(L^1\le\sqrt{\ell(\ell+1)}\le \ell+1/2\). Summing those positive weights gives \(a_0+(a_0-a_1)/2<16\). Thus the actual full linear return cost is at most 16. The exact raw stationary band is \(8/3\) up to \(32/N\) since \(\operatorname{tr}_d B=1/N\) and tent variation 32.

To bound the effective linear cost, write \(X=\mathsf A^{-1}B^{1/2}\), \(Y'=B^{1/2}\mathsf A^{-1}\), \(S=I-B^{1/2}\mathsf A^{-1}B^{1/2}\). Woodbury gives coefficients \(XS^{m-1}Y'\) for \(m\ge1\). Accretivity above shows \(X^\ast X\preceq I-S^\ast S\) and \(Y'Y'^\ast\preceq I-SS^\ast\). Factor each trace in all \(m\) splittings \(X S^\ell\cdot S^{m-1-\ell}Y'\), then Cauchy and telescope the two squared defect sums. This gives \(m|\operatorname{tr}_d[XS^{m-1}Y']|\le1\) and effective cost \(\le312/175+28/N\). Indeed \(\int w(t)/t\le312/175\) by even center and normalized variance \(1/160\), with \(1/(1-z^2)\le1+(36/35)z^2\) at \(|z|\le1/6\); its variation is bounded by \((4/5)\cdot32+(16/25)\cdot (8/3)<28\). The original signed band is therefore bounded below by \(V_N-16-8/3-312/175\) minus the far-core, tail, raw-far and \(60/N\) errors, all derived next.

## 3. Sharp actual tent moment and trace-ideal transfer

Use \(\alpha=y/N\), core \(|y|\le a=A/2=1000\), and \(Y=41^7\), \(N\ge41^{30}\). The continuum Fourier modulus of the unweighted squared tent is
\[
 g(y)=256[1-\operatorname{sinc}(y/4)]/y^2,\quad g(0)=8/3.
\]
It is nonnegative after removing the centered phase. The **actual** sampled kernel differs from this modulus after division by N by at most \((32+(8/3)|y|)/N\) via the complex total variation of \(w(t)e^{-iyt}\). Globally \(|F_N(\alpha)|\le1280/(N\alpha^2)\) on \(0<|\alpha|\le\pi\), since two grid differences have l1 norm \(\le512/N\) from \(\operatorname{Var} w'=512\). We use the Riemann comparison only through \(|y|\le Y\); beyond Y the genuine discrete bound suffices.

On the core let \(\rho\uparrow1\) at fixed N. For each far small gap \(\Delta\le|\theta|\le.1\), take \(c=.999\), \(K=cA=1998\), \(|1-e^{i\theta}|\ge c|\theta|\). The exact resolvent difference uses denominator \(|1-e^{i\theta}|\,|1-ze^{i\theta}|\); the second factor is bounded below by \(c|\theta|-|\alpha|-(1-\rho)\). Retaining its actual y-dependence, the inverse-difference normalized trace norm contribution in the radial limit is bounded by
\[
 \frac4{c^2}\frac{|\alpha|\, I_\Delta}{1-|y|/K}.
\]
This uses positivity of M, \(\|\int f\,M\|_{1,\mathrm{norm}}\le\int |f|d\nu\), and inverse norms at most two. It is not a measurement of the operator norm of the raw gap measure. For \(|\theta|>.1\) the global chord bound and small core give difference kernel \(\le5|\alpha|/|\theta|^2\) in the limit, contributing at most \(2000|\alpha|\) after inverse transfer. The radial bounds are uniform close enough to one, and their \((1-\rho)\) pieces vanish for the finite weighted limit; in the core far phases have distance at least \(\Delta-a/N>0\).

For \(0\le y\le4\), \(g(y)\le8/3\); for \(y\ge4\), \(g(y)\le256(1/y^2+4/y^3)\). In the core moment integral,
\[
 \frac1\pi\int_0^a\frac{yg(y)}{1-y/K}\,dy
 \le M_*:=\frac1{\pi_{\rm lo}}\left[\frac{64/3}{1-4/K}
       +256\bigl((1+4/K)\,6.22+1\bigr)\right],
 \qquad \pi_{\rm lo}=157/50.
\]
Use \(1/[y^2(1-y/K)]=1/y^2+1/[K y(1-y/K)]\). The log from the \(y\ge4\) integral is at most \(\log[a/(4(1-a/K))]<6.22\), verified by the positive truncated exponential series. The plain moment without its inverse weight is also bounded by \(M_*\). With \(R_1=(16a^2+(8/9)a^3)/(\pi_{\rm lo}N)\), the core cost is at most
\[
 4J_A c^{-2}\bigl(M_*+R_1/(1-a/K)\bigr)+2000(M_*+R_1)/N .
\]
Outside the core, both endpoints are Schur. The doubled angular tail is bounded by
\[
 2\left[\frac{256}{\pi_{\rm lo}}\left(\frac1a+\frac2{a^2}\right)
   +\frac{32Y+(4/3)Y^2}{\pi_{\rm lo}N}+\frac{1280}{\pi_{\rm lo}Y}\right],
\]
where the middle term is the actual Riemann error through Y, and the final term is the discrete bound after Y. The raw far cost is bounded separately by
\[
 256(1+4/A)J_A
   +(32+(8/3)Y)(25.4+.327Y)/N
   +1280\bigl(25.4/Y^2+.654/Y\bigr).
\]
This uses the actual CDF again for the Riemann error up to Y and the far-raw tail beyond Y, not an operator norm substitution. All sums use the original tent and no \(\rho\)-modified coefficients survive in the limit.

## 4. Directed finite signs and scope

The exact verifier replays the original W1 clock lower \(V_N>21.72712406,21.72481347,21.14292525\) at \(m=kT/41^j\), \(j=0,1\), with j=1 excluding 41-divisible k and 4+164 marks. It checks all rational angular constants just stated, taking worst N only in errors where allowed. Exact upper component decimals are core \(0.450272953153\), two Schur tails \(0.163383443677\), raw far \(0.048314039499\), and \(60/N\). Their total is strictly \(<0.662\), and the residual lower endpoints exceed \(0.615629814148,0.613319224148,0.031431004148\). Thus the exact original finite positive nonlinear claim follows. The accompanying exact rational replay agrees under ordinary and optimized Python.

The validity of this estimate does not depend on a model for the true positional eigenvectors. It does not determine the signed nonlinear sum at the much smaller \(0.1/N\) cutoff: scalar gap transport fixes the direct term, but not the compressed mixed overlaps entering the nonlinear return.
