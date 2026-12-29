# A Heisenberg-relevant norm gap for the native equal-offset compression by all-power observations and classical controllability

**Registry:** BGS-TRACE-1909. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Heisenberg-relevant native norm-gap theorem.** Use the exact literal native odd-dimensional \(U_N=\exp(iN\tau A_N)M_N\), \(\tau=10^{-80}\), equal-coordinate-offset projector \(P=\Pi_{\rm eq}\), \(V=\operatorname{Ad}(U_N\otimes U_N)\), chronological matrices \(D_j=(U_N\otimes U_N)^j D_0(U_N\otimes U_N)^{-j}\), and compression \(A=P V P\) on the equal-offset two-traceless range. All notation and physical Weyl signs are those of the previous native \(N^{-22}\), \(N^{-6}\), \(N^{-4}\), and direct backward \(N^{-2}\) norm-gap proofs. In particular use the **already established primitive defect reconstruction** of the direct backward stripe proof: for \(X\) commuting exactly with \(D_0\),
\[
 M_X:=\max_{\text{four primitive one-shore }W_i}\|[X,W_i]\|_{\rm HS}
       \le 2\cdot10^{91}
         \max\{\|[X,D_{-1}]\|_{\rm HS},\|[X,D_{-2}]\|_{\rm HS}\}.            \tag{R}
\]
The following proof uses more information than (R), namely the uniform commutator defects for **all** powers of the observed chronological matrices. Norms on matrices are normalized Hilbert--Schmidt throughout (equivalently all estimates are homogeneous in the unnormalized norm), and superoperator norms are the corresponding induced norms.

**Theorem.** For each fixed \(p\) with \(2/3<p<1\), for all sufficiently large odd \(N\) (depending on \(p\) and the literal map),
\[
               \boxed{\quad \|A^2\|\le 1-\tfrac12 N^{-p}.\quad}              \tag{1}
\]
In particular choosing \(p=3/4\) gives \(\|A^m\|\le\exp(-\tfrac12 N^{-3/4}\lfloor m/2\rfloor)\). Thus on this actual equal-offset two-traceless sector, at clocks \(m\asymp N\) all polynomial dimension prefactors times the norm bound decay, unlike the previous \(N^{-2}\) gap. The separately proved [critical-cutoff refinement](native_equal_offset_all_power_critical_cutoff.md) reaches the exponent \(2/3\) with a fixed map-dependent positive constant, not the prefactor \(1/2\) of (1). This theorem concerns this one compression sector, **not** the complete total-Weyl or multiset monitor, the entire pinned form factor, or the full BGS result.

## 1. Exact classical observation groups

Use \(z=(z_1,z_2)\in\mathbb T^4=(\mathbb R^2/\mathbb Z^2)^2\), with character \(e_k(z)=\exp(2\pi i k\cdot z)\), \(k=(k_1,k_2)\in\mathbb Z^4\), and \(\Omega_4(k,l)=\Omega(k_1,l_1)+\Omega(k_2,l_2)\), \(\Omega((a,b),(c,d))=ad-bc\). Let \(J\) be the block skew map \(J(a,b)=(-b,a)\) on each shore, so \(Jk\cdot l=\Omega_4(k,l)\). The real Hamiltonian vector field derivation used for a kick \(h\) is
\[
             L_h f=\frac{1}{2\pi}(J\nabla h)\cdot\nabla f .
\]
In particular \(L_{e_k}e_l=-2\pi\Omega_4(k,l)e_{k+l}\), precisely the \(N\to\infty\) multiplier of \(iN\)-scaled Weyl commutation in the native conventions. For a circle-valued real phase \(\theta\) also write \(Z_\theta=(J\nabla\theta)\cdot\nabla\), well-defined through any local lift. These derivations generate pullback by the corresponding smooth torus flows. The flows are symplectic and preserve Haar volume: their vector fields are Hamiltonian locally (divergence zero), and the Jacobian preserves the constant symplectic form by the symmetric Hessian identity, also for the closed one-forms of linear circle phases.

