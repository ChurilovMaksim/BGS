# Complete clean physical force profiles carry unavoidable coherent signed cancellation

**Registry:** BGS-TRACE-2064. The analytic proof and finite constituent verification are distinct.

**Scope.** Use the literal odd-dimensional native $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, the primitive coordinate modulation $Z_N$ of TRACE-2057, and its actual rank-one position projectors $E_j$. For $m\asymp N$ let $f_m(\gamma)=\operatorname{Tr}(E_{\gamma_0}U_N\cdots E_{\gamma_{m-1}}U_N)$ and $C_m(d)=\sum_\gamma f_m(\gamma)\overline{f_m(\gamma+d)}$ be the complete single-body signed histories of TRACE-2057 (12). The whole pair trace is $\sum_d C_m(d)=|\operatorname{Tr}U_N^m|^2$. The new result groups this **entire** signed family into exact native quadratic-action force profiles, sums every fibre of that action map, then eliminates the complete geometric far set and nonliftable deck set in square energy as well as in signed total. The surviving clean force classes must still cancel exponentially in relative terms. The absolute signed native residue is not evaluated.

## 1. Complete cyclic force pushforward and its true action-gauge dual

On the exact cyclic word group $G=(\mathbb Z/N)^m$ set $L=6I-S-S^{-1}$, where $S$ shifts cyclically by one date. Use $d=y-x$ as offset, so $Ld$ is the physical bare force of TRACE-476/484 up to the common sign if their notation uses $x-y$. All clean thresholds and nonzero deck tests are sign-invariant. Define for **every** $r\in G$
$$
 B_m(r)=\sum_{d:Ld=r} C_m(d),\qquad
 \sum_r B_m(r)=|\operatorname{Tr}U_N^m|^2 .                         \tag{1}
$$
Empty fibres contribute zero. This sums over every microscopic difference calendar with the same exact sequence of force residues, not just one representative, and over every initial path at each of those offsets. It is the true force profile of the unmodified matrix path product. The homogenous recurrence $d_{j+1}=6d_j-d_{j-1}$ over $\mathbb Z/N$ shows $K:=|\ker L|\le N^2$ and all nonempty fibres have exactly K elements. This holds for composite odd N without dividing by any residue; it is also TRACE-476 §2. Write $e_N(t)=e^{2\pi it/N}$ and use unnormalized finite Fourier with sign plus. Directly from (1), $L^T=L$, and the exact single-body Fourier identity of TRACE-2057,
$$
 \widehat B_m(v)=\sum_r B_m(r)e_N(v\cdot r)
     =\left|\operatorname{Tr}(Z_N^{-(Lv)_0}U_N\cdots Z_N^{-(Lv)_{m-1}}U_N)\right|^2.       \tag{2}
$$
The minus sign follows from the chosen offset $d$ in $C_m$; reversing both conventions or the chronological indexing leaves every conclusion unchanged.

There is an exact physical action interpretation of (2) without treating the marks as independent at each clock. Use the actual bare covariance label $T$ of TRACE-1967, and $Z_N=W_b$ for the primitive one-axis label b; $(b,Tb)$ is a basis over every odd modulus and $T^2=6T-I$. A cyclic gauge $a_j=x_j b+y_j Tb$ has step $a_{j+1}=Ta_j+h_j b$ exactly when
$$
 x_j=y_{j+1}-6y_j,\qquad h_j=y_{j+2}-6y_{j+1}+y_j=-(Ly)_{j+1}.       \tag{3}
$$
Indices are cyclic. Every cyclic y gives such a closed gauge, and every such gauge has this representation. Thus the set of allowable marked sequences in (2) is precisely the set of cyclic closed gauges, allowing the initial gauge to range freely, since $\operatorname{im}L$ is invariant under cyclic shifts and minus. In the chronological step convention of TRACE-1967 the exact moving Weyl identity turns a marked step into a translated literal kick followed by M, times a fixed Weyl scalar. Over the closed gauge the end conjugators coincide, so the trace differs from that true time-dependent translated-kick trace by just the unit scalar. In intensity (2) this scalar disappears exactly. There is **no replacement of the physical generator**: at each gauge the generator is the original $A_N$ conjugated by the corresponding Weyl translation. The unmarked word is still the pin $v=0$ and its intensity is (1), not an average of (2).

