# Actual full conditional operator law in the diffusive critical window

**Registry:** BGS-TRACE-1731. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**New critical-window result, 27 December 2026.** This proof uses only the actual native centered kick symbol, exact compatible-return chart/deck, ordinary/weighted cover, and finite Weyl estimates already audited in F6/F7/F8. It identifies an explicit **homogenized positive operator** governing the entire raw balanced conditional moment channel at \(\beta^2 N=O(1)\). It is dimension-uniform in operator norm on normalized Hilbert--Schmidt space, not trace norm or a matrix-conjugacy/independent-sample replacement. It handles the noncommuting degree-two generators by a separate short-block time-order estimate. Its comparison operator depends on \(N\); this is a precise varying-dimension approximation, not an asserted operator limit under an unspecified identification of different dimensions. No pinned spectral-statistics law or fixed literal strength asymptotic follows.

## 1. Statement

Let \(p=41,N=p^n\to\infty\), \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(R=T^t\), and use the exact native centered ordinary Weyl Fourier coefficient table \(g_v\) with support \(\mathcal S\subset\mathbb Z^2\setminus\{0\}\). As in F6, \(B(x)=e^{i\beta A(x)}M_N\), \(A(x)=\sum_v g_v e(v\cdot x)W_v\), and \(B_m(x)=\prod_{j=0}^{m-1} B(R^j x)\) in that chronological order. For \(r=1,2\), let
\[
  \rho_r(U)=\operatorname{Ad}^{\otimes r}(U),\quad
  \mathcal M^{(r)}_{h,m}
    =\frac{1}{|\det(R^m-I)|}\sum_{(R^m-I)x=h/N}
                    \rho_r(B_m(x)W_{Jh}),\qquad D=\rho_r(M_N).
\]
Here \(J(h_1,h_2)=(-h_2,h_1)\), and \(h\) is a compatible deck of the actual finite cover. All norms of these moment operators use normalized HS on the internal matrix space. Scalar phases of the representative disappear in the balanced representation, but the specified common chart is retained.

For integer \(v\), put \(V_v X=[\sum_{i=1}^r W_v^{[i]},X]\). Define the following **positive scalar weights**:
\[
 d_v=\tfrac12|g_v|^2
       +\sum_{u:\,Tu=v,\ u\in\mathcal S}
                         \operatorname{Re}(\overline{g_v}g_u),\qquad
 H_{N,r}=\sum_{v\in\mathcal S}d_v V_v^* V_v .                             \tag{1}
\]
The only pairs in the extra sum are \((1,-1)\to(1,1)\) and their negatives. The two terminal pair coefficients are \( (6-8i)/4000,(6+8i)/4000\) in that order. Their product in (1) has real part \(-.28s_0\), \(s_0=1/400^2\), so the terminal weights are \((.5-.28)s_0=.22s_0>0\). All others are their positive direct weights. The exact variance identity from TRACE-1609 gives
\[
        2\sum_v d_v=\sigma_g^2=1650797/4000000 .
\]
In particular \(H_{N,r}\ge0\), \(H_{N,r}\) is self-adjoint and \(\sup_N\|H_{N,r}\|<\infty\) for the stated fixed r. With \(P_n=5p^{n-1}\), define
\[
      \overline H_{N,r}
        =\frac1{P_n}\sum_{j=0}^{P_n-1} D^j H_{N,r}D^{-j}.
\]
The actual bare \(M_N^{P_n}\) is scalar (TRACE-1609 §3), so \(D^{P_n}=I\); \(\overline H_{N,r}\) is a positive self-adjoint operator commuting with D, and vanishes on the invariant Haar subspace exactly as every \(V_v\) does.