Put \(v_0=(0,1)\), \(w=S^{-1}v_0=(-4,3)\), \(w_2=S^{-2}v_0=(-24,17)\), and let \(\ell_u(z)=u\cdot z_1-u\cdot z_2\bmod1\). Its flow \(T_u^s=\exp(s Z_{\ell_u})\) multiplies \(e_k\) by \(\exp(2\pi i s\Omega_4((u,-u),k))\). This is the exact classical translation for \(\operatorname{Ad}(C_u^m)\) at \(s=m/N\), \(C_u=W_u\otimes W_{-u}\). Let \(h_1,h_2\) be the classical symbols of \(A^-_\Sigma,A^{--}_\Sigma\) in the preceding direct stripe proof (the native two-shore kick polynomial transformed by \(S^{-1}\), \(S^{-2}\)). Write
\[
 K_i=\exp(-\tau L_{h_i}),\qquad
 G_0^s=T_{v_0}^s,\qquad
 G_1^s=K_1 T_w^s K_1^{-1},\qquad
 G_2^s=K_1 K_2 T_{w_2}^s K_2^{-1}K_1^{-1}.                                 \tag{2}
\]
These are exact period-one groups on \(L^2(\mathbb T^4)\). They correspond, respectively, to the full powers of \(D_0,D_{-1},D_{-2}\), because the exact negative chronological expressions in the direct stripe proof are \(D_{-1}=K_{1,N} C_w K_{1,N}^{-1}\), \(D_{-2}=K_{1,N}K_{2,N} C_{w_2}K_{2,N}^{-1}K_{1,N}^{-1}\), with \(K_{i,N}=\exp(-iN\tau A^{(-i)}_\Sigma)\).

For physical phases, the classical generators of (2) are \(Z_{\theta_0},Z_{\theta_1},Z_{\theta_2}\) with
\[
 \theta_0=\ell_{v_0},\quad
 \theta_1=K_1\ell_w=\ell_w+f_1,\quad
 \theta_2=K_1K_2\ell_{w_2}=\ell_{w_2}+f_2 .
\]
The periodic increments \(f_i\) are defined on the universal cover by subtracting the original linear phase; a lift of each kick flow is the identity plus a periodic vector. Symplectic pullback conjugates Hamiltonian derivations: \(K Z_\ell K^{-1}= Z_{K\ell}\), so these identities are exact for the circle-valued phases.

## 2. Pointwise span by finitely many transported classical fields

Here the literal native coefficients and the backward stripe **direct** selectors are essential. Define the classical relative stripe for scalar periodic functions by
\[
             \mathcal P_s F=\int_0^1 e^{2\pi i s t}G_0^t F\,dt .
\]
The character multiplier of \(G_0^t\) is \(\exp(2\pi i t(-a_1+a_2))\), hence \(\mathcal P_s\) selects exactly \(a_1-a_2=s\). Conjugating \(Z_{\theta_i}\) by \(G_0^t\) and integrating against this scalar weight for \(s\ne0\) removes the constant linear vector field and gives \(Z_{\mathcal P_s f_i}\). This uses linearity in the phase gradient and the fact the translation of the linear \(\ell_u\) changes it only by a constant. These averages need not be group elements; they will be used solely to test the pointwise linear span of the actual transported vector fields.

We first record rigorous small-\(\tau\) derivative control on the periodic increments. The symbols \(h_i\) have coefficient mass \(<4\) and four-label length \(\le398\), as in the direct backward proof. Their vector fields \(B_i=J\nabla h_i/(2\pi)\), together with first and second derivatives in Euclidean operator norm, are bounded by \(M=10^{12}\): termwise these norms are at most \(4\cdot398(2\pi\cdot398)^r\), \(r=0,1,2\). For the flow \(\phi_i^t\) of \(B_i\) on \(\mathbb R^4\), periodicity makes these bounds global. The integral flow and derivative equations give, for \(|t|\le10^{-20}\),
\[
 \|\phi_i^t-\operatorname{id}-t B_i\|_\infty\le M^2 t^2,\qquad
 \|D\phi_i^t-I-t DB_i\|_\infty\le 4 M^2 t^2 .
\]
Indeed \(|\phi_i^s(z)-z|\le M|s|\), \(\|D\phi_i^s\|\le e^{M|s|}\), \(\|D\phi_i^s-I\|\le e^{M|s|}-1\), and subtracting the derivative equation's initial integrand \(DB_i(z)\) uses \(\|D^2 B_i\|\le M\). Integrating \(M^2|s|e^{M|s|}+M(e^{M|s|}-1)\) proves the generous constant. Composing two such negative-time maps yields \(\phi_2^{-t}\circ\phi_1^{-t}=\operatorname{id}-t(B_1+B_2)+O_{C^1}(20 M^2 t^2)\): evaluate the second increment at \(\phi_1^{-t}(z)\), use the same Lipschitz bounds for \(B_2,DB_2\), and multiply the two derivative expansions; \(M|t|\le10^{-8}\) bounds all remainder products. Here \(C^1\) remainder can be read separately as sup of value norm and of first derivative norm.

