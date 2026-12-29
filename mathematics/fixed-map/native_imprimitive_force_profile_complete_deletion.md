# Complete signed deletion of imprimitive clean liftable physical force profiles

**Registry:** BGS-TRACE-2066. The analytic proof and finite constituent verification are distinct.

**Scope (synthesis of TRACE-2063 and TRACE-2064).** Keep the literal odd-dimensional native $U_N=e^{iN10^{-80}A_N}M_N$, the exact single-body signed offset correlations $C_m(d)$ from TRACE-2057 (12)--(15), the complete cyclic physical force map $L=6I-S-S^{-1}$ and $B_m(r)=\sum_{d:Ld=r} C_m(d)$ from TRACE-2064, with $S$ the cyclic time shift on $G=(\mathbb Z/N)^m$. The whole signed pair trace is the exact sum of $B_m(r)$ over G. Fix any proportional clock band $0<a\le m/N\le b<\infty$. Let $\mathcal R_m^0$ be the all-sites-clean force profiles at the literal threshold $\delta=10^{-75}$, and $\mathcal R_m\subset\mathcal R_m^0$ the liftable ones (zero deck obstruction of TRACE-484/485), as in TRACE-2064 §4. Empty force fibres have zero score. A force profile has minimal cyclic period $\operatorname{per}(r)\mid m$.

There is $c>0$ such that, uniformly on this band and for **every** proper divisor $p\mid m$, $p<m$,
$$
 \boxed{\quad\sum_{\substack{r\in\mathcal R_m\\ S^p r=r}}B_m(r)=1+O(e^{-cm}).\quad}                 \tag{1}