## 2. Square energy of the complete force profiles from the exact gaps

Let $\vartheta_j<1$ be the actual degree-j one-axis constant character gap of TRACE-2053, which gives the all-calendar estimate of TRACE-2057. At single-body degree one each complete coefficient satisfies
$$
 |C_m(d)-\mathbf 1_{d=0}|\le N\vartheta_1^m.
$$
Summing over a whole force fibre gives uniformly for every r
$$
              |B_m(r)-\mathbf1_{r=0}|\le K N\vartheta_1^m\le N^3\vartheta_1^m .       \tag{4}
$$
For every v the fourth power of the marked trace in (2) has exact Fourier coefficients over the **unrestricted mark group** obtained at balanced degree two by inserting the individual one-axis character projections at all m dates. Their support ranks are $N^3$ and the reducing permutation invariant subspace has dimension two. Cyclic closure adds the final edge, so every such coefficient differs from $2\mathbf1_{d=0}$ by at most $N^3\vartheta_2^m$ (the degree-two version of TRACE-2057 (15)--(17), not a new unmarked estimate). Finite group orthogonality says $(\operatorname{im}L)^\perp=\ker L^T=\ker L$; indeed $e_N(b\cdot Lv)$ is identically one in v exactly when $L^Tb=0$. Uniform v maps to uniform $Lv$ on the image, with exact constant fibre multiplicity K. Consequently the mean of this fourth power over the image equals the sum of its unrestricted Fourier coefficients over $\ker L$. Parseval in (2), normalized uniform probability on v, therefore gives
$$
       \boxed{\quad\sum_r |B_m(r)|^2=2+O(K N^3\vartheta_2^m),\qquad
           \sum_{r\ne0}|B_m(r)|^2=1+o(1).\quad}                   \tag{5}
$$
The latter follows from (4). All errors are uniform across any fixed positive proportional m band, and the same statements hold at $m/\log N\to\infty$. These are exact complete force-class square energies, not assuming statistical independence of the marks conditioned on cyclic closure. In particular no supports of individual offset amplitudes have been inferred from their small aggregated values.

## 3. Native local action screening survives complete partial Parseval

Take the literal threshold $\delta=10^{-75}$, $s=1/36$ and $\eta>\delta/50$ of TRACE-476 (1)--(3), with $p_N=e^{-\eta N}$. An r coordinate is clean when $|r_i|_N<\delta N$ in least absolute residue; put $\mathcal R_m^0=\{r: r\text{ clean at every date}\}$. The exact native coefficient bounds checked there are $H(k,l)=|bk+dl|+|l|\le36$ (here b,d are the bare kernel entries, not the Weyl carrier of §1), $\sum|c_{kl}|\le52$, with physical coupling $\tau=10^{-80}$. They apply to the actual same two physical colors of the present pair. The existing TRACE-476 full joint finite Ward inclusion--exclusion gives directly
$$
 \left|\sum_{r\notin\mathcal R_m^0}B_m(r)\right|
    \le N^2[(1+p_N)^m-1]=o(1)                                    \tag{6}
$$
for m proportional to N. This is its single all-clean difference estimate, **not** a sum of individual absolute path weights or an inference from (4). The hypothesis that both colors have the same actual cat and kicks is satisfied here; the force-only profile is exactly the one defined by (1).

We strengthen (6) to a full counting-measure square-energy estimate over the *exact*, not censored, force profiles. Fix one date i. For h with $|h|_N\ge\delta N$, and any $v$ on the other $m-1$ dates let
$$
       G_{i,h}(v)=\sum_{r:r_i=h} B_m(r)
                                 e_N\left(\sum_{j\ne i}v_jr_j\right).          \tag{7}
