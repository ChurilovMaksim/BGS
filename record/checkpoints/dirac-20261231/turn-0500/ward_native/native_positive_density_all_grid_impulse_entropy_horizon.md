# Positive-density arbitrary macroscopic impulses cannot restore a logarithmic native return

Use the unaltered $U_N$, its classical $F=\Psi$, geometric potential $\phi=\log J^u_F$, and area entropy $h_\ell$ of the two entropy-horizon companions. Here the number of inserted Weyl pulses may **grow proportionally to $\log N$**; their positions and full grid labels have no restrictions. These are uniform controlled-return statements on the actual finite propagator, not a random-source ensemble.

**Theorem.** For every fixed $0<c<2/h_\ell$ there exist $\alpha(c)>0$, $\delta(c)>0$, $C<\infty$ such that throughout the odd sequence
\[
 \max_{1\le m\le c\log N}\ \max_{\#\{j:k_j\ne0\}\le\alpha(c)\log N}
 \left|N^{-1}\operatorname{Tr}\big[(W_{k_m}U)\cdots(W_{k_1}U)\big]\right|
 \le C N^{-\delta(c)} .                                                       \tag{1}
\]
All nonzero impulses may be adversarial and macroscopically large, including adjacent pulses, and repetitions are allowed. Since a further arbitrary terminal Weyl readout costs at most one impulse (two simultaneous Weyls reduce to one up to scalar), every evolution with at most $\alpha(c)\log N-1$ pulses has Weyl-basis squared mass $o(1)$ on any adaptive set of $o(N^{2\delta(c)})$ directions. Equation (1) is not inferred by making the fixed-pulse theorem uniform in its number of seams. The new input is an area concentration estimate for a time-dependent classical itinerary, proved next. Neither $\alpha$ nor $\delta$ is claimed explicitly evaluated; in particular this is not unlimited positive-density control or a Heisenberg-time statement.

## 1. A uniform pressure bound for area along a driven orbit

Write $x_0=x$, $x_{j+1}=T_{v_j}F x_j$ on the torus, where $T_v$ is translation, and let $d$ be the number of nonzero $v_j$ in $0\le j<L$. For any fixed real Hölder potential $f$ and any $\epsilon>0$ there is $D=D(f,\epsilon)>1$ independent of $L$, of all impulse values and of their placement, such that
\[
 \int \exp\left(\sum_{j=0}^{L-1}f(x_j)\right)d\ell(x)
     \le D^{d+1}\exp\{[P_F(-\phi+f)+\epsilon]L\}.                            \tag{2}
\]
The last iterated state rather than the first may be included in the sum: the change is at most $2\|f\|_\infty$ in its logarithm. This bound does not require exponential mixing of an unspecified nonautonomous transfer system.

Use the constant adapted eigenframe of the original near-linear toral map. Its derivative everywhere sends a fixed narrow unstable cone strictly into itself. The projective slope maps of these derivatives are uniformly $\kappa_0$-contracting, $\kappa_0<1$, on that cone. The same holds for any average of derivatives along a sufficiently short segment: all the derivatives are uniformly close to the same constant $L_0=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)$, whose matrix in the adapted frame is $\operatorname{diag}(3+2\sqrt2,3-2\sqrt2)$. These are precisely the uniform cone bounds used by TRACE-113/1496; the coarse strict inequalities remain true in their convex matrix neighborhood. The invariant unstable direction of the *unforced* $F$ lies in that cone, and $\phi$ is the logarithmic expansion in that direction. Norms on this fixed frame and the physical Euclidean metric are equivalent; using the latter in the instantaneous log expansion gives the same $\phi$ as the companion (changing a smooth norm along the line is also a bounded coboundary on unforced segments).

Cut immediately after each impulse into at most $d+1$ nonempty runs. Inside each run the dynamics are $F$; only its final output may be translated. Fix a very small radius $r>0$. Cover the initial states of a run of $q$ steps by ordinary $F$-Bowen balls tracking dates $0,\ldots,q$, centered on a maximal separated set $E_q$. For an entire choice of one center per run, intersect the corresponding pullbacks; if nonempty, call this set $Y$ and choose one actual representative trajectory $x_j$ in it. All other paths $y_j$ in $Y$ lie within $2r$ of it at every date, including the final one, since translations are isometries. These bounds use torus distance; initial $Y$ is in one small lifted chart.

