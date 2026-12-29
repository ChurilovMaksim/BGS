# The central signed W6 strata: Gaussian homogenization, trace-dependent standing waves, and moving-node profiles

Use the actual fixed odd-dimensional W6 roots and the complete signed multiplicity layers of LH (SHA256 a746841688884418b4d19dbbbf89010345d35707b0197e6a0ee7fc53309e64cf) in the original band \(N<m<2N\). Set \(q=r-j\) unmatched copies per shore, \(c_q=C_{r,r-q}/(r!A^r)\), \(x=|\operatorname{Tr}U_N^m|^2/A\), with \(A=m(1+O(e^{-cm}))\) the true orbit-square sum. The density-one entropy theorem DE (ec732b53179236fad46d757047ae62787b62864548b380b7874921ca8f897e87) identifies the exponential layer masses of both signs. The following instead determines their **diffusive** central distributions, including the case of a moving Laguerre zero at the binomial maximum. No uniform non-vanishing of one Laguerre polynomial, random root phase, or clock replacement is imposed.

Let \(r\to\infty,\ r=o(m),\ x=o(r)\). Put \(n_*=\lfloor r/2\rfloor,\ s_q=(q-n_*)/\sqrt r\) and
\[
  W_r^\pm=\sum_{q=0}^{r}(\pm c_q)_+,\qquad
  \sigma_r^\pm=\frac1{W_r^\pm}\sum_q(\pm c_q)_+\,\delta_{s_q},
  \qquad p(s)=\sqrt{2/\pi}\,e^{-2s^2}.
\]
Thus \(p\) is the centered Gaussian density of variance \(1/4\). Write \(L_n=L_n(x)\) for ordinary Laguerre. The conclusions for both signs hold on every actual sequence satisfying the given hypotheses and hence on the **same** density-one true clocks of DE (3) when \(N/\log N=o(r_N),\ r_N=o(N)\). That density-one assertion imposes \(x=o(r)\), not \(x\to\infty\).

**Theorem.** If \(x\to\infty\), then both \(\sigma_r^\pm\) converge to \(p(s)\,ds\) with convergence of every fixed absolute moment. Put \(\cos\theta_n=1-x/[2(n+1)]\) on the central bulk, and
\[
 R_r=\left[L_{n_*}^2+
 \left(\frac{\cos\theta_{n_*}\,L_{n_*}-L_{n_*-1}}{\sin\theta_{n_*}}\right)^2\right]^{1/2}.
\]
The two original positive masses have quantitatively normalized asymptotic
\[
                        W_r^\pm=(1+o(1))\,2^{r-1}R_r\,\frac2\pi.        \tag{1}
\]
The unknown physical trace remains in the exact positive factor \(R_r\); the shape is nevertheless universal in this regime.

On subsequences with \(x\to x_*\in[0,\infty)\) instead put
\[
 M_r=\left[L_{n_*}^2+r(L_{n_*}-L_{n_*-1})^2\right]^{1/2},\qquad
 (a_r,b_r)=M_r^{-1}(L_{n_*},\sqrt r(L_{n_*}-L_{n_*-1})).
\]
After any subsequence with \((a_r,b_r)\to(a,b)\), \(a^2+b^2=1\), let
\[
 g(s)=a\cos(\sqrt{2x_*}\,s)
       +b\,\frac{\sin(\sqrt{2x_*}\,s)}{\sqrt{2x_*}},
 \qquad g(s)=a+bs\quad\text{if }x_*=0,\qquad
 I_g=\int_{\mathbb R}p(s)|g(s)|\,ds>0 .
\]
Then simultaneously
\[
      W_r^\pm=(1+o(1))\,2^{r-1}M_r I_g,\qquad
      \sigma_r^\pm\ \Longrightarrow\ I_g^{-1}p(s)|g(s)|\,ds,           \tag{2}
\]
again with convergence of every fixed absolute moment. This statement maps the *actual* trace and its central two-polynomial data to a limit. It does not claim that every phase \((a,b)\) is realized by the fixed map. In particular a Gaussian multiplied by the absolute value of a nonzero affine function can occur at a moving node in the abstract parameter problem, so discarding the second component at \(x_*=0\) is not in general valid.

Taken together these are a subsequential classification without any assumption that \(x\) converges: the two signs are tight on precisely the \(\sqrt r\) scale with nondegenerate subsequential profiles; their expectations and variances after this scaling have matching \(o(1)\) differences on the full sequence. In particular the variances of the unscaled unmatched counts of both signs are bounded above and below by positive multiples of \(r\) eventually on any such sequence. The two sign laws on the lattice are not asserted close in total variation (they have disjoint support).

