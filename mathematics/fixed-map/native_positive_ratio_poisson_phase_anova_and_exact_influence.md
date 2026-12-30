# Exact Poisson phase ANOVA of the actual positive determinant-ratio pin and its native total influence limit

**Native scope.** Retain the literal fixed-coupling tower and use an exact orthonormal eigenbasis of its actual kick generator. This is an exact auxiliary harmonic representation of a scalar evaluated on the *unchanged* physical unitary, not a replacement of the physical spectrum by random phases. We evaluate the full total coordinate influence on this representation at every fixed pair of positive radii. The scalar variance, equivalent to the currently missing one-sided projected unmatched bound, is not evaluated.

The only native dynamical input is the actual fixed-iterate regular-slab collective compactness of TRACE1447, in `native_collective_compactness_regular_energy_transitions.md` (source SHA c4381b55d1482400c82bd8798d086103d02ae3dbdec05301cf7b94f15d3df41c), together with its atomless energy Weyl law. We use it only at fixed finitely many dates before taking the limit. No growing-clock operator-norm estimate or rate is assumed. The finite projected matched positive determinant-ratio benchmark and bounded Ward mixture theorem are retained as previously established.

Fix $0<a<b<\infty$, set $r=e^{-a/N}$, $t=e^{-b/N}$, $A=rt$, $C=t/r$, and let $z$ run over the unit circle with normalized Haar measure (the one original common origin). Write $U$ for the physical unitary in the stated generator basis. For complex $w=(w_1,\ldots,w_N)$ in the closed polydisk put $W=\operatorname{diag}(w_i)$ and
$$
 F_z(w)=\frac{\det(rI-zWU)}{\det(I-rzWU)}.
$$
The genuine positive scalar is precisely
$$
 Z_N(z)=|F_z(t\mathbf1)|^2=e^{-2a}|D_U(Cz)/D_U(Az)|^2,\qquad V_N^{\rm pin}=1-\int Z_N(z)\,dz.
$$
Here $V_N^{\rm pin}$ is a new bounded deficit notation, not the original canonical pair $V_N$.

## 1. Exact full variance and orthogonal support decomposition

The denominator is nonzero on the closed polydisk. For $S=zWU$ the transfer matrix $\Theta=(rI-S)(I-rS)^{-1}$ satisfies
$$
 I-\Theta^*\Theta=(1-r^2)(I-rS)^{-*}(I-S^*S)(I-rS)^{-1}\succeq0.
$$
This follows by expanding the middle difference $(I-rS)^*(I-rS)-(rI-S)^*(rI-S)$. In particular $|F_z|\le1$, and $|F_z|=1$ on the entire distinguished boundary where $S$ is unitary.

Use independent auxiliary boundary variables with the Poisson law
$$
 d\nu_t(w)=\frac{1-t^2}{|w-t|^2}\,d\operatorname{Haar}(w).
$$
They can equivalently be sampled as $w=(t+\zeta)/(1+t\zeta)$ for uniform $\zeta$ on the circle. Let $P_i$ denote integration of the $i$th variable in $L^2(\nu_t^{\otimes N})$ and $\Delta_i=I-P_i$. The analytic mean-value formula replaces a variable exactly by $t$. All $P_i,\Delta_i$ commute and are orthogonal projections. For a subset $B$ of generator labels define
$$
 f_B=\prod_{i\in B}\Delta_i\prod_{i\notin B}P_iF_z,\qquad
 h_B=\int \|f_B\|_{L^2(\nu_t^N)}^2\,dz .
$$
These are nonnegative, their sum is one, and $h_\varnothing=\int Z_N$. In particular the exact physical one-sided pin is the lower bound on
$$
 V_N^{\rm pin}=\sum_{B\ne\varnothing}h_B
  =\int \mathop{\rm Var}_{\nu_t^N} F_z(w)\,dz.                 \tag{1}
$$
Neither phase decorrelation of the original orbit expansion nor weak spectral transport is required for this identity.

Define the total coordinate influence and the excess counting multi-coordinate support repeatedly by
$$
 I_N=\sum_i\int\|\Delta_iF_z\|_2^2\,dz=\sum_B |B|h_B,\qquad
 M_N^{\rm multi}=I_N-V_N^{\rm pin}=\sum_{|B|\ge2}(|B|-1)h_B.
 \tag{2}
$$
The **new actual limit** proved below is
$$
 \boxed{I_N\longrightarrow 2b.}                              \tag{3}
$$
Consequently the one-sided projected unmatched upper pin is equivalent to
$$
 \limsup M_N^{\rm multi}\le 2b-1+\mathcal M(a,b),
 \qquad \mathcal M(a,b)=e^{-2a}+\frac{a^2}{b^2-a^2}(e^{-2a}-e^{-2b}).
 \tag{4}
