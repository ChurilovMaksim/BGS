# The native raw secular-box Ward current: complete exact own-clock feedback and seam-free shorter-period calendar target

Literal original $U_N$, $N=41^n$, zero twist, $\tau=10^{-80}$, actual W6 matched ratio and raw secular prefix Gram. Work on a compact high-clock band $(1+\epsilon)N\le m\le BN$ (in particular the original canonical support). This is a joint physical pair/third-clock resummation distinct from the triangular selection in native_exact_triangular_matched_ward_and_two_single_feedback.md. It isolates the complete exact self-feedback of the period equal to the output clock, including its mixed long-to-split terms, giving a uniform strictly positive coefficient on the unknown actual pair energy; the remaining Ward current thereafter contains only strictly shorter primitive periods. Neither the remaining shorter-period calendar sum nor native $J_2$ is evaluated.

Let $D_U(z)=\sum_{j=0}^N c_j z^j$ be the physical characteristic determinant and
$$
 F_m(T)=[z^m]D_U(zT)/D_U(z)=(1-T)A_m(T),\qquad m\ge1 .
$$
For $m\ge N$, $\deg A_m\le N-1$ exactly, though the individual primitive marker prefix polynomials summing to it need not have this support. Use the actual raw matched prefix Gram $J_m=\sum_{\kappa:m}A_\kappa A_\kappa^*$ (TRACE1220 and TRACE1224); $M_m=A_m A_m^*-J_m$. On the first $N$ coordinates put $e_r=1$, $b_r=r$, and $b^\circ_r=r-(N-1)/2$; zero-extend outside the box when pairing with $m$-dimensional prefix arrays. Define for any Hermitian raw Gram coefficient $M$
$$
 K_{\rm box}(M)=e^*Me,\qquad
 W_{\rm box}(M)=(N+m-1)e^*Me-2\Re(b^*Me),\qquad
 C_{\rm box}(M)=W_{\rm box}(M)-m K_{\rm box}(M)=-2\Re((b^\circ)^*Me).
 \tag{1}
$$
The last is the centered current. The raw-box pair identity of TRACE1224 and the new exact second derivative imply for the **physical** rank-one coefficient
$$
 K_{\rm box}(A_m A_m^*)=|p_m|^2,\quad
 W_{\rm box}(A_m A_m^*)=W_m=N|p_m|^2+\Re(\bar p_m G_m),\quad
 D_{m,N}=m(|p_m|^2-N)+C_{\rm box}(A_m A_m^*).
 \tag{2}
$$
These are seam-free one-clock identities. All cutoff boxes in the marked terms are the actual first $N$ indices, not a tacit removal of higher primitive prefix degrees.

## 1. Exact raw identity and independently evaluated matched centered current

By the exact first/second derivatives of the determinant ratio at source one,
$$
 p_m=A_m(1),\qquad G_m-(m-1)p_m=-2A'_m(1),
 \qquad G_m=\sum_{k=1}^{m-1}p_k p_{m-k}.
$$
As the physical $A_m$ is supported entirely in the first $N$ coordinates, substituting gives (2) exactly. No triangular reflections are used.

Use the actual single-pressure factorization TRACE1221,
$$
 Z_{\rm match}=R(a_hx,T,T')\widetilde L_h(x,T,T'),\qquad
 a_h=e^{P_h},\quad |P_h|\le C/N^2 .
$$
Let $l_{a,u,v}$ be the pressure light-factor coefficients (write $a$ for the input degree, not the pressure multiplier $a_h$), with fixed exponential absolute coefficient decay and both one-source margins equal one. The audited TRACE1224 box coefficient is
$$
 K_{\rm box}(J_m)=a_h^m(N-C_h)+O_{\epsilon,B}(e^{-cN}),\qquad
 C_h=\sum_{a,u,v} a_h^{-a}\max(u,v) l_{a,u,v} .
 \tag{3}
$$
This $C_h$ is precisely half the signed absolute-offset moment of that prior box theorem; $C_h=O(1)$ and tends to its fixed classical limit at a power rate.