## 1. Recovering a genuinely normalized central limit, not just an entropy saddle

Write \(B_r(q)=2^{-r}\binom rq\). The exact LH source gives
\[
   c_q=\binom rq(-1)^qL_q(x)+O(e^{-c_0m})
\]
uniformly on all layers. DE §2 gives \(\max(|L_{n_*-1}|,|L_{n_*}|)\ge e^{-o(r)}\) while \(\sup_{q\le r}|L_q|\le e^{2\sqrt{rx}}=e^{o(r)}\), so either norm \(M_r\) or \(R_r\) used in its proper regime is \(\ge \frac12e^{-o(r)}\) (both control this central pair). In particular no division by a possible single zero occurs. Since positive part is one-Lipschitz and \(r=o(m)\), the total error after scaling by \(2^r M_r\) or \(2^rR_r\) is \(o(1)\), even against any fixed polynomial in \(|s_q|\). For \(q\notin[r/4,3r/4]\) the binomial weights total \(O(e^{-c_1r})\); this pays both that subexponential global Laguerre bound and the inverse of the central norm, including polynomial moments. There is *no* corresponding assumption that the same subexponential allowance would be harmless just \(O(\sqrt r)\) away from the center.

Stirling's formula gives \(\sqrt r\,B_r(n_*+\lfloor s\sqrt r\rfloor)\to p(s)\) uniformly on bounded \(s\) and \(\sqrt r B_r(q)\le C e^{-c_2 s_q^2}\) throughout \([r/4,3r/4]\) (use the bounded central Stirling prefactor and strict quadratic entropy deficit). We now control the Laguerre amplitude **relative** to its central size throughout this latter bulk.

## 2. Bounded trace parameter: the full two-coordinate ODE across a zero

Put \(Y_n=(L_n,d_n)\) with \(d_n=\sqrt r(L_n-L_{n-1})\). The exact three-term recurrence gives
\[
 d_{n+1}=\frac n{n+1}d_n-\frac{\sqrt r\,x}{n+1}L_n,\qquad
 L_{n+1}=L_n+\frac{d_{n+1}}{\sqrt r}.                                  \tag{3}
\]
For \(x\) in a fixed bounded set, on the whole bulk the step is within \(C/\sqrt r\) of identity in Euclidean operator norm, as is its inverse for large \(r\) (or solve (3) backwards). Thus \(|Y_q|/M_r\le C e^{C|s_q|}\) throughout that bulk. Coupled with the binomial Gaussian upper this gives uniform tails tending to zero as \(|s|>B\), **relative** even if \(L_{n_*}=0\), and also after weighting by any fixed \((1+|s|)^k\).

On \(|s_n|\le B\), the actual step is
\[
 Y_{n+1}=\left[I+r^{-1/2}
 \begin{pmatrix}0&1\\-2x&0\end{pmatrix}+O_B(r^{-1})\right]Y_n
\]
uniformly, since \(r/(n+1)=2+O_B(r^{-1/2})\). By telescoping \(O_B(\sqrt r)\) products, replacing each step by the constant matrix exponential of its first-order generator costs \(O_B(r^{-1/2})\) in operator norm; products and inverses cost only \(O_B(1)\). This holds in both time directions from \(n_*\). With the specified normalized initial vector limits, \(L_q/M_r=g(s_q)+o_B(1)\) uniformly there. The nonzero initial value/slope pair forces \(g\) not identically zero, even when \(x_*=0\).

For compactly supported continuous tests \(H\), the absolute part of the normalized binomial sum converges to \(\int H p |g|\). The alternating part \(\sum_q(-1)^q B_r(q)H(s_q)L_q/M_r\) tends to zero, by pairing even and odd sites and using Riemann convergence/uniform continuity on the compact set. Since \((\pm(-1)^q y)_+=(|y|\pm(-1)^q y)/2\), the two sign limits are exactly half the same nonzero unnormalized measure. The relative tail estimate above extends this to total mass and fixed moments. This proves (2). The absolute value of a signed standing wave, not its square or its positive part alone, is required.

## 3. Diverging trace parameter: stable rotating coordinates and homogenization

