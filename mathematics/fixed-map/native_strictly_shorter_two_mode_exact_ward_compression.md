# Exact two-mode compression of the shorter-only raw prefix and its matched identity limit

**Companion.** Use the actual strictly-shorter-period raw Gram decomposition and estimates in native_raw_box_ward_self_feedback_and_earlier_current.md, the literal matched factorization TRACE1221 and exponential prefix light estimates. On a fixed high-clock band $(1+\epsilon)N\le m\le BN$, write $c=1-N/m$, $e_{\rm full}=(1)_{0\le r<m}$, $e=(1_{r<N})_{0\le r<m}$, and define two real vectors
$$
 u=e-(N/m)e_{\rm full},\qquad
 v_r=(r-(N-1)/2)\mathbf1_{\{r<N\}}.
$$
They are exactly perpendicular to one another and to $e_{\rm full}$, with $\|u\|^2=Nc$ and $\|v\|^2=N(N^2-1)/12$. Denote their orthonormal versions by $U,V$ (capital letters here indicate vectors, not the physical unitary). Let $B_m^<$ be the actual prefix sum over marker configurations of total clock $m$ containing only primitive periods strictly below $m$ and $J_m^<$ its positive matched Gram.

The short-only actual two-mode vector is EXACTLY
$$
 U^*B_m^<=\sqrt{\frac{c}{N}}p_m,\qquad
 V^*B_m^<=\frac{(m-N)p_m-G_m}{2\sqrt{N(N^2-1)/12}},
 \qquad G_m=\sum_{k=1}^{m-1}p_kp_{m-k}.
 \tag{1}
$$
This has no W17 approximation or signed error, even at gigantic clocks. Indeed $e^*B_m^<=p_m-NS_m$ and $e_{\rm full}^*B_m^<=p_m-mS_m$, so in their exact difference the own-clock primitive first sum cancels identically. Also $v^*$ annihilates the period-$m$ ones vector, and $\partial_T^2F_m|_{T=1}=G_m-(m-1)p_m=-2A'_m(1)$ gives the second scalar.

The corresponding two-mode matched Gram is asymptotically the identity in operator norm:
$$
 \begin{pmatrix}
 U^*J_m^< U&U^*J_m^< V\\
 V^*J_m^< U&V^*J_m^< V
 \end{pmatrix}
 =e^{mP_h}I_2+O_{\epsilon,B}(N^{-1})=I_2+O_{\epsilon,B}(N^{-1}).
 \tag{2}
$$
This is a native matched target, not a statement of the distribution of the actual rank-one vector. In particular a candidate high-band plateau has first scalar normalized variance $c$, not one, after all longest-period inputs have been removed. The centered Ward correction concerns the real off-diagonal actual scalar product of these two modes; it is not a trace norm of the entire unmatched prefix.

## Proof of (2) with uniform boundary costs

The matched period-$m$ own Gram is $W_m^{\rm prim} e_{\rm full}e_{\rm full}^*$ and both modes annihilate it exactly, so the compression of $J_m^<$ equals that of $J_m$ before any estimate. Use the actual exact prefix factorization of TRACE1224:
$$
 J_h=J_{R,a_h}\widetilde L_h+(\widetilde L_h-1)/[(1-T)(1-T')],\qquad
 [x^k]J_{R,a_h}=a_h^k I_k,\quad a_h=e^{P_h}.
$$
Every light coefficient $l_{a,r,s}$ at the input degree $a$ translates the matched identity indices by $r,s$ into the $m$-index array. The coefficient weight is $a_h^{m-a}l_{a,r,s}$ and the index runs $0\le j<m-a$ (if $a\ge m$ the term is absent). The support $a\ge\max(r,s)$ ensures these indices are inside the array. Compare to the unshifted sum for the unnormalized vectors $u,v$. The shifted product sum differs from the unshifted identity sum by at most
$$
 \begin{array}{ll}
 C_\epsilon(a+r+s),&u,u,\\
 C_B N(a+r+s),&u,v\ \text{or}\ v,u,\\
 C_B N^2(a+r+s),&v,v.
 \end{array}
$$
For $u$, the values are bounded constants with one step discontinuity at $N$; only $O(a+r+s)$ indices near its boundary or those deleted by shortening can change. For $v$ the values are bounded by $N/2$, affine with slope one below $N$, zero above it. Away from the $O(a+r+s)$ indices crossing an endpoint or its jump, shifting the product with one $v$ changes it by at most $r+s$ (with two $v$'s by $N(r+s)$), over at most $m=O(N)$ indices. The exceptional indices cost at most $O(1)$, $O(N)$, $O(N^2)$ each, respectively. If $a\ge m$ the absent whole identity sum obeys the same bounds because $m\le a$. This proves all estimates with no assumed smoothness of the step vector and no loss from completion seams.

All light coefficients have the fixed uniform exponential absolute first moment, also after weighting by $a_h^{-a}$; their weighted total is exactly $\widetilde L_h(a_h^{-1},1,1)=1$. Thus the leading unnormalized response is $a_h^m$ times the exact inner product of the unshifted vectors, with the three stated errors summed to $O(1),O(N),O(N^2)$. The divided light remainder has uniformly analytic germ and its clock-$m$ coefficient absolute norm is exponentially small, so even the largest unnormalized product $O(N^2)$ is harmless. Divide by the vector norm products (uniformly of orders $N$, $N^2$, $N^3$ for these three matrix entries); this proves (2). The bound on $a_h^m-1$ follows from the actual scalar pressure $|P_h|\le C/N^2$.

Equations (1) and (2) isolate a finite two-by-two compression of the earlier-only unmatched Gram; no triangle seam enters this projection. The entire difficulty of the canonical pair and the centered Ward cross term now resides in the actual rank-one two-mode field (1). Its coefficients involve the unchanged native trace and split-join convolution; matched asymptotics do not identify their joint law or make either component small. All scales are fixed before $N$ varies; no independence or stochastic replacement is asserted.