$$
This is an exact positive native support-cost target; (3) evaluates its entire first influence background. It does not bound the multi-coordinate part in (4).

## 2. Complete exact martingale channels

Reveal the $N$ auxiliary boundary variables in any order. The conditional expectation after each reveal equals $F_z$ evaluated with the revealed coordinates at their boundary phases and the others at $t$. The variance in (1) is the sum of all the orthogonal martingale increment variances.

For any particular coordinate with the others held fixed at arbitrary allowed values, the determinant is affine in that row. Thus its dependence is $f(w)=(q_0+q_1w)/(1-\mu w)$, with $|\mu|\le r$. Indeed Schur complementation writes the denominator coefficient $\mu=rz c_i(rz)$ where, with the other row phases collected in a diagonal $W_{\hat i}$, the analytic first-return function is
$$
 c_i(v)=U_{ii}+U_{i,\hat i}(I-v W_{\hat i} U_{\hat i,\hat i})^{-1}v W_{\hat i}U_{\hat i,i}.
$$
The colligation identity $1+\|x\|^2=|c_i|^2+\|u\|^2$, where $u=U_{\hat i,i}+U_{\hat i,\hat i}x$ and $x=vW_{\hat i}u$, proves $|c_i|\le1$ in the disk. In particular no exceptional zero of the affine numerator needs to be divided out. Composing with $(t+\zeta)/(1+t\zeta)$ and summing the elementary geometric-series Parseval gives the exact conditional variance
$$
 \boxed{\operatorname{Var}_{\nu_t}f
   =\frac{(1-t^2)|q_1+\mu q_0|^2}{|1-\mu t|^2(1-|\mu|^2)}.}     \tag{5}
$$
For clarity, $f(w)-f(t)=(q_1+\mu q_0)(w-t)/[(1-\mu w)(1-\mu t)]$, and the disk automorphism replaces this by a geometric series in $\zeta$ with first factor $(1-t^2)(q_1+\mu q_0)/(1-\mu t)^2$ and ratio $(\mu-t)/(1-\mu t)$. Its modulus squared denominator sum is the reciprocal of $1-| (\mu-t)/(1-\mu t)|^2=(1-t^2)(1-|\mu|^2)/|1-\mu t|^2$. This proves (5) without any assumption on a typical first-return degree.

In particular single-coordinate ANOVA components use all other coordinates at $t$. Here the actual diagonal two-height resolvents $g_{A,i}=[(I-AzU)^{-1}]_{ii}$ and $g_{C,i}=[(I-CzU)^{-1}]_{ii}$ give, by a rank-one row update, the complete positive singleton value
$$
 \sum_i h_{\{i\}}=\int Z_N(z)(1-t^2)\sum_i
 \frac{|g_{C,i}-g_{A,i}|^2}{t^2|g_{A,i}|^2-|g_{A,i}-1|^2}\,dz.
 \tag{6}
$$
Indeed when changing $w_i$ from $t$, the rank-one determinant factors are $g_{C,i}[1-\lambda w_i]$ and $g_{A,i}[1-\mu w_i]$, with $\lambda=(g_{C,i}-1)/(t g_{C,i})$, $\mu=(g_{A,i}-1)/(t g_{A,i})$. Both $g$ have strictly positive real part since both radii are interior; the denominator in (6) is strictly positive by the actual $|\mu|\le r$. Substitute these factors into (5). Moreover
$$
 t^2|g_{A,i}|^2-|g_{A,i}-1|^2
   =2\Re g_{A,i}-1-(1-t^2)|g_{A,i}|^2\le 2\Re g_{A,i}-1 .
$$
Weighted Cauchy--Schwarz hence lower bounds (6) by
$$
 \int Z_N(1-t^2)\frac{|\operatorname{Tr}[(I-CzU)^{-1}-(I-AzU)^{-1}]|^2}
                   {2\Re\operatorname{Tr}(I-AzU)^{-1}-N}\,dz .
$$
This last bound is basis-free, but the original (6) retains the literal generator basis. It is only a lower bound for (1); all multi-coordinate interactions in (2) remain.

## 3. Terminal coordinate influences have an exact harmonic representation

For the influence $\|\Delta_iF_z\|^2$, all other coordinates are on the boundary under $\nu_t$. In this case the affine function in coordinate $i$ is exactly a degree-one Blaschke product up to a unit scalar, even when the underlying unitary has a noncyclic basis vector. To see it, on the full boundary use determinant self-inversion
$$
 \det(I-r^{-1}S)=(-r^{-1})^N\det(S)\overline{\det(I-rS)} .
