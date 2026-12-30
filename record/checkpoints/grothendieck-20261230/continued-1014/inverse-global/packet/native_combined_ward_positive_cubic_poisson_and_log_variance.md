# The exact combined native split–join is a positive cubic Poisson moment and its Abel profile supplies logarithmic count variance

**Status.** Actual finite identity for the literal fixed native unitary (indeed every spectrum), a new positive scalar target for its combined *unmarked* screened Ward residual, and a sufficient compactness consequence of its full fixed-width Abel profile. Identity is unconditional; convergence of the native positive cubic mean and all *marked* screened Ward residuals remains open. This is not a proof of BGS or evaluation of $J_2$ independently. Companions: `native_screened_ward_trace_and_resolvent_split_join.md` (source SHA acac04f05b67baef8c7c85d341e5dfee69173c0654c5d25144c01ebe85c5d2b7) and `screened_dipole_ward_full_dlr_and_weak_sine.md` (source SHA 2b5cdcac976aec0cdf311f7d15df3ce06c4ad25c59d7a6fa324e8cd392021619). The ordinary pair transfer through local square-count UI is the prior result; the positive cubic reduction of the pair-plus-split–join loop and its implication supplying the entire variance hypothesis of the screened criterion are the new elements. No priority claim is made for elementary Poisson semigroup/Fejér kernel facts.

## 1. Exact reduction including the Heisenberg endpoint and repeated powers

For any unitary spectrum of size $N$, in the actual native case $U_N=e^{iN10^{-80}A_N}M_N$, put $p_m=\operatorname{Tr}U_N^m$. For a uniform angular origin $s\in[0,2\pi)$ and fixed $0<r<1$, define
\[
 P_r(s)=\sum_{m\ge1}r^m p_m e^{ims},\qquad
 G_r(s)=1+2P_r(s)/N,\qquad X_r=\Re G_r=\frac1N\sum_{j=1}^N\frac{1-r^2}{|1-r e^{i(s+\theta_j)}|^2}.                \tag{1}
\]
All sums are absolutely convergent at finite $N,r$ and $X_r\ge0$, $EX_r=1$. The physical angular convention in (1) differs from subtracting the uniform origin only by reflection. Define exactly the combined unmarked loop discrepancy from the companion,
\[
 D_{m,N}=N(|p_m|^2-m)+\Re\left(\bar p_m\sum_{k=1}^{m-1}p_k p_{m-k}\right),\quad m\ge1.                  \tag{2}
\]
Then the **single positive cubic moment identity** is
\[
 \boxed{\frac1{N^3}\sum_{m\ge1}r^{2m}D_{m,N}
          =\frac{E X_r^3-1}{6}-\frac{r^2}{N^2(1-r^2)^2}.}            \tag{3}
\]
In particular with $r=e^{-a/N}$, $a>0$ fixed, the subtracted last term tends to $1/(4a^2)$. The exact native normalized Abel combination of the signed pair and split–join is zero asymptotically iff
\[
      E X_{e^{-a/N}}^3\longrightarrow 1+\frac{3}{2a^2}.              \tag{4}
\]
There is no exclusion of any repeated/merged clock or orbit pair in (3): the series includes all exact powers and the entire split sum with its signed real part.

Proof: by orthogonality of origin harmonics, the sum on the left before normalization and before the elementary subtraction $N\sum m r^{2m}$ equals
\[
  \Re E[\bar P_r(NP_r+P_r^2)]=N E|P_r|^2+E[\Re P_r\,|P_r|^2].         \tag{5}
\]
Write $P_r=A+iB$. The upper holomorphic function $P_r$ has zero constant coefficient, hence $EP_r=EP_r^2=EP_r^3=0$. Taking real parts gives $EA^2=EB^2$ and $EA^3=3E(AB^2)$. Thus (5) equals $2N EA^2+(4/3)EA^3$. Since $X_r=1+2A/N$ and $EA=0$, expansion of its cube gives exactly $N^3(E X_r^3-1)/6$. Finally $\sum_{m\ge1}m r^{2m}=r^2/(1-r^2)^2$. Equivalently the positive normalized identity
\[
 E[(1+X_r)|G_r-1|^2]=(4/3)(E X_r^3-1)                              \tag{6}
\]
is the same calculation with $G_r-1=2P_r/N$. Every formulation keeps the coherent pair and three-clock interference *combined*. In particular (3) makes the unmarked Abel target a **positive one-point radial cubic statistic**, not an evaluation of each huge signed calendar separately.

