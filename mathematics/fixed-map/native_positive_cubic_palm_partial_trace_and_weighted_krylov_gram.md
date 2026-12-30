# The actual cubic Ward excess is a sum of positive ordinary partial-trace and time-Krylov Gram defects

**Scope.** Exact identities for the original unchanged $U_N=e^{iN10^{-80}A_N}M_N$ (indeed every spectrum, multiplicities allowed), and an equivalent positive single one-body observable for the large-width cubic bound in the combined Ward companion `native_combined_ward_positive_cubic_poisson_and_log_variance.md`. This is not a bound for that actual observable. No auxiliary ensemble, random spectral eigenvector basis, or control of a signed split calendar is used. It goes beyond replacing the signed split--join by one positive cubic moment: that cubic excess itself splits into a sum of **four nonnegative native terms**, and its boundedness/large-width decay is equivalent to an ordinary $N\times N$ partial-trace Hilbert--Schmidt excess, rather than a three-body coherent signed trace.

## 1. Statement

For $U$ unitary of dimension N with eigenvalues $e^{i\theta_j}$, $0<r<1$, put $q=r^2$ and let $P_r(x)=(1-r^2)/|1-r e^{ix}|^2$. The sole uniform angular origin $s$ gives
\[
 X_r(s)=N^{-1}\sum_j P_r(s+\theta_j),\qquad u_m=N^{-1}\operatorname{Tr}U^m.
\]
Set $K_{ij}=N^{-1}P_q(\theta_i-\theta_j)$, a real entrywise nonnegative symmetric PSD matrix. Define the actual positive operator
\[
 C_q=N^{-1}\operatorname{Tr}_{\bar{\mathbb C^N}}\!\left[(1-q^2)(I-q\operatorname{Ad} U)^{-1}(I-q\operatorname{Ad} U)^{-*}\right] ,        \tag{1}
\]
where under vectorization $\operatorname{Ad} U$ is $U\otimes\bar U$ and the partial trace is the ordinary (unnormalized) trace over the second physical factor. Its eigenvalues in the actual basis are precisely $h_i=\sum_j K_{ij}$; hence $\|C_q\|_{2,N}^2=N^{-1}\mathbf1^T K^2\mathbf1$ for normalized Hilbert--Schmidt norm. Let the infinite **weighted time-Krylov Gram** on $\ell^2(\mathbb Z)$ and its diagonal be
\[
 G_{ml}=q^{(|m|+|l|)/2}u_{l-m},\qquad D_{mm}=q^{|m|},\qquad R=G-D.
\]
$G$ is PSD trace class of rank at most N, its nonzero eigenvalues are those of $K$, and $R$ is selfadjoint trace class with zero diagonal. Define the two positive scalar factors
\[
 A(q)=\frac{3q}{(1+q)^2},\qquad b(q)=\frac{(1-q)(q^2+q+1)}{(1+q)^3}.       \tag{2}
\]
Then the exact identities are
\[
 E_s X_r^3=A(q)\|C_q\|_{2,N}^2+b(q)\operatorname{Tr}K^3,              \tag{3}
\]
\[
\boxed{\begin{split}
 E_s X_r^3-1={}&A(q)\left(4\sum_{m\ge1} q^m|u_m|^2+\|C_q-I\|_{2,N}^2\right)\\
 &+b(q)\left(2\|D^{1/2}R\|_{\rm HS}^2+\|G^{1/2}R\|_{\rm HS}^2\right).
\end{split}}                                                           \tag{4}
\]
The final two HS norms on the time-index Hilbert space are ordinary, not normalized. Every term in (4) is nonnegative. The first of those two is also a purely quadratic explicit native clock statistic:
\[
 \|D^{1/2}R\|_{\rm HS}^2=2\sum_{h\ge1} W_q(h)|u_h|^2,\quad
 W_q(h)=\frac{(1+q+q^2+q^3)q^h-(q+q^2)q^{2h}}{1-q^3}.                \tag{5}
\]
There is a dimension- and radius-free exact comparison of excesses,
\[
 \boxed{\quad \|C_q\|_{2,N}^2-1\ \le\ E_s X_r^3-1\ \le\ 64(\|C_q\|_{2,N}^2-1).\quad}       \tag{6}
\]
In particular at the *actual* Planck radius $q=e^{-2a/N}$, the full fixed-then-large positive cubic bound $\limsup_N E X_{e^{-a/N}}^3\le1+C/a^2$ for every fixed $a\ge a_0$ of the screened Ward criterion is equivalent, up to absolute constants, to the single actual ordinary partial-trace estimate
\[
 \limsup_N\Big(\|C_{e^{-2a/N}}\|_{2,N}^2-1\Big)\le C'/a^2\qquad(a\ge a_0).       \tag{7}
\]
This would supply the logarithmic count-variance and bounded third-count compactness inputs of the screened theorem. No such estimate is established here; equality of the cubic benchmark and the other marked Ward residuals are separate problems. In (3), $A(e^{-2a/N})\to3/4$ and $N b(e^{-2a/N})\to3a/4$ for each fixed $a>0$, so the exact combined Abel target is evaluation of these two positive terms with their actual weights, not evaluation of either in isolation.