Since the coefficient vectors of \(\ell_w,\ell_{w_2}\) have norm \(\le82\), at the literal \(\tau\) the periodic phases consequently obey
\[
 \left\|\frac{2\pi i f_1}{\tau}+2\pi i L_{h_1}\ell_w\right\|_{C^1},
 \quad
 \left\|\frac{2\pi i f_2}{\tau}
           +2\pi i(L_{h_1}+L_{h_2})\ell_{w_2}\right\|_{C^1}
                                 <10^{-49}.                               \tag{3}
\]
For example the larger uniform remainder before division is \(2\pi\cdot82\cdot20 M^2\tau^2\). The stripe projections contract the sup norms of values and derivatives, so (3) persists after projection. For a coefficient at a single-shore label \(k\) of a linear phase with first-shore label \(u\),
\[
                  -2\pi i L_{e_k}\ell_u=-2\pi\Omega(u,k)e_k.
\]
The same multiplier holds on its paired second-shore label \(-k\). Thus the first jets selected by the stripes in (3) have precisely the real symplectic multipliers of the previous direct backward stripe proof, including their signs.

We recall and detail the selections needed here. Native labels satisfy \(|a|\le1,|b|\le9\), with real-symbol conjugacy \(c_{-k}=\overline{c_k}\). The \(S^{-1}\) and \(S^{-2}\) transformed hops are \(3a-4b\) and \(17a-24b\). At stripe \(s=-4j\) in \(\mathcal P_s f_2\), \(j=1,2\), the first transform has sole source \((0,j)\), the second none (would require \(j=6b\)). The first-shore label is \(jw\) and \(\Omega(w_2,jw)=-4j\). Native \(c_{(0,1)}=1/20-i/200\), \(c_{(0,2)}=-i/400\). Dividing by \(8\pi j c_{(0,j)}\) (modulus \(>.01\)) gives complex Hamiltonian functions close in \(C^1\) to
\[
       H_j=x^j+r_j y^j,\quad
       x=e^{2\pi i w\cdot z_1},\quad y=e^{-2\pi i w\cdot z_2},\qquad
       r_1=(99+20i)/101,\quad r_2=-1.                                      \tag{4}
\]
In stripe \(s=7\) of \(\mathcal P_s f_1,\mathcal P_s f_2\), the sole first source is \((1,-1)\), the sole second source \((-1,-1)\), and both transforms produce \(k_*=(7,-5)\). As in the previous direct proof, \(\Omega(w,k_*)=-1\), \(\Omega(w_2,k_*)=1\); \(c_{(1,-1)}=-e^{-i\alpha_0}/400,\ c_{(-1,-1)}=-e^{i\alpha_0}/400,\ \cos\alpha_0=-3/5,\ \sin\alpha_0=4/5\). The first normalized jet is \(e^{2\pi i k_*\cdot z_1}+r e^{-2\pi i k_*\cdot z_2}\) with \(r=e^{2i\alpha_0}\); the second has ratio 1 because \(c_{(1,-1)}+c_{(-1,-1)}=3/1000\). Both first coefficients have modulus \(>.01\), and \(|1-r|=8/5\). Solving the two linear equations, we obtain functions close in \(C^1\) to the isolated mixed single-shore characters \(e^{2\pi i k_*\cdot z_1}\), \(e^{-2\pi i k_*\cdot z_2}\). All four functions just constructed (two position groups, two mixed single-shore) are complex linear combinations of \(\mathcal P_s f_i\), with the scaling \(2\pi i/\tau\) and normalization/separation factor \(<10^3\) from (3).

