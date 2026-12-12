# Angular baselines and the critical raw synchronized kernel

Registry: **BGS-TRACE-656**. Independently checked internally; no external refereeing.

12 December 2026. **Scoped project proof.** R = **bgs_20261212_raw_synchronized_analytic.md**, D = **bgs_20261212_raw_synchronized_diagonal.md** including its D6 geometric skew extension K. The fixed literal map, odd N, \(m\asymp N\), roots, characters, masks, and Fourier-algebra conventions are exactly those of R. The two main inputs are its squarefree identity (R11) and the fixed-strength signed limit (D2). We give a direct rank-dependent escape proof, requiring no smallness of the phase at zero damping. The constant-phase example at the critical exponent was also obtained independently by the sparse-mask method.

## 1. The critical profile

At each date let \(a_j^0(x,y), V_j(x,y)\) be holomorphic, periodic and bounded by M on the common strip of R1. Allow arbitrary dependence on N, m and j. Suppose on the real torus
\[
  |a_j^0|=1,\quad a_j^0(z,z)=1,\quad
    V_j(z,z)=0,\quad \operatorname{Re}V_j(x,y)\ge c\,d(x,y)^2,
  \qquad c>0 .
\]
Set \(a_j(t)=a_j^0 e^{-tV_j}\), and use a fixed Wiener test D on the bare torus pair (the same conclusions hold uniformly on compact subsets of that Wiener algebra). Define
\[
 \begin{split}
  L_m(t)&=\sum_{X,Y}\beta(x)\overline{\beta(y)}D(X,Y)
                                \prod_{j<m} a_j(t)(x_j,y_j),\\
  \omega_j&=\int_{\mathbb T^4}V_j(x,y)\,dx\,dy,\qquad
  \omega_m^{\rm av}=m^{-1}\sum_{j<m}\omega_j,\qquad
  I_D=\int_{\mathbb T^2}D(H^{-1}z,H^{-1}z)\,dz .
 \end{split}
\]
In particular \(\inf_j\operatorname{Re}\omega_j>0\) uniformly. Then
\[
 \boxed{\qquad
    2\int_0^1 t L_m(t)\,dt
       = I_D+\frac{2L_m(0)}{m^2(\omega_m^{\rm av})^2}+o(1).
             \qquad}                                          \tag{J1}
\]
For the sum restricted to distinct primitive orbits remove \(I_D\); one can use either version of \(L_m(0)\) on the right. For \(0<\alpha<2\), uniformly with \(\alpha\) fixed, we also have
\[
 \frac{m^\alpha}{N^2}
      \left(\alpha\int_0^1t^{\alpha-1}L_m(t)\,dt-I_D\right)
      =\frac{\Gamma(1+\alpha)}{(\omega_m^{\rm av})^\alpha}
                           \frac{L_m(0)}{N^2}+o(1),             \tag{J2}
\]
using the right half-plane branch. For \(\alpha>2\) the integral with prefactor \(\alpha\), unscaled, equals \(I_D+o(1)\). These are additive asymptotics, with no claim of relative error at a zero of the signed observable.

For \(D=1,\ a_j^0=1,\ V_j=V_0=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\), \(\omega_m^{\rm av}=1\). Put \(S_\ell(x,y)=\sum_{j<m} V_0(x_j,y_{j+\ell})\) and \(K_2(s)=2[1-(1+s)e^{-s}]/s^2\), continued at zero by 1. Thus uniformly at every offset
\[
  \boxed{\displaystyle
  \sum_{x,y}\beta(x)\overline{\beta(y)}K_2(S_\ell(x,y))
        =1+\frac{2}{m^2}|\operatorname{Tr}U_N^m|^2+o(1).
       }                                                       \tag{J3}
\]
This follows by cyclic reindexing. The positive kernel has a uniform floor of order \(m^{-2}\); its sum over offsets has floor of order \(m^{-1}\). In (J3), convergence to the diagonal value at prescribed clocks is **equivalent** to the absence of macroscopic trace peaks \(|\operatorname{Tr}U_N^m|=o(N)\) there. On every compact Heisenberg band the mean absolute error from the diagonal value is \(o(1)\), by the consecutive Gram bound L2 or its absolute-pressure predecessor. The identity does not itself rule out individual peaks, and even doing so would not give the CUE form factor.