The same convolution now evaluates the full combined Ward box. The coefficient of $J_{R,a_h}=a_hx/[(1-a_hx)(1-a_hxTT')]$ at clock $k$ is $a_h^k I_k$. At clock $m$ the light monomial with shifts $a,u,v$ gives shape $(r,s)=(u+j,v+j)$, $0\le j<m-a$, restricted to $r,s<N$. For $a\le\epsilon N$ and small $u,v$, the count is $\ell=N-\max(u,v)$. The exact weight sum for (1) is
$$
 \sum_{j=0}^{\ell-1}(N+m-1-u-v-2j)
       =\ell(m-\min(u,v)).
$$
The divided light remainder $(\widetilde L_h-1)/[(1-T)(1-T')]$ is analytic on a fixed tridisk (both source margins vanish), and all missing large shifts are exponentially small even after $O(N^2)$ as a worst box weight. Just as TRACE1224, extend the weighted light sum to all indices; the $a_h^{-a}$ weight is dominated by the fixed exponential coefficient radius. Since each weighted source marginal is 1, the sums of $a_h^{-a}u l$ and $a_h^{-a}v l$ vanish, so the sum of $\min(u,v)$ is $-C_h$. Write $B_h=\sum a_h^{-a}uv l_{a,u,v}=O(1)$ (real by Hermitian symmetry). Thus the exact high-band asymptotic is
$$
 \boxed{W_{\rm box}(J_m)
   =a_h^m[Nm+(N-m)C_h+B_h]+O_{\epsilon,B}(e^{-cN}).}               \tag{4}
$$
In particular $C_{\rm box}(J_m)=a_h^m(NC_h+B_h)+O(e^{-cN})=O(N)$ uniformly on this high band. All three raw matched coefficients are independently evaluated. Subtracting $(m-N)K_{\rm box}(J_m)$ from (4) gives the especially simple $a_h^m(N^2+B_h)+O(e^{-cN})$, canceling the entire signed fixed offset $C_h$. The actual raw-box Ward and triangular Ward matched terms both have leading $Nm$, so replacing the complete unmatched triangular response by the complete unmatched raw one costs only $O(N)$ per high clock, or $O(1/N)$ at normalized band scale $N^{-3}$. They are not termwise equal.

## 2. Exactly the own-clock two-single self-feedback

For two distinct geometric primitives both of least period $m$ with imbalances $\pm1$, the projected ratio before box division at input clock $m$ contains **no** common positive repetition anywhere: it would increase the input clock beyond $m$. Therefore its exact coefficient polynomial is just
$$
 (1-T^m)(1-T'^m)\alpha_m,\qquad
 \alpha_m=\left|\sum_{\gamma:m}\operatorname{Tr}T_\gamma\right|^2
                  -\sum_{\gamma:m}|\operatorname{Tr}T_\gamma|^2.
$$
This is exact at the chosen clock, with no exponential replacement. Dividing by $(1-T)(1-T')$ and projecting to the first $N$ indices yields the actual selected raw Gram $\alpha_m ee^*$, because $m>N$ and the box lies fully inside the ones vector $D_m(T)=\sum_{r<m}T^r$. Hence its exact pair and Ward responses are $N^2\alpha_m$ and $mN^2\alpha_m$, respectively, while its centered current is **identically zero**. This own-clock two-single sector may be amplified; dropping it as a rare calendar is not valid.

Define $K_m^{\rm rest}$ and $C_m^{\rm rest}$ to be the actual complete raw unmatched pair and centered-current sums, respectively, after removing exactly that own-clock sector. A primitive of period $m$ at clock $m$ cannot be accompanied by any other marker on its own shore: it occupies that entire input degree. The opposite shore can nevertheless be a combination of shorter primitives. Such a *different-period* calendar also contains this maximal period on one shore; consequently the superscript "rest" here excludes only the **balanced two-single own-clock self-feedback**, not every long-to-split join. We keep all those mixed split-join terms in the remainder. (This distinction is essential and no deletion of them is asserted.)

By the actual same-geometric squared-weight pressure estimate TRACE1221 (6), and the actual W17 signed-imprimitive control on this high band,
$$
 \alpha_m=\frac{|p_m|^2}{m^2}-\frac{a_h^m}{m}+O_{\epsilon,B}(e^{-cN})
$$
uniformly (polynomial factors in $N$ absorbed). Together with the exact selected own-clock term and (3), this proves
$$
 \boxed{
 K_m^{\rm rest}
   =\left(1-\frac{N^2}{m^2}\right)
      \left[|p_m|^2-\frac{Nm}{N+m}\,a_h^m\right]
       +a_h^m C_h+O_{\epsilon,B}(e^{-cN}).}                       \tag{5}
$$
The self-feedback gain $N^2/m^2$ is uniformly at most $(1+\epsilon)^{-2}<1$ on this high band: the coefficient of the unknown actual $|p_m|^2$ is bounded strictly away from zero. On the canonical support it is at least $9/25$. This is an exact elimination of the own-clock two-single feedback, not a proof of contraction of the other actual calendars. In particular deleting this remaining sum at the scale $N$ would predict the **wrong** baseline $Nm/(N+m)$, rather than plateau $N$. Conversely, if high-band native energies tend to plateau in the weak clock sense, (5) forces the remaining sum at leading density $N^2(m-N)/m^2$, not zero. Its normalized integrated version has the explicit factor $(1-t^{-2})$.

For the centered current no own-clock self-feedback survives. Combining (2) and (4),
$$
 D_{m,N}
   =m(|p_m|^2-N)+a_h^m(NC_h+B_h)+C_m^{\rm rest}
                      +O_{\epsilon,B}(e^{-cN}).                 \tag{6}
$$
Therefore the desired actual high-band plateau follows if the actual unmarked combined Ward residual is small in weight $\omega(t)/t$ and the remaining centered-current sum is small in that same weight; conversely a plateau and small Ward residual force that remaining centered current to vanish on this weighted scale. The following subsection removes also the other maximal-period mixed terms.


## 2.1 Eliminate **every** maximal-period calendar, including mixed long-to-split terms

There is a stronger self-feedback identity with a different positive coefficient. At input clock $m$, any positive primitive marker configuration containing a primitive of period $m$ has that one primitive with multiplicity one and no other positive marker. Therefore the exact positive full prefix decomposes as
$$
 A_m=S_m D_m^{\rm geom}+B_m^{<},\qquad
 D_m^{\rm geom}(T)=\sum_{r=0}^{m-1}T^r,\quad
 S_m=\sum_{\gamma:m}\operatorname{Tr}T_\gamma ,
 \tag{7a}
$$
where $B_m^{<}$ sums **all and only** configurations involving strictly shorter primitive periods. Similarly the exact matched coefficient decomposes as
$$
 J_m=W_m^{\rm prim}\,D_m^{\rm geom}(D_m^{\rm geom})^*+J_m^{<},
 \qquad W_m^{\rm prim}=\sum_{\gamma:m}|\operatorname{Tr}T_\gamma|^2 .
$$
Here $W_m^{\rm prim}$ is the primitive squared weight, distinct from the Ward coefficient $W_m$ in (1). The shorter Gram $J_m^{<}$ is PSD, and the full physical Gram includes both mixed cross terms in (7a); none is discarded.

Since the physical prefix has no coefficients $r\ge N$, (7a) proves the **exact tail constraint**
$$
 (B_m^{<})_r=-S_m,\qquad N\le r<m.
 \tag{7b}
$$
Let $\zeta_m=e^*B_m^{<}=p_m-NS_m$. With $I_m=p_m-mS_m$ the actual full signed imprimitive subtotal, the whole $m$-index prefix sum is $\zeta_m-(m-N)S_m=I_m$ exactly. In particular at the high clocks in question, $\zeta_m=(1-N/m)p_m+O(e^{-cN})$, and the full prefix sum is exponentially small by W17. The raw pair contribution from **every calendar involving a period-$m$ primitive on at least one shore**, including the mixed earlier-shore terms, is exactly
$$
 N^2|S_m|^2+2N\Re(S_m\bar\zeta_m)
  =2N\Re(S_m\bar p_m)-N^2|S_m|^2
  =(2N/m-N^2/m^2)|p_m|^2+O(e^{-c'N}).
$$
Thus the complete strictly-shorter-period raw unmatched pair target is
$$
 \widetilde K_m=K_{\rm box}(B_m^{<}(B_m^{<})^*-J_m^{<})
              =|\zeta_m|^2-K_{\rm box}(J_m)+N^2 W_m^{\rm prim}.
$$
Put $c_m=1-N/m>0$. Using the same uniform primitive estimates and (3), we obtain
$$
 \boxed{\widetilde K_m=c_m^2|p_m|^2
                    -a_h^m(N c_m-C_h)+O_{\epsilon,B}(e^{-cN}).}
 \tag{7c}
$$
Now the coefficient on actual pair energy is $c_m^2$, at least $1/25$ on the canonical support, strictly positive uniformly. **Every** maximal-period contribution, matched or unmatched or mixed long-to-split, has been eliminated from the unknown target. The remaining shorter-period signed target is not zero even if a plateau holds: in that case its leading density is $-N c_m(1-c_m)$, rather than the positive self-single-only correction in (5).

For the centered Ward current $b^\circ\cdot D_m^{\rm geom}$ within the box is zero, so put $\xi_m=(b^\circ)^*B_m^{<}=(b^\circ)^* A_m$. This scalar, despite being a sum of possibly large primitive prefix coefficients, has a deterministic polynomial bound:
$$
 \xi_m=A'_m(1)-\tfrac12(N-1)p_m
       =\tfrac12[(m-N)p_m-G_m], \qquad |\xi_m|\le C_B N^3 .
$$
Then the physical centered shorter-period coefficient is $-2\Re(\bar\zeta_m\xi_m)=c_m C_{\rm box}(A_m A_m^*)+O(e^{-c'N})$. Also the centered matched own-period coefficient is zero, hence $C_{\rm box}(J_m^{<})=C_{\rm box}(J_m)$. Define $\widetilde C_m=C_{\rm box}(B_m^{<}(B_m^{<})^*-J_m^{<})$. Substituting these identities into (2) gives the exact asymptotic joint shorter-period target
$$
 \boxed{D_{m,N}=m(|p_m|^2-N)
            +c_m^{-1}\big(\widetilde C_m+a_h^m(NC_h+B_h)\big)
            +O_{\epsilon,B}(e^{-cN}).}                          \tag{7d}
$$
Errors remain exponential under multiplication by $N^3$ and division by $c_m\ge\epsilon/(1+\epsilon)$. Together (7c),(7d) are a coupled, same-clock exact self-elimination of all highest-period inputs, not merely of the two-single sector. The mixed split-join term with the longest primitive on one shore is accounted for by the exact $2N\Re(S_m\bar\zeta_m)$ and the linear rescaling of the centered current, not presumed negligible. A proof of the shorter-period coupled target would address the original plateau and Ward residual; the two formulas do not already bound its two unknown components.

The shorter matched Gram has a useful actual null-direction property on the *full* $m$-index vector of ones $e_{\rm full}$. In the exact primitive prefix sum, $A_\kappa(1)=-F_\kappa'(1)$; if at least two distinct primitive markers have positive multiplicity, the product has at least a double zero at $T=1$ and this derivative vanishes. The only possible contributions to $e_{\rm full}^*J_m^{<}e_{\rm full}$ are single shorter primitives with repeated lap $m/d\ge2$, with source derivative $-d\operatorname{Tr}T_\gamma^{m/d}$. Consequently
$$
 e_{\rm full}^*J_m^{<}e_{\rm full}
   =\sum_{d\mid m,\ d<m} d^2\sum_{\gamma:d}
                  |\operatorname{Tr}T_\gamma^{m/d}|^2
   =O(e^{-cN})
$$
from the actual positive stability sum and $d\le m/2$. The full matched prefix matrices have uniform operator norm $O_B(1)$ by TRACE1220, and $0\le J_m^<\le J_m$. Thus $\|J_m^<e_{\rm full}\|=O(e^{-c'N})$ by the PSD square-root inequality. This exact shorter-period near-null direction agrees with the exponentially small full row sum $I_m$ of the actual $B_m^{<}$, but does not estimate its centered components. The constant tail (7b) is a new exact boundary constraint on the strictly shorter-period correlated prefix. No arbitrary rank-one Gram estimate or assumption of random independent prefix entries is used.

## 3. Complete raw two-single feedback for every strictly earlier period

For $aN\le d<m$ and high output $m$, the actual two-single source aggregation from TRACE1218 and its prefix division (TRACE1225) give
$$
 M_m^{(2,d)}
 =\alpha_d E_d J_{m-d} E_d^*+\mathcal E_{m,d},\qquad
 E_d v=(1-T^d)v,\qquad \|\mathcal E_{m,d}\|_1\le e^{-c_aN}.
$$
This holds also when $m-d$ is small but positive: the constant ratio coefficient contributes only at $m=d$, already treated; for positive degree $k=m-d$, $(1-T)(1-T')J_k=[x^k]Z_{\rm match}$. No strictly earlier or nearby half-clock period is omitted.

Set $s=(N-d)_+$, $\ell=\min(m-d,N)-s$ (positive except a possible zero boundary). Since $m>N$, $\min(m-d,N)\ge s$ when $d<m$. On the input $k=m-d$ coordinates
$$
 (E_d^* e)_j=1_{\{s\le j<N\}},\qquad
 (E_d^* b)_j=j\,1_{\{j<N\}}-(j+d)1_{\{j+d<N\}} .
$$
The first vector is the indicator of the interval $[s,s+\ell)$. The second is bounded by $C_B N$, piecewise affine with at most two nonzero jumps, and equals $j$ on that interval. Hence the identity-matrix responses on those coordinates are exactly $\ell$ and $\ell(N+m-2s-\ell)$ for the pair and combined Ward boxes, respectively.

We verify that actual $J_k$ differs from this particular identity response only by $O_B(1)$ and $O_B(N)$, uniformly even for $k$ small. Use the light-heavy representation of TRACE1210 in prefix form
$$
 J_{\rm match}=J_R L_{\rm light}\exp E_{\rm heavy}
             +(L_{\rm light}\exp E_{\rm heavy}-1)/[(1-T)(1-T')],
 \quad [x^k]J_R=I_k .
$$
The light multiplication is a sum of shifted identities with bounded exponential moments in all shifts. For each shift $(a,u,v)$ at degree $k-a$, replacing its shortened/shifted indicator pair response by $\ell$ costs $O(a+u+v)$: only points within that distance of a boundary of the interval or domain can change. Replacing the cross response of the two indicated vectors by the unshifted one costs $O_B(N(a+u+v))$: away from their finitely many boundaries and jumps the second vector changes by at most $u+v$, and at most $O(a+u+v)$ exceptional index values cost $O_B(N)$ each. This also covers a missing shifted identity when $a\ge k$, since then $\ell\le k\le a$. The light coefficient sum is one and its first moments are bounded, so the light error has the claimed orders. The heavy multiplier has operator norm $O_B(N^{-1})$ at degree $k$ (shifted identities have norm at most one; use coefficient absolute norm as in TRACE1220 section 4). The first vector norm is at most $\sqrt N$ and the second at most $C_BN^{3/2}$, so its pair/cross errors cost $O(1)$/$O_B(N)$. The divided light factor has uniformly bounded coefficient absolute norm and therefore costs $O(1)$/$O_B(N)$ using the sup of the two vectors. The divided heavy factor has operator norm $O_B(N^{-1})$ at each degree by the rank-one $d|\eta_d|$ estimate and convolution in TRACE1220 section 4; same errors follow. Thus the raw strictly-earlier responses are
$$
 K_{\rm box}(M_m^{(2,d)})=\alpha_d[\ell+O_B(1)]+O(e^{-c_aN}),\quad
 W_{\rm box}(M_m^{(2,d)})=\alpha_d[\ell(N+m-2s-\ell)+O_B(N)]+O(e^{-c_aN}).
 \tag{7}
$$
The centered response is accordingly $\alpha_d[\ell(N-2s-\ell)+O_B(N)]$. These are seam-free, with ordinary pair multiplier nonnegative for every period, and ordinary Ward multiplier also nonnegative. They differ genuinely from the triangular selected cells. Summing the error over any macroscopic period subset costs $O_a(N/\log N)$ for pair and $O_a(N^2/\log N)$ for Ward, by the already used Fejér bound on $\sum|\alpha_d|$; weighted normalizations retain $O(1/\log N)$ errors. All mixed long-to-split joins and other calendars remain outside (7).

For $d<N$, write $q=\min(m-d,N)$, so $\ell=q-s$. Comparing the ordinary parts in (7) to the triangular formulas (3) of the companion:
$$
 F_{\rm triangle}-F_{\rm box}=-\min(d,N-d),\quad
 F^W_{\rm triangle}-F^W_{\rm box}
       =-\min(d,N-d)\,[m-\max(d,N-d)] .
$$
Indeed $F_{\rm triangle}=q-2s+(N-2d)_+$ and $F_{\rm box}=q-s$; for Ward $F^W_{\rm box}=q(N+m-q)-s(m+d)$, while $F^W_{\rm triangle}=q(N+m-q)-2sm+(N-2d)_+m$. These identities hold at both ordinary hinge sides, including $d=N/2$. For $d\ge N$ and $d<m$ the ordinary parts agree. In the joint seam-eliminating combination $W-(m+N/2)K$ the ordinary difference is the particularly simple positive factor
$$
 \min(d,N-d)\,[\max(d,N-d)+N/2],\qquad d<N.
$$
The explicit triangular numerator seams cancel in that combination as independently proved in the companion. This gives another precise forced compensation relationship among the remaining calendar classes because the two full unfolded Gram responses are identical and their full matched backgrounds differ only by normalized $o(1)$. It is not a bound on either individual unmatched remainder.

All assertions involve the original physical spectrum and actual W6 factors; there is no comparison phase averaging, no assumption on a generic unmatched sign, and no inference that the whole residual in (5), (6), (7c), or (7d) vanishes.