**Theorem A (raw critical moment law).** For every \(0<a<A<\infty\), \(B<\infty\), uniformly over all real \(\beta\) with \(\beta^2 N\le B\), integer \(aN\le m\le AN\), every compatible deck h, and \(r=1,2\),
\[
 \boxed{
 \left\|\mathcal M^{(r)}_{h,m}
       -e^{-m\beta^2\overline H_{N,r}}D^m\rho_r(W_{Jh})\right\|_{2\to2}
              \longrightarrow0 .
       }                                                                \tag{2}
\]
For \(\beta^2 N\to b\in[0,\infty)\), \(m/N\to\kappa>0\), replace \(m\beta^2\) by \(\kappa b\) in (2) with the same \(o(1)\) error. This gives a true operator-valued effective critical law, including nonresonant clocks and all compatible decks. The two-copy homogenized generator is **not** asserted to be diagonal in the product Weyl basis; time ordering is controlled before homogenizing.

**Theorem B (exact one-copy conductor profile).** For \(r=1\), \(\overline H_{N,1}\) is diagonal on the Weyl basis. For every nonzero \(a\in(\mathbb Z/N)^2\) of additive order \(p^s\), put \(a=(N/p^s)a_s\), with \(a_s\) primitive modulo \(p^s\). Its exact eigenvalue is
\[
 \lambda_s(a_s)=2\sum_{v\in\mathcal S} d_v
     \left[1-\frac1{P_s}\sum_{j=0}^{P_s-1}
            \Re e_{p^s}([T^j v,a_s])\right],\qquad P_s=5p^{s-1}.         \tag{3}
\]
For high conductors \(s\to\infty\) these eigenvalues tend uniformly to \(\sigma_g^2\). The minimum over all nonzero labels is exactly a constant \(\lambda_*\) independent of N, attained on the conductor-41 orbit \(\{\pm T^j(19,0):0\le j<5\}\) embedded as \((N/41)a_1\). Its exact definition is the finite sum (3) at \(s=1,a_1=(19,0)\), and a reproducible rational interval proves
\[
                   .068170<\lambda_*<.068172
\]
(the direct floating evaluation .06817116526 is illustrative only). Thus, writing \(\Pi_{\rm H}^{(1)}\) for the scalar-line Haar projection,
\[
 \|\mathcal M^{(1)}_{h,m}-\Pi_{\rm H}^{(1)}\|_{2\to2}
             =e^{-m\beta^2\lambda_*}+o(1)                               \tag{4}
\]
with precisely the uniformity of (2). The restriction \(X\mapsto X\otimes I\) in degree two already implies an operator-norm lower bound \(e^{-m\beta^2\lambda_*}-o(1)\) at **every** deck/time, much stronger at positive b than the bound from Jensen's scalar fourth moment. A separate four-leg spectral-minimum proof, being independently developed/audited, is needed to conclude this is also the exact two-copy distance. Theorem A itself does not assert a diagonal two-copy channel.

## 2. A dimension-uniform two-step memory equation

Use F6's genuine full unprojected weighted Fourier Hilbert space, with base index \(k\in\mathbb Z^2\) and fixed exponential anisotropic weight \(w(k)\) on amplitudes. Let \(\mathcal T=L_\beta=e^{i\beta\mathscr K} L_0\), where \(L_0f(x)=D f(Rx)\) and \(\mathscr K\) is multiplication by the actual collective Lie differential \(\sum_v g_ve(v\cdot x)V_v\). It is self-adjoint in ordinary base \(L^2\); weighted self-adjointness is not assumed. Since r=1,2 is fixed the weighted and ordinary differential norms are bounded by absolute constants, not by N. Let P be the base-constant projection **onto all** internal vectors, and Q its complement. \(L_0\) reduces them, \(P L_0P=D\), and \(F_0=QL_0Q\) has norm at most \(20/21\). The exact physical transfer is unitary in ordinary \(L^2\).

