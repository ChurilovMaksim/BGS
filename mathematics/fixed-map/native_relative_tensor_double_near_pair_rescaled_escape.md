# Double-near tensor escape at the product effective scale, with exact swap role exchange

**Registry:** BGS-TRACE-1263.

## Part I: Double-near-pair tensor escape at the product chord-center scale

**Theorem.** In the actual two-copy tensor adjoint, use total chord label \(w=v_1+v_2\), relative label \(u=v_1\), common center \(\theta=\theta_2\) and difference center \(b=\theta_1-\theta_2\). Suppose relative shell \(|u|_\infty\in[r,2r]\), center-difference scale \(\beta\), both \(\eta=r/N\) and \(\beta\) small, and the **product scale** \(\mathcal L=r\beta\to\infty\). Assume \(\beta N\ge N^\delta\) for one fixed \(\delta>0\) (needed below solely to bound large alias tails). A low-total tensor input \(|w|_\infty\le R\), with \(R\le c\log\mathcal L\), carrying positive mass at \(|b|/\beta\) in a fixed separated shell, necessarily leaks in one actual kick out of a shrinking output total aperture \(|w|\lesssim\tau\mathcal L\), with loss at least \(\mathcal L^{-1/8}\) times this mass minus \(O(\mathcal L^{-1/2})\). This extends previous single near-pair rescaling to **both physical pair separations tending to zero** under the product-scale condition. It does not control uncertainty-limited \(\mathcal L=O(1)\), inputs outside low-total, or the full native Heisenberg trace.

Use the literal exact generator of native_relative_tensor_rescaled_chord_shell_escape.md §1, with physical \(z_\pm=\theta_i\pm\eta J a_i/2\) and the same orientation as its independently audited physical state kick. All scale parameters depend on N but \(\tau=10^{-80}\) is fixed.

### 1. Double rescaling and exact cancellation in the combined generator

The change of integer labels \((v_1,v_2)\mapsto(w,u)=(v_1+v_2,v_1)\) is invertible modulo N, a unitary relabeling of the chord basis. Its center dual variables are precisely \(\theta=\theta_2,\ b=\theta_1-\theta_2\). Introduce
\[
        W=w/\mathcal L,\qquad A=u/r,\qquad B=b/\beta,
              \quad \eta=r/N,\quad \mathcal L=r\beta.
\]
Here W,A,B are real two-vectors in the rescaled charts, while θ is periodic of period1. B is periodic of period \(1/\beta\) in each coordinate; symbols used below are compactly supported in one fixed central B-chart, with \(\beta\) small enough that no chart crossing occurs. The alternating physical product symplectic form in the original physical endpoints pulls back to
\(-(\mathcal L/N)\sum_i(dW_i\wedge d\theta_i+dA_i\wedge dB_i)\);
this follows from the previous exact two-factor chord form by
\(dw\wedge d\theta+du\wedge db=\mathcal L(dW\wedge d\theta+dA\wedge dB)\).
A physical centered chord pair in these variables has first chord \(\eta J A\) and second chord \(\eta J(\beta W-A)\), with the respective centers θ+βB and θ.

The exact tensor adjoint kick is \(\exp(i\tau\,\mathcal L \,\mathscr H)\). Ignoring only unit Weyl alias signs at the centered residue seam (all main terms below are strictly away), its exact divided generator \(\mathscr H\) has symbol
\[
 \begin{split}
 H_{\eta,\beta}(W,A,\theta,B)
 =(\eta\beta)^{-1}\big[&
   g(\theta+\beta B+\eta JA/2)-g(\theta+\beta B-\eta JA/2)\\
   &+g(\theta+\eta J(\beta W-A)/2)-g(\theta-\eta J(\beta W-A)/2)\big].
                                                               \tag{1}
 \end{split}
\]
Indeed a first-layer generator shift k sends \((w,u)\to(w+k,u+k)\), with coefficient \(2iN g_k\sin(\pi[k,u]/N)\); a second-layer shift sends \((w,u)\to(w+k,u)\) with \(2iN g_k\sin(\pi[k,w-u]/N)\). The midpoint in each coefficient is exact by skewness of \([k,k]\). Divide by \(\mathcal L=N\eta\beta\).

More importantly write this exact symbol in grouped form
\[
 H_{\eta,\beta}
   =\sum_k e(k\theta)\left[
          C_k(W,A)+ A_k(A)\frac{e(k\beta B)-1}{\beta}
                          \right],                         \tag{2}
\]
where
\[
 A_k=2i g_k\eta^{-1}\sin(\pi\eta[k,A]),\qquad
 C_k=2i\pi g_k[k,W]\int_0^1
                     \cos(\pi\eta[k,-A+t\beta W])\,dt .
\]
The latter is exactly the combined same-θ generator coefficient. All derivatives of \(A_k,C_k\) on any fixed compact W,A domain are uniform at \(\eta,\beta\to0\); their magnitudes grow at most linearly in |A| or |W|, with higher derivatives at most polynomial there, uniformly. The remaining divided character is uniformly smooth on every fixed compact B-domain, including \(\beta=0\). Thus the **combined** H has all derivatives uniformly bounded on the fixed compact rescaled supports used below. The individual two layers divided by \(\mathcal L\) may be O(1/β), so a commutator estimate applied independently to each would not be uniform. Section 2 explicitly retains their cancellation.

### 2. Uniform effective-\(\mathcal L^{-1}\) Egorov on compact rescaled symbols

