# A sharp increasing-concave order for the physical pin, all trimmed common origins, and a square-root translation threshold

Keep the rotatable angular measure \(\mu_N\), actual \(p_m\), \((a,b)\), \(Z_N=e^{-L_N}\), \(P,c_*,K=\lfloor c_*\log N\rfloor\), and \(M=N/K\) of the physical post-pressure exclusion theorem, including its **two registered short-time inequalities only** as native input. All random expectations below are over the one common uniform origin, realized as an angular turn \(v\in[0,1)\); the variable denoted \(x\) when giving translations is in unfolded length-\(N\) units. Define \(D_N=M(1-Z_N)\), and let \(Y=ab\,\csc^2(\pi V)\) with \(V\) a dummy uniform turn used to describe a comparison law, not another native random input.

**Sharp all-score statement.** For every bounded, continuous, nondecreasing concave score \(g:[0,\infty)\to\mathbb R\),
\[
 \liminf_{N\to\infty}\mathbb E\,g(D_N)\ \ge\ \mathbb E\,g(Y).
 \tag{1}
\]
The same conclusion holds for \(M L_N\). Every subsequential weak law on the compactification \([0,\infty]\) therefore dominates the displayed finite reference variable in increasing-concave order for bounded scores; this is **not** ordinary stochastic domination. In particular for every \(0<\gamma<1/2\),
\[
 \liminf M^\gamma\mathbb E(1-Z_N)^\gamma
 \ \ge\ (ab)^\gamma\int_0^1|\sin\pi v|^{-2\gamma}\,dv,
 \tag{2}
\]
which specifies the sharp native-envelope coefficient below the half-moment threshold, not just its exponent. For \(\gamma\ge1/2\), (1) also implies \(\liminf\mathbb E D_N^\gamma=\infty\) for \(1/2\le\gamma\le1\) (and then for every \(\gamma>1\)); the companion gives the finer normalizations and constants in the half- and supercritical concave ranges. In terms of the normalized comparison law, \(M=N/K\sim N/(c_*\log N)\), not \(N/\log N\).

At the opposite extreme, uniformly over *every* original angular origin,
\[
 \min_x M(1-Z_N(x))\ge ab-O_{a,b}(1/K).
 \tag{3}
\]
Even after discarding any adaptively chosen \(1-q\) fraction of the origins, for each fixed \(0<q<1\) one has the sharp trimmed law
\[
 \liminf\,\inf_{|A|=q}\ \int_A D_N\,dv
     \ \ge\ \frac{2ab}{\pi}\tan(\pi q/2).                  \tag{4}
\]
Here \(A\) is any measurable subset of the native common-origin circle, normalized to circumference one, chosen separately at each dimension. All lower bounds (1)--(4) are attained by the **same** simple comparison arrays on *every* odd dimension that obey the full trace envelope of the post-pressure theorem. This gives limits of what this input alone controls, not asymptotic equality for the native spectrum.

**Poisson representation and a pointwise finite inequality.** Let \(r_u=e^{-u/N}\), \(u\in[b-a,b+a]\), \(P_r(t)=(1-r^2)/|1-r e^{it}|^2\), \(H_u(\varphi)=(P_{r_u}*\mu_N)(\varphi)\) on the angular circle. Differentiating \(\log(\cosh(u/N)-\cos t)\) and summing the exact native log factors yields
\[
             L_N(\varphi)=\int_{b-a}^{b+a}H_u(\varphi)\,du.
 \tag{5}
\]
The geometric partial sum provides an exact trigonometric minorant
\[
 P_r(t)\ge\frac{1-r^2}{(1+r^K)^2}
                  \left|\sum_{\ell=0}^{K-1}r^\ell e^{i\ell t}\right|^2.
\]
Write \(T_r=\sum_{\ell=0}^{K-1}r^{2\ell}\). A nonconstant positive Fourier coefficient of the square at \(m<K\), divided by \(T_r\), is at most \((K-m)/(K r^{2K})\). Thus the weighted endpoint Fejér bound \(\sum_{m<K}(1-m/K)|p_m|/N=O(1/K)\) of the companion gives uniformly in \(u,\varphi\),
\[
 H_u(\varphi)\ge \frac{(1-r_u^2)T_{r_u}}{(1+r_u^K)^2}(1-O(1/K))
                =\tanh(Ku/(2N))(1-O(1/K)).
\]
Integration in \(u\) gives \(ML_N(\varphi)\ge ab-O(1/K)\); since \(s\mapsto M(1-e^{-s/M})\) is increasing and \(M^{-1}=o(K^{-1})\), this proves (3). A lower bound on means alone would not have implied (3).