Write the four blocks of \(\mathcal T\) as \(\mathsf A=P\mathcal TP,\ \mathsf B=P\mathcal TQ,\ \mathsf C=Q\mathcal TP,\ F=Q\mathcal TQ\). As \(\mathscr K\) has no base-zero Fourier coefficient,
\[
 \begin{split}
 \mathsf A&=D-\tfrac12\beta^2P\mathscr K^2P D+O(|\beta|^3),\\
 \mathsf B&=i\beta P\mathscr K L_0Q+O(\beta^2),\qquad
 \mathsf C=i\beta Q\mathscr K P D+O(\beta^2),\\
 F&=F_0+O(|\beta|).
 \end{split}                                                            \tag{5}
\]
These are operator-norm Taylor bounds in the same weighted spaces and their block norms are uniform in N. Choose a fixed \(q<1\) (e.g. .96) so \(\|F\|,\|F_0\|\le q\) for all sufficiently small \(\beta\) here. The exact telescope gives \(\|F^\ell-F_0^\ell\|\le C|\beta|\ell q^{\ell-1}\) for \(\ell\ge1\) and zero at \(\ell=0\). Consequently the *entire* memory coefficient satisfies for \(\ell\ge0\)
\[
 \|\mathsf B F^\ell \mathsf C+
          \beta^2 P\mathscr K L_0^{\ell+1}\mathscr K P D\|
   \le C|\beta|^3(\ell+1)q^{\max(\ell-1,0)}.                            \tag{6}
\]
There are no missing Q's in the leading term: \(\mathscr K P\) has nonzero base modes, and \(L_0\) preserves the nonconstant sector. This is a summable memory remainder, uniform in the number of dates and internal dimension.

Consider \(x_j=P\mathcal T^jP\) as an operator on the internal fibre. In particular \(\|x_j\|\le1\) for all j: the constant initial input is in ordinary \(L^2\) and the transfer is unitary there, while base-zero norm agrees exactly with its weighted norm. At each finite time a constant initial input evolves to a finite product of analytic multipliers composed with torus automorphisms, with the same Fourier coefficients in the weighted and ordinary realizations. No claim is made that arbitrary weighted initial vectors are ordinary vectors. From the exact Q recursion starting with Q component zero,
\[
  x_{j+1}=\mathsf A x_j+\sum_{\ell=0}^{j-1}
                           \mathsf B F^\ell\mathsf C\,x_{j-1-\ell}
       \quad(j\ge1),\qquad x_0=I,\quad x_1=\mathsf A.                     \tag{7}
\]
The true native *integer base* frequency support has just the two lag-one correlations listed in §1 (TRACE-1609 explicit support calculation); \(\mathscr K\) has finite support. Thus \(P\mathscr K L_0^{\ell+1}\mathscr K P=0\) for every \(\ell\ge1\). This is an integer Fourier-base fact, not a modular alias statement about internal Weyl labels. Using (5)–(7) gives for \(j\ge1\)
\[
 x_{j+1}=D x_j-\tfrac12\beta^2P\mathscr K^2 P D x_j
                    -\beta^2 P\mathscr K L_0\mathscr K P D x_{j-1}
                    +O(|\beta|^3),                                     \tag{8}
\]
uniformly in j because every \(x_j\) is bounded by one and the error sum in (6) is finite. Independently (5) and (7), with the geometric bound on the Q memory, show \(\|x_j-Dx_{j-1}\|\le C\beta^2\) for \(j\ge1\). Hence \(D x_{j-1}\) can be replaced by \(x_j\) in (8) at cost \(O(\beta^4)\).

The resulting one-step approximation has the **specified D order**
\[
 x_{j+1}=(I-\beta^2 H_{N,r})D x_j+O(|\beta|^3),\quad
 H_{N,r}=\tfrac12P\mathscr K^2P+P\mathscr K L_0\mathscr K P D^{-1}.       \tag{9}
\]
The first term in \(H_{N,r}\) equals \(\frac12\sum_v|g_v|^2V_{-v}V_v\). For the second, \(D V_uD^{-1}=V_{Tu}\) in the actual ordinary unreduced convention; the base Fourier phase at \(Tu\) is returned to zero only by \(-Tu\). Thus its coefficient equals \(\overline{g_{Tu}}g_u V_{-Tu}V_{Tu}\). Paired opposite signs conjugate that scalar coefficient, and since \(V_v^*=V_{-v}\) and \(V_v\) is normal (\(J_v\) normal), the two opposite differential products coincide. Their sum gives exactly the real weights in (1). This proves positivity on the entire internal fibre, including all total-label sectors and both degrees.