## 2. Positive pointwise three-Poisson kernel identity

For three angles $a,b,c$ let $x=a-b,y=b-c,z=c-a$, and $L_x=1-2q\cos x+q^2$ etc. We first prove the exact **pointwise positive decomposition of the origin integral**
\[
 \begin{split}
 E_s[P_r(s+a)P_r(s+b)P_r(s+c)]={}&\frac{q}{(1+q)^2}\left[P_q(x)P_q(y)+P_q(y)P_q(z)+P_q(z)P_q(x)\right]\\
 &+b(q) P_q(x)P_q(y)P_q(z).                                           \tag{8}
 \end{split}
\]
All Fourier series are absolutely convergent at these fixed finite radii. The zero-frequency assignments in the product give one constant plus the three nonconstant two-factor correlations. For any assignment with every frequency nonzero, precisely one is of opposite sign to the other two. When the lone negative frequency sits on the third label and the positive two are $k,l\ge1$, the product of Fourier radial weights is $r^{2(k+l)}=q^{k+l}$. The coherent sum is $S_q(a-c)S_q(b-c)$ where $S_q(t)=\sum_{m\ge1}q^m e^{imt}=qe^{it}/(1-qe^{it})$; the other two choices of anchor and conjugate assignments exhaust all nonzero cases. Write $H_q(t)=2q\sin(t)/L_t$ (odd real) and $2S_q=P_q-1+iH_q$. Combining the three pair terms and the three anchor products, the integral is exactly
\[
 \tfrac12\left[\sum_{\{d,e\}\subset\{x,y,z\}}\big(P_q(d)P_q(e)+H_q(d)H_q(e)\big)-1\right].       \tag{9}
\]
The three plus signs on the H products in (9) result because the two differences from a common anchor have opposite cyclic orientations, with H odd. This sign is checked before any rearrangement; (9) is not yet a positivity argument.