**Analytic contraction and all scores.** Use the genuine Herglotz and Schur functions \(F(z)=\int(1+ze^{-it})/(1-ze^{-it})\,d\mu_N(t)\), \(f=(F-1)/(F+1)\); \(f(0)=0\), \(|f(z)|\le1\), and \(H_u(\varphi)=\Re F(r_u e^{i\varphi})\). Take
\(k=K-\lceil(3/P)\log K\rceil\). For all large \(N\), \(k>0\), \(k/K\to1\), and \(\varepsilon=\sum_{1\le m<k}|p_m|/N=O(KN^{-(1-P\Lambda_-)}+K^{-3})=o(1)\), by the endpoint exponential tail. The sum of the first \(k\) Schur displacements \(A=\sum_{j=0}^{k-1}\operatorname{artanh}|\alpha_j|\) is \(O(\varepsilon)\). Here is a direct proof. The first \(k\) Taylor coefficients of \(f=h/(1+h)\), \(h=(F-1)/2\), have absolute sum \(B_0\le \varepsilon/(1-\varepsilon)\) by the truncated geometric series. At the \(j\)th Schur step put \(B_j=\sum_{\ell<k-j}|[z^\ell]f_j|\), \(\alpha_j=f_j(0)\). Multiplicativity of the absolute-sum bound for truncated products gives \(B_{j+1}\le (B_j-|\alpha_j|)/(1-|\alpha_j|B_j)\) from \(f_{j+1}=(f_j-\alpha_j)/(z(1-\bar\alpha_j f_j))\), taking \(B_k=0\). Thus all these parameters are strictly inside the disk and \(\sum_{j<k}\operatorname{artanh}|\alpha_j|\le\operatorname{artanh} B_0\). Backwards Schur contraction gives for \(|z|\le r<1\)
\[
 \operatorname{artanh}|f(z)|\le\operatorname{artanh}(r^k)+A .
 \tag{6}
\]
Indeed each inverse step adds at most \(\operatorname{artanh}|\alpha_j|\) after applying \(t\mapsto\operatorname{artanh}(r\tanh t)\), a 1-Lipschitz map; its \(k\)-fold iterate at \(+\infty\) is \(\operatorname{artanh}(r^k)\). This is the short-prefix Schur mechanism of TRACE-2548/2560: TRACE-2560 already gives the one-radius all-height concave comparison, including the clamped single Poisson-density bound, and TRACE-2568 uses the stronger headline clock range. The new conclusions concern the nonlinearly transformed *whole radial integral* at Planck heights, its simultaneous sharp law after trimming even optimally chosen native origins, and joint spatial behavior, not a new one-radius disk subordination theorem.

Set \(b_u=\tanh(\operatorname{artanh}(r_u^k)+A)<1\). The analytic disk map \(w(z)=f(r_u z)/b_u\) maps the closed disk into the closed disk and \(w(0)=0\). For every continuous bounded concave \(G\) on the nonnegative axis and every \(d>0\) the function
\[
 z\longmapsto G\!\left(d\,\Re\frac{1+b_u z}{1-b_u z}\right)
\]
is superharmonic (an affine-harmonic input followed by a concave function, by Jensen). Its harmonic extension of its boundary values is a minorant. Evaluation at \(w(e^{i\varphi})\), followed by averaging over \(\varphi\), preserves the minorant's value at zero by harmonicity and the analytic disk map fixing zero. This proves
\[
 \mathbb E_\varphi G(d H_u(\varphi))\
           \ge\ \int_0^1G(d\,P_{b_u}(2\pi v))\,dv .         \tag{7}
\]
No randomness of the radii, phases or physical word histories is used.