For a smooth symbol \(s(W,A,\theta,B)\) compactly supported in \((W,A,B)\) and periodic θ, use its central B-periodization with period \(1/\beta\) and write its Fourier coefficients
\[
 s(W,A,\theta,B)=\sum_{l,j\in\mathbb Z²}
     \beta^2\,\widetilde s_{l,\beta j}(W,A)e(l\theta+\beta j B).
\]
Here \(\widetilde s_{l,\zeta}\) is the ordinary Fourier series/continuous Fourier transform of the nonperiodized compact B-symbol. Every fixed W,A derivative and continuous \(\zeta\)-derivative of \(\widetilde s\) is rapidly decreasing in \((l,\zeta)\), uniformly for a bounded smooth family of compact symbols, by integration by parts and the compact B moments. In particular \(\sum_{l,j} \beta^2 (1+|l|+|\beta j|)^{-M}\) stays bounded for M sufficiently large. Quantize each term as the shift \((w,u)\to(w+l,u+j)\) with coefficient evaluated at the midpoint \((w+l/2)/\mathcal L,(u+j/2)/r\) and multiplied by \(\beta^2\), with centered starting labels as in the previous exact rescaled calculus.

First restrict \(|l|_\infty,|j|_\infty\le N/10\). For sufficiently small fixed \(r/N,\beta\), the compact W,A support makes all nonzero midpoint terms central, also after the finitely many native generator shifts. They have no residue seam, so the ordinary exact finite midpoint product formula holds (unit alias signs of other terms are irrelevant). The omitted symbol shifts have total op norm \(O_M((\beta N)^{-M})\) to arbitrary M by the Fourier bounds. The true tensor generator before division has norm at most \(CN\); since \(\beta N\ge N^\delta\), all commutator-tail errors are \(O_\delta(\mathcal L^{-K})\) for any fixed K by choosing sufficiently high Fourier decay (use \(\mathcal L\le N\)). The formal leading and residual Fourier tails can also be discarded with this bound: the individual divided layers grow at most polynomial in \(1/\beta\le N\). Hence there is no misuse of a tail estimate dominated only by \(\mathcal L\) when \(\mathcal L\) grows slowly.

In the main midpoint calculation abbreviate \(X=(W,A)\), \(q=(l,\zeta)\) with \(\zeta=\beta j\); a generator Fourier vector is \(p=(k,\zeta_p)\) with \(\zeta_p=0\) or \(\beta k\). Actual shifts in X are exactly \(p/\mathcal L,q/\mathcal L\). For a generator amplitude D(X), the contribution of its Fourier term to the scaled commutator is, before the common \(\beta^2\) Fourier normalization,
\[
 i\mathcal L\big[D(X+q/(2\mathcal L))
                       \widetilde s_{l,\zeta}(X-p/(2\mathcal L))
                -D(X-q/(2\mathcal L))
                       \widetilde s_{l,\zeta}(X+p/(2\mathcal L))\big].
                                                               \tag{3}
\]
The exact odd Taylor subtraction gives the leading
\(i(q\cdot \partial D\,\widetilde s-p\cdot\partial\widetilde s\,D)\)
and a remainder \(\mathcal R_D(p,l,\zeta,X)\).
For \(D=C_k\) or \(A_k\), this remainder and its first derivatives in the bounded p variables and continuous ζ variables have bounds
\[
                   C_M \mathcal L^{-2}(1+|l|+|\zeta|)^{-M}
                                                               \tag{4}
\]
for any fixed M, uniformly in the scaling parameters, after taking enough seminorms of s. To verify it, use integral third-order Taylor remainders in the common interpolation parameter between the plus and minus terms in (3). A remainder term consists of three X derivatives distributed on the product, contracted with p or q, times \(\mathcal L^{-2}\). The s-factor remains in a fixed compact X support enlarged by the bounded p shift, so D is evaluated within a region with X norm \(\le C(1+|q|)\). Its derivatives have at most fixed polynomial growth there, uniformly (see §1). Differentiating once in p or ζ differentiates these polynomial factors, the arguments, or the Fourier s-factor; the argument derivatives cost no loss (a factor \(1/\mathcal L\)), and the last derivative is still rapidly decreasing by the compact B moment. Choose arbitrarily large Fourier decay of s to absorb the polynomial growth in each bound. This proves (4) with a common constant on compact input symbol families.

For the \(C_k\) terms in (2) sum (4) directly with \(\beta^2\). For the divided difference \(A_k(e(k\beta B)-1)/\beta\), group its two commutator contributions at the **same output Fourier index** \((l+k,\beta(j+k))\). Their residual there is
\[
 \frac{\beta^2}{\beta}
       [\mathcal R_{A_k}((k,\beta k),l,\zeta,X)
         -\mathcal R_{A_k}((k,0),l,\zeta+\beta k,X)] .
\]
The mean-value theorem in p and ζ, applied to (4) across the distance \(O(\beta)\), cancels the displayed \(1/\beta\). Thus after summing all output coefficients the residual is \(O(\mathcal L^{-2})\) in operator norm, using the uniformly summable weighted Fourier bounds. This is the essential mixed-layer cancellation; an ungrouped estimate would incorrectly cost \(1/\beta\).

The leading terms sum exactly to the classical Poisson bracket of the combined local symbol (1) with s in canonical coordinates \((W,A,\theta,B)\), with the physical state-map orientation (for \(U^*\,\mathrm{Op}s\,U\) use minus the \(i\mathcal L[\cdot,\cdot]\) bracket as in the previous sign-checked rescaled proof). By the exact symplectic scaling in §1 this is the actual product kick \(\Phi_\tau^{\times4}\) expressed in these rescaled variables, denoted \(\mathscr C_{\eta,\beta}\). On the bounded rescaled regions used below every fixed derivative of this real flow is uniform as the scaling parameters tend to zero, since (2) is uniformly smooth on a fixed larger compact region. For the stated literal tiny time and the fixed moderate support boxes (choose a spare fixed box), their trajectories remain in that compact region, as do the inverse images of the output compact supports. This also follows by elementary local ODE continuation with uniform bounds. In particular they stay inside the chosen long B-chart, and the no-seam midpoint argument remains valid after choosing r/N small enough. Apply the commutator bound along the smooth compact transported symbols and integrate the residual by Duhamel with the exact finite unitary:
\[
  \|T_K^*\mathrm{Op}(s)T_K-\mathrm{Op}(s\circ\mathscr C_{\eta,\beta})\|
                                  \le C_{s,\delta}\mathcal L^{-2}.      \tag{5}
\]
No continuous approximation of the finite kick is used outside its exact compact symbol calculus.

