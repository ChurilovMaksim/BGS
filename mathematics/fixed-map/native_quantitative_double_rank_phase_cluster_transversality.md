# Doubled effective phase-cluster response and isolated-cluster transversality

**Registry:** BGS-TRACE-1420.

# Effective doubled rank of spectral-cluster phase response {#sec:double-rank-phase-cluster}

Let $M$ be a unitary $N\times N$ matrix with $p=\max_{xy}|M_{xy}|^2$, and $U=D(z)M$ for arbitrary diagonal unitary $D(z)$. Let $P$ be its spectral projection onto an angular arc of radius $0\le\delta\le1$ centered at $\lambda$, with rank $k$. Consider the real linear map $${\cal L}_P(h)=P\operatorname{diag}(h)P,\qquad h\in\mathbb R^N,$$ from the Euclidean norm to the ordinary Hilbert--Schmidt norm on Hermitian operators. Its Gram matrix is $G_{xy}=|P_{xy}|^2$, real positive semidefinite. There is a numerical $C$ such that $G$ has at least $$2k-CN(\delta^2+p^{1/12})
 \quad\text{eigenvalues }\ge p^{1/6}. \tag{1}$$ More sharply, let $\alpha=k/N>0$ and $b=\sqrt p/\alpha\le1$. Then $G$ has at least $$[2-C(\delta^2+b^{1/5})]k
 \quad\text{eigenvalues }\ge\alpha^2 b^{2/5}. \tag{2}$$ A nonpositive lower count is vacuous. In particular the effective dimension doubles asymptotically whenever $k\gg N\sqrt p$ and $\delta\to0$; the corresponding singular threshold for the phase-response map in (2) is $\alpha b^{1/5}$. These statements are uniform in the phase vector and center. They use the entry cap but no stochastic mixing or semiclassical hypothesis.

#### Proof by leverage truncation.

Put $d_x=P_{xx}$. For a coordinate set $B$ let $P_B,U_B$ denote the principal compressions. The spectral arc gives, for every vector $x$ supported in $B$, $$\operatorname{Re}\langle x,\overline\lambda Ux\rangle
 \ge (1+\cos\delta)\langle x,Px\rangle-\|x\|^2.$$ Consequently $$0\le P_B\le \frac{1+\|U_B\|}{1+\cos\delta}I_B,\qquad
 \|U_B\|\le\min(1,|B|\sqrt p). \tag{3}$$ For a threshold $\eta>0$, restrict to $I=\{x:d_x\ge\eta\}$ and set $Q_{xy}=|P_{xy}|^2/\sqrt{d_xd_y}$ on $I$. Then $Q\ge0$, $\operatorname{Tr}Q\ge k-N\eta$, and $\|Q\|\le1$: the latter is the weighted Schur bound with weights $\sqrt{d_x}$, since $\sum_y|P_{xy}|^2=d_x$.

First split $Q=Q_{\rm lg}+Q_{\rm sm}$ according as $|P_{xy}|\ge\epsilon$ or not. The set $B_x$ of such large indices together with $x$ has cardinality at most $1+\epsilon^{-2}$. By (3), $$\sum_{y\ {\rm large}}|P_{xy}|^2
 \le (P_{B_x}^2)_{xx}\le\|P_{B_x}\|d_x\le a\,d_x,
 \quad a\le\tfrac12+C(\delta^2+\epsilon^{-2}\sqrt p).$$ The same weighted Schur bound implies $\|Q_{\rm lg}\|\le a$. It need not be positive semidefinite. Moreover $$\|Q_{\rm sm}\|_{\rm F}^2
 \le \epsilon^2\eta^{-2}\sum_{xy}|P_{xy}|^2
 \le N\epsilon^2\eta^{-2}.$$ If orthonormal eigenvectors of $Q$ have eigenvalues exceeding $a+s$, their expectations of $Q_{\rm sm}$ exceed $s$. Cauchy--Schwarz and summation bound their number by $N\epsilon^2/(\eta^2s^2)$. Hence, with $r$ eigenvalues of $Q$ at least $t$, $$k-N\eta\le r(a+s)+Nt+N\epsilon^2/(\eta^2s^2).
 \tag{4}$$ Choose $\epsilon=p^{5/24}$ and $\eta=s=t=p^{1/12}$, giving the count in (1). The congruence $G_I=\operatorname{diag}(\sqrt{d_x})Q
        \operatorname{diag}(\sqrt{d_x})$ and minmax transfer the threshold $t$ to $\eta t$; compression interlacing transfers it from $G_I$ to $G$.