$$
The character multiplier in (7) is exactly a product of time-dependent diagonal site characters on the positive path and its conjugate on the negative path, since r=Ld. It has modulus one and depends only on the differences; it is invariant under translating both position labels at the named date by the same increment. Apply the fixed-insertion-history one-bin identity TRACE-476 §1 at S={i}, with the Fourier test on all other force coordinates left in place. Expand only the at most four incident physical kicks (two edges in each color); all other edges and the extra inserted site characters are unitary and are not expanded. For each fixed ordered insertion history the common translation at i still kills every local bin except its one predicted force h by exact finite character orthogonality. In that surviving bin its tested contribution equals the unrestricted trace of those touched Weyl words and remaining unitary factors, product of two traces of modulus at most N each, independent of any other force values. Distinct local h use disjoint insertion histories. This is the original Ward orthogonality with an additional difference-only Fourier character, which cannot change the bin selection. The requirement $|h|_N\ge\delta N$ costs $p_N$ in the tilted coefficient estimate (TRACE-476 (3) at one named bad time). Therefore for every fixed v,
$$
       \sum_{h:|h|_N\ge\delta N}|G_{i,h}(v)|\le N^2 p_N .                         \tag{8}
$$
In particular the weaker individual bound $N^2p_N$ is uniform even with all other m−1 frequencies arbitrary. Taking square sums over h at fixed v costs at most $N^4p_N^2$ by (8); if one instead uses just the individual bound, the loss is at most an extra N. The stronger estimate uses that the added character of the other force coordinates is fixed at this v independently of h and the histories really partition by their one predicted bin. Now use normalized Parseval on the other m−1 coordinates of r at each fixed h: (7) is their full unnormalized finite Fourier transform. Summing over bad h and then over the possible bad dates gives
$$
 \boxed{\quad
 \sum_{r\notin\mathcal R_m^0}|B_m(r)|^2
    \le\sum_{i=0}^{m-1}\sum_{h\,\mathrm{bad}}\mathbb E_v|G_{i,h}(v)|^2
    \le mN^4e^{-2\eta N}.\quad}                                  \tag{9}
$$
Thus there is no spurious $N^m$ factor from resolving all other force values. It is an energy estimate on the actual **full** array of force-fibre sums. It does not assert absolute suppression of the fully resolved far array in $\ell^1$, which (9) alone could not give.

## 4. The fully liftable clean subset still carries the exponential absolute mass

For odd N and the literal bare cat the deck obstruction of TRACE-484 §1 is determined by the force profile alone (the formula there is $N^{-1}\sum_j 3^{m-j}r_j\bmod h_m$, with $h_m=\gcd(4,3^m-1)$; our common sign of r may reverse it). Division is legal modulo $h_m$ since N is odd. For r outside the image of L one can set this test arbitrarily because $B_m(r)=0$. Write $\mathcal R_m=\{r\in\mathcal R_m^0:\bar\kappa(r)=0\}$. This is precisely the all-clean periodic-shadow force set with a periodic phase-space lift, and includes zero. TRACE-485 §2 proves that the true nonzero deck obstruction requires an alias in the regrouped raw insertion histories, and bounds the complete jointly censored profiles with that obstruction by
$$
 E_{N,m}=N^2m e^{-2.39N}(1+2 e^{-\delta N/50})^{m-1}.
$$
This is the all-clock profile bound of TRACE-485 (1), not the individual-shadow absolute-sum bound restricted to m≤2.7N. In its proof the same bound holds with an extra difference-only force character $e_N(v\cdot r)$ on the original histories: the factor is a product of actual unitary diagonal site characters since r=Ld, invariant under every common-site translation. Thus it preserves the one-bin orthogonality and raw alias condition; in the fixed-history trace product it changes only unitary factors. The exact local resummation charges the same raw anomaly magnitudes, and the untouched physical edges stay unitary. This is the simpler force-character case of the character-testing mechanism of TRACE-485 §3 (there the more complicated shadow character also required real translated kick symbols). No unproved assertion about individual clean shadow amplitudes is used. It follows uniformly in every v, including v=0, that
$$
 \left|\sum_{r\in\mathcal R_m^0\setminus\mathcal R_m}B_m(r)e_N(v\cdot r)\right|\le E_{N,m}.