### 3. Double-squeezed finite coherent frame and anti-Wick comparison

On the relabeled \(w,u\in G_N^2\) use product Gaussian windows with respective coordinate widths \(\sigma_w=\sqrt{\mathcal L}\), \(\sigma_u=r/\sqrt{\mathcal L}\), \(\gamma_\sigma(v)=c_\sigma e^{-\pi |v_c|²/\sigma²}\) centered and normalized. These widths both grow, are \(o(N)\), have corresponding center widths \(1/\sigma_w\) and \(1/\sigma_u\), and give uncertainty \(O(\mathcal L^{-1/2})\) in each of W,A,θ,B. Ordinary finite shifts and modulations \(e(-\theta\cdot w-b\cdot u)\) produce the normalized translated windows. Their exact covariance and Haar/grid summation give the tight resolution with weight \(N^{-4}\), independently of the window widths. For a bounded sampled symbol b define the positive operator AW by weighting this frame. For compact smooth symbols s as above,
\[
                  \|\mathrm{AW}(s)-\mathrm{Op}(s)\|
                                \le C_{s,\delta}\mathcal L^{-1/2}.       \tag{6}
\]
Indeed exact modulation summation gives the discrete Fourier coefficient at a centered shift \((l,j)\), averaged against the two translated Gaussian overlaps. Large centered l,j and coefficient alias terms are negligible by the same Fourier-tail bound in §2. For the remaining central chart terms replace the coefficient at the Gaussian center by that at the ordinary final midpoint. The error per shift is bounded by \(\mathcal L^{-1/2}\) times the C¹ coefficient norms weighted by \(1+|l|+|\beta j|\): mean deviations in W and A are \(\sigma_w/\mathcal L=\sigma_u/r=\mathcal L^{-1/2}\), and overlaps differ from one by \(C(|l|/\sigma_w+|j|/\sigma_u)\), by scalar unit-shift norm and telescoping. The discrete Gaussian second moments give these mean bounds directly by Cauchy–Schwarz. Ordinary centered representatives cause only \(O(e^{-c N²/\sigma_w²}+e^{-c N²/\sigma_u²})=O(e^{-c\mathcal L})\) tail loss, uniformly; use squared Gaussian tail sums normalized by their full Gaussian norms and Cauchy-Schwarz for each overlap, **not a bound multiplied by the number of grid sites** (which can be huge when \(\mathcal L\) grows slowly). The Fourier sum of weighted coefficient norms is bounded independently of β, as proved in §2. This gives (6). The proof also shows that for a fixed smooth q of W alone, possibly independent of the other coordinates, AW(q(W)) differs from its exact diagonal multiplier by \(O(\mathcal L^{-1/2})\): in this case the modulation sum is diagonal and it is just the normalized \(\sigma_w\)-Gaussian convolution of the sampled smooth total-coordinate function, with the same Lipschitz mean deviation. Use q compact near the centered total origin so the periodic seam is smooth.

Common physical translations shift θ by the same grid vector t, leaving B and relative/total labels unchanged. The corresponding character acts on the exact basis by \(e(\pm t\cdot w)\). Thus for a state with \(|w|_\infty\le R\), its squared double-squeezed Husimi density on each common translation orbit agrees **exactly on the finite grid** with a nonnegative trig polynomial of degree \(2R\) in each coordinate, just as in the two previous tensor macro proofs.

### 4. Classical escape from the product-scale total aperture

Take the rescaled shell \(|A|_\infty\in[1/2,3]\), \(|B|_\infty\in[1/2,3]\) and \(W=0\). Choose small η,β so neither corresponding physical chord \(d=\eta J A\) nor center difference \(b=\beta B\) wraps in the centered torus representative. The physical quadruple is an exact parallelogram. Its actual one-kick physical total chord, divided by \(\eta\beta\), is
\[
             -\frac{\tau}{\eta\beta}\Delta_d\Delta_b B_{\rm kick}(x),
             \qquad B_{\rm kick}=(\Phi_\tau-\mathrm{id})/\tau .
\]
The three-frequency actual vector coefficient certificate \(|\widehat B_{\rm kick}(k)|\ge1/500\) for \(D=\{e_1,e_2,e_1+e_2\}\) is as in the independently audited rescaled chord shell escape proof §4 (ultimately TRACE-1177). Each of d and b has at least two deviations on those three characters bounded below by a fixed constant times its norm, by the unimodular pair argument. They have a common label. Since \(|d|\asymp\eta,\ |b|\asymp\beta\), the scaled mixed difference as a function of the common translation t has a Fourier coefficient of magnitude ≥\(c\tau\), uniform in both scaling parameters. Its sup is ≤\(C\tau\) by the bounded second derivative of the actual kick vector. Hence a fixed positive Haar proportion of common translations has output scaled-total magnitude ≥\(c\tau/2\) by the elementary L²/sup argument. The output **rescaled** total W is this physical normalized vector up to the fixed rotation sign, because v1+v2 = \(\mathcal L W\).

Choose fixed \(\delta_{\rm out}>0\) smaller than \(c\tau/8\), and \(q_o(W)\) equal to one near zero and supported in \(|W|<\delta_{\rm out}\), with \(0\le q_o\le1\). For sufficiently small fixed \(\delta_{\rm in}>0\), the same escape remains true with input \(|W|\le\delta_{\rm in}\): replace W by zero in the **rescaled** coordinates, whose actual kick has uniformly bounded derivative on this compact region by §2. Choose compact smooth \(0\le\chi_o(W,A,B)\le1\) identically one on all outputs of these compact input sets (including every common θ translation), and define
\(s_o(W,A,\theta,B)=\chi_o(W,A,B)[1-q_o(W)]\).
On the positive translation fraction its pullback is 1. This fixed rescaled symbol family has all smooth norms uniformly bounded, even as η,β→0. Hence by uniform Lipschitz sampling in the common θ translations, for every such input point the grid contains at least \(\nu N²\) translations with \(s_o\circ\mathscr C_{\eta,\beta}\ge1/2\), with fixed \(\nu>0\). No sampling in the small B direction is involved in this count.