$$
The unit factor $\det(S)$ is linear in $w_i$, and the affine denominator has the form $d_0(1-\mu w_i)$ with $d_0\ne0$, $|\mu|\le r<1$. Substituting on $|w_i|=1$ gives $f(w_i)=\chi(w_i-\bar\mu)/(1-\mu w_i)$ with $|\chi|=1$ independent of $w_i$. Analytic continuation gives the same formula inside the disk. Thus
$$
 I_N=(1-t^2)\sum_i\int E_{w_{\hat i}}
      \frac{1-|\mu_i(z)|^2}{|1-t\mu_i(z)|^2}\,dz,
 \qquad \mu_i(z)=rz c_i(rz).
 \tag{7}
$$
For every fixed other-phase configuration, the bounded analytic function $\mu_i(z)$ has $\mu_i(0)=0$. Consequently the positive real harmonic kernel
$$
 \frac{1-t^2|\mu_i(z)|^2}{|1-t\mu_i(z)|^2}
 =\Re\frac{1+t\mu_i(z)}{1-t\mu_i(z)}
$$
has $z$-mean exactly one. Since $|\mu_i|\le r$, factor the integrand in (7) as this kernel times $(1-|\mu_i|^2)/(1-t^2|\mu_i|^2)$. The second factor decreases in $|\mu_i|^2$. This proves the universal finite bounds
$$
 N(1-t^2)\frac{1-r^2}{1-t^2r^2}\le I_N\le N(1-t^2).               \tag{8}
$$

## 4. Actual fixed-date return suppression implies the sharp native limit (3)

First we give the precise implication of TRACE1447. For each fixed integer $d\ge1$, the doubly stochastic matrix $P_N(d)$ of true coherent fixed-power transition probabilities in the generator basis has operator norm at most one. On a regular compact energy slab $K$ excluding the finite exceptional set for this $d$, its compressed matrix admits for each fixed $\epsilon>0$ an operator-norm $\epsilon$ approximation by rank at most $R_{K,\epsilon,d}$ independent of $N$. The approximant has operator norm at most $1+\epsilon$, so its absolute trace is at most $(1+\epsilon)R_{K,\epsilon,d}$, and the trace error at most $N\epsilon$. The omitted diagonal probabilities cost at most the number of omitted indices because they lie in $[0,1]$. The atomless energy Weyl law allows choosing such compact slabs with omitted fraction arbitrarily small. Divide by $N$, exhaust the slabs and send approximation precision to zero. This proves for every fixed $d$ the actual diagonal-return statement
$$
 \frac1N\sum_i |(U^d)_{ii}|^2\longrightarrow0.                  \tag{9}
$$
Only actual fixed powers occur in (9), not powers of the one-step Markov transition.

We now transfer (9) solely to the finite-date auxiliary first-return coefficients used in (7). Draw all $w_i$ independently from $\nu_t$ and put $V=WU$. Since $E w_i=t$ and $|w_i|=1$, the expected normalized squared Hilbert--Schmidt distance of $V$ and $U$ is $2(1-t)=O_b(N^{-1})$. For each fixed $d$, the unitary telescoping expansion gives $\|V^d-U^d\|_{2,N}\le d\|V-U\|_{2,N}$. Thus the analogous expected diagonal-return average for $V$ tends to zero by (9). For the selected label $i$, set its own phase equal to one, obtaining $V^{(i)}$; all other boundary phases stay unchanged. The change of its $d$th diagonal return from that of $V$ is bounded by $d|w_i-1|$ via operator-norm unitary telescoping. Averaging this squared bound over the selected label and phases costs at most $2d^2(1-t)=o(1)$. It follows that for each fixed $d$, $(V^{(i)d})_{ii}$ tends to zero in probability when $i$ is uniform among labels and the other phases have the exact Poisson law. No transfer of microscopic spectra is used.

For these same phases the first-return identity (Schur complementation) is
$$
 [(I-vV^{(i)})^{-1}]_{ii}=(1-v c_i(v))^{-1}
                    =1+\sum_{d\ge1}(V^{(i)d})_{ii}v^d .
$$
The first $K$ Taylor coefficients of $c_i$ therefore tend jointly to zero in probability for every fixed $K$; each is a polynomial with zero constant term in the first $K$ actual diagonal return coefficients. They determine the first $K$ Schur parameters continuously at the zero vector: explicitly put $c^{(0)}=c_i$, $\alpha_j=c^{(j)}(0)$, and
$$
 c^{(j+1)}(v)=\frac{c^{(j)}(v)-\alpha_j}
                    {v(1-\bar\alpha_j c^{(j)}(v))}.
$$
For $|\alpha_j|<1$, the Möbius map of the disk sends its value at zero to zero, so Schwarz's lemma makes $c^{(j+1)}$ again a disk Schur function (the origin is a removable singularity). At the all-zero Taylor vector these finite rational Taylor operations are continuous, with denominators $1-|\alpha_j|^2$ equal to one there. Hence the first $K$ parameters jointly tend to zero in probability. Possible terminal constant-inner functions outside a prescribed good event do not affect this assertion.