Replace \(I-\beta^2 H_{N,r}\) in (9) by \(e^{-\beta^2 H_{N,r}}\) at an additional \(O(\beta^4)\) cost. The initial step \(x_1\) differs from this effective map times D by \(O(\beta^2)\), since the very first actual step has not yet had the lag-one memory interaction. The effective map \(E=e^{-\beta^2H_{N,r}}D\) is a contraction. Telescoping the uniform per-step error yields for all m
\[
         \|P\mathcal T^mP-E^m\|\le C\{\beta^2+m|\beta|^3\}.               \tag{10}
\]
This derivation does not assume that \(\overline H\) and the original \(H\) commute, nor that this effective map represents a full operator-norm approximation to \(\mathcal T\) on arbitrary base functions.

## 3. Recover the entire actual deck partial trace, including all nonconstant Fourier blocks

F6's exact matrix-valued partial trace says that the complete raw \(\mathcal M^{(r)}_{h,m}\) is the sum of all base-diagonal blocks of \(\mathcal T^m\mathscr D_h\), where \(\mathscr D_h f(x)=\rho_r(W_{Jh}) f(x-h/N)\). The same proof applies to r=1 as well as r=2; a scalar character trace is not enough for this step. On a base index k let \(\iota_k v=w(k)^{-1}e(k\cdot x)v\) be the isometric embedding. The deck translation is block-unitary and does not change the base index. The diagonal Fourier phases in this partial trace are precisely the affine-kernel average; the ordinary and weighted diagonal coefficients agree. We now bound the sum of all nonconstant blocks uniformly in operator norm.

For \(P\)-initiated powers, the Q recursion and \(\|x_j\|\le1\) give \(\sup_{j\ge0}\|Q\mathcal T^jP\|\le C|\beta|\). The exact first-P-visit formula for Q-initiated data gives, after projecting onto Q on the left,
\[
  Q\mathcal T^jQ=F^jQ+
          \sum_{\ell=0}^{j-1} Q\mathcal T^{j-1-\ell}P\,\mathsf B F^\ell Q .
\]
Accordingly \(\|Q\mathcal T^jQ\|\le q^j+C\beta^2\). These weighted bounds include \(j=0\).

For every \(k\ne0\), the bare step transforms the index to \(Tk\ne0\) with norm \(w(Tk)/w(k)\le e^{-|k|_\infty/20}\). The added multiplier differs from identity by \(O(|\beta|)\) in weighted norm, and its norm is bounded. Since P annihilates the bare image at such k, this gives the stronger first-step estimates
\[
   \|P\mathcal T\mathscr D_h\iota_k\|\le C|\beta|\,e^{-|k|_\infty/20},\qquad
   \|Q\mathcal T\mathscr D_h\iota_k\|\le C e^{-|k|_\infty/20}.
\]
For the k-diagonal block of the full product, use \(\iota_k^*Q=\iota_k^*\) and split after this first step. We obtain
\[
 \big\|\iota_k^*\mathcal T^m\mathscr D_h\iota_k\big\|
   \le C(\beta^2+q^{m-1}) e^{-|k|_\infty/20},\qquad k\ne0 .
\]
Summation is uniform over all decks and N because the last scalar factor is summable on the two-dimensional integer lattice. This is an operator-norm bound, not an \(N^{2r}\) trace-norm estimate. The base-zero block is exactly \(P\mathcal T^mP\,\rho_r(W_{Jh})\). Combining with (10) proves the already uniform raw time-ordered critical approximation
\[
 \boxed{\quad
   \|\mathcal M^{(r)}_{h,m}-(e^{-\beta^2H_{N,r}}D)^m\rho_r(W_{Jh})\|
         \le C\{\beta^2+m|\beta|^3+q^{m-1}\}.
          \quad}                                                        \tag{11}
\]
No mixing or Haar identification of the single physical pin has been made.

## 4. Homogenizing the genuine noncommuting positive generators