Here is the quantitative volume estimate for this intersection, including possible disconnected slices. Slice the initial chart in a fixed straight unstable direction of $L_0$. For any two points in one such slice of $Y$, choose their small lifted differences $w_j=y_j-z_j$. At each date
\[
 w_{j+1}=A_j w_j,\qquad A_j=\int_0^1 DF(z_j+t w_j)dt .                       \tag{3}
\]
Indeed translated outputs cancel and the displayed lifted difference, of size $\le 4r\sup\|DF\|$, is the unique short difference if $r$ was chosen below the injectivity bound. For distinct initial points $w_0$ is in the fixed unstable cone; all $w_j$ remain in it, without sign restriction on the oriented line. Let $s_j$ denote its unoriented slope and $u(x_j)$ the slope of the unforced unstable line at the representative. Uniform projective contraction and smooth dependence on matrix in the cone give
\[
 |s_{j+1}-u(x_{j+1})|
   \le\kappa_0 |s_j-u(x_j)|+C\omega_{DF}(Cr)+C\mathbf1_{v_j\ne0} .          \tag{4}
\]
For zero impulse this uses the invariant line relation; for any nonzero impulse both possible unstable slopes stay bounded. Summing the geometric series gives a total discrepancy at most $C(1+d)+CL\omega_{DF}(Cr)$. The logarithmic growth of a normalized vector in this cone depends Lipschitz-continuously on its slope and matrix; its value at $DF(x_j),u(x_j)$ is exactly $\phi(x_j)$. Thus
\[
 |w_L|\ge |w_0|\exp\{\sum_{j<L}\phi(x_j)-C(1+d)-CL\omega_{DF}(Cr)\}.
\]
The final points are within $4r$, so the *diameter* of every such initial slice satisfies the reciprocal upper bound times $4r$, even if the slice has infinitely many components. Its transverse range is $O(r)$ in the initial chart. Fubini therefore bounds $\ell(Y)$ by $Cr^2$ times that same reciprocal exponential. The initial slope mismatch and impulses each cost only a fixed lost factor, not a factor per ordinary date.

The representative Birkhoff sums of $f,\phi$ on each run differ from those of its chosen ordinary center by at most the length times the corresponding modulus of continuity at $Cr$. The nonnegative integrand may be overcounted when summing over all tuples. On the other hand for every $q\ge1$
\[
 \sum_{z\in E_q}\exp S_q(-\phi+f)(z)\le C_{r,\epsilon}\exp\{[P_F(-\phi+f)+\epsilon/3]q\} .
\]
Indeed a separated set for dates $0,\ldots,q$ is separated at scale $r/\max(1,\operatorname{Lip}F)$ for dates $0,\ldots,q-1$; then use the separated-set definition of pressure and enlarge the constant for finitely many short $q$. The sum over tuples factorizes into these run partition sums. Choose $r$ so small that all combined moduli of continuity contribute at most $2\epsilon/3$ per date. Their remaining constants and the volume loss $e^{C(d+1)}$ enter $D^{d+1}$. This proves (2), allowing also a single run without impulses. The estimate applies to continuous $f$ whenever the pressure facts used for it hold.

## 2. Positive score concentration and the genuine quantum filter with a moving clock

Take the same fixed positive trigonometric alphabet $d_i,D_i$, scores $c_i$, mean $u$ and shape cutoff $\chi$ as in the power-saving companion. Its construction gives $\sum d_i=1$, $d_i\ge\kappa>0$, $\|\sum c_i d_i-\phi\|_\infty<\eta$ and $\sum_i d_i e^{-c_i/2}\le e^{\eta-\phi/2}$. The cutoff equals one on $|s-u|\le\eta/2$ and vanishes on $|s-u|>\eta$. For a driven trajectory sample classical letters with probabilities $d_i(x_{j+1})$ independently conditional on that trajectory. The exact centered mgf is the integral in (2) with the endpoints shifted and $f_t=\log\sum_i d_i e^{t(c_i-u)}$. As previously proved by the geometric variational equality, uniqueness of area equilibrium, and the zero area mean of its first variation, $P_F(-\phi+f_t)=o(|t|)$ at zero. Choose two sufficiently small fixed $t_+>0,t_-<0$ and $\epsilon>0$ so $P_F(-\phi+f_t)+\epsilon<|t|\eta/4$ for each. Applying (2) and exponential Markov in each direction shows there are fixed $\theta,a>0$ such that for every block of length $L$ containing at most $\theta L$ impulses, the integrated probability of score deviation $>\eta/2$ is at most $Ce^{-2aL}$. For example take $\theta\max_\pm\log D(f_{t_\pm},\epsilon)<\min_\pm |t_\pm|\eta/8$. No stochastic dynamics is substituted in the statement, only a finite classical decoration identity is bounded here.