For (1) let \(G_N(s)=g(M(1-e^{-s/M}))\), still increasing concave; for \(ML_N\) just use \(G_N=g\). Jensen applied to (5) with the **probability measure** \(u\,du/(2ab)\) gives a lower bound for \(\mathbb E g(D_N)\) equal to the \(u\)-average of \(\mathbb E G_N((2abM/u)H_u)\). Apply (7). The Cayley identity
\[
 \frac{1-b_u}{1+b_u}=e^{-2A}\frac{1-r_u^k}{1+r_u^k}
\]
shows that \(M P_{b_u}(2\pi v)\to (u/2)\csc^2(\pi v)\) for every \(0<v<1\). The selected Jensen weight cancels the varying factor \(u\); hence dominated convergence for bounded \(g\) gives (1). For (2) apply (1) to the increasing concave scores \(\min(s,R)^\gamma\), then let \(R\to\infty\); this also gives the stated divergences. For (4), for every \(T>0\) and any \(A\) with \(|A|=q\), \(\int_A D_N\ge\mathbb E\min(D_N,T)-(1-q)T\). The lower \(q\)-quantile of \(Y\) is \(ab\sec^2(\pi q/2)\), since the least scores occupy the symmetric central interval of length \(q\) about \(v=1/2\). Choose \(T\) equal to this quantile in (1). The resulting lower bound is the integral of the quantile function up to \(q\), giving exactly (4).

**Simultaneous sharpness for every odd dimension.** For \(G=K+1\), use \(s\) complete \(G\)-clocks and \(t<G\) complete \((G+1)\)-clocks with \(N=sG+t(G+1)\); distinct shifts \(< e^{-N}\) open exact coincidences. This is the simple all-odd comparator of the post-pressure theorem. Ignoring the negligible tiny splits, a uniform common origin induces a uniform turn \(v_J\) modulo each grid of order \(J\). Each such grid alone contributes \(Q_{T_J}(T_Jv_J)\) to \(L_N\), where \(T_J=N/J\) and \(Q\) is the same exact pin kernel at positive real size parameter \(T_J\). This follows by the polynomial factorization for the \(J\)th roots. The dominant contribution \(Ms Q_{T_G}(T_Gv_G)\to ab\csc^2\pi v_G\) in law by direct rescaling off \(v_G=0\), with its \(\gamma\)th power bounded by \(C|\sin\pi v_G|^{-2\gamma}\). The remaining contribution is at most \(C(G^2/N)|\sin\pi v_{G+1}|^{-2}\) **after** multiplication by \(M\), using \(\sinh((a+b)/(2T_{G+1}))=O(1/T_{G+1})\) and \(\log(1+t)\le t\). It vanishes in probability as well as in every absolute \(\gamma\)-moment with \(0<\gamma<1/2\). Tiny rotations perturb \(L_N\) by \(O(N^2e^{-N})\) uniformly. Thus \(D_N\) and \(M L_N\) converge in law to \(Y\), including those fractional moments; bounded-score limits are simultaneous. The median-cell origin \(v=1/(2G)\) has \(v_G=1/2,\ v_{G+1}=1/2+1/(2G)\), attaining (3) asymptotically. For (4), trimmed lowest \(q\)-means converge by quantile convergence: since \(Y\) has a continuous, strictly increasing finite quantile on \(0<q<1\), the quantiles of \(D_N\) converge there and are uniformly bounded on \((0,q]\) for each fixed \(q<1\). This does not claim uniform integrability of \(D_N\) at \(q=1\).

