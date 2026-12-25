# Actual almost-unmarked modular innovation channel attenuation and reducing-copy trace

**Registry:** BGS-TRACE-1341.

### Almost-unmarked innovation attenuation and an exact original second-trace subrepresentation

Retain the matched modular innovation channel $M$, full paired unitary $T=Q_N\otimes\overline{Q_N}$, and their common two-dimensional invariant space $\mathcal W$. For real $1/2\le w\le1$ put $F(w)=wT+(1-w)M$. Uniformly for $m\ge1$ and all sufficiently large $N$, $$|\operatorname{Tr}F(w)^m-2|
         \le CN^4\exp\!\left(-c(1-w)m/(\log N)^2\right).
 \label{eq:paired-innovation-almost-unmarked}$$ Indeed for any vector $x$ the exact convex norm identity is $$\|x\|^2-\|F(w)x\|^2
   =(1-w)(\|x\|^2-\|Mx\|^2)+w(1-w)\|(T-M)x\|^2.$$ Let $x$ be a unit vector on $\mathcal W^\perp$, $B=\lceil C_*\log N\rceil$ the matched-channel block length and $\Delta=1-\|F(w)^B x\|^2$. Sum the nonnegative losses along $F(w)^t x$, and apply Cauchy--Schwarz in the telescope with $F(w)-M=w(T-M)$ and contractive powers of $M$; for $w<1$ this gives $$\|F(w)^B x-M^B x\|
                         \le \sqrt{wB\Delta/(1-w)}.$$ The matched block has norm at most $r_0<1$, so $\sqrt{1-\Delta}\le r_0+\sqrt{wB\Delta/(1-w)}$. Necessarily $\Delta\ge c(1-w)/B$: if $\Delta$ is larger than a sufficiently small fixed constant the claim is immediate, and otherwise the left side exceeds $r_0$ by a fixed positive amount. Iteration proves [\[eq:paired-innovation-almost-unmarked\]](#eq:paired-innovation-almost-unmarked){reference-type="eqref" reference="eq:paired-innovation-almost-unmarked"}; at $w=1$ it reduces to the elementary dimension bound.

For the *original one-copy second trace*, there is a sharper exact mechanism. Let $J_N=L_0$ be the true zero modular innovation weighted permutation, and set $$Q_N(w)=wQ_N+(1-w)J_N .$$ This downweights every nonzero modular net innovation by $w$, with all true zero innovations retained. The actual one-step bound $$\|J_N|_{I^\perp}\|\le \rho_*<1,\qquad
   |\operatorname{Tr}Q_N(w)^m-1|
       \le (N^2-1)\,[1-(1-\rho_*)(1-w)]^m,\quad 0\le w\le1
 \label{eq:single-innovation-almost-unmarked}$$ holds with a fixed $\rho_*$ at the literal pin. Consequently the complete marked second-trace canonical value tends to zero whenever $w_N\to1$ with $N(1-w_N)/\log N\to\infty$.

#### Exact multiplication bridge.

Realize the paired space as the Hilbert space of operators on $E_N=\operatorname{End}(\mathbb C^N)$. The left-multiplication embedding $X\mapsto \mathcal L_X$, $\mathcal L_X(Y)=XY$, is isometric in normalized Hilbert--Schmidt norms, since $N^{-2}\operatorname{Tr}_{E_N}(\mathcal L_X^*\mathcal L_X)=N^{-1}\operatorname{Tr}X^*X$. By exact adjoint covariance $T\mathcal L_X=\mathcal L_{Q_NX}$. The matrix $\mathcal L_{V_d}$ lies wholly in the total-difference block $d$ by exact ordinary Weyl multiplication. Therefore $MP_d=P_{Ad}TP_d$ gives the identity $$M\mathcal L_{V_d}
                             =(Q_N)_{Ad,d}\mathcal L_{V_{Ad}} .$$ The multiplication subspace reduces $T$ and $M$, since the corresponding backwards projection of $T^*$ also preserves it. The restriction of $F(w)$ to this exact subspace is thus $Q_N(w)$.

The character gauge $D_\theta V_l=e^{2\pi i\theta\cdot l/N}V_l$, $\theta\bmod N$, is an inner adjoint by the corresponding ordinary Weyl unitary. The true zero modular innovation component is exactly the uniform finite average of genuine adjoints $D_\theta Q_ND_{-A^{\mathsf T}\theta}$, by finite character orthogonality. Thus $J_N$ and $Q_N(w)$, $0\le w\le1$, are unital trace-preserving completely positive channels, with reducing scalar line.

#### Uniform nonzero-label diagonal kick gap.

The nonzero-label permutation weights of $J_N$ have moduli $$|k_N(q)|=|\operatorname{tr}_N(V_q^*K_NV_qK_N^*)|,
                     \qquad q=Al\bmod N .$$ For any fixed nonzero ordinary $q$, the fixed-symbol actual kick Egorov and trace limit identify its limit with the integral of the unit circle character of $q$ applied to the true kick displacement (in the consistent direction). The two linearly independent true displacement Fourier coefficients at $e_1,e_2$ imply this real phase lift is nonconstant. Its circle character cannot be constant by continuity; hence equality in the integral triangle inequality is impossible and the limiting absolute value is strictly below one.

For every growing sequence of centered labels, use the true uniformly valid short-kick WKB, not a long-time approximation. In the ordinary symbol conventions, with $v=q/N$, it has the form $$(\operatorname{Ad}K_N)V_q
  =\operatorname{Op}_N(e^{2\pi iq\cdot z}\,e^{iN T(v,z)}a(v,z))
                                                   +O_{2,N}(N^{-1}).$$ Its amplitude has uniform fixed spatial seminorms. The earlier normalized short-action construction gives compact analytic closure of $h_v=T(v,\cdot)/(\tau|v|_\infty)$, including directional limits at $v=0$; every member has a uniform nonzero Hessian witness. Thus a finite set of positive directional derivative lower bounds on a finite spatial/parameter cover suffices, by analyticity and absence of a constant member. A subordinate smooth spatial partition and one-dimensional oscillatory integral estimates give, uniformly in this family, $$\left|\int e^{iLh_v(z)}a(v,z)\,dz\right|
                                       =O(L^{-\eta}),\qquad
           L=\tau|q|_\infty\longrightarrow\infty,\quad \eta>0 .$$ For the diagonal finite Weyl coefficient, all other lift aliases have phase $NT(v,z)-2\pi N\kappa\cdot z$, $\kappa\ne0$. The uniform short-action gradient bound $C\tau\ll1$ gives nonstationary integration by parts in the largest coordinate of $\kappa$; their total is $O(N^{-A})$ for arbitrary fixed $A$, with exact unit folding signs. The WKB error costs $O(N^{-1})$ in the coefficient. Hence $k_N(q)\to0$ along every growing centered-label sequence, at the fixed nonzero literal $\tau$.

If the supremum over nonzero labels approached one, a maximizing sequence would have either a bounded subsequence, contradictory to the fixed-label strict limit, or a growing subsequence, contradictory to the uniform decay. This establishes the first part of [\[eq:single-innovation-almost-unmarked\]](#eq:single-innovation-almost-unmarked){reference-type="eqref" reference="eq:single-innovation-almost-unmarked"}. Convexity on the scalar complement gives $\|Q_N(w)\|\le w+(1-w)\rho_*$ there, proving the displayed trace bound. The canonical time weight then costs $O(N^{-1})+O(N e^{-cN(1-w_N)})$ on a fixed positive Heisenberg band.

#### Complete full-space signed sparse-active deletion.

In fact there is a fixed positive fraction of active dates which can be removed in the original *uncompressed* second trace, without a low-mode aperture or a deck-count restriction. On the fixed complex circle $|w|=r$, for sufficiently small fixed $r>0$, the same uniform gap gives $$\|(J_N+w(Q_N-J_N))|_{I^\perp}\|\le \rho_*+2r<1 .$$ Each coefficient of the actual trace polynomial counts precisely its number of nonzero modular net innovations. Taking the trace, subtracting the scalar one and applying Cauchy's estimate costs $r^{-j}$ for coefficient $j$; summing $j\le c_0m$ for sufficiently small fixed $c_0>0$ gives total absolute coefficient error $O(mN^2e^{-c_1m})$. This is independent of the number or size of net-deck wraps and includes all exact aliases in the ordinary modular innovations.

Neither [\[eq:paired-innovation-almost-unmarked\]](#eq:paired-innovation-almost-unmarked){reference-type="eqref" reference="eq:paired-innovation-almost-unmarked"} nor [\[eq:single-innovation-almost-unmarked\]](#eq:single-innovation-almost-unmarked){reference-type="eqref" reference="eq:single-innovation-almost-unmarked"} transfers the marked trace to exactly $w=1$. In the real convex completely positive expansion the all-original term is covered only with probability $w^m$; nonnegativity yields $\operatorname{Tr}Q_N(w)^m\ge w^m\operatorname{Tr}Q_N^m$, with a penalty exceeding the attenuation exponent. The complete unmarked statistic and genuinely dense unmatched interference remain open.

### Finite arbitrary-clock marker regularization and weak Poisson interpolation

There is a fixed finite integer $p>2$ such that the actual zero modular innovation marker $J_N$ has uniformly bounded ordinary Schatten norm $\|J_N\|_{\mathfrak S_p}$. Indeed the normalized short-action oscillatory estimate used above gives, uniformly for all centered labels, $$|k_N(q)|\le C(1+|q|_\infty)^{-\alpha}+CN^{-1},
                      \qquad \alpha>0 ,$$ with the fixed literal strength absorbed into the constant. The finite WKB error supplies the $CN^{-1}$ term, and the other aliases are superpolynomial. Including the exact scalar weight, the weighted permutation singular values therefore give $$\|J_N\|_{\mathfrak S_p}^p
   \le C_p\left(1+\sum_{q\in\mathbb Z^2\setminus0}
          (1+|q|_\infty)^{-p\alpha}+N^{2-p}\right)\le C_p$$ for a fixed integer $p>\max(2,2/\alpha)$. All these norms are unnormalized.

Any chronological product of original $Q_N$'s and at least $p$ copies of $J_N$, at completely arbitrary dates, has bounded trace norm by noncommutative Schatten Hölder, placing $p$ marker factors in Schatten-$p$ and all other factors in operator norm. On the reducing scalar complement it has trace norm $O(\rho_*^{k-p})$ when there are $k\ge p$ markers, by the uniform zero-innovation gap. For $1\le k<p$ markers its Schatten-$p/k$ norm is at most $C^k$, hence its trace norm is bounded by $C^k(N^2)^{1-k/p}$. Thus with $$k_0=\lfloor p/2\rfloor+1,\qquad
              \delta=2k_0/p-1>0,$$ every actual word having at least $k_0$ markers has absolute trace $O(N^{1-\delta})$.

For bounded complex $\gamma$ use $w_N(\gamma)=(1+\gamma/N)^{-1}$, and define the compensated canonical response $$G_N(\gamma)=N^{-2}\sum_m \mathsf w(m/N)(1+\gamma/N)^m
                                \operatorname{Tr}Q_N(w_N(\gamma))^m ,$$ where $\mathsf w$ is the fixed canonical tent-squared weight. Uniformly on every bounded complex parameter set, $$G_N(\gamma)=\sum_{k=0}^{k_0-1}a_{N,k}\gamma^k
                         +O_\Gamma(N^{-\delta}),\qquad
               a_{N,k}\ge0,\quad a_{N,0}=V_N .
 \label{eq:innovation-finite-poisson-response}$$ In particular the weak response is asymptotically a fixed finite-degree polynomial after exact compensation.

To verify this assertion, use the exact identity $(1+\gamma/N)Q_N(w_N(\gamma))=Q_N+(\gamma/N)J_N$. The trace of its $m$-th power expands with coefficient $C_{m,k}$ equal to the complete trace sum over all chronological date sets of size $k$. Each term is a completely positive map, whose matrix-space trace is nonnegative: for its finite Kraus realization the trace is the sum of squares of the ordinary Kraus traces. Thus $a_{N,k}=N^{-2-k}\sum_m\mathsf w(m/N)C_{m,k}\ge0$, and the zero coefficient is the unmarked canonical value. The contribution of $k\ge k_0$, before normalization at a fixed band clock, is at most $$CN^{1-\delta}\sum_{k\ge k_0}\binom mk(\Gamma/N)^k
                    \le C_\Gamma N^{1-\delta}.$$ Division by $N$ gives the corresponding per-clock polynomial result; summation over the band with the $N^{-2}$ weight proves [\[eq:innovation-finite-poisson-response\]](#eq:innovation-finite-poisson-response){reference-type="eqref" reference="eq:innovation-finite-poisson-response"}. For the uncompensated real mark the same tail estimate uses the exact binomial probabilities $\binom mk w^{m-k}(1-w)^k$, which sum to one, and gives an $O(N^{-\delta})$ canonical tail uniformly for $0\le w\le1$.

Consequently for any $k_0$ distinct fixed positive values $\gamma_j$, the exact Lagrange evaluation at zero gives $$V_N=\sum_{j=1}^{k_0}
             \left(\prod_{i\ne j}\frac{-\gamma_i}{\gamma_j-\gamma_i}\right)
                 G_N(\gamma_j)+O(N^{-\delta}).
 \label{eq:innovation-conditional-finite-interpolation}$$ This is a conditional evaluation formula involving finitely many actual weak-innovation-marked evaluations at strength of order $1/N$. Those evaluations have not been established. In particular the strong-attenuation norm bound at strengths larger than $(\log N)/N$ cannot supply them: the compensation factor then grows, and those parameter values do not belong to a fixed bounded set in [\[eq:innovation-finite-poisson-response\]](#eq:innovation-finite-poisson-response){reference-type="eqref" reference="eq:innovation-finite-poisson-response"}. No unmarked limit is inferred from the finitely many regularized marker classes.