To remove H, let $s_1=\cos x+\cos y+\cos z$, $s_2=\cos x\cos y+\cos y\cos z+\cos z\cos x$, $s_3=\cos x\cos y\cos z$, and $d_0=1+q^2$. Since $x+y+z=0$, elementary cosine addition gives
\[
 \sum_{\rm cyc}\sin x\sin y=s_2-s_1,\quad
 \sum_{\rm cyc}\sin x\sin y\cos z=s_3-1.
\]
For the second use $\sin x\sin y=\cos x\cos y-\cos z$ and $\cos^2x+\cos^2y+\cos^2z=1+2s_3$. With common positive denominator $L_xL_yL_z$, the numerator of (9) is therefore
\[
 \tfrac12\big[(1-q^2)^2(3d_0-2qs_1)+4q^2(d_0(s_2-s_1)-2q(s_3-1))
                  -(d_0^3-2q d_0^2s_1+4q^2 d_0s_2-8q^3s_3)\big].
\]
Here $s_2,s_3$ cancel identically. The remaining polynomial factors as
\[
 (1-q)^2\left[q(L_x+L_y+L_z)+(1-q)^2(q^2+q+1)\right].
\]
Dividing by the common denominator proves exactly (8), using $1-q^2=(1-q)(1+q)$. Coinciding labels require no limiting treatment because all radii are strictly interior and $L>0$. Summing over the N³ ordered triples divided by N³ proves (3): the three double-kernel terms each sum to $N^{-1}\mathbf1^TK^2\mathbf1$ and the triangle to $\operatorname{Tr}K^3$. Formula (1) for the actual partial trace follows directly from the original eigenvector basis; it is independent of basis choice inside a repeated phase.

## 3. Exact nonnegative excess decomposition and quadratic clock weights

Let $V$ be the Hilbert--Schmidt matrix from $\ell^2(\mathbb Z)$ to $\mathbb C^N$ with $V_{jm}=q^{|m|/2}e^{im\theta_j}/\sqrt N$. Then $VV^*=K$ and $V^*V=G$ exactly. All subsequent trace products are justified by trace class and bounded factors; equivalently truncate the frequency columns then pass by trace-norm convergence of the Gram matrix. $D$ is the diagonal of G. In particular $\operatorname{Tr}D^3=(1+q^3)/(1-q^3)$ and $\operatorname{Tr}D^2 R=0$. Expanding the **noncommuting** cube and cycling the trace gives
\[
 \operatorname{Tr}G^3-\operatorname{Tr}D^3
   =3\operatorname{Tr}(D R^2)+\operatorname{Tr}R^3
   =2\operatorname{Tr}(D R^2)+\operatorname{Tr}(G R^2)\ge0.               \tag{10}
\]
Both final traces are genuine nonnegative Hilbert--Schmidt squared norms. The baseline is exactly $A(q)+b(q)\operatorname{Tr}D^3=1$ because $b(q)=(1-q^3)/(1+q)^3$.

Next $\operatorname{tr}_N C_q=1+2\sum_{m\ge1}q^m |u_m|^2=1+\operatorname{Var}_s X_r$ by the scalar trace identity and positive Poisson Fourier coefficients. Thus
\[
      \|C_q\|_{2,N}^2-1=\|C_q-I\|_{2,N}^2+4\sum_{m\ge1}q^m|u_m|^2.
\]
Subtract the baseline in (3), and insert (10) to obtain (4). Finally $R_{ml}=q^{(|m|+|l|)/2}u_{l-m}$ off the diagonal, so $\operatorname{Tr}(D R^2)=\sum_{h\ne0}|u_h|^2\sum_{m\in\mathbb Z}q^{2|m|+|m+h|}$. For $h\ge1$ split the last sum into $m\ge0,m\le-h,-h<m<0$. These three contributions are respectively $q^h/(1-q^3),q^{2h}/(1-q^3),(q^{h+1}-q^{2h})/(1-q)$. Their sum is exactly $W_q(h)$ in (5), and symmetry gives the factor two. No arithmetic equal-phase assumption is used.

The remaining weighted time-Gram defect also has a practical exact interpretation: with $v_m(j)=e^{im\theta_j}$, direct multiplication gives $(VR)_{jm}=q^{|m|/2}[(Kv_m)_j-q^{|m|}v_m(j)]/\sqrt N$. Consequently
\[
 \|G^{1/2}R\|_{\rm HS}^2=\|VR\|_{\rm HS}^2
   =N^{-1}\sum_{m\in\mathbb Z}q^{|m|}\|K v_m-q^{|m|}v_m\|_{\ell^2(\{1,\ldots,N\})}^2.         \tag{11}
\]
This is the actual spectral-label quadrature error of Poisson convolution against the uniform circle multiplier, integrated in the full weighted time basis. Neither a static commutant spectral norm nor a logarithmic prefix bounds (11) at microscopic q in this argument.

