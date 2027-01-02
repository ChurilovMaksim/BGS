# The exact one-port boundary flux equals the squared closed Dyson force

Fix any **simple** deterministic circle unitary with $N\ge2$ (in particular the unheated literal $N=41^n$ tower, by FM-008). The opening is the genuine orthogonal deletion of a complex Haar unit vector. In the actual compression eigenvalue chart let $b=-N\log|\zeta|$, $D_N(d)=N^{-1}\mathbb E\#\{\zeta:b\le d\}$. An optional central Schur zero does not affect this observable. Take the positive depth derivative at zero with **$N$ fixed**. Write $\lambda_j=e^{i\theta_j}$ and $C_j=\sum_{k\ne j}\cot((\theta_k-\theta_j)/2)$. Then
\[
 \boxed{\quad D_N'(0+)
  =\frac{(N-1)(2N-1)}{3N^2}+\frac1{N^3}\sum_j C_j^2
  =\frac{(N-1)(N-2)}{3N^2}
       +\frac1{N^3}\sum_{j\ne k}\csc^2((\theta_k-\theta_j)/2).\quad}       \tag{1}
\]
The sharp minimum is attained exactly at a rotated $N$-clock. Thus this unheated passive scalar reads out the *squared deterministic closed Dyson drift*, without a curvature/differential estimate of any nonnormal eigenvalue at a multiple closed input. No dimension limit is used in the exact identity. A prior shallow radial census at fixed positive height cannot simply be differentiated at a limiting boundary.

## 1. Which actual resonances contribute, including joint angular mark

The joint Haar weights are Dirichlet$(1,\dots,1)$. Fix one coordinate $j$, let $x=w_j$ and let $v_k=w_k/(1-x)$, $k\ne j$. The vector $v$ is uniform on the $(N-2)$-simplex independently of $x$ with density $(N-1)(1-x)^{N-2}$ for $x$. In the eigenvalue chart the cofactor polynomial of the actual compression is $\sum_\ell w_\ell\prod_{m\ne\ell}(z-\lambda_m)$, so near $\lambda_j$ its zero equation is exactly
\[
 x+(1-x)(z-\lambda_j)A_j(z)=0,\qquad
 A_j(z)=\sum_{k\ne j}v_k/(z-\lambda_k).
\]
Here $\lambda_j A_j(\lambda_j)=(1+iK_j(v))/2$, where $K_j(v)=\sum_{k\ne j}v_k\cot((\theta_k-\theta_j)/2)$ is real. In particular $|\lambda_j A_j(\lambda_j)|\ge1/2$ uniformly, even on the closed spectator simplex. At fixed simple spectrum choose small disjoint disks about its sites. The analytic expression and derivatives of $A_j$ are uniformly bounded there over $v$. Shrink these disks (depending on this spectrum) so that $|A_j|\ge1/4$. For small positive $x$, Rouché at the fixed circle gives a unique near-site root. It has a uniform Taylor expansion in $x$ over the whole simplex:
\[
 \zeta_j/\lambda_j=1-\frac{2x}{1+iK_j}+O_U(x^2),\quad
 b_j=\frac{2Nx}{1+K_j^2}+O_U(x^2),\quad
 \frac{N(\arg\zeta_j-\theta_j)}{b_j}=K_j+O_U(x).                        \tag{2}
\]
The last angular difference is in the local oriented chart. The errors (and the derivative of the first remainder) are uniform at fixed $U$, by a uniform small complex disk for $x$ and Cauchy's bounds; $|K_j|$ is bounded with the same scope. The positive leading derivative of $b_j$ is separated from zero at this fixed spectrum, so the boundary cutoff $b_j\le d$ for small $d$ is exactly $0\le x\le d(1+K_j^2)/(2N)+O_U(d^2)$.

No further pole contributes as $d\downarrow0$. Otherwise take a converging subsequence of weight vectors in the closed simplex and boundary limiting compression eigenvalues. The compression of a unitary can have a unimodular eigenvalue only in an original eigendirection orthogonal to the port: equality in the projection contraction forces $Uu=\lambda u$. Equivalently, on the face the cofactor polynomial factors off precisely the zero-weight simple closed labels, and its remaining positive-site block has no boundary eigenvalue. Thus the near-boundary poles must tend to some $\lambda_j$ with $w_j\to0$, already counted. Within the disk about each such site the unique branch just proved works even when several distinct weights tend to zero; expectations sum the actual distinct poles and do not subtract a duplicate event. This argument is NOT a uniform lower bound on the away-from-zero depth for moving $N$.