We now replace the time-ordered product in (11) by a single averaged exponential at physically critical clocks. This is an additional argument specific to the fast actual bare orbit. Define \(H_j=D^jH_{N,r}D^{-j}\), and take block length \(L=\lceil N^{3/4}\rceil\), eventually \(L<P_n\).

**Uniform block-average lemma.**
\[
  \Delta_N:=\sup_{j_0\in\mathbb Z}
       \left\|\frac1L\sum_{j=j_0}^{j_0+L-1}H_j-\overline H_{N,r}\right\|
          \longrightarrow0 .                                          \tag{12}
\]
For rigor, prove this using the actual finite Weyl families and the **untapered** completion estimate F8 (3), not assuming rapid operator mixing. Every native nonzero seed \(v=(a,c)\in\mathcal S\) has both split coordinates units at p: modulo p the square root is 17 and inverse square root is 29, so \(a\pm29c\) are nonzero for the exact support (for c=0, \(a\ne0\), and for \(c=\pm1\), none of the actual \(a=0,\pm1,\pm6,\pm7,\pm8\) equals either \(\pm12\)). This is also checked exactly in the accompanying guard. Thus each orbit \(T^j v\) is additively equivalent to \((\mu^j,\mu^{-j})\) via an invertible linear change. Translation of a j-interval multiplies the two split coordinates by units, preserving that property and its energy bound.

For an arbitrary additive character a of order \(p^s>1\), the real orbit sums in this interval have the form from F8 with primitive coefficients A,B at conductor \(q=p^s\). For \(s\le n/2\), its normalized length-L average differs from its complete mean by at most \(2P_s/L=O(\sqrt N/L)=o(1)\), uniform in start and a. For \(s>n/2\), the F8 completion-frequency bound
\[
 \left|L^{-1}\sum_{j=j_0}^{j_0+L-1} e_q(A\mu^j+B\mu^{-j})\right|
 \le58p^{-\lfloor s/2\rfloor/2}
      +17(1+2\lfloor s/2\rfloor)\frac{P_s}{L p^{\lfloor s/2\rfloor}}
                            (2+\log(2P_s))
\]
is \(O(N^{-1/8}+n^2\sqrt N/L)=o(1)\) uniformly. Translating \(j_0\) only rescales A,B by units; the normalized complete mean is invariant under that translation. The complete mean itself is \(O(p^{-\lfloor s/2\rfloor})\) by the untwisted stationary count. Thus in both regimes the interval versus complete averages differ uniformly by \(o(1)\). The trivial character has both values one. The complete average over \(P_n\) is precisely the complete conductor-\(p^s\) mean because \(P_s\mid P_n\).

For \(r=1\) this already proves (12): each \(V_v^*V_v\) is diagonal in the ordinary Weyl basis, with eigenvalue \(2(1-\operatorname{Re}e_N([v,a]))\). For \(r=2\), expand \(V_v^*V_v\) on the four Hilbert--Schmidt legs as in F8. Its diagonal part is \(4I\). Each matched left/right conjugation has the character \(e_N([v,a])\) on one of the individual Weyl labels; swapping the two right slots is a fixed unitary change of these diagonal bases, handling the crossed left/right terms. The just proved uniform character estimate therefore controls all their interval-minus-complete operator-norm differences. For the two same-side mixed terms the direct bound
\[
            \left(\frac{2N}{L^2}+\frac{(p/5)(1+16n)}L\right)^{1/4}
\]
on either mixed Weyl operator average follows from the actual restricted additive-energy counting proved in the long-orbit packet and the alternative F8 exceptional-set proof. Its fourth trace is on each dimension-N Weyl block, not the whole dimension-\(N^2\) tensor product. The count applies to any consecutive arc of length \(\le P_n\) of a unit split seed (including the full period) because the points remain distinct; translated arc energies are identical by the invertible label transformation. Both length L and length \(P_n\) same-side averages thus tend to zero in operator norm. For right multiplication the central sign is reversed but the same norm estimate holds; the trace-zero condition still requires equality of signed labels. The triangle inequality on the four-leg expansion proves the uniform difference for \(V_{T^j v}^*V_{T^j v}\). Summing over the fixed finite seed family with weights \(d_v\) proves (12). There is no assumption of simultaneous diagonalization of the matched and crossed bases.