For (2), redefine the large entries on $I$ by $|P_{xy}|^2\ge\epsilon d_xd_y$. Since each such $y$ has $d_y\ge\eta$, at most $1/(\epsilon\eta)$ of them occur in a row. The argument above now uses $$a\le\tfrac12+C(\delta^2+\sqrt p/(\epsilon\eta)),\qquad
 \|Q_{\rm sm}\|_{\rm F}^2\le\epsilon\sum_{xy}|P_{xy}|^2=\epsilon k.$$ Thus (4) sharpens to $k-N\eta\le r(a+s)+Nt+\epsilon k/s^2$. Take $\eta=t=\alpha b^{1/5}$, $s=b^{1/5}$, and $\epsilon=b^{3/5}$. All relative errors in this bound are $O(\delta^2+b^{1/5})$, and the transferred threshold is $\eta t=\alpha^2 b^{2/5}$, proving (2). All thresholds may be restricted to sufficiently small $p$ or $b$, since the count is otherwise vacuous after increasing the numerical constant.

#### An exact local multiplicity implication.

At a phase point with a rank-$k$ eigenvalue centered at $\lambda$, continue the separated projection analytically, identify it with its base range by a normalized analytic isometric frame, and take its relative Hermitian logarithm. At this scalar compression the logarithm differential is precisely ${\cal L}_P$, as also proved below. The zero set forcing all $k$ eigenvalues to remain exactly $\lambda$ is therefore locally contained in a real-analytic submanifold of codimension at least the effective-rank count in (1) or (2), by the implicit function theorem on that many independent coordinate functionals. A variable common center loses at most one dimension. The following quantitative version makes the chart size and the local probability estimate explicit.

## Nonlinear whole-cluster small-ball estimate

Suppose the base $U$ has a cluster of $k$ eigenangles within $[-\delta,\delta]$ relative to $\lambda$, where $0\le\delta\le1/4$, and all other eigenangles lie outside $(-\delta-g,\delta+g)$ for $0<g\le1/4$. Let $r\ge1$ be an integer effective-rank count from (1) or (2) and $s_0$ its respective singular threshold $p^{1/12}$ or $\alpha b^{1/5}$. Take $h_x$ independent centered real Gaussians of variance $\sigma^2$ and $U(h)=e^{i\operatorname{diag}(h)}U$. There is an absolute $c>0$ such that the cluster continues on the cube $\|h\|_\infty\le a=cg^4s_0$, and $$\mathbb P\left\{\begin{array}{l}
       \text{all continued \(k\) eigenangles are within \(R\) of
       \(\lambda\)},\\ \|h\|_\infty\le a
       \end{array}\right\}
 \le \min\left(1,
      \left[\frac{C\sqrt{k/r}\,R}{\sigma s_0}\right]^r\right).
 \tag{5}$$ Adding $2N\exp(-a^2/(2\sigma^2))$ bounds the unrestricted experiment, regardless of how the event is defined outside the continuation cube. A common center allowed to vary within the logarithm branch replaces $r$ by $r-1$, if positive.

#### Uniform analytic chart.

Rotate the center to one. Use the positively oriented boundary of the annular sector with radii $1\pm g/8$ and angles $\pm(\delta+g/4)$ as a separating contour. Its length is bounded and its distance from the base spectrum is $\ge c_1g$. For real $h$ with $\|h\|_\infty\le c_2g^2$, the perturbation has operator norm $\le\|h\|_\infty$. The contour resolvent is bounded by $C/g$ by the Neumann identity applied to the normal base resolvent. Let $P(h)$ be the Riesz projection, orthogonal of rank $k$. Resolvent differentiation gives, for real directions $u,v$, $$\begin{split}
 \|D P(h)[u]\|_{\rm op}&\le Cg^{-2}\|u\|_\infty,\\
 \|D P(h)[v]\|_{\rm F}&\le Cg^{-2}\|v\|_2,\\
 \|D^2P(h)[u,v]\|_{\rm F}&\le
                Cg^{-3}\|u\|_\infty\|v\|_2 .
 \end{split} \tag{6}$$ Indeed the first unitary derivative is $i\operatorname{diag}(u)U(h)$, bounded in operator norm by $\|u\|_\infty$ or, in direction $v$, in Frobenius norm by $\|v\|_2$. The mixed derivative is bounded in Frobenius norm by $\|u\|_\infty\|v\|_2$. A first resolvent derivative inserts one between two resolvents; the mixed derivative inserts either two between three resolvents or one mixed derivative. Integration over the bounded-length contour and ideal-norm inequalities prove (6). The first estimate ensures $\|P(h)-P(0)\|\le1/4$ for a sufficiently small $c_2$.

