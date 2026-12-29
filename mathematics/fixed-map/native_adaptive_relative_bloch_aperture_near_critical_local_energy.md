# The true compatible scalar energy is equidistributed on near-critical balanced packets

Use the original zero-characteristic map \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), and fixed \(0<a<b<\infty\), \(aN\le m\le bN\), each integer \(m\). Let \(T\) denote the bare Weyl frequency cat, \(\lambda=3+2\sqrt2\); \(X_m\) is the true complete compatible Bloch twist group of TRACE1255, \(D_m=|X_m|\asymp\lambda^m\). On that group put \(F(\xi)=|\operatorname{Tr}U_{\xi,m}|^2\), with the original scalar \(F(0)=|\operatorname{Tr}U_N^m|^2\). Write \(E_q(t)=q^{-1}|\sum_{j=0}^{q-1}e(jt)|^2\) for the normalized circle Fejér kernel, \(e(t)=\exp(2\pi it)\). Fix
\[
  \eta=10^{-63},\qquad K=1+10\eta,\qquad
  q=\left\lfloor {\lambda^{m/2}\over 100 N^K}\right\rfloor,\qquad
  \epsilon_0=10^{-65}.
\]
Then the actual unmarked local energy satisfies
\[
 \sup_{\xi_0\in\mathbb T^2}\left|{1\over D_m}\sum_{\xi\in X_m}
 E_q(\xi_1-\xi_{0,1})E_q(\xi_2-\xi_{0,2})F(\xi)-1\right|
                       =O_{a,b}(N^{-\epsilon_0}).                      \tag{1}
\]
The kernel has exact normalized counting mass one at each center. For any true sharp axis-parallel twist rectangles whose **two side lengths** grow relative to \(q^{-1}\), ordinary sharp conditional energy also tends uniformly to 1 (no further polynomial scale inflation). This concerns the *full physical return*, not a Weyl-averaged scalar or a surrogate coupling. In particular these neighborhoods need only have side lengths slightly larger than \(N^{1+10^{-62}}\lambda^{-m/2}\), improving the large fixed power of \(N\) in TRACE1255. The proof gives small error per entry for any fixed marked covariance as well, not a simultaneous \(N^2\)-dimensional matrix operator-norm error at that scale. Neither (1) nor its sharp-box version evaluates a single distinguished twist. The strict-pressure entropy-spreading method of 8b385907 cannot automatically be combined with these exponents to improve \(F(0)\le N^2\).

## 1. Uniform physical relative Taylor cap, and actual character extraction

Work in the ordinary centered finite Weyl basis, \(w=(k,c)\), \(M(w)=\max(|k+c/\sqrt2|,|k-c/\sqrt2|)=|k|+|c|/\sqrt2\). The bare Weyl cat multiplies the two adapted coordinates by \(\lambda,\lambda^{-1}\). The actual sine commutator generator, including all ordinary Weyl half-shift phases, has elementary shifts of \(M\)-size at most 9, with absolute Fourier coefficient sum at most \(79/50\) before the sine factor. The unweighted absolute order-\(l\) column budget with bare first is
\[
   (2000\tau)^l {l+\lceil16 M(w)\rceil+1\choose l}                     \tag{2}
\]
as directly derived in a87fca6c (3) and b102752b. This particular Dyson bound uses only \(N|\sin(\pi z/N)|\le\pi |z|\), starting from a chosen centered ordinary input and then following the unwrapped shifts of that order-\(l\) history. It holds for all centered inputs, not merely the low support of the *subsequent weighted estimate* in a87fca6c, and it is uniform in the true translated twist phases.