For this block set $V_j=W_{k_j}U$, and define $C_{L,N}^{\boldsymbol k}$ by its full coherent score sum of $D_{i_L}V_L\cdots D_{i_1}V_1$. Its operator norm is uniformly bounded by $\|\widehat\chi\|_1$ from the contractive POVM Fourier generating product, now inserting the actual unitary $V_j$ at each date. For $d\le\theta L$,
\[
 \|C_{L,N}^{\boldsymbol k}-V_L\cdots V_1\|_{2,N}
          \le C(e^{-aL}+N^{-1}e^{A L}).                                      \tag{5}
\]
Indeed (12) of the companion iterates uniformly for the maps $T_{v_j}F$: conjugation by a torus Weyl at an arbitrary grid point implements the corresponding translation **exactly** up to the conventional harmless global phase, and does not change $C^r$ derivative norms. Derivatives of any sequence of these maps to a fixed order grow at most $e^{C_r L}$ by the chain rule, uniformly in the translations. The per-word Weyl product estimate, the $|I|^L$ summation and the Fourier alias tail argument therefore go through verbatim. The classical symbol is the conditional retained score probability for precisely these driven points $x_{j+1}$. Its $L^2$ distance to one is $\le Ce^{-aL}$ by the previous paragraph. Thus the estimate uses all entire small blocks including their impulses; it does not discard all short intervals between neighboring pulses.

## 3. Uniform control of the filtered trace and all parameter choices

At an impulse the finite plane kernel of $V_j$ has phase $S_v$ and amplitude $B_{h,v}$ of the power-saving companion, with centered representatives $v\in[-1/2,1/2]^2$. Placing $D_i$ **after** it is governed by exact marked formula (4) of the entropy companion with these two inputs. The normalized contour edge, divided by $d_i(T_vFx_j)\ge\kappa$, converges in trace norm to $K_0(x_j)$ uniformly in $x_j,i,v$: the physical output gradient now is $(Fx_j)_p+k/N$, the affine piece drops upon centering, and all added linear coefficients and shifts are in a fixed compact set. The uniformly summable marked Fourier modes remain the *fixed* ones of $d_i$, not those of the possibly enormous $W_{k_j}$. Real representatives can be retained as an auxiliary compact decoration parameter for the normalized graph transform along $F$; the argument only needs its uniform norm neighborhood, not a global seam chart for these representatives. All unmarked trace sector identifications also persist on the full grid.

Between impulses, consecutive edge bases follow $F$. From the established normalized product bound on each such run (including its terminal edge), the entire trace costs at most $C^{d+1}e^{m\epsilon_N}$ times the periodic native product after the Green continuation, with $\epsilon_N\to0$ independent of the number and positions of impulses. To spell out the dependence: the two-sided exponentially weighted cyclic Green contraction gives $\mathrm{dist}(x_j,F^j z)\le C\sum_{s\in S}e^{-a\,\mathrm{dist}(j,s)}$ for every driven root, in bijection with $z\in\mathrm{Fix}F^m$. For a fixed Hölder observable the total discrepancy in the two sums is $O(d)$, since $|\sum b_s|^\beta\le\sum |b_s|^\beta$ for $0<\beta\le1$. This applies to the log Gaussian scalar and $\phi$. Runwise comparison is in operator norm except for one trace norm; the rank-one endpoint evaluation is uniformly bounded whether or not its arguments agree. In particular no hidden constants depending superexponentially on $d$ are used. The residual and leading weights in each marked history keep their exact common product of real divisors $\prod_j d_{i_j}(x_{j+1})$.

Choose $\eta$ small so $c(h_\ell/2+3\eta)<1$. Fix $b>0$ sufficiently small that $2bA<1/2$ in (5), and that the elementary unfiltered absolute bound at all $m\le b\log N+2$ is $O(N^{1/2})$. That last choice is uniform even with every date impulsed there: centered unmarked edge norms and trace norms are uniformly bounded, and the exact fixed-root count of the driven word is the ordinary $|\det(L_0^m-I)|<\lambda^m$ by the cyclic Green bijection. Hence $|\operatorname{Tr}(\prod V_j)|\le C_0^{m+1}$ without any stroboscopic cancellation. For $m>b\log N+2$ divide the full chronological sequence into a bounded number of blocks with lengths between $b\log N-O(1)$ and $2b\log N+O(1)$. Choose $\alpha<\theta b/2$, so every block has at most $\theta L$ impulses even if the entire allowed budget lies in one block. By (5) telescoping changes the normalized trace by $O(N^{-\delta_1})$, uniformly in the entire calendar. Each filtered block imposes its own score upper and all dates are covered. Tilting by $e^{-c_i/2}$ at every date and summing the alphabet therefore bounds the absolute filtered trace by
\[
 C^{d+1}e^{(h_\ell/2+2\eta+\epsilon_N)m}\sum_{z\in\mathrm{Fix}F^m} e^{-S_m\phi(z)}
 \le (C')^{d+1}e^{(h_\ell/2+3\eta+\epsilon_N)m}.
\]
The total extra geometric potential evaluated at outputs rather than inputs on the cyclic driven itinerary is unchanged. Choose $\alpha>0$ still smaller, if necessary, so $\alpha\log C'<(1-c(h_\ell/2+3\eta))/2$. The full normalized right side is now $O(N^{-\delta_2})$, proving (1). All thresholds are fixed in the stated order before taking $N\to\infty$, and no limit in the number of pulses is exchanged with an unquantified fixed-word result. The genuine unmarked Heisenberg signed complement remains open.
