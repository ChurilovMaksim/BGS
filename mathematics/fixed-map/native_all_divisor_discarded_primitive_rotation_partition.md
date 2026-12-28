# Complete arithmetic localization of the discarded primitive negative rotation interference at the unmodified pin

**New candidate.** Use the actual odd $N$, literal $U=e^{iN10^{-80}A_N}M_N$, $aN\le m\le bN$. For true position words let $f(x)=\prod U_{x_j,x_{j+1}}$, $d=y-x$, $L_m=6I-S_m-S_m^{-1}$ and $r=L_m d$. Let $\mathcal R_m$ be the all-clean, zero-obstruction liftable physical forces of TRACE2064, and $\operatorname{per}(r)$ their minimal cyclic period. Fix **any** divisor factorization $m=kp$, even with both factors tending to infinity. Write $\Sigma_p r=(\sum_{i=0}^{k-1}r_{ip+j})_{j=0}^{p-1}$, and for $s\bmod m$ put
$$ C_{s,p}=L_p(S_p^s-I)\quad\text{on }G_p=(\mathbb Z/N)^p,\qquad
 A_{m,p}(b')=\sum_{s=1}^{m-1}\frac{\mathbf1_{b'\in\operatorname{im} C_{s,p}}}{|\operatorname{im} C_{s,p}|}.\tag{1}$$