Their Hamiltonian vector fields therefore lie within \(10^{-44}\) uniformly of those of the four ideal functions in (4) and the isolated mixed characters, since \(Z_H=J\nabla H\) and (3) controls derivatives. Also \(Z_{\theta_1}\) itself is within \(10^{-64}\) of the bare constant \(Z_{\ell_w}\) by the first flow's derivative bound.

Take a real unit covector \(\xi=(\xi_1,\xi_2)\) at any point \(z\), and suppose it annihilates **all** actual real transported vector fields \((G_0^t Z_{\theta_i}(G_0^t)^{-1})(z)\), \(i=1,2,\ t\in[0,1]\). It then annihilates their complex weighted integrals and linear combinations. The mixed ideal fields, whose multipliers are \(2\pi i\) times unit phases, give
\[
                 |\xi_1(Jk_*)|,\quad|\xi_2(-Jk_*)|<\varepsilon,
                 \qquad \varepsilon=10^{-40}.
\]
Define \(a=\xi_1(Jw)\), \(b=\xi_2(-Jw)\). The bare approximation to \(Z_{\theta_1}\) gives \(|a+b|<\varepsilon\), and (4) gives
\[
                 |a x^j + b r_j y^j|<\varepsilon,\quad j=1,2 .
\]
For \(x,y\) on the unit circle, at least one of \(|x-r_1y|\) and \(|x^2-r_2y^2|\) is \(\ge .01\): put \(q=y/x\); if \(|1-r_1 q|<.01\), then \(|q-(99-20i)/101|<.01\), so \(|1+q^2|\ge198/101-.02>1\). In the detecting case
\[
         a x^j+b r_j y^j=a(x^j-r_j y^j)+(a+b)r_j y^j
\]
gives \(|a|\le200\varepsilon,\ |b|\le201\varepsilon\). But \(5w+3k_*=(1,0)\), \(7w+4k_*=(0,1)\), with determinant \(\Omega(w,k_*)=-1\). Evaluating \(\xi_1,\xi_2\) on these fixed integer combinations after applying \(J\) shows every Euclidean coordinate of \(\xi\) is \(<1500\varepsilon\) in modulus, contradicting its unit norm. Thus the original real transported fields span the full tangent space pointwise. By continuity and compactness of \(\mathbb T^4\), finitely many of the fields suffice globally: at each point pick four spanning fields, maintain their determinant nonzero on an open neighborhood, and take a finite subcover. This is pointwise spanning by actual flow transports, not an appeal to generic ergodicity or a conjectural joining classification.

## 3. Uniform classical all-power Poincaré inequality

For \(F\in L^2(\mathbb T^4)\) define \(\delta(F)=\max_{j=0,1,2}\sup_{0\le s\le1}\|G_j^s F-F\|_2\). We prove a constant \(c_{\rm cl}>0\) depending only on the fixed map such that
\[
                         \delta(F)\ge c_{\rm cl}\|F-\textstyle\int F\|_2. \tag{5}
\]
Let \(Y_1,\ldots,Y_J\) be the finite family of real transported spanning fields of §2. Their flows are exact conjugations of one of \(G_1,G_2\) by \(G_0^t\), and their displacement of \(F\) is at most \(3\delta(F)\) by unitary triangle inequality and period one (including negative parameters). Products of four flows have displacement \(\le12\delta(F)\).

Here are explicit details of the geometric comparison. For an ordered four-tuple \(I=(i_1,\ldots,i_4)\), let \(\Psi_I(z,\mathbf t)\) be the action on the point \(z\) of the composition of its four real torus flows of durations \(t_1,\ldots,t_4\); the pullback may reverse the product order, irrelevant to the displacement bound. At each \(z\), at least one tuple has its \(\mathbf t\)-derivative at zero invertible; by finite spanning and compactness the largest smallest singular value among these tuples is bounded below by some \(\sigma>0\). Derivatives of the finitely many \(\Psi_I\) are uniformly continuous and bounded near \(\mathbf t=0\). Choose a small uniform Euclidean parameter ball of radius \(\eta>0\) such that these maps lift in local torus coordinates based at \(z\), their Jacobian norms are bounded above by a finite constant \(B\), and for each good tuple the \(\mathbf t\)-derivative differs from its value at zero by \(<\sigma/2\) therein. The lifted map for a good tuple is injective on the ball by the linearization inequality for any two parameters (integrate the derivative on their segment). Its image contains the ball about \(z\) of radius \(\sigma\eta/2\): writing its increment as \(L\mathbf t+R(\mathbf t)\) with inverse \(L^{-1}\) norm \(\le1/\sigma\) and \(R\) Lipschitz \(<\sigma/2\), the fixed point equation \(\mathbf t=L^{-1}(y-z-R(\mathbf t))\) is a contraction from the closed parameter ball into itself whenever \(|y-z|<\sigma\eta/2\). These assertions also follow from the uniform inverse function theorem. The change of variables thus shows the pushforward of normalized parameter-ball measure for this tuple has density \(\ge [B\,\operatorname{vol}(B_\eta)]^{-1}\) on that image ball (take \(B\) an upper bound for absolute Jacobian determinants). Averaging all finitely many tuples still dominates \(c\,1_{\{|y-z|<r\}}\,dy\) pointwise in \(z\), with \(c,r>0\).