More precisely, for a bounded continuous test $h(\theta,u,v)$ and the nearest closed angular parent of each pole near the boundary,
\[
 \lim_{d\downarrow0}\frac1{Nd}\mathbb E
  \sum_{b\le d} h\!\left(\theta_{\rm parent},b/d,
                  N(\arg\zeta-\theta_{\rm parent})/b\right)
 =
 \frac{N-1}{2N^2}\sum_j
  \mathbb E_v (1+K_j(v)^2)\int_0^1 h(\theta_j,u,K_j(v))\,du.             \tag{3}
\]
Use the independent marginal density of $x$ and the monotone change $b_j/d=u$ in (2), or scaled dominated convergence with the uniform cutoff. Thus, conditionally on the parent, the microscopic normal mark is uniform on $[0,1]$ and the tangential-to-normal slope has the **$1+K_j^2$ biased** Dirichlet mean law, not its unbiased law. This also fixes the angular orientation/sign convention.

## 2. Integrate the exact face; algebraic force square and sharpness

For $m=N-1$, the standard simplex integral gives $\mathbb E v_kv_l=(1+{\bf1}_{k=l})/[m(m+1)]$, also for $m=1$. Hence $\mathbb E K_j^2=[C_j^2+\sum_{k\ne j}c_{jk}^2]/[N(N-1)]$, $c_{jk}=\cot((\theta_k-\theta_j)/2)$. For every unordered triple $i,j,k$, $c_{ij}c_{jk}+c_{jk}c_{ki}+c_{ki}c_{ij}=1$ by the sine addition formula on a three-edge angular cycle; the products with a common initial label enter with the opposite sign. Therefore
\[
 \sum_j C_j^2=\sum_{j\ne k}c_{jk}^2-2{N\choose3},\qquad
 \sum_{j\ne k}\csc^2((\theta_k-\theta_j)/2)
           =N(N^2-1)/3+\sum_j C_j^2 .
\]
Substitute into (3) at $h=1$ to obtain (1). For equality in the minimum all $C_j=0$. Let $p(z)=\prod_k(z-\lambda_k)$; the cot identity says $\lambda_j p''(\lambda_j)=(N-1)p'(\lambda_j)$ at every root. The polynomial $z p''-(N-1)p'$ has degree less than $N$ and therefore vanishes identically; coefficient comparison leaves $p(z)=z^N-c$, $|c|=1$. Conversely a clock has canceling opposite cotangent contributions. For $N=2$ this gives $D_2'(0+)=\tfrac14\csc^2((\theta_2-\theta_1)/2)$ as independently follows by uniform interpolation along the chord. The inverse-square energy/force trigonometric identity is classical in form; the identification with the genuine rank-one open boundary flux and its marked law (3) is the result here.

## 3. What one positive native flux bound would buy

Assume only $\limsup_N D_N'(0+)<\infty$ on a simple unheated sequence. By (1), the mean inverse-square energy is bounded there. Since $\csc^2(g/(2N))\ge4N^2/g^2$ for a positive adjacent radian-unfolded gap $g=N(\theta_{j+1}-\theta_j)$, its empirical small-gap fraction obeys $F_N(s)\le C s^2$, uniformly in the tail. The finite two-sided square-gap census then yields $\lim_{d\downarrow0}\limsup_N D_N(d)=0$. This last limit controls the no-loss/complete-late-absorption condition of Neumann d67a6082, NOT its independent conditional odd-phase symmetry.

The very same scalar bound also controls unheated **third moments** in every fixed window. In the radian-unfolded circle of length $2\pi N$ partition using a uniform common translated origin into $N$ bins of length $2\pi$. For a bin of count $r\ge2$ the $r-1$ internal successive positive gaps $g_i$ satisfy $\sum g_i\le2\pi$ and by convexity
\[
   \sum_{\rm internal}g_i^{-2}\ge (r-1)^3/(2\pi)^2 .
\]
Different bins charge disjoint physical adjacent pairs. By (1), $N^{-1}\sum_jg_j^{-2}\le C(1+D'_N(0+))$. Summing over the bins, averaging the common origin and treating $r=0,1$ separately yields $\mathbb E_X r^3\le C(1+D'_N(0+))$. Finite coverings prove the same bounded-moment conclusion at any fixed window length. Thus original second-count powers are uniformly integrable. Bounded third moments do NOT imply third-power UI, nor are they necessary for the weak Sine limit. It follows that if this native flux is bounded **and** the actual independent conditional odd-fiber criterion in d67a6082 holds on all sublimits, the weak unheated law follows by the prior bead-uniqueness theorem and the original canonical pair value $8/3$ (with signed $-4/3$ on the tower) follows by the established pair-UI bridge. The native flux bound is not established by this identity; a single exceptionally close pair can make it diverge. The clock actually minimizes the flux but fails the odd-phase requirement. In particular there is no claim of unheated Sine from flux minimization or from absence of pileup by itself.