The finite Haar benchmark is exactly
\[
           E_{\mathrm{CUE},s}X_r^3=1+\frac{6r^2}{N^2(1-r^2)^2}.       \tag{7}
\]
For verification independently of any third-correlation formula, the CUE joint labelled circle density is proportional to the squared Vandermonde. Its logarithmic derivatives off collisions are the cotangent pair drifts. For the smooth periodic equivariant wedge $f_i=p_{-m}e^{im\theta_i}-p_m e^{-im\theta_i}$, the integral of the circular divergence is zero by ordinary periodic integration by parts against that density (the product derivative extends across the collisions as a polynomial). The finite split–join computation in the preceding note gives the residual a nonzero constant times $D_{m,N}$, so $E_{\mathrm{CUE}}D_{m,N}=0$ for every $m$, including $m>N$; the exact factor is $(4\pi i/N)$ in unfolded units. Inserting into (3) gives (7). No use is made of a heuristic Gaussian trace approximation above or below Heisenberg time.

## 2. Positive Abel profile supplies the entire count-variance assumption

Suppose for some fixed $a_0>0$ we have the actual bounds
\[
 \limsup_{N\to\infty} E X_{e^{-a/N}}^3\le 1+C/a^2\quad\text{for every }a\ge a_0,                    \tag{8}
\]
where $C$ is independent of these **fixed** $a$. The equality profile (4), for all $a\ge a_0$, is more than (8) and in particular implies it. Only fixed-then-large widths are used; there is no moving-scale assertion. Then:

* A single bounded third Poisson moment at width $a_0$ gives bounded third count moments on every fixed window. Consequently intensity and ordinary pair measures are uniformly integrable under local weak convergence. It need not give third-count uniform integrability.
* The full bound (8) gives the much stronger fixed-then-large variance estimate
\[
                \limsup_{N\to\infty}\operatorname{Var}_{P_N} C_L\le C'\log(2+L)\quad(L\ge1),         \tag{9}
\]
with $C'$ independent of fixed $L$. In particular the power variance hypothesis of the screened dipole Ward theorem follows automatically from the unmarked cubic profile; it is not another assumption on the literal map.
* Hence if the actual fixed-map spectrum has (4) for all $a\ge a_0$ and its *marked/count-conditioned* screened wedge residuals of the preceding note tend to zero, then its full weak Sine₂ law follows, along the same dimension sequence, and ordinary pair uniform integrability gives the canonical statistic $V_N\to8/3$ and $J_{2,N}\to-4/3$ on the tower with the exact TRACE-2279 decomposition. One can equivalently assume (8) in place of (4) if all the screened residuals are separately evaluated. The single positive profile without the other required marked residuals is not asserted sufficient to identify the full process.

**Proof of the count moment.** For $r=e^{-a_0/N}$ and unfolded coordinate $x$ with circular distance at most one, the normalized Poisson kernel satisfies
\[
 \frac1N\frac{1-r^2}{(1-r)^2+4r\sin^2(\pi x/N)}\ge c_{a_0}>0        \tag{10}
\]
for all sufficiently large $N$. This follows immediately by multiplying numerator and denominator by $N$ and $N^2$ respectively and using $N(1-r)\to a_0$. Thus $X_r\ge c_{a_0}$ times the count in a centered unit window for the same origin. Cubing and using (8) at $a_0$ proves bounded local third counts. Cover any fixed longer interval by finitely many unit intervals and apply Minkowski in $L^3$. The third-moment bound gives square-count UI by $E[C_L^2;C_L>K]\le K^{-1}E C_L^3$. No exclusion of small gaps or multiplicities is used.

**Low band from positivity.** Since $X_r\ge0$ and $EX_r=1$,
\[
 E[(X_r-1)^2(X_r+2)]=E X_r^3-1\ge2\operatorname{Var}X_r.            \tag{11}
\]
Let $q_m=p_m/N$ and note that $\operatorname{Var}X_r=2\sum_{m\ge1}r^{2m}|q_m|^2$. Therefore for each fixed $a\ge a_0$,
\[
 \limsup_{N\to\infty}\sum_{1\le m\le N/a}|q_m|^2\le C_1/a^2.         \tag{12}
\]
Indeed on these clocks $e^{-2am/N}\ge e^{-2}$; (8) and (11) give the bound with $C_1=e^2 C/4$. The estimate is a true positive Fourier mass bound, not a termwise oscillatory ramp assumption.