Integrate \(|F(\Psi_I(z,\mathbf t))-F(z)|^2\) over \(z\), the normalized parameter ball, and uniformly over all tuples. Volume preservation and the displacement bound give an upper bound \(144\delta(F)^2\); the lower kernel estimate gives at least \(c\int dz\int_{|y-z|<r}|F(y)-F(z)|^2dy\). These integrals are valid for any \(L^2\) function by measure preservation, Tonelli and the change-of-variables inequality. The latter quadratic form controls the centered \(L^2\) norm: choose a centered coordinate cube \([-a,a]^4\) inside the translation ball, with \(0<a<1/2\). Parseval gives for each nonzero \(k\in\mathbb Z^4\) multiplier
\[
  \int_{[-a,a]^4}|e^{2\pi i k\cdot h}-1|^2\,dh
  =2(2a)^4\left(1-\prod_{\nu=1}^4\operatorname{sinc}(2\pi k_\nu a)\right),
\]
using \(\operatorname{sinc}(u)=\sin(u)/u\), value 1 at zero. This is bounded below by a positive constant uniformly for \(k\ne0\), since at least one coordinate is a nonzero integer and \(\sup_{m\in\mathbb Z\setminus\{0\}}|\operatorname{sinc}(2\pi m a)|<1\) (each is strictly smaller than 1 and tends to zero as \(|m|\to\infty\)). This proves (5) without any regularity assumption on \(F\).

## 4. A quantitative \(L^2\) Egorov estimate on low Weyl frequencies

For clarity control aliasing on the actual finite odd-\(N\) Weyl system. For smooth \(F\) on \(\mathbb T^4\) put \(Q_N F=\sum_{k\in\mathbb Z^4}\widehat F(k)W_k\), using tensor Weyls and normalized Hilbert--Schmidt. The Weyls on the centered representative cube \(\mathcal C_N=\{-(N-1)/2,\ldots,(N-1)/2\}^4\) form an orthonormal basis; any other label gives the representative Weyl times a scalar of modulus one. For each fixed integer \(r>2\), by Cauchy--Schwarz over nonzero aliases of any representative \(k\),
\[
 \left|\sum_{\gamma\ne0}\widehat F(k+N\gamma)
                  \,(\text{alias phase})\right|
 \le C_r N^{-r}
       \left(\sum_{\gamma\ne0} (1+|k+N\gamma|^2)^r
                                  |\widehat F(k+N\gamma)|^2\right)^{1/2}.
\]
Indeed \(|k+N\gamma|\ge (N/2)|\gamma|_\infty\) for \(\gamma\ne0\), so the inverse-weight sum is \(\le C_r^2 N^{-2r}\) in dimension four. Summing squares over representatives and using also the ordinary \(L^2\) tail bound outside \(\mathcal C_N\), one obtains
\[
 \|Q_N F\|_{\rm HS}\le\|F\|_2+C_r N^{-r}\|F\|_{H^r},\qquad
 \|F\|_2\le\|Q_N F\|_{\rm HS}+C'_r N^{-r}\|F\|_{H^r}.                       \tag{6}
\]
Here \(H^r\) uses the weight \((1+|k|^2)^r\) for the squared norm. These bounds handle alias signs without a choice of convention beyond the actual Weyl phases.