### 5. Actual quantum loss and scope

Take normalized ψ with exact centered relative labels \(r\le|u|_\infty\le2r\), \(|w|_\infty\le R\), where \(R/\mathcal L\to0\). Its double-squeezed Husimi mass outside initial \(|A|_\infty\in[1/2,3]\), \(|W|\le\delta_{\rm in}\) is \(O(\mathcal L^{-1/2})\): choose a fixed smooth diagonal cutoff equal to one on the exact label support eventually and supported in the stated region, and use the corresponding elementary Gaussian convolution comparison from §3 in both W,A. Let \(\beta_*(B)\in[0,1]\) be any fixed smooth test supported on \(1/2\le|B|_\infty\le3\), and let \(B_*=AW(\beta_*)\) in the double-squeezed frame. No global Weyl comparison is needed for this noncompact A,W symbol.

For each sampled point in this initial label-region and B-shell, §4 supplies a common translation subset of grid density ≥ν with loss≥1/2. Apply the independently verified factorial-sharpened discrete 2D Remez inequality of native_discrete_remez_logarithmic_total_aperture_sharpening to its exact band-limited Husimi translation polynomial of §3. Sum over the invariant initial region and remove the translation average by its exact grid bijections. Include the remaining nonnegative Husimi loss and the initial-region tail bound. This yields
\[
 \langle\psi,AW(s_o\circ\mathscr C_{\eta,\beta})\psi\rangle
    \ge \kappa_R\langle\psi,B_*\psi\rangle-C\mathcal L^{-1/2},
            \qquad \kappa_R\ge c_0 e^{-C_0R}.
\]
Here all masks and separation scales in **rescaled** coordinates are fixed. By positivity of the frame \(AW(s_o)\le AW(1-q_o(W))\), and the latter is within \(O(\mathcal L^{-1/2})\) of the exact diagonal \(I-Q_o\) with \(Q_o(v)=q_o(w_c/\mathcal L)\), by §3. Transfer the compact \(s_o\) using (5),(6) and conclude the actual one-kick estimate
\[
      \boxed{\quad
        \langle T_K\psi,(I-Q_o)T_K\psi\rangle
           \ge \kappa_R\langle\psi,B_*\psi\rangle
                             -C_\delta\mathcal L^{-1/2}. \quad}        \tag{7}
\]
For \(R\le a\log\mathcal L\) and fixed a sufficiently small, \(\kappa_R\ge\mathcal L^{-1/8}\) eventually. This is a relative-scale escape outside an aperture of total label size \(\delta_{\rm out}\mathcal L\), parametrically larger than R, even though both physical separations η and β may tend to zero. It is not an assertion of loss outside the full wide Green aperture.

The condition \(\beta N\ge N^\delta\) is explicit; it avoids a possibly large uncontrolled finite-alias term when the B-period becomes too huge. One may suspect a separate exact exchange symmetry of the two pairing roles can arrange this condition in a covering by scales, since \(r\,(\beta N)=N\mathcal L\), but transferring an arbitrary shell state by that symmetry requires checking the relative coordinate and squeezed test transformation; it is not used here. Likewise no conclusion is asserted at uncertainty-limited \(\mathcal L\) bounded. The full native tensor transfer may never access such low-total inputs or may return coherently across shells. The result controls this selected actual phase-space shell, not the full canonical statistic.



### Extension: no hard relative-shell input restriction is necessary for a joint positive shell test

The proof just given can drop the exact relative label shell imposed on the entire state \(\psi\). Retain only exact low total \(P_R\), and replace the center-only positive test \(B_*\) by the double-squeezed anti-Wick operator of any fixed smooth \(0\le b_*(A,B)\le1\) compactly supported in both rescaled annuli \(1/2\le |A|_\infty,|B|_\infty\le3\) (or any fixed comparable bounds away from zero). The initial region used in §5 is exactly these shell conditions together with \(|W|\le\delta_{\rm in}\). Initial Husimi leakage outside this last total condition is \(O(\mathcal L^{-1/2})\) on **every** low-total state, by the elementary diagonal Gaussian comparison in §3 for a q(W) cutoff alone. No relative-shell leakage estimate is needed: the positive shell test is already supported there. All compact-symbol Egorov and frame comparison estimates are global operator norm estimates on the finite space (their symbols, not the input state, are compactly supported). Consequently the same counting proof gives
\[
    \langle T_K\psi,(I-Q_o)T_K\psi\rangle
       \ge \kappa_R\langle\psi,AW(b_*(A,B))\psi\rangle
                                         -C_\delta\mathcal L^{-1/2}
\]
for **all** normalized \(\psi\in P_R\) under the same scale and alias assumptions. This avoids a decomposition into exact relative shells, allowing a positive phase-space shell observable inside one arbitrary low-total input. It still does not allow summing an unbounded collection of shell tests against one fixed output aperture without tracking their respective output scales and errors, or any inference on inputs not in low total.


### 6. Removing the polynomial alias-scale assumption in the double-near regime by exact swap symmetry

For the genuine double-near regime \(\eta=r/N\to0,\ \beta=s/N\to0,\ \mathcal L=rs/N\to\infty\), there is no need to assume a polynomial lower bound on s separately. The positive joint shell-test formulation just established permits an exact right-swap transfer to the reciprocal rescaled orientation, where one can always arrange \(s\ge\sqrt N\). The error of the swap in the localized coherent shell expectation tends to zero uniformly on the exact low-total input, and it is multiplied by the loss coefficient in the final estimate. We spell out the finite symmetry and estimates to avoid an unjustified metaplectic covariance of shrinking charts.

### 6.1. Exact fixed-total swap matrix including odd-dimensional signs