$$
In particular the once-counted full imprimitive family is exponentially evaluated:
$$
 \begin{split}
 \sum_{\substack{r\in\mathcal R_m\\ \operatorname{per}(r)<m}} B_m(r)&=1+O(e^{-c' m}),\\
 \sum_{\substack{r\in\mathcal R_m\setminus\{0\}\\ \operatorname{per}(r)<m}}B_m(r)&=O(e^{-c'm}),\\
 \sum_{\substack{r\in\mathcal R_m\\\operatorname{per}(r)=m}}B_m(r)&=|\operatorname{Tr}U_N^m|^2-1+O(e^{-c'm}).
 \end{split}                                                          \tag{2}
$$
This is the actual full signed lattice of *force* values, each summed over **all** microscopic difference offsets in its affine fibre, and all clean and liftable classes are kept in the definition. It is not a deletion of just temporally repeated offsets; an imprimitive force can have primitive offsets. It is not a selected-library estimate, an independent marked ensemble or a square-energy deletion.

For the canonical nonnegative weight $w(t)=16(1-4|t-3/2|)_+^2$, the surviving full primitive clean liftable force subtotal is therefore exactly
$$
 N^{-2}\sum_m w(m/N)\sum_{\substack{r\in\mathcal R_m\\\operatorname{per}(r)=m}}B_m(r)
                        =V_N(U_N)-\frac{8}{3N}+o(N^{-1}).             \tag{3}
$$
No value or boundedness of the remaining native scalar is claimed.

## 1. Periodicity of the force is an affine periodicity problem for the offset

Since L commutes with the cyclic shift, for each divisor p we have the exact equivalence
$$
 S^p Ld=Ld\quad\Longleftrightarrow\quad h=(S^p-I)d\in\ker L.          \tag{4}
$$
There are at most $N^2$ possibilities for h: the recurrence $d_{j+1}=6d_j-d_{j-1}$ determines a zero-force word from its first two coordinates, over any odd composite modulus. This is the same kernel bound as TRACE-476 §2 and TRACE-2064 §1. For a fixed admissible h the solution set of $(S^p-I)d=h$ is one entire affine coset $d^0+\ker(S^p-I)$; an inadmissible h has no solution. Distinct h yield disjoint offset sets. Here $\ker(S^p-I)$ consists of precisely the p-periodic offset words, since $p\mid m$. Thus if $m=kp$, then at each date $j=0,\ldots,p-1$ across the k tape blocks, the labels form $(x+d^0_{0,j},\ldots,x+d^0_{k-1,j})$ with arbitrary independent common x. This is exactly the no-defect shifted good-set case (1)--(2) of TRACE-2063, with $J_j=\mathbb Z/N$ and deterministic shifts given by $d^0$. Its uniform estimate for every repetition count $k\ge2$ (possibly growing) says that the complete signed sum of $C_m$ on this coset equals one if it contains the zero offset, zero otherwise, plus $O(e^{-c_0m})$. This last error is not multiplied by the coset cardinality $N^p$; the exact chronology theorem TRACE-2063 already evaluated that full coherent coset. The coset contains zero exactly for $h=0$, which always has solutions. Summing over the at most $N^2$ distinct h, we obtain the unrestricted exact force-period sum
$$
  A_m(p):=\sum_{r:S^p r=r} B_m(r)
            =1+O(N^2 e^{-c_0m})=1+O(e^{-c_1m})\quad(p<m),           \tag{5}
$$
with $c_1>0$ because $m\ge aN$. No replacement of force-periodicity by offset-periodicity was used: (4) includes all translated fibres with nonzero h, even when the underlying offsets have least period m.

## 2. Uniform full Ward screening against any force character

It remains to pass from (5) to the stipulated all-clean and liftable restriction, without inferring monotonicity of a signed sum. For $v\in G$ put $\chi_v(r)=e_N(v\cdot r)$ with $e_N(t)=e^{2\pi it/N}$. We first prove the following complete jointly far estimate, with the same literal constants $p_N=e^{-\eta N}$, $\eta>\delta/50$ of TRACE-476 (1)--(3):
$$
 \boxed{\quad\sup_{v\in G}\left|\sum_{r\notin\mathcal R_m^0}B_m(r)\chi_v(r)\right|
                      \le N^2[(1+p_N)^m-1].\quad}                 \tag{6}
$$
TRACE-476's unweighted all-clean difference is the v=0 case. The extension to every v (not merely a finite list or bounded Fourier frequency) must be checked at the multi-site level. Write $d=y-x$ for the physical position differences, $r=Ld$; the opposite simultaneous sign convention in TRACE-476 only changes the sign of the force. Then
$$
 \chi_v(r)=e_N((L^Tv)\cdot d)
            =\prod_j e_N(-(L^Tv)_j x_j)e_N((L^Tv)_j y_j).
$$
Thus the extra weight is a product of conjugate unitary diagonal site characters on the two original physical words, invariant under an arbitrary simultaneous translation of both colors at **any** collection of sites.

For each nonempty required bad-date set $I\subset\{0,\ldots,m-1\}$, repeat the fixed-insertion-history identity of TRACE-476 §1, expanding only the genuine kick factors on the colored edges incident to I (at most $2|I|$ edges per color). All untouched factors remain the actual unitary $U_N$ factors, with any inserted site diagonals themselves unitary. A fixed ordered history of these touched expansions, after extracting its scalar coefficient, is a product of actual Weyl unitaries and bare cat matrices at the touched edges. Its exact common-translation character at each named date depends on that one history and the force residue, as in TRACE-476 (2). The added $\chi_v$ is invariant under every such simultaneous translation and hence changes none of these force-bin selection equations, including when two selected dates are adjacent or an edge touches two dates. Orthogonality in all named translations kills **every** prescribed I-tuple of force values except the one predicted tuple. In that surviving I-tuple the weighted score of this history equals its unrestricted weighted score, since all other I-tuples vanish; this is the unrestricted product of two traces with unitary site characters and unitary edge factors, of modulus at most $N^2$. No norm estimate on an individual coordinate path or any partial union of nonselected force values is needed.

If all predicted residues in I are bad, their centered absolute magnitudes sum to at least $\delta N|I|$. The total insertion weight $H(k,l)=|bk+dl|+|l|$ of this touched history is at least that sum, exactly as TRACE-476 (3): the endpoint portions on an incident edge use its two complementary frequency contributions, never counting either twice. The native checked values $s=1/36$, $\delta=10^{-75}$, $\tau=10^{-80}$, $H\le36$ and $\sum_{k,l}|c_{kl}|\le52$ yield the same tilted absolute coefficient sum $p_N^{|I|}$ over all histories with those bad predictions. This bound is unaffected by v because the added character occurs only in the unrestricted tested trace, not in the expansion coefficients or its force selection predicate. Summing once over these distinct histories therefore gives
$$
 \left|\sum_{r:\,|r_i|_N\ge\delta N\ \forall i\in I} B_m(r)\chi_v(r)\right|
                                  \le N^2p_N^{|I|}.                  \tag{7}
$$
Every force profile with any bad date belongs to the exact union of the named-date events. The elementary signed inclusion--exclusion of their indicators, (7), and the binomial sum give (6). In particular this is a full union proved coherently, not a triangle estimate on all fully resolved force profiles. The bound is $O(e^{-c_2m})$ uniformly for $aN\le m\le bN$, since $N^2[(1+p_N)^m-1]\le 2N^2mp_N$ for large N. Neither the number of force character values nor any indicator of period occurs in the error exponent.

For the clean but nonliftable profiles we have the exact uniform force-character test established in TRACE-2064 §4 using TRACE-485's raw alias selection:
$$
 \sup_{v\in G}\left|\sum_{r\in\mathcal R_m^0\setminus\mathcal R_m}
                 B_m(r)\chi_v(r)\right|\le E_{N,m},\qquad
 E_{N,m}=N^2m e^{-2.39N}(1+2e^{-\delta N/50})^{m-1}.               \tag{8}
$$
Its extra character is exactly the same unitary difference-only site test; the deck-nonzero condition forces a raw wrap in the local insertion resummation, and no coefficient weight changes under the character. The all-clock profile estimate TRACE-485 (1) is used, not its individual-shadow absolute-sum estimate limited to $m\le2.7N$. It too is $O(e^{-c_3m})$ uniformly on the fixed band. This force-profile result does not rely on multiplying the number of separate classical shadow centres by E, nor on an individual-centre absolute estimate.

## 3. Exact subgroup masks, divisor inversion, and full native residual

For each p put $H_p=\{r:S^p r=r\}$, a subgroup of G. Finite character orthogonality gives
$$
       \mathbf1_{H_p}(r)=\frac1{|H_p^\perp|}\sum_{v\in H_p^\perp}\chi_v(r),             \tag{9}
$$
where $H_p^\perp$ is its character annihilator under the standard finite pairing. This uses the finite abelian group, not a vector space over a field. In particular the normalized Fourier $\ell^1$ cost is exactly one, independent of p and N. Multiplying the *fully signed* far array in (6) by this subgroup indicator and using (9) is just an average of its uniformly bounded tested totals. The same applies to the clean nonliftable array (8). Thus for every divisor p, including p=m,
$$
 \left|\sum_{r\in H_p} B_m(r)-\sum_{r\in H_p\cap\mathcal R_m}B_m(r)\right|
                  \le N^2[(1+p_N)^m-1]+E_{N,m}=O(e^{-c_4m}).        \tag{10}
$$
For all proper p, (5) and (10) imply (1). For p=m the complete sum on the left before screening is $|\operatorname{Tr}U_N^m|^2$ by finite fibre partitioning, so (10) also strengthens the complete clean liftable signed subtraction to the stated exponential error.

Let $A_m^{\rm good}(p)=\sum_{r\in H_p\cap\mathcal R_m}B_m(r)$. At fixed m the same exact clean/liftable condition is used for every divisor. Minimal period gives a disjoint partition of each $H_p$, therefore signed arithmetic Möbius inversion is legitimate with no positivity assumption. The exact primitive clean liftable sum is
$$
 \sum_{q\mid m}\mu(m/q)A_m^{\rm good}(q)
              =A_m^{\rm good}(m)-1+O(m e^{-cm}),                  \tag{11}
$$
since $m>1$ and the proper-divisor Möbius coefficients sum to −1. Absorbing the polynomial divisor factor into a smaller positive constant, the full imprimitive clean liftable sum is one plus the exponential error. The zero profile is clean and liftable (its deck obstruction is zero by TRACE-484), and has $B_m(0)=1+O(N^3\vartheta_1^m)$ by TRACE-2064 (4). Subtracting this gives the second line of (2). Equations (10)--(11) give its third line. Finally the weighted Riemann sum $N^{-1}\sum_m w(m/N)\to8/3$ proves (3) without assuming a limit or upper bound of order one for the unknown native canonical energy.

**Scientific boundary.** TRACE-2063 provides the full shifted temporal-coset signed estimate (including growing repetition counts), whereas TRACE-2064 supplies the complete physical force pushforward, deck test and counting-square-energy result. The new steps are (4)--(5), the multi-site uniform force-character Ward test (6)--(7) and its use with the norm-one exact subgroup mask (9). They eliminate all imprimitive force profiles in the actual all-clean liftable action lattice, embracing nonperiodic offsets as well, and subtract their exact full signed scalar contribution. The signed smallness of the nonzero imprimitive sector says nothing about its absolute or square-energy content. In particular the full nonzero clean force square mass in TRACE-2064 is not transferred by this proof to the primitive force sector. The surviving complete primitive physical force sum is still unknown; this neither evaluates the geometric −4/3 residue nor proves the pin's Heisenberg tightness, canonical plateau 8/3 or BGS universality.