## 4. Absolute-constant equivalence to the one-body partial-trace excess

Use normalized empirical circle measure $\mu=N^{-1}\sum_j\delta_{-\theta_j}$; sign is immaterial. Regard $h_i=(P_q*\mu)(-\theta_i)=(P_r*X_r)(-\theta_i)$ by the exact Poisson semigroup, and $X_r=P_r*\mu$. Jensen in this last convolution, followed by Fubini, gives
\[
 \int h_i^2d\mu\le \int P_r*(X_r^2) d\mu=E_s X_r^3.                    \tag{12}
\]
This is the lower bound in (6), without subtracting any artificial reference.

For the reverse, fix an origin s and denote $P_i=P_r(s+\theta_i)$. For any two labels choose the corresponding unit complex numbers $z_i,z_j$ of these rotated phases. The exact triangle identity $1-r^2 z_i\bar z_j=(1-r z_i)+r z_i(1-r\bar z_j)$ implies
\[
 P_q(\theta_i-\theta_j)\ge\frac{1+r^2}{2}\frac{P_iP_j}{P_i+P_j}.       \tag{13}
\]
Indeed square the triangle upper bound using $(d_i+d_j)^2\le2(d_i^2+d_j^2)$ with $d_i=|1-r z_i|$, then divide positive denominators; $1-r^4=(1+r^2)(1-r^2)$. By symmetry and (13),
\[
  \int P_i h_i d\mu_i=\tfrac12\int(P_i+P_j)P_q(\theta_i-\theta_j)d\mu_i d\mu_j
          \ge\tfrac14 X_r(s)^2.
\]
Since $X_r(s)>0$, normalize the weights $P_i/X_r(s)$ against $\mu$. Their mean h is at least $X_r(s)/4$. When $X_r(s)>8$ their mean $h-1$ is at least $X_r(s)/8$. Jensen for the square then gives
\[
    \int P_i (h_i-1)^2 d\mu_i\ge X_r(s)^3/64\quad (X_r(s)>8).
\]
Integrating over s, $E_s[X_r^3;X_r>8]\le64\|C_q-I\|_{2,N}^2$ because $E_s P_i=1$ for every label. On the complement $(X_r-1)^2(X_r+2)\le10(X_r-1)^2$; on the large-value event this same nonnegative cubic excess is at most $X_r^3$. Since $E X_r=1$,
\[
 E X_r^3-1=E[(X_r-1)^2(X_r+2)]
     \le10\operatorname{Var}X_r+64\|C_q-I\|_{2,N}^2
     \le64(\|C_q\|_{2,N}^2-1),
\]
using the exact $\|C_q\|_{2,N}^2-1=2\operatorname{Var}X_r+\|C_q-I\|_{2,N}^2$. This proves (6) at every finite radius, not just for convergent subsequences or a bounded spectrum count. It also shows why the one-body **excess** and not merely bounded positive partial-trace norm is the useful large-width target.

**Scientific boundary.** The positive scalar benchmark for the exact combined unmarked Ward has already been established in the cubic Poisson companion. The present identities resolve its further sign cancellations, including the baseline, and replace the unmarked cubic compactness quota by the ordinary physical partial trace (7). No proof is given that the actual fixed map satisfies (7), the precise equality profile, or any of the marked conditional Ward residuals. The Fourier, cosine and Poisson semigroup identities used here are standard; the combined positive defect representation (4) and dimension-free excess comparison (6) are the contributions of this note. Analytic proof, finite tests and finite Lean kernels are separate.