**Joint radial and spatial identification, with a sharp translation threshold.** For any fixed finite list \(0<a_i<b_i\), and any possibly \(N\)-dependent shifts \(|s|\le d_N=o(\sqrt M)\) in unfolded units, put \(W_{i,N}(x)=M(1-Z_{i,N}(x))/(a_i b_i)\). Then
\[
 \max_i\sup_x\sup_{|s|\le d_N}
 \left|\frac{1}{1+W_{i,N}(x+s)}
             -\frac{1}{1+W_{1,N}(x)}\right|\ \longrightarrow0 .
 \tag{8}
\]
In particular every compactified joint limit of these actual positive readouts is diagonal. This statement remains true for **any** spectral configuration whenever \(M\to\infty,\ M=o(N)\); the native prefix supplies the identified scale and reference bound (1). To prove (8), whenever one \(W\) is bounded by a fixed \(R\), its total log potential is \(O_R(1/M)\). The pointwise estimate \(Q_N(t)\gtrsim_{a,b}(1+d_N(t,0)^2)^{-1}\), where in this sentence \(d_N(t,0)\) is circle distance, implies that every eigenlevel is at unfolded distance \(\ge c_R\sqrt M\) there. Uniformly at such an origin, at every allowed shift, and for all the chosen radii, each individual factor has the common asymptotic
\[
  \frac{Q_{i,N}(x+s-y)}{a_i b_i}
    =\frac{1+o_R(1)}{N^2\sin^2(\pi(x-y)/N)} .
\]
Indeed the chord \(|N\sin(\pi(x-y)/N)|\gtrsim_R\sqrt M\) changes relatively by \(O_R(d_N/\sqrt M)\), and the hyperbolic numerator difference is \(a_i b_i/N^2\,(1+O(N^{-2}))\). The logarithm can be linearized uniformly termwise; the same relative estimate persists on summing positive terms. Finally \(1-e^{-L}=L(1+O_R(1/M))\) here. If the bounded observer is at \(x+s\), run the argument back from it. Hence when either readout is \(\le R\) the compactified difference is \(o_R(1)\); otherwise it is at most \(1/(1+R)\). Send \(R\) to infinity.

The \(o(\sqrt M)\) in (8) cannot be enlarged to all \(O(\sqrt M)\) from the full envelope, **even in common-origin law**. To see it, put \(G=K+1\), \(\ell=\lfloor\sqrt M\rfloor\), \(J=G\ell\). Add one full \(J\)-clock and tile \(N-J=sG+t(G+1)\) with \(t<G\) as before, shifting the grids infinitesimally to make them simple. All first \(G-1\) traces vanish (before optional individual generic splitting); the upper envelope remains true. At shift \(s_N=T_J/2=N/(2J)\sim\sqrt M/2\), for the same fixed radii,
\[
 (W_N(x),W_N(x+s_N))\ \Rightarrow\
 \big(\csc^2\pi U+\csc^2\pi V,\ 
      \csc^2\pi U+\sec^2\pi V\big).
 \tag{9}
\]
Here the two formal limit uniforms \(U,V\) are independent **as a limit of one common origin only**: \((v_G,v_J)=(v_G,\ell v_G\bmod1)\) converges to uniform measure on the two-torus by integrating trigonometric characters. The dominant \(G\)-phase changes by \(1/(2\ell)\to0\); the \(J\)-phase changes by exactly \(1/2\). The single \(J\)-clock contributes \(M Q_{T_J}(T_Jv_J)/(ab)\to\csc^2\pi v_J\) off zero since \(T_J^2/M\to1\); the \(G+1\) group is negligible in probability as above. Excluding arbitrarily small phase neighborhoods of the finite singular angles makes these approximations uniform there; their excluded probabilities tend to zero uniformly. All limiting coordinates are finite almost surely, so \(M(1-e^{-L_N})/(ab)\) has the same limit as \(M L_N/(ab)\). The two entries in (9) differ almost surely. This sharp example is *not* native, not a counterexample to BGS, and not a claim about a true native critical-shift law. The native Heisenberg signed complement remains open.