Write \(\tau=\beta^2\) only in the following product estimate (this \(\tau\) is a time-step variable, not the fixed physical kick parameter). The algebraic identity
\[
   (e^{-\tau H_{N,r}}D)^m
             =\left(\prod_{j=0}^{m-1}e^{-\tau H_j}\right)D^m
\]
has factors ordered **from left to right in increasing j**. Each factor is a contraction. For a block of L factors, positivity and a uniform bound \(\|H_j\|\le C\) allow the elementary estimate
\[
 \left\|\prod_{j=j_0}^{j_0+L-1}e^{-\tau H_j}
                -e^{-\tau\sum_{j=j_0}^{j_0+L-1} H_j}\right\|
                  \le C'(\tau L)^2
 \quad\text{if }\tau L\le1.                                               \tag{13}
\]
To see this without commuting the factors, expand the ordered product around identity. The sum of the linear differences \(\sum_j(e^{-\tau H_j}-I)\) equals \(-\tau\sum_j H_j+O(L\tau^2)\) in norm, and the sum of all ordered products of at least two differences is bounded by \(\exp(C\tau L)-1-C\tau L=O((\tau L)^2)\). The single exponential has the same linear expansion. This proves (13) for genuinely noncommuting \(H_j\). By Duhamel's exact derivative formula for exponentials of positive operators and contraction of both semigroups,
\[
 \left\|e^{-\tau\sum_{j=j_0}^{j_0+L-1} H_j}
                            -e^{-\tau L\overline H_{N,r}}\right\|
              \le \tau L\Delta_N .
\]
Telescope the complete blocks, with a possible terminal short block at cost \(O(\tau L)\) by contraction and bounded generators. We obtain
\[
 \|(e^{-\beta^2 H_{N,r}}D)^m-e^{-m\beta^2\overline H_{N,r}}D^m\|
         \le C m\beta^4 L + m\beta^2\Delta_N+C\beta^2 L .
\]
If \(\beta^2N\le B\), \(m\in[aN,AN]\), this tends uniformly to zero because \(L/N=O(N^{-1/4})\), \(\Delta_N\to0\), and \(m\beta^2\) is bounded. Also the right side of (11) is \(O(N^{-1/2})+o(1)\) in this range. Together they prove Theorem A. This is the **raw** compatible conditional moment on each actual h, with its exact bare/unitary factor; the real positive operator in (2) remains after that factor is removed. At a bare resonance with h=0, the factor is the identity.

## 5. One-body conductor structure and exact finite minimum

For r=1, \(V_v^*V_v W_a=2(1-\Re e_N([v,a]))W_a\) as above. Therefore \(\overline H_{N,1} W_a=\lambda_s(a_s)W_a\), with (3), by exact orbit-period reduction. For \(s\ge2\) all native seeds have both split coordinates units; the primitive untwisted phase count used in F8 gives
\[
           |P_s^{-1}\textstyle\sum_{j<P_s}e_{p^s}([T^jv,a_s])|
                                 \le17/p^{\lfloor s/2\rfloor}.
\]
(The bound at s2,3 is conservative; if one coefficient is nonunit there are no unit stationary roots.) As all \(d_v>0\), (3) gives
\[
              \lambda_s(a_s)\ge (1-17/41)\sigma_g^2>.24
                      \qquad(s\ge2),
\]
and uniform convergence to \(\sigma_g^2\) as \(s\to\infty\).

