# Diagonal phase concentration, finite clock certificates, and sparse eigenbasis support delocalization

**Registry:** BGS-TRACE-1301.

## Collective overlap under the diagonal phase torus {#sec:native-charge-torus-overlap}

The exact stationary gap does not by itself control a cluster of almost equal total phases. A complementary estimate concerns the distribution of the collective overlap under rotation of all eigenbasis phases, rather than any one phase cluster.

::: theorem
[]{#thm:native-charge-torus-overlap label="thm:native-charge-torus-overlap"} Use the literal zero-twist tower $N=41^n$, ordinary vectorized Hilbert--Schmidt normalization, $Q=(\operatorname{Ad}U_N)^{\otimes2}$, and $\rho(W)=(\operatorname{Ad}W)^{\otimes2}$. For the actual polynomial tight one-design loop frame with weights $p_l$ and the two fixed anchors $l_1=(7,0)$ and $l_2=(0,1)$, write $$\begin{split}
 d(X)^2&=\sum_l p_l\|\rho(W_l)X-X\|^2,\quad
 e_j(X)=\|\rho(W_{l_j})X-X\|,\\
 D(X)^2&=(d(X)^2+e_1(X)^2+e_2(X)^2)/3,\\
 R_f&=\sum_l p_l\rho(W_l),\qquad
 R=(R_f+\rho(W_{l_1})+\rho(W_{l_2}))/3 .
 \end{split}$$ Here $W_l=W_l(0)$. In an actual eigenbasis of $U_N$ let $D_\varphi$ be diagonal with entries $e^{i\varphi_i}$, and define $$F_X(\varphi)=\langle\rho(D_\varphi)X,R\rho(D_\varphi)X\rangle,
 \qquad \overline F_X=\int_{\mathbb T^N}F_X(\varphi)\,d\varphi$$ for normalized Haar measure. For each fixed positive integer $k$ and every unit $X$, $$\label{eq:native-charge-torus-moment}
 \int_{\mathbb T^N}|F_X-\overline F_X|^{2k}\,d\varphi
 \le C_k(N^{-1}+d(X)^2)^k .$$ The same estimate applies with the frame-only contraction $R_f$. For $X\perp\mathcal P_N=\operatorname{span}\{I,\mathrm{Swap}\}$, $$\label{eq:native-charge-torus-mean}
             \Re\overline F_X\le 1-c(\log N)^{-2}.$$ For $X\perp E_0=\ker(Q-I)$, the frame-only mean has modulus at most $CN^{-1/2}$.

Consequently, for sufficiently small fixed $b>0$ and unit $X\perp\mathcal P_N$, $$\label{eq:native-charge-torus-rarity}
 \Pr_\varphi\{D(\rho(D_\varphi)X)\le b/\log N\}
 \le C_k(\log N)^{4k}(N^{-1}+d(X)^2)^k.$$ If $X\perp E_0$, the corresponding frame-only probability $\Pr_\varphi\{d(\rho(D_\varphi)X)\le1\}$ is at most $C_k(N^{-1}+d(X)^2)^k$. Both probability bounds are also upper asymptotic density bounds for the physical integer clocks $t$ with the corresponding defect for $Q^tX$, at fixed $N$. No uniform onset in $N$ is asserted.
:::

::: proof
*Proof.* Decompose $X=\sum_q\sqrt{w_q}\,Y_q$ into its orthogonal exact torus charge spaces, with $w_q\ge0$, $\sum_q w_q=1$, and unit $Y_q$ whenever $w_q>0$. Charges have integral coefficients, sum zero, and at most four nonzero coordinates. The native projective phase independence identifies charge zero with $E_0$ and distinct charges with distinct eigenvalues of $Q$.

Put $P_i=\sum_{q:q_i\ne0}w_q$. If a basis vector has $q_i\ne0$, at least one of its four ordinary or conjugate legs has eigenlabel $i$. Let $H_i$ project onto this union of four coordinate events. The charge projector for $q_i\ne0$ is a subprojection of $H_i$. The one-design Choi estimate bounds the weighted average squared hit mass after $\rho(W_l)$ by $(1+\epsilon_N)/N$ on each leg, including the conjugate factors. Taking the triangle inequality in the $l$-weighted Hilbert direct sum gives $$\begin{split}
 P_i^{1/2}&\le\|H_iX\|\\
 &\le\left(\sum_l p_l\|H_i\rho(W_l)X\|^2\right)^{1/2}
          +d(X)
 \le 2\sqrt{(1+\epsilon_N)/N}+d(X).
 \end{split}$$ Thus $P_*:=\max_iP_i\le C(N^{-1}+d(X)^2)$.

For either contraction $R$ or $R_f$, define $a_{qq'}=\langle Y_q,RY_{q'}\rangle$. Its matrix is a compression of a contraction, so each row and column has squared norm at most one. With the first inner product slot conjugate-linear, $$F_X(\varphi)=\sum_{q,q'}\sqrt{w_qw_{q'}}a_{qq'}
               e^{i(q'-q)\cdot\varphi}.$$ The mean is the diagonal sum. For nonzero difference charge $\delta$, choose a coordinate $i$ with $\delta_i\ne0$. Split the coefficient $$F_\delta=\sum_{q'-q=\delta}\sqrt{w_qw_{q'}}a_{qq'}$$ into pairs with $q_i\ne0$ and the remaining pairs, for which $q'_i\ne0$. By Cauchy--Schwarz the first sum has squared modulus at most $P_i\sum w_{q'}|a_{qq'}|^2$ over its pairs. Indeed, at fixed $\delta$ each $q$ has at most one partner $q'$. The other sum is bounded by $P_i\sum w_q|a_{qq'}|^2$ in the same way. Joining the two groups costs a factor two. Summing over $\delta$ and using Parseval therefore proves $$\label{eq:native-charge-torus-variance}
 \begin{split}
 \int|F_X-\overline F_X|^2
 &=\sum_{\delta\ne0}|F_\delta|^2\\
 &\le2P_*\sum_{q,q'}(w_q+w_{q'})|a_{qq'}|^2
 \le4P_* .
 \end{split}$$

We include the dimension-independent passage to fixed higher moments. Every difference charge has at most eight nonzero coordinates, each of absolute value at most four. On one circle let $f=a+g$ be a real trigonometric polynomial of frequencies $-4,\ldots,4$, with $a=\int f$, $\int g=0$, and $s=\|g\|_2$. Orthogonality of the characters gives $\|g\|_\infty\le\sqrt8\,s$. Choose $0<\lambda_k<1$ such that $$\sum_{j=2}^{2k}{2k\choose j}
           \lambda_k^j(\sqrt8)^{j-2}\le1 .$$ After normalizing $a^2+s^2=1$, binomial expansion, zero linear mean, and $|\int g^j|\le(\sqrt8)^{j-2}s^j$ show $$\int(a+\lambda_k g)^{2k}
              \le a^{2k}+s^2\le1,$$ because $|a|^{2k-j}s^j\le s^2$ for $j\ge2$. Thus the one-coordinate multiplier fixing the mean and multiplying the nonconstant modes by $\lambda_k$ is a real $L^2$-to-$L^{2k}$ contraction on this subspace. Its tensor product has the same property: apply the one-coordinate inequalities successively and interchange the mixed $L^{2k}$ and $L^2$ norms by Minkowski's inequality. On a character the tensor multiplier is $\lambda_k$ raised to its number of nonzero coordinates. Its inverse on polynomials supported on at most eight nonconstant coordinate factors has $L^2$ norm at most $\lambda_k^{-8}$. Applying this to the real and imaginary centered parts of $F_X$, and using [\[eq:native-charge-torus-variance\]](#eq:native-charge-torus-variance){reference-type="eqref" reference="eq:native-charge-torus-variance"}, proves [\[eq:native-charge-torus-moment\]](#eq:native-charge-torus-moment){reference-type="eqref" reference="eq:native-charge-torus-moment"}.

For any normalized vector $Y$ in a nonzero charge there is a label of fixed nonzero sign. Every coordinate in its support hits this label in at least one of the two outgoing or two incoming factors, according to that sign. The same weighted one-design estimate and Cauchy--Schwarz imply $$|\langle Y,R_fY\rangle|
                 \le\sqrt{2(1+\epsilon_N)/N}.$$ The two anchor overlaps have modulus at most one. Hence the combined contraction has real overlap at most $(2+O(N^{-1/2}))/3$ on any nonzero charge. For the normalized zero-charge component of $X\perp\mathcal P_N$, the exact stationary gap gives $d+e_1+e_2\ge c/\log N$, whence $D^2\ge c'/\log^2N$. For any unit vector $Y$ we have the identity $$\Re\langle Y,RY\rangle=1-D(Y)^2/2.$$ Averaging the charge-diagonal overlaps with weights $w_q$ proves [\[eq:native-charge-torus-mean\]](#eq:native-charge-torus-mean){reference-type="eqref" reference="eq:native-charge-torus-mean"}. If $X\perp E_0$, the frame-only estimate on nonzero charges bounds its mean in absolute value by $O(N^{-1/2})$.

If $D(\rho(D_\varphi)X)\le b/\log N$, then by the last identity and [\[eq:native-charge-torus-mean\]](#eq:native-charge-torus-mean){reference-type="eqref" reference="eq:native-charge-torus-mean"}, $|F_X(\varphi)-\overline F_X|\ge c''/\log^2N$ for sufficiently small $b$. Apply Markov's inequality to [\[eq:native-charge-torus-moment\]](#eq:native-charge-torus-moment){reference-type="eqref" reference="eq:native-charge-torus-moment"}. For the frame-only mean and $d\le1$, the modulus of the discrepancy is bounded below by a fixed constant. This yields the two Haar probability bounds.

At fixed $N$ the actual projective powers of $U_N$ equidistribute on the diagonal torus modulo its common scalar. All the functions used above are invariant under this common scalar. More directly, expansion of the finite character polynomial $|F_X-\overline F_X|^{2k}$ and geometric averaging show that its physical clock mean equals its Haar mean: each nonconstant projective character has nonunit phase by actual phase independence. The same pointwise Markov majorants therefore bound the upper asymptotic densities, without any condition on the boundary of the small-defect set. ◻
:::

#### The finite-clock discrepancy.

For any $|\zeta|=1$, put $r=\|(Q-\zeta I)X\|$. The unitary telescope $\|Q^tX-\zeta^tX\|\le |t|r$ and the phase invariance and 2-Lipschitz property of $D$ give $$\label{eq:native-charge-torus-telescope}
                D(Q^tX)\le D(X)+2|t|r.$$ The same bound holds with $d$ alone. Thus $D(X)\le b/(2\log N)$ implies $D(Q^tX)\le b/\log N$ for all $|t|\le b/(4r\log N)$; if $X\perp E_0$ and $d(X)\le1/2$, then $d(Q^tX)\le1$ for all $|t|\le1/(4r)$. At $r=0$ these conclusions hold at all clocks. For sufficiently small $d$, an approximate eigenvector with small collective defects would therefore yield a long initial exceptional block despite a small asymptotic density of such clocks.

Write $\theta=(\theta_1,\ldots,\theta_N)$ for the actual eigenangles and $\omega_\delta=\delta\cdot\theta$. For positive integer $T$ the exact finite-clock identity is $$\label{eq:native-charge-torus-finite-clock}
 \frac1T\sum_{t=0}^{T-1}|F_X(t\theta)-\overline F_X|^2
 =\sum_{\delta,\delta'\ne0}F_\delta\overline{F_{\delta'}}
             \frac1T\sum_{t=0}^{T-1}
                   e^{it(\omega_\delta-\omega_{\delta'})}.$$ The diagonal is the small Haar variance, whereas an off-diagonal multiplier is bounded in modulus by $$\min\left\{1,\frac{2}
             {T|1-e^{i(\omega_\delta-\omega_{\delta'})}|}\right\}.$$ Exact phase independence excludes a zero denominator at fixed $N$, but gives no useful uniform lower bound here. In a coherent narrow charge cluster the occupied total phases can lie in an arc of width $r$; the occupied difference frequencies then lie in an arc of width $O(r)$. On clocks $T\le c/r$ these multipliers need not be small. The required additional estimate concerns the weighted off-diagonal finite-clock sum, rather than merely the nonresonance of individual characters.

## A sparse collection of physical clocks certifies collective separation {#sec:native-sparse-clock-certificate}

The diagonal-torus mean admits a finite simultaneous certificate for all tensor vectors. Its cardinality is polylogarithmic but the positions of the physical clocks are not controlled.

::: theorem
[]{#thm:native-sparse-clock-certificate label="thm:native-sparse-clock-certificate"} In the setting of Theorem [\[thm:native-charge-torus-overlap\]](#thm:native-charge-torus-overlap){reference-type="ref" reference="thm:native-charge-torus-overlap"}, let $H=I-(R+R^*)/2$. For all sufficiently large $N$ there are $K=\lceil C\log^3N\rceil$ distinct nonnegative integer clocks $t_j=t_{j,N}$ such that on $\mathcal P_N^\perp$, $$\label{eq:native-sparse-clock-certificate}
          \frac1K\sum_{j=1}^K Q^{-t_j}H Q^{t_j}
                   \ge c(\log N)^{-2} I.$$ In particular, with $T_N=\max_j t_j$, every unit $X\perp\mathcal P_N$ and $|\zeta|=1$ satisfy $$D(X)+2T_N\|(Q-\zeta I)X\|\ge c'/\log N .$$ No estimate of $T_N$ on the Heisenberg scale is claimed.
:::

::: proof
*Proof.* On $\mathcal P_N^\perp$, $0\le H\le2I$. All collective unitaries preserve this space. Theorem [\[thm:native-charge-torus-overlap\]](#thm:native-charge-torus-overlap){reference-type="ref" reference="thm:native-charge-torus-overlap"} gives the operator inequality $$\int\rho(D_\varphi)^*H\rho(D_\varphi)\,d\varphi
                   \ge \gamma_N I,\qquad
    \gamma_N=c_1(\log N)^{-2}.$$ Take independent Haar diagonal torus samples and let $H_j=\rho(D_{\varphi_j})^*H\rho(D_{\varphi_j})$. For $a=1/4$ scalar chord convexity on $[0,2]$ gives $$e^{-aH_j}\le I-c_aH_j,\qquad
 c_a=(1-e^{-2a})/2>a/2.$$ Consequently $\mathbb E e^{-aH_j}\le e^{-c_a\gamma_N}I$. The Golden--Thompson inequality (Thompson, 1965, [Theorem I](https://doi.org/10.1063/1.1704727)) and successive conditional expectation yield $$\mathbb E\operatorname{Tr} e^{-a\sum_{j=1}^K H_j}
 \le \dim(\mathcal P_N^\perp)e^{-c_aK\gamma_N}.$$ In fact, conditional on the previous samples, the trace of the exponential of their sum and $-aH_j$ is at most the trace of the product of the two exponentials, and the displayed one-sample expectation bounds this product. If $\lambda_{\min}(\sum_j H_j)\le K\gamma_N/2$, the trace on the left is at least $e^{-aK\gamma_N/2}$. The probability of that event is at most $$N^4e^{-(c_a-a/2)K\gamma_N}<1$$ for the stated $K$ and sufficiently large $C$. Choose a successful tuple. The projective nonnegative powers of $U_N$ are dense in the eigenbasis diagonal torus, and every tail of that orbit is also dense. By continuity, choose distinct nonnegative integer clocks approximating the selected samples with each conjugation error below $\gamma_N/4$. This gives [\[eq:native-sparse-clock-certificate\]](#eq:native-sparse-clock-certificate){reference-type="eqref" reference="eq:native-sparse-clock-certificate"} with $c=c_1/4$. Since $D(Y)^2=2\langle Y,HY\rangle$ for any unit $Y$, some $t_j$ has $D(Q^{t_j}X)\ge\sqrt{\gamma_N/2}$. The telescope [\[eq:native-charge-torus-telescope\]](#eq:native-charge-torus-telescope){reference-type="eqref" reference="eq:native-charge-torus-telescope"} then gives the last bound. ◻
:::

## Delocalization in the actual ordered spectral coordinates {#sec:native-sparse-spectral-support}

The large near-zero charge clusters may contain vectors with nearly uniform one-factor marginals. We show that collective almost-invariance and almost-stationarity impose an additional requirement: the vector cannot be concentrated on any linear number of ordered tensor coordinates in the actual eigenbasis.

::: lemma
[]{#lem:native-fixed-loop-transfer-cap label="lem:native-fixed-loop-transfer-cap"} Let $(u_i)_{i=1}^N$ be the eigenbasis of the actual $U_N$, and $W_l=W_l(0)$ the actual holonomy for a fixed integral winding label $l$. Write $a_l(z)=e(l\cdot h(z))$ for its continuous principal character, with $e(x)=e^{2\pi i x}$, and $m_l=\int a_l\,dm$, where $m$ is physical area on the torus. For every fixed $\eta>0$ there is an exceptional set $\mathcal B_{l,N,\eta}$ of relative size tending to zero such that every row $a$ and every column $b$ outside this set satisfy $$\label{eq:native-fixed-loop-transfer-cap}
 \max_j |(W_l)_{aj}|^2\le |m_l|^2+\eta,\qquad
 \max_j |(W_l)_{jb}|^2\le |m_l|^2+\eta .$$
:::

::: proof
*Proof.* Let $\theta_i$ denote the actual eigenangles. The spectral transfer probability for column $i$ is $$\mu_i=\sum_b |(W_l)_{bi}|^2\delta_{\theta_b-\theta_i}.$$ With the angular Fourier convention $\widehat\mu(k)=\int e^{ikx}
\,d\mu(x)$ its $k$th coefficient is exactly $$\widehat\mu_i(k)=
      \langle u_i,W_l^*U_N^k W_lU_N^{-k}u_i\rangle .$$ For each fixed integer $k$ this converges in probability over uniform $i$ to $C_l(k)=\int\overline{a_l}(a_l\circ F^{\pm k})\,dm$, with the Egorov orientation chosen consistently with $U_N$. Indeed, take a fixed finite smooth approximation of the principal character from the actual fixed-loop principal-symbol theorem. Both its uniform symbol error and the eventual operator-norm approximation error can be made arbitrarily small. Fixed-time Egorov and the Weyl product formula compare the displayed operator to the smooth symbol product with error tending to zero apart from those arbitrarily small approximation errors. Quantum ergodicity for each fixed smooth observable, obtained by mixing and logarithmic-time Egorov, gives convergence in probability of its eigenbasis diagonals to the smooth symbol mean. The mean differs arbitrarily little from $C_l(k)$ by uniform approximation, proving the claimed convergence. Mixing also gives $C_l(k)-|m_l|^2\to0$ as $|k|\to\infty$.

Use the nonnegative height-one kernel $f_H(x)=|H^{-1}\sum_{j=0}^{H-1}e^{ijx}|^2$. Every atom $\mu_i(\{y\})$ is bounded by $\int f_H(x-y)\,d\mu_i(x)$. The moment sum with the limiting coefficients $C_l(k)$ has constant-mean part $|m_l|^2 f_H(y)\le |m_l|^2$ and centered absolute error bounded uniformly in $y$ by $$\frac1H\sum_{|k|<H}|C_l(k)-|m_l|^2|\longrightarrow0.$$ Fix $H$ large enough that this error is below $\eta/2$. Then outside a set of relative size tending to zero the finitely many moments of $\mu_i$ are within $\eta/2$ of the corresponding limits. The Fourier coefficients of $f_H$ are nonnegative and sum to one, so the remaining kernel error is at most $\eta/2$, uniformly in $y$. This proves the column bound. The row bound follows by applying the same argument to $W_l^*$, whose principal character is $\overline{a_l}$, and taking the union of the two exceptional sets. ◻
:::

::: theorem
[]{#thm:native-sparse-spectral-support label="thm:native-sparse-spectral-support"} Consider any sequence of unit vectors $X_N\in\mathcal H_N^{\otimes2}\otimes
            \overline{\mathcal H_N}^{\otimes2}$ and scalars $|\zeta_N|=1$ on the actual zero-twist tower, such that $$\label{eq:native-sparse-spectral-hypothesis}
 \|(Q-\zeta_N I)X_N\|+d(X_N)+e_1(X_N)+e_2(X_N)
                         \longrightarrow0 .$$ For a set $S\subset\{1,\ldots,N\}^4$, let $P_S$ denote the orthogonal projection onto its ordered tensor coordinates in the actual eigenbasis, with the last two legs conjugated. Then for every fixed $C<\infty$, $$\label{eq:native-sparse-spectral-conclusion}
                \sup_{|S|\le CN}\|P_SX_N\|^2\longrightarrow0 .$$ This conclusion is uniform over vectors and phases satisfying any prescribed bound $\delta_N\to0$ on the left side of [\[eq:native-sparse-spectral-hypothesis\]](#eq:native-sparse-spectral-hypothesis){reference-type="eqref" reference="eq:native-sparse-spectral-hypothesis"}.
:::

::: proof
*Proof.* We use the stationary-gap argument's one-design marginal estimate, which holds without any stationarity hypothesis: for every positive one-leg contraction $A$ and unit $X$, $$\label{eq:native-sparse-spectral-marginal}
       \|A^{1/2}X\|
        \le\sqrt{(1+\epsilon_N)\operatorname{Tr}A/N}+d(X),
        \qquad\epsilon_N\longrightarrow0 .$$ The estimate is valid on every ordinary or conjugate leg. For a label set $\mathcal B$, the projection onto tuples touching $\mathcal B$ in any leg has squared mass bounded by $8(1+\epsilon_N)|\mathcal B|/N+8d(X)^2$: use the union of the four commuting coordinate projectors and square [\[eq:native-sparse-spectral-marginal\]](#eq:native-sparse-spectral-marginal){reference-type="eqref" reference="eq:native-sparse-spectral-marginal"}.

Put $r_N=\|(Q-\zeta_N I)X_N\|$. The actual covariance $W_{Bl}=U_N W_l U_N^*$ transfers the small defect of $l_2=(0,1)$ to $Bl_2=(2,3)$ with additional error $2r_N$. The identity $(1,0)=(7,0)-3(2,3)+9(0,1)$ shows that the two anchors and the transported one generate the integral winding lattice. Fixed-word multiplication and inverse comparison of the physical loops, up to a scalar and an inverse-power operator error, therefore imply $$\|\rho(W_l)X_N-X_N\|\longrightarrow0
                   \quad\text{for every fixed }l .$$ The same comparison implies $$\|\rho(W_{l_i})^*\rho(W_{l_j})
                 -\rho(W_{l_j-l_i})\|\longrightarrow0$$ for any two fixed labels; scalar phases cancel under $\rho$. No growing word length is used.

The measure $\nu=h_*m$ is nonatomic because $h$ is a homeomorphism and area is nonatomic. Its Fourier means $m_l$ satisfy the Wiener mean identity $$\begin{split}
 \frac{1}{(2R+1)^2}\sum_{|l|_\infty\le R}|m_l|^2
 =\iint \prod_{j=1}^2
       \left(\frac1{2R+1}\sum_{k=-R}^R e(k(x_j-y_j))\right)
       d\nu(x)d\nu(y)\longrightarrow0 .
 \end{split}$$ For distinct points of the torus at least one factor in the product tends to zero, the factors are bounded by one, and the diagonal has zero product measure. This proves the limit by dominated convergence. Hence for any $\eta>0$ the set of labels with $|m_l|^2\ge\eta$ has square density zero, as do its finitely many translates. Given any fixed $K$, choose distinct fixed integral labels $l'_1=0,l'_2,\ldots,l'_K$ successively outside those finite translated exceptional sets. They then satisfy $$|m_{l'_j-l'_i}|^2<\eta\quad(i\ne j).$$ This selection does not require pointwise decay of all Fourier coefficients.

First suppose every eigenlabel occurs at most a fixed integer $D_0$ times in each separate leg of $S$. Fix $K,D_0,\eta$ and the indicated labels. Apply Lemma [\[lem:native-fixed-loop-transfer-cap\]](#lem:native-fixed-loop-transfer-cap){reference-type="ref" reference="lem:native-fixed-loop-transfer-cap"} with tolerance $\eta$ to all the finitely many nonzero differences. Their exceptional row and column sets have a union $\mathcal B_N$ of size $o(N)$, independent of $S$. Remove from $S$ all tuples touching $\mathcal B_N$ to obtain $S'$. The lost squared mass is $o(1)$ uniformly in $S$, by [\[eq:native-sparse-spectral-marginal\]](#eq:native-sparse-spectral-marginal){reference-type="eqref" reference="eq:native-sparse-spectral-marginal"}.

For a difference label let $W=W_{l'_j-l'_i}$ and $T=P_{S'}\rho(W)P_{S'}$. The entries of $T$ in the surviving coordinate basis have moduli equal to products of four absolute entries of $W$. For every surviving row $s$, Holder's inequality with four factors gives $$\sum_{t\in S'}|T_{st}|
     \le\prod_{\nu=1}^4
          \left(\sum_{t\in S'}|W_{s_\nu,t_\nu}|^4\right)^{1/4}
     \le2D_0\eta .$$ Indeed, each label of each leg occurs at most $D_0$ times, and on good rows $\sum_b |W_{ab}|^4\le\max_b|W_{ab}|^2\sum_b|W_{ab}|^2
\le2\eta$. The corresponding column bound holds by the good-column estimate. Schur's test gives $\|P_{S'}\rho(W)P_{S'}\|\le2D_0\eta$ independently of $S$.

Define $P_j=\rho(W_{l'_j})P_{S'}\rho(W_{l'_j})^*$. For $i\ne j$ the fixed multiplication estimate and the last compression bound imply $\|P_iP_j\|\le2D_0\eta+o(1)$ uniformly in $S$. The synthesis map from $\bigoplus_j\operatorname{ran}P_j$ to the tensor space, $(v_j)\mapsto\sum_j v_j$, has block Gram operator with identity diagonal and off-diagonal blocks of norm at most $2D_0\eta+o(1)$. The scalar Schur bound on block norms therefore gives $$\left\|\sum_jP_j\right\|
                   \le1+(K-1)(2D_0\eta+o(1)).$$ On the other hand the fixed-loop small defects imply $\|P_jX_N\|^2=\|P_{S'}X_N\|^2+o(1)$ uniformly in $S$. Combining these estimates and restoring the removed coordinates yields $$\limsup_N\sup_{S:\,\text{multiplicity}\le D_0}\|P_SX_N\|^2
                 \le K^{-1}+2D_0\eta.$$ All labels, kernel sizes, and tolerances are fixed before taking the limit in $N$. Let $\eta\downarrow0$ and then $K\to\infty$, at fixed $D_0$, to prove vanishing mass on bounded-multiplicity supports.

For arbitrary $|S|\le CN$, a label is heavy if its multiplicity in any leg exceeds $D_0$. At most $4CN/D_0$ labels are heavy in the union. Remove all tuples touching any of them. Their squared mass is at most $32(1+\epsilon_N)C/D_0+8d(X_N)^2$ by [\[eq:native-sparse-spectral-marginal\]](#eq:native-sparse-spectral-marginal){reference-type="eqref" reference="eq:native-sparse-spectral-marginal"}. The remaining support has bounded multiplicity. Take the limit in $N$ at fixed $D_0$, and then $D_0\to\infty$. This proves [\[eq:native-sparse-spectral-conclusion\]](#eq:native-sparse-spectral-conclusion){reference-type="eqref" reference="eq:native-sparse-spectral-conclusion"}. All exceptional sets and constants depend only on $N$ and the fixed parameters, and the vector-dependent errors are controlled by the defects in [\[eq:native-sparse-spectral-hypothesis\]](#eq:native-sparse-spectral-hypothesis){reference-type="eqref" reference="eq:native-sparse-spectral-hypothesis"}. The prescribed-defect uniformity follows. ◻
:::

For a prescribed sequence $\delta_N\to0$, diagonal selection in Theorem [\[thm:native-sparse-spectral-support\]](#thm:native-sparse-spectral-support){reference-type="ref" reference="thm:native-sparse-spectral-support"} also permits some slowly diverging factors $C_N\to\infty$ in place of fixed $C$; no explicit rate follows from the fixed-label argument. In particular a near-stationary vector supported on the linearly many coordinates of a disjoint matching of near-zero quartets cannot simultaneously have vanishing frame and anchor defects. The theorem does not give a gap on an entire dense near-charge cluster, whose dimension may be much larger than linear, and it does not determine the complete unmarked canonical statistic.
