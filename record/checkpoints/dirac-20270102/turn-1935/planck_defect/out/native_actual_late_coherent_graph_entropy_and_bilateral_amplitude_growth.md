# The true late propagator has polynomial coherent amplitude spread: bilateral entropy and a canonical directional graph budget

Fix the literal unheated Floquet unitary \(U\), actual normalized torus Gaussian grid \(G_x\), and all-center short-word dispersion (native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md, (1)): for \(1\le d\le K=\lfloor a\log N\rfloor\), \(\kappa_d=\max_{x,y}|\langle G_x,U^d G_y\rangle|\le C e^{-cd}\). Every reduction in this note uses the same fixed map and phases at all dates; no random matrix, fresh displacement, or long-time Egorov is needed. The absorption of constants below is for large \(N\).

For every density matrix \(\rho\), every integer \(m\), let
\[
 b_m(x)=\langle G_x,U^m\rho U^{-m}G_x\rangle,\qquad
 p_m(x)=b_m(x)/N,\quad L_m=N^{-1}\sum_x\sqrt{b_m(x)},\quad
 S_m=-\sum_x p_m(x)\log b_m(x).
\]
Here \(p_m\) is a probability, \(S_m=H(p_m)-\log N\ge0\), \(1\le L_m\le\sqrt N\), with improved lower constant \(2-o(1)\) in 8006c367. Then for **every** elapsed \(1\le d\le K\) and **arbitrarily late** \(m\),
\[
 L_m L_{m+d}\ge \kappa_d^{-1},\qquad S_m+S_{m+d}\ge -2\log \kappa_d .             \tag{1}
\]
The right sides are respectively \(\ge C^{-1}e^{cd}\) and \(\ge 2cd-2\log C\). A stable version of the first estimate replaces \(L_m\) on each side by the *minimum coefficient* \(\ell^1\) norm of any exact coherent synthesis of the corresponding pure state. Indeed for any two unit vectors \(u,v\) with arbitrary expansions \(u=\sum a_xG_x,\ v=\sum b_yG_y\), \(|\langle v,U^d u\rangle|\le\kappa_d\sum |a_x|\sum |b_y|\). Apply to \(v=U^du\), and then use the exact coefficients \(\langle G_x,u\rangle/N\). For an arbitrary mixture take its original eigenstate ensemble on both dates, apply concavity of square root, then Cauchy to the two ensemble means. In particular these inequalities do not require a smooth coherent input or assume that a transported packet stays Gaussian.