At \(s=1\) there are 1680 labels. The exact native 32 Fourier coefficient pairs from TRACE-1609 are:
\[
 r_k=4,2,-2,-1,-1\text{ for }|k|=0,1,7,6,8\text{ respectively, zero otherwise;}
\]
for \(c=0\), \(4000(\Re g_{k,0},\Im g_{k,0})=(2000\,1_{|k|=7}+100r_k-400\,1_{k=0},\ 5(r_{k+1}-r_{k-1}))\); for \(c=\pm1\), \(4000(\Re g_{k,c},\Im g_{k,c})=(-3(-1)^kr_k,-4c(-1)^k r_k)\). The companion exact Fraction guard reconstructs them (including all zero cases), forms the signed-terminal correction \(d_{(\pm1,\pm1)}\) from (1), and verifies \(\min_v d_v>0,\ 2\sum d_v=\sigma_g^2\) and the two split-coordinate units.

For each residue phase \(2\pi k/41\) take centered \(0\le k\le20\). Use lower/upper rational \(\pi\) brackets \(314159/100000<\pi<314160/100000\) certified by alternating Machin arctangent sums. Since cosine decreases on \([0,\pi]\), evaluation at the upper rational angle with the Taylor polynomial through degree 14 is a lower bound, and at the lower angle through degree 16 an upper bound (the respective alternating tails have the required signs). All weights \(d_v\) are positive. Exact lower/upper sums for (3) over every length-five cat orbit then show:
- the ten labels in \(\{\pm T^j(19,0):0\le j<5\}\) all have the same eigenvalue by orbit invariance and cosine parity, and it lies strictly between .068170 and .068172;
- every other nonzero conductor-41 label has value \(>.088360\).

The guard also verifies the ten-element orbit has size ten and equality of its rational interval endpoints; this identifies the minimum exactly as the **finite sum** at \((19,0)\), not a floating estimate. The sharper numerical rational endpoint printout .06817105838… and .06817146119… is not needed. Together with the \(s\ge2\) bound this proves the exact \(\lambda_*\) minimum, uniformly for all tower N.

Both \(D^m\) and \(\rho_1(W_{Jh})\) fix the identity line on both sides and act unitarily on its traceless complement. \(\overline H_{N,1}\) is positive, with zero at the identity and first positive eigenvalue \(\lambda_*\). Thus the operator distance of the comparison in (2) to scalar Haar projection is exactly \(e^{-m\beta^2\lambda_*}\). The triangle inequality yields (4). In degree two the isometric invariant subspace \(a\mapsto a\otimes I\) carries the one-copy adjoint action; on traceless a it is orthogonal to both I and Swap. The latter follows from \(\operatorname{Tr}[(a\otimes I)\mathrm{Swap}]=\operatorname{Tr}a=0\). It is preserved by every raw moment and by every collective differential. Therefore the exact degree-two distance is at least the one-copy distance, even without any claim about diagonalizing its other irreducible sectors.

## 6. Sources, boundary and verification

- [TRACE-522 genuine equivariant-cover formula](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md), [TRACE-525 weighted transfer and FGR framework](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_peripheral_fgr.md), [TRACE-1609 actual coherent factor and integer-support quadratic variance](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_coherent_magnetic_deck_factor_finite_floor.md). The last source supplies the exact centered score coefficients, lag-one support fact, and bare scalar period. It does **not** state the new block-averaged full-channel critical law proved here.
- The already audited F6 supplies the exact operator-valued full-cover partial trace (also valid at degree one), F8 supplies the uniformly primitive completion-frequency estimate, and the independently proved long-orbit packet supplies the ordered-difference restricted additive-energy bound and mixed Weyl block reduction. Those are not replaced with random matrix assumptions here.
- The rank-one finite minimum guard is an exact rational all-label computation with certified elementary cosine intervals, not a native trajectory simulation. Suggested additional independent controls: build an artificial finite P/Q transfer with two lag-one couplings and compare \(\mathcal T^m\)'s constant and nonconstant blocks, signs and D ordering; check finite Weyl-mode exponents from the diagonal formula; test short-block noncommuting positive factors against (13). A full real-native numeric diagonalization or complete analytic Lean proof has not been run. This result is independent of the unavailable predecessor's last notes. Strong trace-norm convergence at the threshold does not follow from these operator-norm \(o(1)\) estimates with diverging dimension, nor does the law recover any fixed individual compatible return or the pinned BGS limit.