In \(\operatorname{End}((\mathbb C^N)^{\otimes2})\) let \(\mathcal S_R X=X\,\mathsf{Swap}\), right multiplication by the place permutation of its two underlying tensor factors. It is an exact selfadjoint unitary, commutes with \(T_K\) and the full \(T_N\) since the swap commutes with \(K_N^{\otimes2},U_N^{\otimes2}\), and commutes with every exact total Weyl-character projection/multiplier: it commutes with simultaneous adjoint Weyl translations because the swap commutes with \(W_k^{\otimes2}\). It therefore commutes with both the exact input \(P_R\) and the output \(Q_o\) at every scale.

Use the modular Weyl convention \(\widetilde W_v=\chi(v)W_v\) on centered representatives with \(\chi(v)=(-1)^{v_1v_2}\) (odd N ensures the modular half inverse differs from the ordinary half by this unit sign). It is periodic modulo N and has product \(\widetilde W_u\widetilde W_v=e_N(2^{-1}[u,v])\widetilde W_{u+v}\). In this convention
\(\mathsf{Swap}=N^{-1}\sum_k \widetilde W_k\otimes\widetilde W_k^*\) by Weyl basis completeness. Its right multiplication within fixed total label w and relative input/output u,u′ is consequently the exact kernel
\[
       N^{-1} e_N([u,u']-2^{-1}[w,u']+2^{-1}[w,u]).
\]
Indeed multiply the tensor Weyls with \(k=u'-u\), collecting the two half-products \(2^{-1}([u,k]+[w-u,-k])\). On conversion back to the ordinary centered tensor basis the two product gauges are
\(\chi(u)\chi((w-u)_c)\) and \(\chi(u')\chi((w-u')_c)\).
When both complementary labels are in the same centered lifts, \(\chi(u)\chi(w-u)=(-1)^{w_1w_2+[w,u]}\), and similarly for u′. These signs exactly cancel the difference between the modular-half and ordinary-half phases in the last display. For all centered u define the diagonal sign
\[
 J_w(u)=\chi(u)\chi((w-u)_c)(-1)^{w_1w_2+[w,u]} .
\]
It equals one whenever \(w-u\) does not wrap. Thus the **exact** fixed-w swap operator on the ordinary centered relative basis is
\[
        \mathcal S_w=J_w\,M_w^*\,\mathcal F_J\,M_w\,J_w,\qquad
        (M_wf)(u)=e([w,u]/(2N))f(u),\quad
        \mathcal F_J(u',u)=N^{-1}e([u,u']/N).               \tag{8}
\]
The last is the unitary symplectic finite Fourier, with \(N^{-1}\) normalization in two dimensions. The formula accounts for all possible centered alias signs; no assumed cancellation of seam contributions.

### 6.2. Exact reciprocal Gaussian Fourier covariance

We may take the scalar relative window to be the normalized periodized Gaussian
\[
 \gamma^{\rm per}_\sigma(u)=c_{\sigma,N}
               \sum_{n\in\mathbb Z²}e^{-\pi|u+Nn|²/\sigma²}
\]
rather than its normalized centered representative. Their L² difference is \(O(e^{-cN²/\sigma²})\) by the Gaussian tails. This substitution changes any AW operator of a bounded sampled symbol by at most a constant times that norm difference: if \(A_\gamma\) is its exact normalized tight-frame analysis map, \(A_\gamma-A_{\gamma'}=A_{\gamma-\gamma'}\) and the exact frame identity for even an unnormalized window makes its norm \(\|\gamma-\gamma'\|_2\). Hence the two \(A^*D_b A\) differ by \(\le2\|b\|_\infty\|\gamma-\gamma'\|\). The same holds for tensor windows. Thus all comparisons in §3 and (7) are unchanged by switching to the periodized windows, with negligible errors \(O(e^{-c\mathcal L})\).