For the entropy inequality use the isometric analysis \(V u=(\langle G_x,u\rangle/\sqrt N)_x\) on the finite counting space. The actual operator \(T=VU^d V^*\) has \(\ell^2\to\ell^2\) norm 1 and \(\ell^1\to\ell^\infty\) norm \(\kappa_d/N\). Interpolation gives \(\|Tv\|_{q'}\le(\kappa_d/N)^{2/q-1}\|v\|_q\) for \(1\le q\le2,\ 1/q+1/q'=1\). Take \(v=V u\), so \(Tv=V U^d u\) and both have norm 1 in \(\ell^2\). Taking the one-sided log derivative at \(q=2\) gives \(H(|v|^2)+H(|Tv|^2)\ge-2\log(\kappa_d/N)\) with \(0\log0=0\). This is the standard entropic uncertainty interpolation, not a new interpolation theorem. Concavity of Shannon entropy extends it to every mixed state. From \(H_{1/2}(p)\ge H(p)\) one also gets \(2\log L_m\ge S_m\).

## Uniform late dates; no choice of windows after the state is redrawn

For each fixed \(\rho\), any threshold \(R\ge1\), and any integer interval of length \(K+1\), the dates with \(L_m\le R\) have **diameter** at most \(c^{-1}(2\log R+\log C)\) whenever two such dates exist. Likewise the dates with \(S_m\le s\) have diameter at most \(c^{-1}(s+\log C)\). Thus in every translated calendar of length \(M\ge K\), including ones centered at \(m\asymp N\) or much later, the fractions of these exceptional dates are \(\le C'(1+\log R)/K\) and \(\le C'(1+s)/K\) respectively (the partial last block costs at most the same number of exceptional dates). A prescribed subpolynomial \(R_N=N^{o(1)}\) or \(s_N=o(\log N)\) has exceptional fraction \(o(1)\). For \(R_N=N^\delta\) the limsup fraction is \(O(\delta)\); no density-one assertion is made for **every fixed** \(\delta>0\). The quantifiers are uniform over initial states and calendar translates, but the exceptional set may depend on the state.

Uniformly for \(M\ge K\), one has a fixed \(\beta>0\) with average \(L_m\ge c' N^\beta\) and average \(S_m\ge c'\log N\). For instance divide the interval into blocks of \(K\) and subdivide each full block into two halves: pair \(\lfloor K/2\rfloor\) dates at distance \(\lfloor K/2\rfloor\) and apply AM–GM to (1). Discarding the remainder costs at most one half of the dates when \(M\ge K\). Equivalently a small fixed \(\delta>0\) in the preceding fraction estimate suffices. For every *actual individual eigenstate* or invariant density, (1) at \(d=K\) yields \(L(\rho)\ge c' e^{cK/2}\) and \(S(\rho)\ge cK-\log C\) separately, with no restriction to a density-one set. This is entropy of the physical fine coherent-cell measurement, not classical KS entropy or the previously maintained small-log word entropy (TRACE1109). The existing robust Weyl-library and coherent dispersion results already constrain concentration; the two-calendar product and directional support consequence are what is used here.

## The full, actual coherent return table, and the long-graph directional width

Set \(R_m=N^{-2}\sum_y L_m(|G_y\rangle\langle G_y|)\) and \(\overline S_m=N^{-2}\sum_y S_m(|G_y\rangle\langle G_y|)\). The same bilateral bounds, calendar fractions and polynomial lower-average laws hold for \(R_m,\overline S_m\): use Cauchy across \(y\) on the \(L\) product, and sum the entropy inequality directly. No \(m\)-dependent reselection of the initial packet is made. The positive, entirely native joint table \(\Pr_m(X=x,Y=y)=|\langle G_x,U^mG_y\rangle|^2/N^3\) has exactly uniform marginals. Its ordinary classical mutual information for that fixed input law is \(I_m=\log N-\overline S_m\); each long calendar therefore loses a definite proportion of \(\log N\) information on average, with two-calendar upper \(I_m+I_{m+d}\le 2\log N+2\log\kappa_d\). It is not a statement that all possible measurements have this capacity or that the map itself loses quantum information.

For the late coherent scalar-graph body of cbcce1a5 and 8006c367, optimize the overlap with the actual long quantum unitary itself:
\[
 d_m=\sup_{|a|\le1}\big|\operatorname{tr}_N[(U^m)^*W_1^*M_aP_mW_1]\big|
       =(1+O_J(N^{-J}))R_m/N,\qquad m\ge C_J\log N.                     \tag{2}
\]
Indeed replace the true graph joint-cell masses by \(N^{-4}(1+O_J(N^{-J}))\) **after** aligning the measurable phase of each finite matrix element; the support of a fixed tester is its positive absolute sum by nonatomicity. Exactly \(N^{-3}\sum_{x,y}|\langle G_x,U^mG_y\rangle|=R_m\). The previous pointwise upper bound for this overlap is \(N^{-1/2}(1+o(1))\); here there is a new lower bound on almost all dates \(d_m>R_N(1-o(1))/N\) for any prescribed subpolynomial \(R_N\), and on the mean \(d_m\ge c'N^{-1+\beta}\) averaged in every long calendar of late dates. In particular on the whole canonical support, with \(w\) the fixed squared tent and \(W=\sum_m w(m/N)\),
\[
 W^{-1}\sum_m w(m/N)d_m\ge c_w N^{-1+\beta}.
\]
Use any fixed inner portion where \(w\) is bounded below. This separates the actual \(U^m\) directional width from the order \(2/N\) worst-matrix width by a polynomial factor in average and by every subpolynomial factor outside a vanishing fraction of clocks. It is not a lower bound on \(|\operatorname{tr}_N U^m|\): these coherent support functions deliberately align phases and hence cannot compute the missing signed complement or the full Sine₂ law.