For each **physical centered input** \(w\) truncate its kick order at
\[
        L_N(w)=\lceil10^7\tau M(w)+C_D\log(2N)\rceil
\]
where \(D\) is fixed sufficiently large and \(C_D\) may increase with it. For \(l>L_N(w)\), use \({l+B\choose l}\le [e(1+B/l)]^l\) and \(e<3\) in (2). The bound is at most \((1/10)^l\), since \(B=\lceil16M\rceil+1\le16M+2\) and \(6000\tau(1+B/l)<1/10\). Consequently the discarded absolute column mass is \(O_D(N^{-D-10})\) by choosing \(C_D\). The physical operator-norm error is at most \(N\) times the maximum absolute column tail (Frobenius first), also uniform in twists. Thus every truncated factor has norm \(1+O_D(N^{-D-9})\). Multiplying \(m=O(N)\) factors and taking the trace on the \(N^2\)-dimensional adjoint space changes the scalar by \(O_D(N^{-D})\); this is an ordinary uniform estimate **before** local Fourier normalization. The same holds after inserting any common diagonal coordinate projections. The scalar vector \(W_0\) is exactly preserved by the cut, and its orthogonal complement is reducing: every positive-order commutator is traceless and every commutator of \(I\) is zero.

In the cut physical product, expand the integer kick shifts as in TRACE1255 §4 and TRACE1254 §1. The truncation criterion depends only on the current physical centered residue, not on the integer lift of a whole word. In particular it survives exactly the unique integer relift after any Fourier mark \(r\in\mathbb Z^2\) on the compatible twist grid. With the convention used there the extracted path satisfies
\[
   w_{t+1}=T w_t+v_t\ (0\le t<m-1),\qquad
   w_0=T w_{m-1}+v_{m-1}+b_r,\qquad b_r=NJr ,
\]
where the opposite consistent Fourier sign only changes \(b_r\)'s sign. For the scalar case there is no further Weyl insertion. Crucially, every retained impulse satisfies
\[
                M(v_t)\le \delta\,\min(M(w_t),N)+L,\qquad
         \delta=10^{-69},\quad L=C'_D\log(2N).                       \tag{3}
\]
Indeed each insertion enlarges the net unwrapped impulse by at most 9; the centered representative of any integer lift has \(M\) no larger than the lift and less than \(N\). Thus (3) holds including all high wraps and even exponentially large unwrapped lifted labels. It does NOT prescribe a small kick on the artificially centered displacement of the output. The original signed phase of each path survives the relift; no estimate on the sum of absolute masses over the full long exterior is being asserted.

## 2. A single shared logarithmic central aperture for the entire Fourier window

Use every \(r\) with \(|r|_\infty\le q\), a box containing the kernel's full Fourier support. The single closing impulse has \(M(b_r)\le C Nq\). The periodic stable/unstable Green formula from TRACE1255 §4, but now with the global fallback \(M(v_t)\le\delta N+L\), shows uniformly for all these paths
\[
 M(w_t)\le C(\delta N+L)+C Nq\,\lambda^{-\min(t,m-t)}.
\]
Let \(T_0=\lceil\log_\lambda(10q)\rceil\), allowing any fixed enlargement. On the common interval \(T_0\le t\le m-T_0\) both endpoints and every intermediate unwrapped size are therefore \(\le C_0N\) for large \(N\). It has length \(H=m-2T_0\ge 2K\log_\lambda N-O(1)\). This first bound uses no cumulative relative-rate estimate through the exponentially long exterior; such a rate estimate would give an unusable exponential error at \(m\asymp N\).

Reindex this interval \(j=0,\ldots,H\). Put \(M_j=M(w_{T_0+j})\). Solving the stable recurrence forward from \(s_0\) and the unstable recurrence backward from \(u_H\), and using (3) on the interval, gives
\[
 M_j\le C_0N(\lambda^{-j}+\lambda^{-(H-j)})
       +6\sum_{r=0}^{H-1}\lambda^{-|r-j|}(\delta M_r+L).             \tag{4}
\]
For example the stable sum has coefficient \(\lambda^{-(j-1-r)}\) for \(r<j\), and the unstable sum has \(\lambda^{-(r-j+1)}\) for \(r\ge j\), each bounded by the displayed kernel with constant 6. This is an open, not periodically reclosed, central inequality.