Choose an isometry $V_0$ onto the base range and write $A(h)=V_0^*P(h)V_0$. The normalized frame $$V(h)=P(h)V_0 A(h)^{-1/2}$$ is isometric onto $P(h)$, and $A(h)$ has spectrum in $[3/4,5/4]$. The integral representation $$A^{-1/2}=\frac1\pi\int_0^\infty t^{-1/2}(A+tI)^{-1}\,dt$$ gives dimension-independent first and mixed derivative bounds for the inverse square root, using one differentiated factor in Frobenius norm and the other in operator norm. All resulting integrals with denominators $(3/4+t)^j$, $j=1,2,3$, are finite. Thus the first operator and Frobenius derivatives of $V$ are bounded respectively by $Cg^{-2}\|u\|_\infty$ and $Cg^{-2}\|v\|_2$; the mixed Frobenius derivative by $Cg^{-4}\|u\|_\infty\|v\|_2$.

The relative compressed unitary $B(h)=\overline\lambda V(h)^*U(h)V(h)$ satisfies the same derivative bounds by the product rule. Its eigenvalues are within angles $\pm(\delta+g/4)$; hence $\|B(h)-I\|<1/2$. The Hermitian logarithm $H(h)=-i\log B(h)$ is given by the convergent power series at $I$. Differentiated series, with the same ideal-norm bounds, give $$\|D^2H(h)[u,v]\|_{\rm F}
          \le Cg^{-4}\|u\|_\infty\|v\|_2. \tag{7}$$ All constants are independent of the dimension, since denominators are bounded away from zero and the remaining power-series factors are summable.

At zero, $P DP P=0$ follows from differentiation of $P^2=P$. The first frame derivative therefore lies in the perpendicular complement of the base range. Its two terms in the compression derivative vanish because the base unitary preserves that range and its complement. Writing $L(h)=V_0^*\operatorname{diag}(h)V_0$, we obtain $DB(0)[h]=iL(h)B(0)$. In an eigenbasis of $B(0)$ with eigenvalues $e^{i\theta_j}$, the analytic logarithm divided difference gives $$(DH(0)[h])_{ij}=
 \frac{\theta_i-\theta_j}{2\sin((\theta_i-\theta_j)/2)}
        e^{-i(\theta_i-\theta_j)/2}L(h)_{ij},$$ with continuous value one when $\theta_i=\theta_j$. Every multiplier has modulus at least one. Thus $DH(0)$ has at least $r$ singular values $\ge s_0$.

#### Gaussian sections of the chart.