**Uniform high-band bound from one fixed width.** The Fourier coefficients $b_m=|q_m|^2\ge0$ of the probability law of the angular difference of two independent uniform labels are even and nonnegative. Let $F_M(t)=\sum_{|k|<M}(1-|k|/M)e^{ikt}\ge0$ be the Fejér kernel. For every integer $l$,
\[
 \sum_{|k|<M}(1-|k|/M)b_{l+k}
   =\int e^{ilt}F_M(t)d\mu_N(t)\le\int F_Md\mu_N
   =\sum_{|k|<M}(1-|k|/M)b_k .                                     \tag{13}
\]
Here the first integral is real, using evenness; the inequality follows from absolute value and nonnegative $F_M$, and the left hand sum is nonnegative. Take $M=2N$ and note all coefficients for $|k|\le N$ are at least $1/2$. By one cubic cap at $a_0$, (11) bounds the central sum $\sum_{|k|<2N}b_k\le1+2e^{4a_0}\sum_{k\ge1}e^{-2a_0 k/N}b_k=O_{a_0,C}(1)$ for all sufficiently large $N$. Equation (13) therefore bounds *every* block of at most $N$ consecutive positive clock labels by a uniform constant, independent of how late the block is. There is no assumption of uniformity in a late-window estimate.

**Count variance dyadic decomposition.** The exact finite Parseval formula in unfolded units is
\[
 v_N(L)=\operatorname{Var}_{P_N}C_L=
 2\sum_{m\ge1}b_m\frac{\sin^2(\pi(m/N)L)}{\pi^2(m/N)^2}               \tag{14}
\]
for any fixed $L<N$ (from Fourier series of the interval indicator). Let $L>2a_0+2$ be fixed. For $0<m/N\le 1/L$ use the bound $\sin^2(\pi(m/N)L)\le\pi^2(m/N)^2 L^2$ and (12) with $a=L$. Its limsup contribution is $O(1)$. For every dyadic band $2^j/L<m/N\le2^{j+1}/L$ with $L/2^{j+1}\ge a_0$, use (12) at the fixed width $a=L/2^{j+1}$ for its total positive mass, and use $(m/N)^{-2}\le(L/2^j)^2$. The limsup contribution is $O(1)$ uniformly per band. There are $O(\log(2+L))$ bands, finite at that fixed $L$. The remaining frequencies are bounded away from zero by a constant depending only on $a_0$; partition into unit bands and sum their inverse-square weights using the uniform-in-band bound (13). This whole tail is $O_{a_0,C}(1)$ uniformly for large $N$. The finitely bounded values of $L$ not covered contribute a fixed bound by §2's local count moment. This proves (9). In particular $v_P(L)/L^2\to0$ for any weak subsequential limit $P$, and (9) is stronger than the subquadratic power bound required in the screened criterion.

For the stated canonical consequence, the preceding square-UI bound and weak Sine₂ give convergence of ordinary pair correlations on compact sets by truncating the bounded-window counts. Pair-correlation mass on strips of unit difference width is bounded uniformly in the strip center, by stationarity and Cauchy--Schwarz on the counts in two unit-size intervals. Thus test kernels with $O((1+|x|)^{-2})$ tails (in particular the inverse transform of the canonical compact piecewise quadratic tent weight) pass from compact to the full pair integral by summing those strip bounds. Equivalently use the previously registered weak-to-canonical pair transfer with local square UI. The benchmark for the stated canonical weight is $8/3$ and the actual tower's exact decomposition TRACE-2279 is $V_N=4+J_{2,N}+o(1)$, yielding the asserted signed value *conditionally*. No actual one-width cubic cap is proved by this argument.

## 3. Exact relation with one complex-conjugate resolvent wedge