Let \(h\) be either fixed real kick symbol \(h_1,h_2\) of finite Fourier support and \(H_N=Q_N h\). Define the exact formal Fourier commutator derivation \(\mathcal L_{h,N}\) by coefficients of \(-2N\sin(\pi\Omega_4(k,l)/N)\) on the shifted label \(k+l\) from \(h_k F_l\). Then \(Q_N\mathcal L_{h,N}F=iN[H_N,Q_NF]\); the formula is exact in finite matrices including aliases. The limiting derivation is \(L_h\). The elementary bound \(|\sin u-u|\le |u|^3/6\) gives
\[
 \|(\mathcal L_{h,N}-L_h)F\|_{H^r}
       \le C_{h,r} N^{-2}\|F\|_{H^{r+3}},\qquad r=0,3.                    \tag{7}
\]
Indeed \(|\Omega_4(k,l)|^3\le |k|^3|l|^3\), and the shift by each of the finitely many fixed \(k\)'s is bounded between the indicated Sobolev norms: \((1+|k+l|^2)^{r/2}\le C_{k,r}(1+|l|^2)^{r/2}\). Apply the triangle inequality for the finite sum. No dimension-dependent \(\ell^1\) norm of \(F\) is used.

For real \(t\) with \(|t|\le\tau\), the exact kicked adjoint \(\mathcal U_N^t=\operatorname{Ad}\exp(iNtH_N)\) is a unitary on matrices; the classical \(U^t=\exp(t L_h)\) is volume-preserving. Composition with these fixed smooth classical flows and their inverses is bounded on each \(H^r\), \(r\le6\), uniformly in \(|t|\le\tau\): differentiate the smooth composition up to \(r\) by the chain rule, use bounded flow derivatives on the compact torus, and change variables by volume preservation. Duhamel applied to \(Q_N U^s F\) versus the exact quantum evolution, using (6)--(7) with \(r=3\) for its alias error and \(r=0\) for its main part, gives
\[
 \|\mathcal U_N^t Q_N F-Q_N U^t F\|_{\rm HS}
       \le C_h N^{-2}(\|F\|_{H^3}+N^{-3}\|F\|_{H^6}).                    \tag{8}
\]
For smooth \(F\) this follows by differentiating \(U_N^{t-s}Q_N U^s F\), integrating and taking the Hilbert--Schmidt norm; the same bound for all \(H^6\) inputs follows by density if needed. The constant includes the bounded time factor.

For \(F\) supported on \(\{|k|_\infty\le K\}\) with \(1\le K<N/2\), its \(H^r\) norm is \(\le C_r K^r\|F\|_2\), and \(Q_N\) is an isometry on that support. Bare translations act exactly on \(Q_N\) for \(s=m/N\) and preserve all Sobolev norms, uniformly in \(m\). Compose (8) through the at most four kick evolutions in (2), using the above Sobolev bounds for the intermediate classical inputs, and exact quantum unitarity at each prior step. This proves uniformly for every \(0\le m<N\) and \(j=0,1,2\),
\[
 \|\operatorname{Ad}(D_{-j}^m) Q_N F-Q_N G_j^{m/N}F\|_{\rm HS}
                      \le C N^{-2}K^3\|F\|_2.                             \tag{9}
\]
In particular the bound is for the full power, not a telescoping of \(m\) separate quantum Egorov remainders. There are only the same finitely many kicks surrounding the bare power. The constants depend on the fixed map and Sobolev orders, not on \(m,N,K\).

Since \(G_j^s\) is a fixed conjugated translation by \(s\), it has bounded \(H^r\) operator norms uniformly in \(s\in[0,1]\) by the same reasoning. Its derivative in \(s\) is the corresponding first-order smooth vector field, with \(L^2\) bound in terms of \(H^1\). Thus
\[
        \|G_j^s F-G_j^{m/N} F\|_2\le C N^{-1}K\|F\|_2
\]
when \(|s-m/N|\le 1/N\), including endpoints by period one. Combining (6) on \(G_j^{m/N}F-F\), (9), and this time-grid bound produces the uniform comparison
\[
 \delta(F)
 \le\max_{j=0,1,2;\,0\le m<N}
       \|\operatorname{Ad}(D_{-j}^m)Q_N F-Q_N F\|_{\rm HS}
   + C\left(N^{-2}K^3+(K/N)^3+K/N\right)\|F\|_2 .                         \tag{10}
\]