Let $E\subseteq\mathbb R^N$ be spanned by the corresponding $r$ orthonormal right singular vectors and $F$ by their left singular vectors. Integration of (7) from zero gives on the cube $$\|DH(h)-DH(0)\|_{\ell^2\to{\rm HS}}
       \le Cg^{-4}\|h\|_\infty\le s_0/2 .$$ For fixed $v\in E^\perp$, the admissible $u\in E$ with $u+v$ in the cube form a convex set. The projected map $u\mapsto\Pi_FH(u+v)$ has derivative within $s_0/2$ of the fixed invertible linear map $DH(0)|_E:E\to F$. Integrating their difference along segments shows $$\|\Pi_F H(u+v)-\Pi_F H(u'+v)\|_{\rm F}
          \ge (s_0/2)\|u-u'\|_2 .$$ In particular the map is injective on the slice and its Jacobian absolute determinant on the interior is at least $(s_0/2)^r$. The change-of-variables theorem bounds the $r$-dimensional volume of the preimage of a ball of radius $\sqrt{k}R$ by $(2/s_0)^r$ times that ball's volume. A lower-dimensional boundary slice has zero Lebesgue measure. The Gaussian splits independently over $E,E^\perp$; its conditional density on $E$ is at most $(2\pi\sigma^2)^{-r/2}$. The spectral event forces $\|H(h)\|_{\rm F}\le\sqrt{k}R$. Combining the Gaussian density bound, the $r$-ball volume bound $(C\sqrt{k/r}R)^r$, and the inverse Jacobian proves (5). The Gaussian cube-complement probability follows by the one-dimensional tail and union bound.

If the center may vary, first project the Hermitian output onto its traceless subspace. Removing this one-dimensional output decreases the count of singular values above $s_0$ by at most one, by minmax for the rank-one Gram subtraction. A common interval of radius $R$ in the branch implies the traceless Hilbert--Schmidt norm bound $\sqrt{k}R$. The same argument therefore gives the claimed modification.

This is a dimension-uniform local small-ball estimate for the *entire isolated cluster*, not for an arbitrary subset of a larger cluster. Its gap and cube conditions must be retained. It does not assert a global inverse determinant bound, a microscopic angular-count estimate at the physical pin, or the unmarked Heisenberg limit.

## Global phase volume for an isolated narrow cluster

Let the diagonal phases be independent Haar variables, and fix $0<G\le1/4$, $0<R\le G/8$. Denote by $E_{k,R,G}(\lambda)$ the event that precisely $k$ eigenangles lie within angular radius $R$ of $\lambda$ and all others have angular distance at least $G$ from $\lambda$. Use the parameters $\delta=g=G/4$ in the preceding theorem, with effective count $r\ge1$ and singular threshold $s_0$. Then $$\mathbb P_{\rm Haar}(E_{k,R,G}(\lambda))
 \le \min\left(1,2
       \left[\frac{C\sqrt{k/r}\,R\sqrt{\log(2N)}}
                    {G^4s_0^2}\right]^r\right).
 \tag{8}$$ For existence of such a cluster at some center, $r\ge2$, the corresponding bound is $$\mathbb P_{\rm Haar}\{\exists\lambda:E_{k,R,G}(\lambda)\}
 \le \min\left(1,\frac{C}{G}
       \left[\frac{C\sqrt{k/(r-1)}\,R\sqrt{\log(2N)}}
                    {G^4s_0^2}\right]^{r-1}\right).
 \tag{9}$$

To prove this, start from an independent Haar diagonal $D_0$. Use the Gaussian phase noise of the chart, conditioned on $\|h\|_\infty\le a=c(G/4)^4s_0$, with $\sigma=a/\sqrt{4\log(2N)}$. The conditioning probability is at least one half by the Gaussian maximum bound. The translated diagonal $D_1=e^{i\operatorname{diag}(h)}D_0$ is Haar by translation invariance, whatever the conditioned independent noise law. Choose $c$ so $a\le G/16$.

The spectra at the endpoints of the unitary path $e^{it\operatorname{diag}(h)}D_0M$ admit a continuous angle matching with displacement at most $\|h\|_\infty$. Indeed local analytic Hermitian logarithms allow angle branches whose slopes at simple angles are diagonal expectations of $\operatorname{diag}(h)$; at degeneracy the slopes are those of the compressed generator. In either case their absolute values are bounded by $\|h\|_\infty$. Thus, if $D_1M$ realizes $E_{k,R,G}(\lambda)$, the base $D_0M$ has exactly $k$ angles within radius $G/4$ and all remaining angles outside radius $G/2$: $R+a<G/4$ and $G-a>G/2$. The continued base cluster is exactly the $k$ target angles.

For any fixed base satisfying those requirements, apply (5) to the target event intersected with the noise cube; conditioning costs at most two. If the base fails those requirements the event is impossible. Integrating over Haar $D_0$ and inserting $\sigma$ proves (8). For a variable center, choose an angular grid of spacing at most $G/16$, with at most $C/G$ points. The closest grid center differs from the target center by at most $G/32$. The same base requirements hold at that grid center, with the additional center error included. The target interval fits in the associated single logarithm branch, so the traceless version of (5) applies, losing at most one effective rank. A union over the grid proves (9).

One limited radial determinant consequence makes the scope precise. Set $R=1-\rho\le G/8$, $\rho\ge1/2$, and fix center one. For every point of $E_{k,R,G}(1)$, the $k$ near factors in $\det(I-\rho D M)$ have modulus at least $1-\rho$ and the other factors modulus at least $cG$, by $|1-\rho e^{i\theta}|^2=(1-\rho)^2+4\rho\sin^2(\theta/2)$. Thus $$\begin{split}
 &\mathbb E_{\rm Haar}\left[|\det(I-\rho D M)|^{-2};
                        E_{k,1-\rho,G}(1)\right]\\
 &\qquad\le
  2(cG)^{-2(N-k)}(1-\rho)^{-2k}
   \left[\frac{C\sqrt{k/r}\,(1-\rho)\sqrt{\log(2N)}}
                       {G^4s_0^2}\right]^r .
 \end{split}$$ This controls the radial power $2k-r$ on the isolated complete collapse, with explicit prefactors. The empty collar must be retained. Configurations in which different groups approach the same angular point at nested scales, and the resulting full inverse determinant integral, are not covered by this argument. Independent diagonal-phase averaging is not the noiseless physical pin.