For \(x\to\infty,\ x=o(r)\), on the whole bulk define \(c_n=\cos\theta_n=1-x/[2(n+1)]\), \(s_n'=\sin\theta_n>0\), and \(Y_n=(L_n,(c_nL_n-L_{n-1})/s_n')\). In this section \(s_n'\) is a sine, not the normalized count \(s_n\). The exact recurrence is
\[
 L_{n+1}=2c_n L_n-L_{n-1}-\frac{L_n-L_{n-1}}{n+1}.                    \tag{4}
\]
Holding \(\theta_n\) fixed, the leading term rotates the two coordinates by \(-\theta_n\). Because \(L_n-L_{n-1}=(1-c_n)L_n+s_n'(Y_n)_2\), its magnitude is \(O(s_n')|Y_n|\). Thus the error in the first component in (4) is \(O(s_n'/n)|Y_n|\), and even after division by \(s_n'\) the second-component error is only \(O(1/n)|Y_n|\). Finally \(s_n'/s_{n+1}'=1+O(1/n)\), \((c_{n+1}-c_n)/s_{n+1}'=O(\theta_n/n)\); this follows directly from \((s_n')^2=x/(n+1)\,[1-x/(4(n+1))]\). Updating to the next true coordinate system therefore gives the exact transfer as a rotation plus an operator error \(O(1/n)\), uniformly even though \(s_n'\to0\). Its inverse is within \(O(1/n)\) of the inverse rotation as well. The full-bulk product has uniformly bounded norm relative to \(R_r=|Y_{n_*}|\), since \(\sum_{r/4\le n\le3r/4}n^{-1}=O(1)\). This supplies the Gaussian relative tails for all fixed moments.

On \(|s_q|\le B\), telescoping against the pure rotations gives a relative vector error \(O_B(r^{-1/2})\). They commute in the fixed comparison plane. Further, \(|\theta_n-\theta_{n_*}|\le C |n-n_*|\,\theta_{n_*}/r\) in this window by the explicit \(2\arcsin\sqrt{x/(4(n+1))}\). The summed phase error therefore costs \(O_B(\theta_{n_*})=o(1)\), including backward times. For some possibly moving initial phase \(\varphi_r\),
\[
 \frac{L_q}{R_r}=\cos\big(\varphi_r-(q-n_*)\theta_{n_*}\big)+o_B(1),
 \qquad \omega_r=\sqrt r\,\theta_{n_*}\sim\sqrt{2x}\longrightarrow\infty.   \tag{5}
\]
No continuous asymptotic formula at the distant turning point has been assumed or needed.

For a continuous compact test, the binomial sum of the absolute value in (5) may be replaced by its integral against \(p(s)H(s)\): the mesh is \(r^{-1/2}\), on which the varying Lipschitz factor \(|\cos(\varphi_r-\omega_rs)|\) changes by at most \(\omega_r/\sqrt r=\theta_{n_*}=o(1)\). The resulting integral is \((2/\pi)\int Hp+o(1)\), uniformly in \(\varphi_r\), by breaking the integral into complete periods and using the modulus of continuity of \(pH\). The alternating sum without absolute values tends to zero as well: pair adjacent sites, their phase difference is \(o(1)\) and the other factors vary uniformly slowly on bounded windows. Combined with the same \(1/2\) identity and full relative tails this proves (1), the common limiting Gaussian and all the fixed-moment assertions. Every subsequence with \(x=o(r)\) admits either this analysis or a further bounded-\(x\) normalized initial limit. All possible resulting densities are nondegenerate with finite moments, giving the stated tightness and variance conclusions by subsequences.

## 4. A genuine moving-node negative control, not a purported native counterexample

For the mathematical Laguerre parameter family \(x=0\) identically, \(L_n=1\) and (2) gives the ordinary Gaussian. On the other hand, for large \(n=\lfloor r/2\rfloor\) take any zero \(x_n\in(0,2/n)\) of \(L_n\). Such a zero exists: \(L_n(2/n)\to\sum_{j\ge0}(-2)^j/(j!)^2<0\), by the defining finite series and dominated convergence. The first three terms sum to zero and the remaining alternating terms start at \(-2/9\) with decreasing magnitude, bounded above by \(-2/9+1/36<0\). Since \(L_n(0)=1\), apply continuity. Consecutive polynomials cannot vanish at the same \(x_n\) by iterating the exact recurrence back to \(L_0=1\). Consequently \(a_r=0\), \(|b_r|=1\), \(x_n\to0\), and the limiting sign densities are proportional to \(|s|e^{-2s^2}\), not Gaussians. This is a counterexample to **deducing** a universal bare Gaussian from \(x/r\to0\) and the Laguerre representation alone. It does not construct an original quantum clock with this exact trace. No conclusion about order-one BGS, unweighted individual eigenphases, or a numerical value of the remaining negative clock interaction is drawn.