## 2. Rank-dependent escape by frequency cones

Write \(d_0=N^2\) for the paired matrix-space dimension. Work throughout this proof with R's **anti-Wick** inserted operators, not D's alternative smoothing. Let
\(\mathcal M_j=\mathcal V_j A_j\) be the contractions on the evolving character fibres, using the masks \(a_j(t)\), \(0<t\le1\). For a vector v put
\(b_j(v)=\|v\|^2-\|\mathcal M_jv\|^2\).
With R's cross-character basis \(E_\rho\), write
\[
  u_\pm=\rho_q\pm\rho_p/\sqrt2,\qquad
  r(\rho)=\max(|u_+|,|u_-|),\qquad R_*=N/100 .
\]
Use the representatives of R4 throughout. By frame compression and (R12), since \(1-|a_j(t)|^2\ge c' t V_0\),
\[
     \|P_{r>R_*}v\|^2\le C b_j(v)/t.                           \tag{J4}
\]
There is no need to control \(I-A_j\) from this loss.

Call \(|u_+|\ge|u_-|\) the forward cone and its complement the backward cone. For \(1\le L\le R_*\) let \(B_L^+\) denote the forward cone at \(L\le r\le R_*\), and \(C_{5L}^+\) the forward cone at \(r\ge5L\) with no upper restriction. Define minus sets from the backward cone. Uniformly in the fibres and masks,
\[
 \|(I-P_{C^+_{5L}})\mathcal M_jP_{B^+_L}\|
       +\|(I-P_{C^-_{5L}})\mathcal M_j^*P_{B^-_L}\|
                                      \le C e^{-c_0 L}.        \tag{J5}
\]

Here are details of this one-step estimate. The matrix \(A_j\) is a sum of frequency shifts by \(n_1+n_2\) modulo \(N\mathbb Z^2\), with unit phases and scalar coefficients bounded in absolute value by \(C e^{-c_1|n|_1}\), \(n=(n_1,n_2)\in\mathbb Z^4\), by (R5). Terms with \(|n|_1>10^{-4} L\) have total norm \(O(e^{-c_2 L})\), also for the adjoint. The metaplectic part acts by \(S^T=L_{\rm map}^{-T}\) in R's notation, diagonal with factors \(\lambda,\lambda^{-1}\) on \(u_+,u_-\). In the kick use the generator of R5 and the power series at time \(t_*=10^{-80}/(2\pi)\). Each shift n of the kick has \(\|n\|_\infty\le9\), \(\sum|g_n|<2\) by OT (5.2), and coefficient modulus at most \(4\pi^2|g_n||[n,\rho]|\). A fixed path of l such shifts, on input of radius r to the **whole step**, has coefficient bounded by
\[
          \frac{t_*^l}{l!}\big(10^6(r+l)\big)^l
                                         \prod_{\iota=1}^l|g_{n_\iota}|.
\]
Indeed \(\|\rho\|_\infty\le\sqrt2\,r\) initially, the retained small analytic shift and metaplectic map give at most \(10r\) per coordinate before the forward kick, and each kick shift increases that bound by at most 9. Reduction to the window only decreases the absolute coordinate bound. In reverse order the kick comes first, with the same bound. Each path including the chosen analytic frequency is a weighted permutation between the two windows; even after restricting its input columns its norm is at most the largest coefficient. All paths with \(l>10^{-4} r\) therefore have total norm at most
\(C\sum_{l>10^{-4}L}(10^{12}t_*)^l\)
by \(l!\ge(l/e)^l\), summing the scalar majorants. The input-dependent path restriction is valid because the largest coefficient on its retained columns uses only \(r<10^4l\).

For the other paths, the small analytic shift changes each \(u_\pm\) by at most \(2\cdot10^{-4}r\); the total kick displacement changes each by at most \(.002 r\) before any subsequent inverse linear map. In either order no wrap can occur: even after the expanding linear map all intermediate coordinates are below \(12 r<N/2\). For a forward-cone input the expanding coordinate at output has absolute value at least \(5r\) and dominates the other; for a backward-cone input the same holds for the reverse step with \(u_-\). This proves (J5).

For vectors \(v_{j+1}=\mathcal M_jv_j\) of norm at most one, (J5) implies
\[
 \begin{split}
  \|P_{B^+_L}v_j\|^2
     &\le\|P_{C^+_{5L}}v_{j+1}\|^2+b_j(v_j)+C e^{-c_0 L},\\
  \|P_{B^-_L}v_{j+1}\|^2
     &\le\|P_{C^-_{5L}}v_j\|^2+C e^{-c_0 L}.
 \end{split}                                                   \tag{J6}
\]
For the first inequality dilate the contraction to the isometry \(v\mapsto(\mathcal M_jv,(I-\mathcal M_j^*\mathcal M_j)^{1/2}v)\). Pair the image of a unit vector supported on \(B_L^+\) with the image of \(v_j\); the first output component outside \(C^+_{5L}\) costs \(O(e^{-c_0L})\), and Cauchy on the remaining components gives (J6). The reverse inequality follows by testing a unit vector on \(B^-_L\) against \(v_{j+1}\) and applying (J5) directly. Keeping the high-frequency loss in **squared norm** matters.

Take \(K\in[1,R_*]\), \(J=1+\lfloor\log_5(R_*/K)\rfloor\). In a fully retained block of \(2J+1\) dates center at j=J with dates numbered from 0. Apply (J6) forward and backward with thresholds \(K,5K,\ldots\), clipping \(r>R_*\) at each date by (J4). The last forward clipping has a retained test at date \(2J\), and \(5^J K>R_*\). Summing gives
\[
       \|P_{r\ge K}v_J\|^2
              \le C t^{-1}\sum_{j=0}^{2J} b_j(v_j)+C e^{-c_0K}.
                                                               \tag{J7}
\]
At most \(16 K^2\) frequencies have \(r<K\) by counting the enclosing square. For any \(k_0\le k\le d_0/2\) set \(K=\sqrt k/1000\), with \(k_0\) a sufficiently large fixed integer. The low projection now has rank strictly less than k. In every k-dimensional input subspace a unit vector has \(P_{r<K}v_J=0\). For it (J7) forces loss at least \(c t\) over the block (otherwise \(\|v_J\|^2\ge1-ct\)). Thus the kth singular value is at most \(1-c't\) on a block of length \(b_k=2J+1\le C(1+\log(d_0/k))\).

Consider now the full word T, with at most \(m/(C_3\log N)\) arbitrary omissions, meaning replacement of \(A_j\) by identity as in R11. For \(C_3\) sufficiently large there are at least \(m/(2b_k)\) disjoint fully retained consecutive \(b_k\)-blocks in the regular decomposition, simultaneously in the sense of a separate bound for every k. Exterior powers and contraction give
\[
 \sigma_{2k}(T)^{2k}\le\|\wedge^{2k}T\|
            \le(1-c't)^{k m/(2b_k)}.
\]
Sum over dyadic rank intervals, treating the \(O(k_0)\) first singular values trivially. This proves
\[
  \boxed{\quad \|T\|_1\le C+C N^2 e^{-c_4\sqrt{mt}} .\quad}       \tag{J8}
\]
Indeed the remaining sum is bounded by \(C N^2\sum_{j\ge0}2^{-j} e^{-c mt/(1+j)}\); half the geometric factor and the second exponential give the asserted stretched decay by AM-GM. The constants in (J8) do not require \(\|1-a_j(t)\|\) to tend to zero. The uniform squarefree bound R10 with weight 2, (R6)–(R11), and the trivial trace bound \(N^2\) beyond the omission threshold show
\[
             |L_m(t)|\le C\|D\|_{\mathcal A_m}
                         [1+N^2 e^{-c_4\sqrt{mt}}] .            \tag{J9}
\]
This last estimate also holds at \(t=0\) by R4.

## 3. Small damping via one centered insertion

We prove, for every fixed \(S>0\), uniformly on \(0\le s\le S\),
\[
      L_m(s/m)
         = e^{-s\omega_m^{\rm av}} L_m(0)
                            +o_S(N^2)\|D\|_{\mathcal A_m}.     \tag{J10}
\]
The error is at the dimension scale, which is precisely what is needed at this endpoint. It is not an estimate for the unmasked \(L_m(0)\).

We first work on a comb return with no Fourier marks except the choice of its two characters. For \(n=(n_1,n_2)\in\mathbb Z^4\) denote by
\(W_j(n)=W_{n_1}\otimes\overline{W_{-n_2}}\)
the frequency operator in the jth fibre. Use the normalized matrix inner product \(d_0^{-1}\operatorname{Tr}(B^*C)\). For uniformly analytic symbols f,g, their frame quantizations obey
\[
       A(f)A(g)=A(fg)+O(h)
\]
in operator norm, uniformly in the characters. This follows by multiplying the absolutely convergent R5 series, using the Weyl product phase error \(O(h|n||l|)\) and the analogous Gaussian errors. In particular \(A(a_j^0)\) is unitary up to \(O(h)\) on both sides, and
\[
 A(a_j^0\, e(n\cdot(\,\cdot\,)))=A(a_j^0)W_j(n)+O_n(h).
\]
These assertions do not say the product over all m dates is close to unitary.

Write \(C_{j:i}\) for the product of **baseline** steps \(\mathcal V_l A_l(a_l^0)\) on \(i\le l<j\), in chronological operator order. For any fixed \(n\ne0\), integer q, and starting date i, the q matrices
\[
           Z_j=C_{j:i}^*W_j(n) C_{j:i},\qquad i\le j<i+q,
\]
have normalized Gram operator norm at most \(C_n+o_{q,n}(1)\), with \(C_n\) independent of q. We detail this uniformity. For fixed q the common prefixes can be removed in each inner product at cost \(O_q(h)\) by near-unitarity. Forward conjugation of a single frequency for a fixed number d of remaining dates converges in normalized Hilbert–Schmidt norm, under the integer-frequency identification, to transfer of its character by \((F^{-1}\times F^{-1})^d\). At each step the two baseline insertion factors cancel up to \(O_n(h)\) on every fixed frequency by the product rule and \(|a_j^0|=1\). For the bare unitary step use (R14) in each of the two equal-character matrix spaces separately; in the second take the conjugate and its reversed frequency. This proves the fixed-d assertion inductively: approximate the fixed smooth classical iterate in \(L^2\) by a finite trigonometric polynomial, use the one-step estimate on its finitely many frequencies and the contraction on the remainder, and then send the approximation error to zero. Under the identification one uses the expanding square window; any fixed polynomial eventually lies in it. No dependence on the initial character or the individual phases survives in these errors.

Consequently each d-separated entry tends uniformly for \(d<q\) to the corresponding area-product correlation of the nonconstant character or its conjugate. These correlations are absolutely summable in d by the Lipschitz mixing used in R15, since the character has zero mean. The row-sum estimate proves the Gram bound for fixed q with \(\limsup_N\) bounded independently of q. In particular for any matrix B of norm at most one on the common input fibre,
\[
    \sum_{j=i}^{i+q-1}\left|d_0^{-1}\operatorname{Tr}(B Z_j)\right|
                    \le \sqrt{q(C_n+o_{q,n}(1))}.              \tag{J11}
\]
This is just Bessel for the q-column synthesis operator and Cauchy. It is uniform in B, including products involving all other dates.

Now use a specified omission set E in the comb trace and telescope between \(a_j(t)\) and \(e^{-t\omega_j}a_j^0\) at the retained sites, \(t=s/m\). All undifferenced steps on either side have norm at most one. Up to \(O(t^2)\) in operator norm, each difference inserted at j is
\[
               -t\,\mathcal V_j A_j(a_j^0(V_j-\omega_j)).
\]
Partition the retained runs into consecutive q-blocks. At most \(q(1+|E|)\) retained sites are left over; bound their differences trivially by \(Ct\). Within each q-block replace every other step **in that block only** by its baseline value. The per-difference error is \(O(q t^2)\); the exterior factors are then fixed as j varies within the block. Truncate the Fourier series of \(V_j-\omega_j\) to \(0<|n|_1\le B_0\) with uniform tail \(\epsilon(B_0)\to0\). The product rule inserts \(W_j(n)\) to the right of the jth baseline step, with error \(O_{B_0}(h)\) before the factor t. Since \(C_{j:i} C_{j:i}^*=I+O_q(h)\), the entire block for this term is
\(C_{i+q:i} Z_j+O_{q,B_0}(h)\).
By cyclicity of the trace the exterior and baseline block give a single B of norm \(\le1\) as in (J11). Fourier coefficients can vary from date to date, by using their uniform absolute bound. Summing the estimates, the error in the **normalized** trace is at most
\[
 C_S\left[
   q t(1+|E|)+\epsilon(B_0)+
                 C_{B_0}q^{-1/2}+o_{q,B_0}(1)\right].
\]
In the scalar product of the mean factors we may restore the missing sites at cost \(Ct|E|\), because \(\operatorname{Re}\omega_j\ge0\). Thus the comparison is to the same omitted baseline word times \(e^{-s\omega_m^{\rm av}}\).

Finally the R11 inverse coefficients \(C_E(t)\) obey
\[
  \sum_E 2^{|E|}\|C_E(t)\|_{\mathcal A_m}\le C,\qquad
  \sum_E 2^{|E|}\|C_E(t)-C_E(0)\|_{\mathcal A_m}\le C t
                        \quad(0\le t\le 1/2).
\]
Indeed the transverse argument R8–R10 uses only the common strip bound, not contraction on the real domain. The coefficients are holomorphic in t (finite squarefree inversion with constant coefficient 1), and uniformly bounded in this norm on \(|t|\le2\) by R10 with the enlarged fixed strip bound. Cauchy's formula gives the second assertion. Apply R11, expanding \(D C_E(t)\) as a sum of characters and using R6; each comb phase is common to the retained and baseline products. The preceding bound therefore sums with \((1+|E|)\) absorbed by \(2^{|E|}\). Replacing \(C_E(t)\) by \(C_E(0)\) on the baseline term costs \(O(tN^2)\|D\|_{\mathcal A_m}\) by contraction. Take N to infinity first, then q, then \(B_0\). This proves (J10) without accumulating pointwise transverse errors or assuming a low-frequency approximation over the entire Heisenberg word.

## 4. Integration, and the restrictions

For any fixed \(0<\epsilon<1\), the masks on \([\epsilon,1]\) obey R1 uniformly. Thus (D2), in its extension by K for non-flat complex diagonals, gives \(L_m(t)=I_D+o_\epsilon(1)\) there. At \(t=s/m\) with \(s\le S\), (J10) yields the small-interval contribution in (J1):
\[
   \frac{2 L_m(0)}{m^2}\int_0^S s e^{-s\omega_m^{\rm av}}ds+o_S(1).
\]
The remaining interval \(S/m<t<\epsilon\) costs at most
\(C\epsilon^2+C\int_S^\infty s e^{-c_4\sqrt s}\,ds\)
by (J9) and \(m\asymp N\). Since \(|L_m(0)|\le C N^2\), the upper endpoint S of the elementary integral can be replaced by infinity at uniform exponentially small cost as \(S\to\infty\). Take the limits in this order, then let \(\epsilon\downarrow0\). This proves (J1). The same argument gives (J2), with the bounded terms annihilated by \(m^\alpha/N^2\); for \(\alpha>2\), (J9) bounds the entire small-interval error by \(C\epsilon^\alpha+O(N^2m^{-\alpha})\).

For distinct primitive orbits the large-t assertion is (D2) with main term zero. At small t the imprimitive slices cost \(O(\min(N,1/t))\) each, by the total \(O(1)\) imprimitive mass and the one-root R4 with its Schatten proof: the pth frame moment for the slice is \(O(N/(pt))\) for \(p\asymp m\), and the large omission tail is exponentially small. The overlap costs \(O(1)\). The same-orbit zero offset costs \(O(1)\); the other rotations in aggregate cost \(O(m(e^{-cm}+e^{-c tm}))\) by R7's fixed-lag separation estimates. These errors integrated against \(2t\,dt\) on \([0,\epsilon]\) are \(O(\epsilon)+o(1)\), negligible in the successive limits. For (J2) the rescaled slice errors are \(o(1)\) as well: split the integral at \(1/N\) and use \(0<\alpha<2\). At \(t=0\) the restrictions cost \(O(N)\) before the \(N^{-2}\) scaling. This proves all claimed variants.

The decisive distinction is between damping of fixed strength, where there is a diagonal law, and damping of strength \(1/m\), where the leading term still contains the undamped physical sum. Nothing here promotes a critical weighted observable to an unweighted Sine₂ law.