The reduction (3) has an equivalent direct form in the genuine secular loop of the preceding note. Let $w=t+iy$ in the upper half-plane, $c=\pi/N$, $r=e^{-2\pi y/N}$, and write $H_N(w)=A-iB$ with $B=\pi X_r$ positive (the real shift $t$ is absorbed in origin averaging). At each label write $r_w(x_j)=a_j-i b_j$, $b_j\ge0$, and $C=\coth(2cy)$. For the global screened wedge
\[
       f_j=\bar H_N r_w(x_j)-H_N\overline{r_w(x_j)},                 \tag{15}
\]
its residual is exactly, pointwise,
\[
 \frac{{\cal W}_N(f)}{2i}=-B(|H_N|^2-\pi^2)+2c^2(C^2-1)B-c C\partial_y B.          \tag{16}
\]
To check, the closed loop of the preceding note gives $H_N^2+\pi^2$ and its conjugate, so the first wedge term is $-2iB(|H_N|^2-\pi^2)$. The cross derivative $\sum(r_w\bar r_w'-\bar r_w r_w')$ equals $4ic C\sum b_j^2-4ic^2 B$, by the cotangent product identity $|r_w|^2=2c C b_j-c^2$. Differentiation in height gives $\partial_y b_j=2c C b_j-2b_j^2$. Substituting $\sum b_j^2=c C B-\partial_y B/2$ proves (16). Since $EB=\pi$ and $E\partial_y B=0$, the origin average of (16) can use $E[B|H_N|^2]=(4/3)E B^3-\pi^3/3$, obtained by the same upper holomorphic zero-constant quadratic/cubic identity in §1. The equality $E\mathcal W_N(f)=0$ is therefore precisely (7), with the matching width. This is an exact finite global resolvent statement; applying the local Ward criterion requires its own localization/cutoffs, not just this unguarded global wedge.

Multiplying (15) by a differentiable scalar $g(B)$ gives an exact additional marked term
\[
 \frac1{2i}\sum_j(\partial_{x_j}g(B))f_j
   =2g'(B)\left[B\sum_j a_j^2 b_j-A\sum_j a_j b_j^2\right].          \tag{17}
\]
Indeed $\partial_{x_j}b_j=2a_jb_j$. These sums too close into derivatives of the same analytic field at a fixed real shift and height: put $Q_2=\sum b_j^2=c C B-B_y/2$. Since $Q_{2,y}=4c C Q_2-4\sum b_j^3$ and $Q_{2,t}=-4\sum a_j b_j^2$, (17) becomes
\[
 2g'(B)\left[B(c C Q_2-c^2 B+Q_{2,y}/4)+A Q_{2,t}/4\right].         \tag{18}
\]
Here $a_j^2=2c C b_j-c^2-b_j^2$ was used. This is a finite mixed *marked* differential residual, retaining both real and imaginary parts and height/real derivatives. Holomorphic identities alone eliminate only the special unmarked cubic above; even for scalar marks the joint mixed field is needed. General marked wedge tests are given by equations (3)–(4) of the preceding note and their cotangent product reductions. None of their asymptotic mixed native statistics is inferred just from the scalar cubic profile.

## 4. Sharp distinction from earlier soft trace-energy caps

One cubic positive cap does not follow from a logarithmic trace-prefix bound at any fixed fraction $Q/N<1$, even with a perfectly regular weak local limit. For odd $N$, start with the regular unit-spaced clock and choose $h_N=\lfloor N^\alpha\rfloor$, $1/3<\alpha<1/2$. Move $h_N$ consecutive labels into a simple cluster of diameter tending to zero at their barycenter, leaving all other labels unchanged. Periodic one-origin local weak law remains the translated unit clock: for any fixed window, the probability of observing a moved label before or after is at most twice its length times $h_N/N\to0$. For every $m$ the power trace changes by at most $2h_N$, and the regular clock has zero positive traces below $N$. Hence for any fixed $b<1$,
\[
 N^{-1}\sum_{1\le m\le bN}|p_m|^2/m\le 4h_N^2(1+\log N)/N\longrightarrow0.          \tag{19}
\]
Yet a set of origins of length bounded below in unfolded coordinates (probability $\asymp N^{-1}$) lies within unit distance of that cluster; by the positive lower bound (10), $X_r\ge c_a h_N$ there for any fixed $a>0$. Consequently $E X_r^3\ge c'_a h_N^3/N\to\infty$. This deterministic comparator is not the native spectrum. It exhibits the real extra cubic control needed by (3), which is not hidden in the already established soft pair log-energy route. Its local square-count UI can still hold, illustrating why controlling the unbounded cubic requires a genuinely higher-order positive estimate.