Set \(A=\lambda(1-10^{-64})>1\) and \(V_j=N(A^{-j}+A^{-(H-j)})+L\). The two-sided convolution of \(\lambda^{-|r-j|}\) with either exponential summand of \(V_r\) is bounded by \(2(1-A/\lambda)^{-1}\) times that summand of \(V_j\). The constant summand costs at most the same number. In particular
\[
 6\delta\sum_{r=0}^{H-1}\lambda^{-|r-j|}V_r\le
           {12\delta\over 1-A/\lambda}V_j<\tfrac12 V_j .
\]
The forcing without \(\delta M_r\) in (4) is at most \(C V_j\), since the constant \(L\) itself has a geometric kernel sum uniformly bounded independent of \(A\). Taking the maximum \(M_j/V_j\) on this finite interval gives
\[
                      M_j\le C V_j .                               \tag{5}
\]
The constants are independent of \(m,r\), and the particular retained path. Since \(\log A/\log\lambda>1-\eta\) and \(K=1+10\eta\), the common interval
\[
       |j-H/2|\le\eta\log_\lambda N
\]
has length at least \(\eta\log_\lambda N\) in entire physical steps for sufficiently large \(N\), and throughout it
\(N A^{-\min(j,H-j)}\le C N^{-7\eta}\).
Indeed \(\min(j,H-j)\ge(K-\eta)\log_\lambda N-O(1)\), and \((K-\eta)(1-\eta)>1+7\eta\). By (5) all selected lifts throughout this common interval have \(M_j\le C_D\log(2N)\). This conclusion simultaneously holds for the entire Fourier box, including arbitrary marked paths before/after this interval.

For comparison, if one merely wants the rank of one middle mask at \(q\asymp\lambda^{m/2}N^{-K'}\) for any fixed \(K'>0\), (5) gives \(R=O_D(\log N+N^{1-K'\log A/\log\lambda})\), hence a local unmarked scalar energy upper \(O_D((\log N+N^{1-K'\log A/\log\lambda})^2)\), with the same argument below using the rank of that one mask instead of its contraction. The useful equidistribution at \(K=1+10\eta\) requires the full short common interval, not just this midpoint rank.

## 3. Contraction of the complete coherent central block before any Fourier summation

Insert the fixed diagonal projection \(P_R\), \(R=C_D\log(2N)\), before and after each of the \(h\ge\eta\log_\lambda N\) entire central steps (including the scalar). In the cut physical products on **every fibre**, make this insertion at these same dates. Every marked integer loop for every Fourier mode in the common window survives: its lift has size \(\le R\) there, so its physical centered residue lies in that aperture. Thus for the complete box of Fourier coefficients the projected cut products equal the unprojected cut products **exactly** after extraction. This is the common-aperture mechanism of TRACE1255 §5; it is not the false sum of exponentially many individual Fourier errors. The adaptive order cut depends only on the residue and does not change this equality.

Now replace all factors in both projected/unprojected functions by their original exact physical unitaries, with uniform sup error \(O_D(N^{-D})\) as in §1. On the scalar-free part of \(P_R\), apply the polynomially conditioned signed operator norm from b102752b (1). Its proof uses only genuine unitary compression of entire good shell-cone blocks and absolute sine-modulus estimates for the bad blocks; those are unchanged in the transported canonical Weyl coordinates of all true Bloch fibres, whose changes add only unit phases. Therefore the same diagonal \(b(w)\) of that proof gives norm \(\|b P_R Q_\xi P_R b^{-1}\|_{2\to2}\le1/4\) for each actual twisted step, uniformly also when the fibre sequence changes between steps. This needs no common-fibre long-power approximation. The intermediate weights telescope exactly; undoing them at the endpoints costs at most \((1+R)^{48}\). The scalar is invariant, including under the endpoint physical deck gauge. All other unmonitored factors of the true product are unitary. By rank \(\operatorname{rank}P_R=O((1+R)^2)\), the pointwise absolute trace error of this projected uncut product from 1 is therefore at most
\[
       C(1+R)^{50}4^{-h}=O(N^{-\epsilon_0}),
\]
since \(\eta\log4/\log\lambda>\epsilon_0\). The inequality is the ordinary trace norm estimate for a complete signed projected block; it does not absolute-value individual histories.