There is $c>0$ uniform in $m,p,b'$ on the band such that:
$$
\begin{split}
 \sum_{\substack{r\notin\mathcal R_m,\ \operatorname{per}(r)=m,\ \Sigma_p r=b'\\
                     y\text{ a rotation of }x}}
         f(x)\overline{f(y)}
      &= A_{m,p}(b')+O(e^{-c\sqrt{m\log N}}),\\
 \sum_{\substack{r\notin\mathcal R_m,\ \operatorname{per}(r)=m,\ \Sigma_p r=b'\\
                     y\text{ not a rotation of }x}}
         f(x)\overline{f(y)}
      &=-A_{m,p}(b')+O(e^{-c\sqrt{m\log N}}).
\end{split}\tag{2}$$
Each sum is over **all** ordered actual coordinate pairs satisfying the displayed properties, counted once, with no phase restrictions or nonphysical marks. Positive and negative here denote the two leading real *subtotals*: an individual nonrotation amplitude need not have negative real part, and for $b'\ne -b'$ its summed error may be complex. The entire primitive discarded subtotal on any target is already $O(e^{-c_0m})$. For fixed $p$ all errors in (2) are $O_p(e^{-c_p m})$. For $p\ge\epsilon\sqrt{m/\log N}$ with a fixed sufficiently small $\epsilon$, (2)'s main term can be replaced to the same uniform accuracy by $(k-1)\mathbf1_{b'=0}$.

In particular for $p=1$, **exactly zero total physical force modulo N** carries $m-1+O(e^{-cm})$ positive and $-(m-1)+O(e^{-cm})$ nonrotation interference on the discarded primitive set. Every other target has $O(e^{-cm})$ signed nonrotation subtotal, and no rotations there at all. In the canonical nonnegative $N^{-2}$-weighted clock sum the zero-total *discarded* nonrotation term tends to $-4$, although the entire zero-total event under the positive complete-force Plancherel law of the dual-bias theorem has mass $1/N+O(e^{-cm})$. This is a compartment in the exact fixed pin, **not** a proposed value of the full signed trace, $V_N$, or its surviving primitive complement.

## 1. Uniform discarded-coset Ward test, including force primitivity

TRACE2066 §2 and TRACE2064 §4 bound uniformly over all characters $v$:
$$\left|\sum_{r\notin\mathcal R_m}B(r)e_N(v\cdot r)\right|\le Ce^{-c_0m},\qquad
     B(r)=\sum_{x,y:L_m(y-x)=r}f(x)\overline{f(y)}.$$
The band and literal $\tau,\delta=10^{-75}$ are the ones in those Ward bounds. An affine coset indicator has normalized Fourier coefficients with $\ell^1$ norm one (empty set costs zero), so intersecting the discarded set with arbitrary affine equations on $r$ preserves this estimate. More explicitly Möbius on the divisors of $m$ expresses $\mathbf1_{\operatorname{per}(r)=m}=\sum_{q\mid m}\mu(m/q)\mathbf1_{S^qr=r}$. The simultaneous constraints $S^q r=r$, $\Sigma_pr=b'$ form one affine or empty set. At most $m$ tests therefore give the exponential smallness of the entire primitive discarded target, without inferring monotonicity of signed restrictions. Hence it suffices to find the positive rotation mass there.

## 2. Positive rotation primitivity and cleaning are negligible corrections

For $y=S_m^s x$, $r_s=L_m(S_m^s-I)x$ and the weight is exactly $\mathfrak p(x)=\prod_j P_{x_j,x_{j+1}}$ for $P=|U|^2$. FM021/TRACE473 give $\max P\le C_0/N$, $C_0=200^2$, $\|P-J\|\le\rho<1$ on constants-complement, $J=\mathbf1\mathbf1^*/N$, and $\sum_x\mathfrak p(x)=\operatorname{Tr}P^m=1+O(N\rho^m)$. For every nonidentity $s$, the all-clean positive subset is $O(e^{-c_1m})$ by TRACE473's proof on the complement of the extensive $10^{-30}$ force detector; all-clean at $10^{-75}$ is contained in that complement. This covers liftability without estimates for a signed subfamily.

For every proper divisor $q\mid m$ and $0<s<m$ the condition $S^qr_s=r_s$ is the homogeneous stencil
$$(S_m^q-I)L_m(S_m^s-I)x=0.\tag{3}$$
Its row word with coincident columns combined is a nonzero *integer* cyclic stencil: evaluate on a primitive complex $m$th root, at which both differences are nonzero and the symbol of $L_m$ is $6-2\cos(2\pi/m)>0$. Its support has at most 12 offsets, coefficients bounded by 32 independent of all $q,s,m$. For large $N$ a fixed nonzero integer row coefficient $c_*$ is nonzero modulo $N$ even if not invertible. Let $T$ be the common support-offset set; greedily select at least $m/(3|T|)^2$ of its translated rows for which $j+T+\{-1,0,1\}$ are pairwise disjoint (each choice forbids at most $(3|T|)^2$ starts). In each selected row choose the pivot at the one translated $c_*$ column. The pivots are not neighboring cycle dates and no selected constraint uses another pivot. Conditional on all other coordinates the single congruence permits at most $\gcd(N,c_*)\le |c_*|$ pivot values. Summing its two actual $P$ factors costs at most $|c_*|C_0^2/N^2$. Equivalently replace those two edges by $(|c_*|C_0^2/N)J$ between the neighboring labels. The newly shortened cycle with $P$ and at least one $J$ traces to one since $PJ=JP=J^2=J$; removing pivots simultaneously shares no replaced edge. The positive weight of (3) is consequently $\le(C/N)^{c_2 m}$ uniformly. The union over $s,q$ is superexponentially small. FM021's overcount bound $m^2N(C_0/N)^{m/2}$ controls passing from the sum over shifts to once-counted pairs, or directly note that a word with a proper period gives periodic force for every rotation. The identity shift always gives zero (hence imprimitive) force and is omitted.

It remains to evaluate $\sum_x\mathfrak p(x)\mathbf1_{C_{s,p}\Sigma_px=b'}$ uniformly over all $s,p,b'$; exact commutation $\Sigma_p L_m(S_m^s-I)=L_p(S_p^s-I)\Sigma_p$ uses only cyclic indices and no division by $k$.

## 3. Small-p readout and all-divisor crossover

For $v\in G_p$, the characteristic function of the positive rotation source measure $\Sigma_p x$ before applying $C_{s,p}$ is exactly
$$ \sum_x\mathfrak p(x)e_N(v\cdot\Sigma_px)
    =\operatorname{Tr}\prod_{j=0}^{m-1} D_{v_{j\bmod p}}P,\qquad D_z=\operatorname{diag}(e_N(zu)).
 \tag{4}$$
At $v=0$ this is $\operatorname{Tr}P^m$. At every nonzero site $z$, $JD_zJ=0$ exactly even for an imprimitive residue; $P$ reduces its constant line, equals identity there, and its norm on the complement is at most $\rho$. Thus $\|P D_z P\|\le\rho_1<1$ uniformly: for a unit input whose complementary component has norm at least $1/3$, the first $P$ contracts by $\sqrt{1-(1-\rho^2)/9}$; otherwise the constant component after $D_zP$ has norm at most $1/3$, and the second $P$ gives at least the same contraction. This argument uses no normality of $P$. The number of active sites in (4) is $k\operatorname{wt}(v)$; a cyclic greedy packing provides at least a third as many nonadjacent active sites, so the two-link blocks use disjoint copies of $P$. Therefore (4) is bounded by $N\rho_1^{k\operatorname{wt}(v)/3}$ for $v\ne0$. Fourier Parseval/Cauchy now gives total variation of the *normalized* $\Sigma_px$ from exact Haar on $G_p$ at most $C N^{1+p/2}\rho_1^{k/3}$ when $\operatorname{Tr}P^m\ge1/2$. For $p\le\epsilon\sqrt{m/\log N}$ with small fixed $\epsilon$, $k=m/p$ makes this $O(e^{-c\sqrt{m\log N}})$; for every fixed $p$ it is exponentially small in $m$. Applying $C_{s,p}$ cannot increase TV, and pushes uniform exactly to uniform on its image. Multiplying back $\operatorname{Tr}P^m$ costs $O(N\rho^m)$. This comparison includes all targets simultaneously in TV in this range.

For larger $p$ and $p\mid s$, $C_{s,p}=0$, giving exactly the point mass at zero times $\operatorname{Tr}P^m$. Otherwise, the rows of $C_{s,p}$ again form a nonzero cyclic integer stencil: test on a primitive complex $p$th root. Its support $T\subset\mathbb Z/p$ has at most six elements and nonzero coefficients have magnitude at most 16. Use the same disjoint-enlarged-row selection, this time on the $p$ **residues**. In each selected $j+T$ choose one pivot residue $j+t_*$. Only one of the $k$ original positions over this residue is used as the variable pivot, for instance its representative in $[0,p)$; all other positions in this and every other nonswitched residue are conditioned upon. Disjoint supports modulo $p$ prevent one chosen pivot entering any other selected row, even though each row tests sums over all $k$ layers. Nonadjacency modulo $p$ guarantees disjoint incident edges in the true $m$-cycle. Thus, for any target,
$$\sum_x\mathfrak p(x)\mathbf1_{C_{s,p}\Sigma_px=b'}\le(C/N)^{c_3p}.$$
Also $|\ker L_p|\le N^2$ by its order-two recurrence and $|\ker(S_p^s-I)|=N^{\gcd(s,p)}$. Consequently the uniform comparison atom is at most $N^{-p+\gcd(s,p)+2}\le N^{-p/2+2}$, even for composite $N$. Both bounds are $O(e^{-c\sqrt{m\log N}})$ in the large-$p$ range, uniformly in $s$. Of the nonidentity shifts exactly $k-1$ have $p\mid s$. Summing polynomially many uniform errors proves (1)--(2). Large-$p$ bounds are *absolute* on individual atoms, not TV nor relative estimates for tiny atoms.

At $p=1$, $S_1=I$ so $C_{s,1}=0$ for every shift; its leading $m-1$ mass is exact before the exponentially small exclusions and stochastic normalization. The normalized canonical weight $w(t)=16(1-4|t-3/2|)_+^2$ has integral $8/3$ and by symmetry $\int t w(t)\,dt=4$. The canonical $-4$ follows by Riemann sums; it is paired by the very same $+4$ rotation mass in the discarded zero-total class. For perspective, at this same zero-total target the *sum of complete* clean plus discarded, rotation plus nonrotation, still has the unknown coherent pin behavior in general; small positive Plancherel mass is no bound on importance to a first signed subtotal.

## 4. A complete joint signed measure theorem at up to order $N/\log N$ microscopic readouts

Define $\Lambda^-_{m,p}(b')$ as the second signed subtotal in (2). For each $D>0$ there is $C_D$ such that
$$\boxed{\quad k\ge C_D\log(Np)\ \Longrightarrow\
             \sum_{b'\in G_p}|\Lambda^-_{m,p}(b')+A_{m,p}(b')|\le O_D(N^{-D}).\quad}\tag{5}$$
Thus the full, *unnormalized* physical signed nonrotation distribution on these targets is approximated simultaneously on **every nonlinear union of targets** or test of absolute value at most one. After the minus sign its comparison mass is $m-1$, not one. The analogous total-variation statement holds with a positive sign for the true discarded rotation mass.

Indeed keep the full Hamming weight in (4), set $\gamma=\rho_1^{1/3}<1$, and sum squared Fourier errors before taking Cauchy. The TV error of the normalized positive source law $\Sigma_p x$ from product uniform is at most
$$ C N\{[1+(N-1)\gamma^{2k}]^p-1\}^{1/2}, $$
by the binomial Hamming enumerator. This is $O_D(N^{-D-3})$ for $k\ge C_D\log(Np)$ after increasing $C_D$. Pushforward by every $C_{s,p}$ costs no error; unnormalize, sum over all $s$, and discard the imprimitive/clean rotations and overcounts with their previous *global positive* bound. For the unpartitioned Ward term in §1, the absolute value at each target is $O(e^{-c_0m})$. Even paying $N^p$ for all targets costs $O(e^{-c_0m/2})$ after increasing $C_D$, since $p=m/k$. The finite-band exponential constant may be tiny but is fixed. This proves (5) for complex signed measures without any assumption that nonrotation terms themselves have one sign.

## 5. Explicit arithmetic strata including the literal $41$-adic tower

For $g\mid p$, put $H_g=\{z:\sum_{i=0}^{p/g-1}z_{j+ig}=0\ (0\le j<g)\}$. If $\gcd(s,p)=g$, then $\operatorname{im}(S_p^s-I)=H_g$: the $g$ cycles are exactly the residue classes modulo $g$, and a prescribed zero-sum difference integrates around each cycle with a free initial label. Therefore
$$ A_{m,p}=(k-1)\mathbf1_{b'=0}
     + k\sum_{\substack{g\mid p\\ g<p}}\varphi(p/g)
               \frac{\mathbf1_{b'\in L_p H_g}}{|L_p H_g|}.\tag{6}$$
Here and in (1), a scalar indicator is identified with the corresponding point mass when no argument is displayed. The cardinality has a two-coordinate closed formula. Set
$$ A=\begin{pmatrix}0&1\\-1&6\end{pmatrix},\qquad
    T_{p,g}=\sum_{i=0}^{p/g-1} A^{gi}.$$
Then
$$ |L_pH_g|=N^{p-g}/|\ker_{(\mathbb Z/N)^2} T_{p,g}|.\tag{7}$$
Indeed $|H_g|=N^{p-g}$ by one freely solved sum per cycle. A word in $\ker L_p$ is determined by $w=(z_0,z_1)^t$ with successive pairs $A^j w$. The sum word on the $g$ residues also satisfies the same recurrence. Its first two consecutive entries are the two coordinates of $T_{p,g}w$, including $g=1$ where a closed word repeats that sum. Conversely $T_{p,g}w=0$ implies $(A^p-I)w=(A^g-I)T_{p,g}w=0$, so the generated word is cyclic; the two zero sum entries propagate to all $g$ residues. This gives a bijection of $\ker T_{p,g}$ with $H_g\cap\ker L_p$, proving (7).

On the **literal tower $N=41^n$** the factor is explicit at every clock and divisor. Define $e(u)=0$ for $5\nmid u$ and $e(u)=1+v_{41}(u)$ for $5\mid u$. Then
$$\boxed{\quad |L_p H_g|=\frac{N^{p-g}}{41^{2\min(n,e(p)-e(g))}} .\quad}\tag{8}$$
To prove it, the two distinct eigenvalues of $A$ modulo 41 are 10 and 37 (their sum is $6\bmod41$, product one, both nontrivial fifth roots). Thus $A^u-I$ is invertible modulo 41 for $5\nmid u$. Direct integer multiplication gives
$$ A^5-I=41\begin{pmatrix}-5&29\\-29&169\end{pmatrix},\qquad
      (-5)169+29^2=-4. $$
If $X=I+41^a C$ with $a\ge1$ and $C$ invertible modulo 41, then $X^{41}=I+41^{a+1}(C+41D)$ by the binomial theorem: the middle coefficients are divisible by 41 and the last power contributes at least $41^{a+2}$. Raising to a positive exponent $v$ coprime to 41 gives $X^v=I+41^a(vC+41D')$. It follows that $A^u-I=41^{e(u)}C_u$ where $C_u$ is an integer matrix invertible modulo 41 for *all* $u\ge1$. Since $g\mid p$, $d=e(p)-e(g)\ge0$. The exact identity $(A^g-I)T_{p,g}=A^p-I$ gives after integer cancellation $C_g T_{p,g}=41^d C_p$. Both $C_g,C_p$ are invertible modulo $41^n$, so the kernel has exactly $41^{2\min(n,d)}$ elements. This computation is only for the given fixed recurrence and fixed tower.

For a concrete microscopic unmarked readout take $p=5$, $m=5k$ and $N=41^n$. Define the **explicit target subgroup**
$$\mathcal H=\{b':\ \sum_{j=0}^4b'_j=0\pmod N,\quad
   \sum_{j=0}^4 10^j b'_j=\sum_{j=0}^4 37^j b'_j=0\pmod{41}\}.$$
Then uniformly even at individual microscopic targets
$$\boxed{\quad \Lambda^-_{m,5}(b')
 =-(k-1)\mathbf1_{b'=0}-\frac{4k\,41^2}{N^4}\mathbf1_{b'\in\mathcal H}+O(e^{-c_5m}).\quad}\tag{9}$$
In fact $L_5H_1\subset\mathcal H$, since these last two covectors are annihilated by $L_5\bmod41$. They are independent on the four-dimensional sum-zero hyperplane modulo 41: the three rows $(1),(10^j),(37^j)$ are independent by their first three coordinates' nonzero Vandermonde determinant. Reduction of the sum-zero subgroup modulo 41 is onto that hyperplane (choose four entries freely, solve the fifth). Hence $|\mathcal H|=N^4/41^2$, which equals (8), proving equality. All four nonzero shifts modulo 5 have this image, each with multiplicity $k$; the remaining nonidentity $k-1$ shifts have zero image. Each attainable $b'\ne0$ therefore has genuinely negative real part $-4k\,41^2/N^4$ to **relative exponentially small** error, including when it changes arbitrarily with $N$. The possible imaginary part is exponentially small. Outside $\mathcal H$ no rotation matches, and the complete nonrotation subtotal is exponentially small by the discarded-coset Ward test. The factor $41^2=1681$ is an actual arithmetic enhancement per accessible target compared to uniform on all $N^4$ zero-total folds, not a rescaling of the physical coupling. Equations (5)--(9) do not transfer these signs to the complementary clean forces.

**Provenance.** FM021 for native positive position mixing/flatness; TRACE473 for all-clean exclusion among positive rotations; TRACE2064/2066 for the exact force/deck and discarded character Ward estimate; the dual-bias theorem only for the final Plancherel comparison. The new conclusions are the full primitive discarded geometric class at each arithmetic image target, uniform over every fold divisor (including the highly ramified target laws at small $p$), with the *full* corresponding nonrotation signed arithmetic distribution. No weak-coupling, gauge averaging, or formal classical comparator is used as the object being asserted.