$$
Normalized Parseval on the full r group gives square energy at most $E_{N,m}^2$ on the excluded clean nonliftable profiles. Equations (6),(9) and the last bound show
$$
 \sum_{r\in\mathcal R_m}B_m(r)=|\operatorname{Tr}U_N^m|^2+o(1),\qquad
 \sum_{r\in\mathcal R_m\setminus\{0\}}|B_m(r)|^2=1+o(1).               \tag{10}
$$
The errors are uniform on the original canonical band; in particular this is a full geometric clean and liftable mask, not a phase-averaged or sparsely selected collection.

Combine (10) with the uniform bound (4) on every nonzero force profile. For all sufficiently large N and every $m\asymp N$ in the canonical band,
$$
 \sum_{r\in\mathcal R_m\setminus\{0\}} |B_m(r)|\ge \frac1{2N^3}\vartheta_1^{-m},\qquad
 \#\{r\in\mathcal R_m\setminus\{0\}: B_m(r)\ne0\}\ge\frac1{2N^6}\vartheta_1^{-2m}.        \tag{11}
$$
The elementary inequalities are square mass at most maximum modulus times absolute mass, or at most its square times support size. With the original nonnegative canonical weight $w(t)=16(1-4|t-3/2|)_+^2$, put
$$
 \begin{split}
 \mathcal A_N^{\rm force}&=N^{-2}\sum_m w(m/N)\sum_{r\in\mathcal R_m\setminus\{0\}}|B_m(r)|,\\
 \mathcal S_N^{\rm force}&=N^{-2}\sum_m w(m/N)\sum_{r\in\mathcal R_m\setminus\{0\}} B_m(r).
 \end{split}
$$
Using (4),(10), $\int w=8/3$, and the interior subband $11/8\le m/N\le13/8$ where $w\ge4$ and there are $\asymp N$ clocks, we obtain
$$
 \begin{split}
 \mathcal S_N^{\rm force}&=V_N(U_N)-8/(3N)+o(1/N),\\
 \mathcal A_N^{\rm force}&\ge c N^{-4}\vartheta_1^{-11N/8},\\
 |\mathcal S_N^{\rm force}|/\mathcal A_N^{\rm force}&\le C N^5\vartheta_1^{11N/8}\to0 .
 \end{split}                                                       \tag{12}
$$
The last uses only $V_N(U_N)\le\sum_m w(m/N)=O(N)$. This exponential relative cancellation concerns the **entire surviving exact physical action-force lattice**, after summing all difference offsets in each fibre of the cyclic action map, eliminating the full far force/event union and nonliftable classes, and retaining the native unmodified pair trace. It is not established by deleting a chosen low-entropy library or by replacing the pin by the mean in (2).

**Scope.** TRACE-476 already proved action force screening and TRACE-484/485 the deck obstruction and cut error; those are not new here. TRACE-2057 already proves dense coherent cancellation before the force pushforward. The new conclusions are the cyclic exact action/gauge force regrouping with full square energy (5), local Ward tests with complete partial Parseval (8)--(9), and consequent exponential actual absolute mass remaining in the full clean liftable force array (10)--(12). The exact zero force contribution here is 1+o(1), not the geometric cyclic same-orbit ramp m. No claim follows that any individual coordinate path or exact offset is clean, that the clean array's absolute sum is controlled, or that its remaining signed value is the required BGS plateau. The missing mechanism is an absolute phase-sensitive evaluation of (10) over the complete dense nonzero-force family, even after this exact action screening; neither the all-calendar gaps nor the force-family square-energy estimates determine that sum.