The finite twist annihilator has shortest nonzero integer frequency at least \(c\lambda^{m/2}\) by TRACE1255 §4's quadratic-irrational norm bound. Hence the product Fejér kernel with these \(q\) has normalized counting mass and \(L^1\) norm exactly one at every torus translate, with its Fourier support in the common selected box. Convolve the exact common-cut identity against this **one** positive kernel. The pointwise projected estimate and the two sup truncation errors are paid only once, yielding (1).

## 4. True sharp rectangles without a power loss

Here is a general positive-measure argument justifying the stated sharp conclusion at the same scale. Denote the energy measure by \(\mu=D_m^{-1}\sum_\xi F(\xi)\delta_\xi\), and the uniform counting measure by \(\nu=D_m^{-1}\sum_\xi\delta_\xi\). Both have product-Fejér convolutions \(1+o(1)\) uniformly by (1) and the exact annihilator identity. In particular every torus square of coordinate side at most \(1/(10q)\) has mass \(O(q^{-2})\) for either measure, using the lower bound \(E_q(t)\ge c q\) on \(|t|\le1/(10q)\) at its center. By covering this gives the same upper bound for **every** square of side \(1/q\).

Let \(J=I_1\times I_2\) have normalized lengths \(h_i>0\). For any positive measure with this square mass bound, uniformly in the centers,
\[
 \left|\mu(J)-\int_J (E_q\otimes E_q)*\mu(x)\,dx\right|
 \le C h_1h_2\left({\log(2+qh_1)\over qh_1}
                 +{\log(2+qh_2)\over qh_2}\right)                   \tag{6}
\]
if \(qh_i\ge1\). To see it, split \(|1_{I_1}(x_1)1_{I_2}(x_2)-g_1(x_1)g_2(x_2)|\) by first changing factor 1 and then factor 2, where \(g_i=E_q*1_{I_i}\in[0,1]\). Partition each circle into bins of length \(1/q\) (one shorter bin if needed), allowing division at interval endpoints, with at most a fixed number of bins per given distance in bin units. For an interval of length \(h\), set \(B=qh\). The sum of bin suprema of \(1_I\), or of \(g=E_q*1_I\), is \(O(B+1)\); the sum of bin suprema of \(|1_I-g|\) is \(O(\log(2+B))\). In detail a bin meeting an endpoint costs one; inside at bin distance \(s\) from its closer endpoint, the convolution tail is \(O((1+s)^{-1})\) by \(E_q(t)\le Cq/(1+q^2\operatorname{dist}(t,\mathbb Z)^2)\). Outside at such distance the insertion costs at most \(C\min((1+s)^{-1}, B(1+s)^{-2})\), by bounding either the entire tail or the length of \(I\) times the maximum kernel there. Summing to \(B\) and then summing the inverse-square tail yields the claimed logarithm. A full-circle interval contributes zero to the difference. On product bins the mass \(O(q^{-2})\) and separated scalar suprema give exactly (6), since \(qh_i\ge1\). This allows atoms on sharp boundaries with any consistent endpoint convention.

For \(\mu\), the integrated convolution over \(J\) is \((1+O(N^{-\epsilon_0}))h_1h_2\); for \(\nu\) it is exactly \(h_1h_2\). If \(qh_i\to\infty\), (6) makes both relative errors vanish. Their ratio is the asserted sharp conditional energy.

The method still does not give the literal single-character plateau. In particular simply bounding \(F(0)\) by positivity of the central kernel costs \(D_m/q^2\asymp N^{2+20\eta}\). Even applying the entropy lower-emission estimate of 8b385907 to polynomial-size subsets does not currently recover this entire exponent: in a general ball of winding labels \(|l|\le N^\kappa\), the proved Gibbs cutoff gain is of order \(\kappa(1-\chi'/\log\lambda)\), whereas the relative force cutoff above is a worst-direction \(O(\tau)\) exponent. No estimate comparing these in the required favorable direction is claimed. In particular we do not infer \(o(N)\) for the scalar trace, \(O(1)\) for the canonical weighted second moment, or Sine2.