Exact Gaussian Poisson summation gives \(\mathcal F_J\gamma_\sigma^{\rm per}=\gamma_{N/\sigma}^{\rm per}\) (the scalar is positive and fixed by norm1, since both are radial periodized Gaussians). By the direct shift/modulation calculation for a grid coherent window \(\gamma_{u_0,b_0}(u)=e(-b_0\cdot u)\gamma(u-u_0)\), its transformed center is exactly
\[
        u'_0=-N J b_0,\qquad b'_0=J u_0/N \quad(\bmod\text{grid}).
\]
The remaining factor is a unit scalar. Therefore exact finite counting of the coherent frame yields Fourier covariance of the AW shell test with reciprocal scale \(\sigma'=N/\sigma\).

In the present scales the relative window has \(\sigma=r/\sqrt{\mathcal L}\), so \(\sigma'=s/\sqrt{\mathcal L}\), exactly the relative width in the swapped orientation \(r'=s,\ \beta'=\eta\). The rescaled shell centers transform by \(A'=-J B,\ B'=J A\), on the fixed compact support where they do not wrap, since both η and β are small. A compact test \(b_*(A,B)\) thus transforms under pure \(\mathcal F_J\) exactly into the swapped compact test
\[
                         b_*'(A',B')=b_*(-J B',J A') .
\]
The total window has width \(\sqrt{\mathcal L}\) in both orientations. Moreover the joint shell AW observable, being independent of W and θ, is **exactly** \(I_w\otimes B_{\rm rel}\) in the relabeled frame: sum the total-coordinate and dual total-center windows by their exact tight identity. This avoids any off-diagonal w comparison.

### 6.3. Localized shell comparison for the remaining exact chirps and seams

For compact shell support in A (say \(|A|\le3\)), the relative positive AW operator \(B_{\rm rel}\) has negligible edge tails outside \(P^{\rm cent}_r\), projection to \(|u|_\infty\le4r\): the pointwise bound by a fixed position-only support cutoff gives
\(\|(I-P^{\rm cent}_r)B_{\rm rel}(I-P^{\rm cent}_r)\|\le C e^{-c\mathcal L}\)
by summing modulations first and using the normalized Gaussian tail outside distance r from its centers. Indeed \(\sigma=r/\sqrt{\mathcal L}\). Positivity and \(\|B_{\rm rel}\|\le1\) give corresponding left/right operator tail norm \(O(e^{-c\mathcal L})\) (after shrinking c). Therefore conjugation by \(J_w\), which equals one on this central region for every \(|w|\le R=O(\log\mathcal L)\) and small η, changes the shell operator by \(O(e^{-c\mathcal L})\).

On the same central region replace the ordinary half-phase modulation \(M_w\) by the nearest grid modulation \(M_w^{g}\) (defined with whichever sign in its character is needed). This rounds its center frequency by at most \(C/N\), so the difference in operator norm on \(|u|_\infty\le4r\) is ≤\(C r/N=C\eta\), by the elementary exponential difference bound. Thus conjugating \(B_{\rm rel}\) by these two diagonal unitaries differs in norm by at most \(C\eta+Ce^{-c\mathcal L}\), uniformly in w. The exact grid modulation shifts only the center coordinate b of the AW test by a grid vector of magnitude \(O((R+1)/N)\); its rescaled shift is \(O((R+1)/s)\). Smoothness of the compact shell symbol (ordinary periodic extension) and the positive frame norm bound imply conjugation by this grid modulation changes \(B_{\rm rel}\) by \(O((R+1)/s)\). Consequently the two input-side factors \(M_w J_w\) of (8) change the shell observable by at most
\[
                  C[\eta+(R+1)/s+e^{-c\mathcal L}].
\]
On the reciprocal orientation the identical argument gives \(C[\beta+(R+1)/r+e^{-c\mathcal L}]\). In that orientation the central coordinate support is \(O(s)\), still no seam because β is small. Apply exact unitary Fourier covariance from §6.2 between these comparisons. We obtain, uniformly over all \(|w|\le R\),
\[
 \|\mathcal S_w B_{\rm rel}\mathcal S_w^*-B_{\rm rel}'\|
     \le C\big[\eta+\beta+(R+1)/r+(R+1)/s+e^{-c\mathcal L}\big]
       =:\epsilon_N\longrightarrow0.                       \tag{9}
\]
Here \(r,s\ge\mathcal L\) eventually since η,β≤1, and R≤a log \(\mathcal L\). Because the full shell observable is block diagonal in w and its restriction to the total sector is exactly \(B_{\rm rel}\), (9) is an operator norm comparison on all of \(P_R\), with no dimension or coherent frame summation factor.

### 6.4. Actual alias-free double-near consequence

If \(s=\beta N\ge\sqrt N\), the theorem (7) directly applies with fixed \(\delta=1/2\). Otherwise choose the reciprocal orientation: \(r'=s,\ s'=r\) so \(s'=r=N\mathcal L/s\ge\sqrt N\) eventually. Its rescaled parameters still tend to zero, and the product \(\mathcal L\), input total bandwidth and output total aperture are unchanged. Apply theorem (7) in that orientation to the exact transformed state \(\mathcal S_R\psi\), whose joint shell expectation is within \(\epsilon_N\) of the original one by (9). Commutation with the exact physical tensor kick and Q_o gives
\[
   \langle T_K\psi,(I-Q_o)T_K\psi\rangle
       \ge \kappa_R\,[\langle\psi,AW(b_*(A,B))\psi\rangle-\epsilon_N]
                                     -C\mathcal L^{-1/2},
       \qquad \kappa_R\ge c e^{-C R}.
\]
Constants may be chosen common to the two fixed rotated shell tests (take the smaller loss-coefficient bound and common fixed output/other cutoffs). For any fixed positive shell mass and \(R\le a\log\mathcal L\), this is a positive loss of order at least \(\mathcal L^{-1/8}\) eventually. Thus no polynomial lower bound on βN remains necessary in the genuine double-near regime, although it was needed in the local rescaled calculus and is supplied there in the chosen orientation by exact symmetry. No comparison of arbitrary coherent superpositions over many shell scales was used. We still require the product \(\mathcal L\to\infty\), exact low-total input, and a positive joint shell mass in at least the selected scale. The uncertainty-limited intersection and the full non-low-total tensor transfer remain open.


## Appendix: localized paired effective-scale calculus without polynomial alias assumption


## Definitions and claims

Use the actual ordinary centered Weyl coordinates of TRACE1263, (w,u)=(v1+v2,v1) mod N, scales r, β, η=r/N, L=rβ, X=(W,A)=(w/L,u/r), θ periodic, B=b/β of period 1/β. Assume L→∞, 0<β≤β0 with β0 sufficiently small, r≤cN with fixed sufficiently small c depending on the fixed normalized symbol support below; r≥L and βN≥L/c. Neither N nor βN is assumed polynomially bounded in L. The actual two-layer kick is exp(iτL Ĥ) on the finite ordinary basis, with exact local combined symbol

 H=Σ_k e(kθ)[ C_k(X)+ A_k(X)(e(βkB)−1)/β ],

 A_k=2i g_k η^-1 sin(πη[k,A]), C_k=2iπ g_k[k,W]∫_0^1 cos(πη[k,−A+tβW])dt.

The elementary generator shifts are exactly p=(k,0) and p=(k,βk) in the effective Fourier coordinate, their ordinary label shifts (k,0),(k,k). This follows from the sine formula and skewness [k,k]=0 as in TRACE1263. For any fixed compact normalized X,B support and smooth θ-periodic s, let s̃_q(X)=s̃_{l,ζ}(X), q=(l,ζ), ζ=βj, denote its Fourier series/transform coefficients BEFORE the β² factor. For bounded families of such compact symbols, fixed X derivatives and first (or any fixed number of) continuous ζ derivative satisfy

 sup_X |∂_X^α ∂_ζ^γ s̃_q(X)| ≤ C_{α,γ,M}(1+|l|+|ζ|)^(-M),

by B-compactness and integration by parts. In particular β²Σ_{l,j}(1+|l|+|βj|)^(-d)≤C_d uniformly β∈(0,β0], for d>4, with tail |q|≥L c0 bounded by C_{d,K}L^-K on increasing d. All seminorm constants here depend on finitely many compact-symbol derivatives, so if each derivative is bounded by a fixed power of a parameter \mathfrak r, the constants are bounded by fixed powers of \mathfrak r. The claim is the direct compact-symbol fixed-time Egorov and AW comparisons in ordinary op norm, with errors O(L^-2) and O(L^-1/2), independent of N other than the stated small-chart constraints. The same proof allows the polynomial derivative losses used by TRACE1272.

## 1. Localize the quantization, not the generator

Choose a fixed smooth real cutoff χ on normalized X-space, equal to 1 on a fixed open neighborhood of the support of s, of its finitely many transported symbols throughout the fixed kick-time interval, and of their derivatives (enlarge one common compact support by a fixed positive distance d0). Require χ to have compact support in a still larger fixed X box. Take c,β0 sufficiently small that this larger box, under u=r A,w=L W, gives |u|∞, |w|∞ and |w-u|∞<N/10. Leave a fixed positive physical fraction of N of spare margin for all finite generator shifts. The χ choice is fixed throughout the Duhamel interval and chosen before N. For the true finite basis with centered start v=(w,u), let

  Op^χ(s) e_v = Σ_{l,j} β² s̃_{l,βj}(X+q/(2L)) χ(X) χ(X+q/L) e_{v+(l,j)}.

In this formula X is the normalized coordinate of the actual centered v; the two χ factors are evaluated on the *ordinary unwrapped* start and finish. The output e_{v+(l,j)} is the finite residue basis. Any nonzero summand has both ordinary labels in the central box (also v2=w-u); it therefore never wraps in any physical chord coordinate, and the ordinary product is exactly the native product convention. Equivalently its midpoint coefficient is

  t_q(Y)=χ(Y−q/(2L)) χ(Y+q/(2L)) s̃_q(Y).

Only the quantization is so localized, never the unitary or generator; generator commutators will be computed with the full actual generator.

Each elementary weighted residue permutation on the finite Hilbert space has norm equal to its maximal coefficient magnitude, hence the norm of the difference between this and the originally defined Op(s) (with any unit alias signs on tails) is bounded by the corresponding sum of coefficient sup norms. If either cutoff is not 1 while s̃_q(Y)≠0, distance from Y to complement of {χ=1}≥d0, so |q|≥2d0 L. The same is true for a shift whose ordinary lift would wrap: when |q|<2d0 L the endpoints are inside the central box (shrink d0 if needed). Therefore

  ||Op^χ(s)−Op(s)||≤ C_M β² Σ_{|q|≥ c0 L}(1+|q|)^(-M)=O_K(L^-K)

for every fixed K after taking M larger. This also absorbs possible residue duplicate Fourier shifts because the bound is on the sum of all ordinary shifts. The symbol family t_q has uniformly bounded X derivatives and ζ-derivatives with arbitrarily high decay in q; derivatives of χ arguments in ζ cost 1/L, not 1/β, while X derivatives cost fixed constants. The differences t_q−s̃_q and their fixed derivatives satisfy the same uniform estimates and are supported in |q|≥c0 L (possibly decrease c0 to allow bounded p shifts). The support of t in midpoint lies in the original compact support. These properties remain true if the coefficients are shifted by bounded p/2L in X or bounded βk in ζ, using the spare margins and sufficiently large L.

## 2. Exact commutator on the centralized support and grouped divided difference

Compute the actual full commutator with Op^χ(s). In either composition order a nonzero Op^χ term has two ordinary endpoints central; a neighboring native generator shift is bounded, so the third/intermediate endpoint is also central and all corresponding v1,v2 centered lifts are ordinary. Thus every nonzero summand in the exact commutator admits the ordinary midpoint product formula with no seam alias signs. Conversely the formula using t_q vanishes when those endpoints are outside the central box except for this fixed one-shift extension; choose χ support as above so all are still within the native central chart. This argument also handles a centered residue at the seam in the *other* product order: if the neighboring native shift lands in the central box, the original residue must itself be central for N large. The comparison involves no contribution from a global generator norm CN. The central shift index of any term is an actual ordinary difference of two central endpoint labels, so distinct represented shifts do not alias (sums over q may simply be kept as ordinary shifts and bounded by their coefficient-sup sums).

For generator harmonic with amplitude D(X) and effective frequency p (|p|≤C for bounded k), its commutator contribution at final midpoint Y before common β² is exactly

 i L [ D(Y+q/(2L)) t_q(Y−p/(2L)) − D(Y−q/(2L)) t_q(Y+p/(2L)) ].

The leading term is i(q·∂D t_q−p·∂t_q D). The odd Taylor residual R_D(p,l,ζ,Y), by the integral third-order remainder, is bounded together with its first derivatives in p and continuous ζ by

  |R_D|+|∂_p R_D|+|∂_ζ R_D| ≤ C_M L^-2 (1+|q|)^(-M).

Proof of this estimate: apply Taylor in the common plus/minus interpolation parameter. Third derivatives distribute over D and t, contracted with three vectors p or q, followed by the factor L^-2. Uniform derivatives of A_k,C_k grow at most polynomially on X with fixed exponent, because their exact sine/integral formulas have divided differences in η and compact k. In a nonzero interpolation term t_q or its derivatives are in the fixed compact midpoint support enlarged by bounded p/L; D is evaluated at distance at most |q|/L, so its derivatives grow at most polynomial in 1+|q|. Differentiation in p or continuous ζ either differentiates these polynomial contraction factors, the X arguments at cost 1/L, or the rapidly decreasing t coefficient (including cutoff derivatives at 1/L). Increase the fixed Fourier seminorm order M to absorb all polynomial factors. Hence all constants uniform in β,η,N; positive required L large. All terms may be regarded formally over real ordinary shifts for estimates; at actual integer l,j the finite shift matrices are exact on their nonzero central supports as just proved.

For C_k the residual is summed directly. For A_k divided pair, group at the same ordinary output Fourier index (l+k,ζ+β k), and **same final midpoint** Y:

 (β²/β) [ R_A((k,βk),l,ζ,Y) − R_A((k,0),l,ζ+βk,Y) ].

The mean value theorem over bounded p change and ζ change O(β) gives β² C_M L^-2(1+|q|)^(-M). This includes endpoint cutoff derivatives because they were incorporated into t_q before Taylor. There is no discontinuous cutoff in frequency or boundary-dependent phase. Sum coefficient sup norms with β²; all residual op norms O(L^-2). The same grouping applies to the leading bracket computed with t_q versus s̃_q: use t_q−s̃_q and its derivatives, which vanish for |q|<c0L; their leading expressions and first p,ζ derivatives are bounded by C_M(1+|q|)^(-M), with no L^-2 required, still supported |q|≥c0L after bounded shift. Mean value over O(β) again cancels the 1/β. Their weighted shift sum is O_K(L^-K) for any fixed K. The resulting ordinary leading series for s is exactly the actual rescaled Poisson bracket from (1) in TRACE1263, with the same state-vs-pullback sign. The bracket has compact X,B support and controlled seminorms (combined H smooth there). Applying the endpoint quantization to it changes its ordinary midpoint series by another O_K(L^-K), by §1. We conclude the exact finite commutator estimate

 || i[L Ĥ, Op^χ(s)] − Op^χ(leading bracket for generator division convention) || ≤ C_s L^-2.

The physical U*Obs U convention uses minus this bracket, as in the established original proof. **No large-alias estimate is multiplied by N or 1/β at any step**: the operator is centralized *before* taking the exact paired commutator; the error in its leading bracket is grouped before summing. We never differentiate a sharp spatial or spectral projection.

## 3. Duhamel and AW comparison, including growing seminorms

Flow of the true combined smooth rescaled H on the compact supports is uniformly smooth, as in TRACE1263 (local ODE continuation over fixed tiny τ). Take transported compact symbols s_t=s∘actual rescaled flow, use the same χ equal one on an enlarged common X support and fixed chart. Differentiate Op^χ(s_t) by linearity, integrate exact unitary Duhamel with the above commutator residual; this gives

 ||T_K* Op^χ(s) T_K − Op^χ(s∘C_{η,β})|| ≤ C_s L^-2.

Uniform O_K(L^-K) equivalence to original ordinary midpoint symbol quantization at the two endpoints transfers this result there. This is valid in both orientations, and for any sufficiently small fixed maximal η,β, not solely sequences tending to zero, by choosing compact support guards for those parameters. It uses the full physical exact kick throughout. If needed, choose fixed upper small constants depending on the compact supports; the macro center or macro relative regions use their separately proved one-scale/physical calculus.

The direct Gaussian AW proof of TRACE1263 does not require βN polynomial in N: ordinary-vs-discrete coefficient alias tails O_M((βN)^-M) are ≤C_M L^-M because βN=L/η≥L/c. They are NOT multiplied by the generator norm in this AW comparison. Gaussian widths σ_w=√L, σ_u=r/√L, mean scaled deviations L^-1/2, overlaps cost C(|l|+|βj|)/√L. Sum β² weighted Fourier bounds. Normalized Gaussian tails outside central chart cost O(exp(-c N²/σ_u²)+exp(-c N²/σ_w²))≤O(exp(-c'L)), using normalized tail sums and Cauchy–Schwarz, not dimension factor. Thus ||AW(s)−Op(s)||≤C_s L^-1/2 with arbitrary slowly growing L, and the same for Op^χ by §1. Diagonal q(W) AW comparison remains Gaussian convolution, no aliases/generator.

For growing symbol families with compact supports fixed and derivatives bounded by powers of \mathfrak r, the entire proof uses a finite list of derivatives/Fourier moments chosen before scaling; constants therefore polynomial in \mathfrak r. In detail, choose a fixed sufficiently high decay order (e.g. >10 plus the finite polynomial degree in the Taylor terms, and high enough for the tail target L^-3). Endpoint cutoff, its derivative, integral Taylor and mean-value estimates add only finitely many orders. Thus L^-2 and L^-1/2 errors are multiplied by at most \mathfrak r^{C_*} with one fixed exponent, and choosing small γ_* with γ_* C_*<1/4 gives required O(L^-1/4) loss error for R≤L^γ_* exactly as in TRACE1272. Fixed compact sets are not enlarged by growing R; narrower output cutoffs have only polynomial derivative cost. Positivity of the **original** AW output symbols and exact operator comparison is preserved; endpoint quantization is auxiliary and need not itself be positive. Consequently sums of localized AW losses at different scales are compared as in TRACE1276 without any common change of orientation or output swap. This completes the missing uniform no-alias input for the historical slow L argument. No new full canonical estimate is obtained.

## Scope and downstream consequence

The original polynomial cases of TRACE1278/1279/1282, and TRACE1283 Parts I–II direct fixed block gap, already had safe βN≥N^δ for their both-near shells (r_H≤N^(1−σ), β≥N^e/r_H, or reference r=N^.53 and β≥cr/N so βN≥cN^.53). They do not depend on this repair. The extra *polylogarithmic* count in TRACE1279 §4 and *arbitrarily slow supercritical alternate proof* in TRACE1283 Part III do need no-alias uniformity; this repair provides the exact missing compact-symbol estimate, conditional only on the same literal finite generator and compact rescaled symbol flow already verified in TRACE1263 (no separate untracked analytic source). TRACE1273 constant annulus estimates at slowly growing scales and later radial sum assertions invoking 1272 also benefit. The stronger polynomial total micro norm theorem TRACE1282 and direct fixed-band theorem TRACE1283 prove actual full micro renewal TRACE1284 independently of the two optional slow-scale statements; registry direct descendants 1281, 1284, 1338, 1341, 1344, 1350 need not fail on this missing proof alone. No full original canonical problem is asserted by any of these results.