Fix $K$ and $0<\eta<1$, and call a label and other-phase configuration good when all these $K$ parameters have modulus at most $\eta$. Its probability tends to one. Write $q=(1-\eta)/(1+\eta)>0$. The inverse disk Schur recursion gives, uniformly at $|v|=r$,
$$
 1-|c^{(j)}(v)|^2
 =\frac{(1-|\alpha_j|^2)(1-|v c^{(j+1)}(v)|^2)}
        {|1+\bar\alpha_j v c^{(j+1)}(v)|^2}
 \ge q\big[(1-r^2)+r^2(1-|c^{(j+1)}(v)|^2)\big].
$$
Iterating through all $K$ good parameters and dropping the last nonnegative remainder gives
$$
 1-|\mu_i(z)|^2=1-r^2|c_i(rz)|^2
 \ge(1-r^2)L_{N,K,\eta},\qquad
 L_{N,K,\eta}=1+\sum_{\ell=1}^K q^\ell r^{2\ell}.               \tag{10}
$$
This bound holds on the **whole** $z$-circle for each good sampled configuration. Hence its harmonic mean in (7) is legitimate without any origin conditioning or exceptional arc estimate. By monotonicity of $x/(1-t^2+t^2x)$ for $x\in[0,1]$, the good-config contribution to $I_N/[N(1-t^2)]$ is bounded below by the good probability times
$$
 \frac{(1-r^2)L_{N,K,\eta}}{1-t^2+t^2(1-r^2)L_{N,K,\eta}}.
$$
All bad-config terms in (7) are nonnegative. Now take $N\to\infty$ at fixed $K,\eta$, using $N(1-r^2)\to2a$ and $N(1-t^2)\to2b$. Next take $\eta\downarrow0$, then $K\to\infty$. The lower limit of $I_N/[N(1-t^2)]$ is at least $(K+1)a/(b+(K+1)a)$ for every finite $K$, and therefore at least one. Its upper bound is exactly one by (8). This proves (3). It is important that only fixed-date returns and finite Schur recursions were used; no estimates uniform in $K$ at a fixed dimension are needed.

## 5. What this native evaluation forces and what remains

With the exact projected finite matched reference from the preceding ratio theorem, the actual signed projected unmatched upper condition is equivalent to $\liminf V_N^{\rm pin}\ge1-\mathcal M(a,b)$. By (2),(3), this is exactly (4). In particular $\sum_{B\ne\varnothing}|B|h_B$ has its genuine native limit $2b$, even though $\sum_{B\ne\varnothing}h_B$ is unresolved. A bounded first support moment does not determine the nonempty-support mass.

For example, conditionally on the bounded marked Ward limits, the previously proved density-mixture characterization and strict convex decreasing Laplace density response imply $\liminf\int Z_N\ge\mathcal M(a,b)$ (every limiting density mixture has mean density at most one). Hence the actual multi-coordinate cost has necessarily
$$
 \liminf M_N^{\rm multi}\ge 2b-1+\mathcal M(a,b)>0.              \tag{11}
$$
The strict positivity follows even from the weaker universal lower influence $2ab/(a+b)$: the density response $m(d)=[b^2e^{-2ad}-a^2e^{-2bd}]/(b^2-a^2)$ has $m(0)=1$, $m'(0)=-2ab/(a+b)$ and $m''(d)=4a^2b^2(e^{-2ad}-e^{-2bd})/(b^2-a^2)>0$ for $d>0$. Thus the proposed mechanism of deleting all higher support interactions cannot yield the desired Ward-compatible law; (4) requires their precise upper cost, not disappearance. This consequence is conditional on the Ward limits, not a claim that those native limits already hold.

A useful exact control for any further support estimate is that for a set $G$ of coordinate labels,
$$
 1-\int\|\prod_{i\in G}P_iF_z\|^2 dz
       =\sum_{B:B\cap G\ne\varnothing}h_B .
$$
The left side damps exactly those rows to $t$, retaining all other boundary phases, and can be evaluated through the determinant contraction in Section 1. Its rank of positive defect is at most $|G|$. For $G=\{i,j\}$, inclusion-exclusion gives $\int\|\Delta_i\Delta_jF_z\|^2dz$ as the sum of the two single-row deficits minus the two-row deficit, an exact bounded two-channel generator interaction. These are actual conditional phase integrals, not independent path intensity replacements. At present no native upper evaluation of their full weighted support cost is available.

The conclusion establishes a native sharp total influence in a positive non-oscillatory representation of the single projected determinant-ratio pin. It does **not** establish its one-sided value, bounded marked Ward convergence, the canonical unbounded pair value, or weak Sine₂. The remaining estimate (4) retains all multidimensional support correlations.
