# Every proper affine displacement test, with the exact native orbit moduli, is compatible with an arbitrary pin

**Information boundary, not a phase reassignment of the actual native map.** Fix the literal root group of W6, $G_m=\ker(T^m-I)$, $T$ as TRACE1972, $H=\log(3+2\sqrt2)$, $N=41^n$, $N<m<2N$. Let $P_m$ be the exact least-period-$m$ roots. Preserve the actual absolute corrected weights $b_x=|\beta_{m,N}(x)|$ for every $x\in P_m$, constant along each oriented orbit. Use only the native pressure and pointwise bounds $\sum_{x\in P_m}b_x^2=1+O(e^{-c m})$ and $\max b_x^2\le C e^{-(H-\kappa)m}$, with fixed $\kappa<H/20$ (the literal tiny fixed-kick bound is much stronger; the pressure after primitive excision follows by cardinality). No actual primitive action or W17 identity is assumed for the new phases.

For **each** desired complex number $s$ with $|s|\le B N$ (fixed $B$), there is an assignment $\widetilde\beta(x)=b_x z_{[x]}$ of unit phases constant along each true primitive orbit such that
\[
 \sum_{x\in P_m}\widetilde\beta(x)=s
\]
exactly and, simultaneously for EVERY proper divisor $h\mid m$, EVERY translate $u+G_h$, including the half-period subgroup when $m$ is even,
\[
 \left|\sum_{\substack{x,y\in P_m,\ [x]\ne[y]\\ y-x\in u+G_h}}
       \widetilde\beta(y)\overline{\widetilde\beta(x)}\right|\le C_B e^{-c' m}. \tag{1}
\]
Thus even completion of the full proper affine sector (including the current open $k=2$) at stronger-than-established exponential precision, and exact knowledge of *every* physical primitive modulus, cannot determine the unmarked pin without phase-sensitive information outside these tests. The full distinct primitive signed total can be $|s|^2-m(1+O(e^{-cm}))$, e.g. zero, $-m$ or $N-m$. No assignment is alleged to come from the physical action, its common N-independent lift, or a single exact unitary family. This is a finite-dimensional inverse-data obstruction to a particular route, not a denial of BGS.

## Proof

Write $i$ for the primitive oriented orbit, $a_i=m b_{x\in i}$, $L_1=\sum_i a_i$, $D=|G_m|\asymp e^{Hm}$. Then $\sum_i a_i^2=m(1+O(e^{-cm}))$, $L_1\ge c e^{(H-\kappa)m/2}$ by $\sum b^2\le(\max b)\sum b$, and number of orbits $M\le D$.

For any proper affine coset $E=u+G_h$ put
\[
 A^E_{ij}=\sum_{\substack{x\in j,y\in i\\y-x\in E}}b_yb_x\quad(i\ne j),\qquad A^E_{ii}=0.
\]
Each orbit pair contains at most $m^2$ terms, and each x has at most $|G_h|$ displacements. Hence Cauchy and $h\le m/2$ give uniformly
\[
 \|A^E\|_F^2\le m^2 D|G_h| (\max b)^4\le C m^2 e^{-(H/2-2\kappa)m}.
\tag{2}
\]
All tests number $\le m D$. All row/column sum vectors have Euclidean norm $\le\sqrt M\|A^E\|_F$ and $\sum_{ij}|A^E_{ij}|\le M\|A^E\|_F$. For self-contained concentration let independent $z_i$ be Haar on the unit circle, and set
\[
 Z_i(\alpha)=z_i\exp(i[\alpha\bar z_i+\bar\alpha z_i]),\quad
 r=4(BN+2m+1)/L_1,\quad |\alpha|\le r.
\]
These phases have modulus one, mean $\mu(\alpha)=O(r)$, and centered independent variables $X_i=Z_i-\mu$ bounded by two. They are Lipschitz with constant 2 in the real Euclidean alpha-plane. For any independent centered complex $X_i$ bounded by two, elementary linear moment bound $\|\sum c_i X_i\|_{2p}\le C\sqrt p(\sum|c_i|^2)^{1/2}$ follows by symmetrizing with an independent copy (conditional Jensen) then independent Rademacher signs: for real coefficients the product cosh bound gives subgaussian tails and moment integration, and split real/imaginary parts. For a zero-diagonal matrix $A$, choose a random subset I by independent fair bits. Since $A_{ii}=0$, the quadratic polynomial $\sum A_{ij}X_i\bar X_j$ equals four times the subset-expectation of the restriction $i\in I,j\notin I$. Jensen/Minkowski followed by the linear inequality conditionally on the second group gives
\[
 \|\sum_{i\ne j} A_{ij}X_i\bar X_j\|_{2p}
 \le 4 C\sqrt p\left\|(\sum_i|\sum_jA_{ij}\bar X_j|^2)^{1/2}\right\|_{2p}
 \le C' p\|A\|_F.
\]
The final step uses triangle in $L^p$ on the squared sum and the same linear inequality. Expanding $Z_i=X_i+\mu$ now bounds the full tested off-diagonal polynomial in $L^{2p}$ by
\[
 C[p+r\sqrt{pM}+r^2M]\|A\|_F. \tag{3}
\]
Since $r=O_B(m e^{-(H-\kappa)m/2})$, $M\le Ce^{Hm}$, (2) and (3), with $p=\lceil m\rceil$, are at most a polynomial times $e^{-(H/4-2\kappa)m}$. In particular $\le e^{-c_0m}$ for a fixed $c_0>0$. Markov gives failure probability at threshold $e^{-c_0m/2}$ bounded by $e^{-c_0m p}$. The function of alpha has Lipschitz constant $\le4\sum |A_{ij}|\le4M\|A\|_F\le e^{C_0m}$. Choose a deterministic Euclidean $e^{-(C_0+c_0+1)m}$-net of the disk including its boundary; it has $e^{O(m)}$ points and the alpha error is exponentially smaller than the threshold. Union bound over all tests and net points, therefore, yields (1) **uniformly** throughout this disk with probability tending to one. No choice of a separate random family per tested coset is made.

The random initial pin and its second-harmonic analogue $S_0=\sum a_i z_i,S_2=\sum a_i z_i^2$ have squared expectations $\sum a_i^2=O(m)$. Markov gives both $\le m$ with probability $1-O(1/m)$; select any phase family satisfying these and the uniform tests. The actual pin at alpha is
\[
 S(\alpha)=S_0+i\alpha L_1+i\bar\alpha S_2+R(\alpha),\quad
 |R(\alpha)|\le C L_1|\alpha|^2,\quad
 \operatorname{Lip}_{|\alpha|\le r}R\le C L_1 r. \tag{4}
\]
The remainder follows from the real Taylor estimate for $e^{it}$ and its first derivative, with $t=\alpha\bar z+\bar\alpha z$ real. The equation $S(\alpha)=s$ is the fixed point
\[
 \alpha=-i(s-S_0)/L_1-\bar\alpha S_2/L_1+i R(\alpha)/L_1.
\]
By the chosen r, the constant term has magnitude at most r/4, the other terms are bounded by $r(m/L_1+Cr)$, and their Lipschitz constant is $m/L_1+Cr=o(1)$. For all sufficiently large m this self-map of the closed disk is a strict contraction, giving the exact prescribed complex pin. The phase choice therefore leaves (1) intact. The sum over all distinct primitive pairs is the square of the pin minus $\sum a_i^2$ exactly. All individual modulus claims follow from the unit phases. For comparison with the pressure-subtracted definition in the direct proper-period lemma, same-geometric pairs in an affine coset are not needed in (1). In fact their nonzero-lag mass is exponentially small under the same pointwise bound: except at even m with h=j=m/2, fiber count $|G_h||G_{\gcd(j,m)}|\le C e^{5Hm/6}$. In that exceptional case, with $A=T^h$, $\operatorname{im}(A-I)\subset\ker(A+I)$ on $G_m$; its intersection with $G_h=\ker(A-I)$ lies in $\ker2$ of cardinal at most 4. Every translate therefore admits at most four possible v in the image, each with fiber $|G_h|$. This too is exponentially small, and v=0 is the separately fixed exact diagonal. Improper endpoints are absent in the assignment; their original phase values are not preserved. No additional claims about repeats or W17 are made.