## 5. Low-loss concentration, all-power defects, and the gap

Let \(X\) be any unit vector of the true equal-offset two-traceless range. Define the two exact losses
\[
  \ell_1=\|(I-P)VX\|,\quad \ell_2=\|(I-P)VA X\|,\qquad
  L=1-\|A^2 X\|^2=\ell_1^2+\ell_2^2.
\]
Since \(VX\) is within \(\ell_1\) of \(AX\), and \(V^2 X\) within \(\ell_1+\ell_2\) of \(A^2X\), whose matrices commute with \(D_0\), unitarity and the definition of \(D_{-j}\) give
\[
 \|[X,D_{-j}^m]\|_{\rm HS}\le 2(\ell_1+\ell_2)\le2\sqrt{2L}
                   \quad (j=1,2,\ m\in\mathbb Z).                        \tag{11}
\]
For \(j=0\) the commutator is exactly zero for all powers. This constant is **independent of the power \(m\)**: compare with the exactly projected matrix that commutes with every power of \(D_0\); do not telescope a one-generator commutator \(m\) times.

Apply (R) with the \(m=1\) case of (11) to bound \(M_X\le C_* \sqrt L\) for an absolute fixed constant \(C_*\) from the previous native theorem. Expand \(X=\sum_{k\in\mathcal C_N} x_k W_k\) in the actual orthonormal Weyl basis. If \(X_{>K}\) is its part with \(|k|_\infty>K\), the primitive Weyl commutator multipliers give
\[
        4M_X^2\ \ge\sum_i\|[X,W_i]\|_{\rm HS}^2
               \ge(4K/N)^2\|X_{>K}\|_{\rm HS}^2 .
\]
In fact for each such label at least one complementary coordinate has absolute value \(>K\) and \(\le N/2\); its chord is \(2|\sin(\pi k_\nu/N)|\ge4|k_\nu|/N\). Thus
\[
                         \|X_{>K}\|\le C_* (N/K)\sqrt L .                  \tag{12}
\]
Let \(F(z)=\sum_{|k|_\infty\le K}x_k e_k(z)\). This symbol has zero Haar mean since \(X\perp I\otimes I\), \(\|F\|_2=\|Q_N F\|_{\rm HS}=(1-\|X_{>K}\|^2)^{1/2}\), and \(Q_NF=X-X_{>K}\). Unitary triangle with (11) gives uniformly
\[
 \max_{j,m}\|\operatorname{Ad}(D_{-j}^m)Q_NF-Q_NF\|
                           \le2\sqrt{2L}+2\|X_{>K}\|.                    \tag{13}
\]

Suppose (1) fails in its squared-loss form at arbitrarily large odd \(N\), so for such dimensions a unit \(X\) has \(L<N^{-p}\). Fix any \(\alpha\) satisfying \(1-p/2<\alpha<2/3\), possible since \(p>2/3\), and take \(K=\lfloor N^\alpha\rfloor\). Equations (12)--(13) imply
\[
         \|X_{>K}\|=O(N^{1-\alpha-p/2})=o(1),\qquad \|F\|_2=1-o(1).
\]
All three comparison errors in (10) tend to zero since \(3\alpha-2<0\) and \(\alpha<1\). Therefore \(\delta(F)=o(1)\). But the uniform classical inequality (5) applied to this centered \(F\) gives \(\delta(F)\ge c_{\rm cl}(1-o(1))\), a contradiction. All constants are uniform over unit \(X\) and the odd dimensions, so for all sufficiently large \(N\) the loss is at least \(N^{-p}\) for all these \(X\). Taking square roots gives (1).

This argument uses two independent mechanisms: primitive Weyl defects eliminate the high frequencies of small-loss vectors, while the much stronger all-power defects on the remaining semiclassically controlled modes contradict the actual classical full-tangent controllability. There is no assumption \(N\tau\ll1\), no density hypothesis about Floquet phases, and no replacement of the actual monitor. For \(m\ge cN\) and \(p=3/4\), any finite polynomial prefactor in a trace estimate on this sector is killed by \(\exp(-c' N^{1/4})\). The other transfer sectors and the complete unmarked native pin are not addressed by this conclusion.
