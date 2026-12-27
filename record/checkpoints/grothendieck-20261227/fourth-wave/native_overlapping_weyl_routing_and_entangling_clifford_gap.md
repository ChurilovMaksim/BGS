# Quantitative physical Weyl routing rigidity and a two-anchor gap for all entangling Clifford gates

**Native, degree-uniform routing theorem.** Write \(N=41^n\), \(V=\mathbb C^N\), \(\Lambda_N=(N^{-1}\mathbb Z/\mathbb Z)^2\) for the ordinary physical displacement grid, and consider \(k\) positive (output) legs and \(k\) conjugate (input) legs. Let \(G,H\) be *any* two subgroups of \(\Lambda_N^{2k}\) whose sets of nontrivial input projections are disjoint. They may translate arbitrarily many outputs, with arbitrary correlations among the shifts in any one group. Write \(O\) for the set of outputs onto which both groups have nonzero projection, \(q=|O|\). At every output in \(O\) the two projected subgroups may be quite different, arbitrarily small, and noncyclic. No band or lift condition is imposed.

Use the actual fixed holonomies \(W_j=W_{v_j}(0)\) at \(v_1=(7,0),v_2=(0,1)\), their balanced tensor unitaries \(R_{j,k}=W_j^{\otimes k}\otimes\bar W_j^{\otimes k}\), and any density matrix \(\rho\) on the balanced space (permuting tensor factors into this order). Put
\[
 \delta_j=1-|\operatorname{Tr}\rho R_{j,k}|,\qquad
 m_O=\|\rho_O-I/N^q\|_1,\qquad
 d_G=\|\rho-{\cal T}_G\rho\|_1,\quad d_H=\|\rho-{\cal T}_H\rho\|_1 .
\]
Here \({\cal T}_G\) is conjugation by the physical product Weyl displacement averaged uniformly over \(G\). A conjugate leg uses the conjugate translation so its *physical* Husimi center moves by the specified displacement. Weyl scalar choices cancel. For \(q=0\) set \(m_O=0\). There are fixed \(C,p>0\), independent of \(k\), for which, at all sufficiently large \(N\),
\[
 \boxed{\quad \delta_1+\delta_2+m_O+d_G+d_H+CkN^{-p}
 \ \ge\ {\gamma^2\over96M}\big(1-e^{-8qM}\big).\quad}               \tag{1}
\]
Here \(\gamma=\tau/3000\), \(\tau=10^{-80}\), and \(M=800\|d\|_\infty^2>0\), with \(d=g-\mathrm{id}\) the small periodic lift of the genuine structural conjugacy \(gF=Lg\) (use a fixed Euclidean or component sup bound dominating both components). The loss for a single overlapping output is fixed; the lower grows linearly for \(qM\ll1\) and saturates for \(qM\gg1\). This is uniform in \(k=k_N=o(N^p)\), not a claim unrestricted in \(k/N^p\). There is no assumption that a unitary or density nearly preserving the actual anchors admits such a Weyl routing in the first place.

**Gate consequence.** A unitary \(C_N:V^{\otimes k}\to V^{\otimes k}\) gives the unit Choi vector \(|C_N\rangle=\operatorname{vec}(C_N)/N^{k/2}\), with exactly maximally mixed joint outgoing marginal. Suppose \(C_N\) conjugates ordinary translations on separate input legs \(a,b\) into prescribed product-output translations, up to scalar. Then the two corresponding translation graphs stabilize the Choi projector exactly; whenever the output supports overlap, (1) gives a positive physical holonomy gap. The same holds with the error terms in (1) for approximate routing. In particular *every genuinely entangling physical \(k\)-body Clifford*, with arbitrary moving modular symplectic matrix, translations and phases, has
\[
 \sum_{j=1}^2\min_{|\zeta|=1}
  \|W_j^{\otimes k} C_N (W_j^*)^{\otimes k}-\zeta C_N\|_{2,N^k}^2
 \ \ge\ {\gamma^2\over48M}(1-e^{-8M})-2CkN^{-p}.                 \tag{2}
\]
Here “genuinely entangling” means not a tensor of on-site unitaries followed by a permutation of the sites. No time evolution or independent action of individual holonomies on the tensor legs is supplied or assumed. The subgroup hypothesis can be tested on a single pair of input sites. This rules out physical Clifford perfect-tensor templates, including their two-body normalized Haar subtractions discussed below; it does not rule out general entangled superpositions or a nonlinear moving-basis analogue.

## 1. Physical inputs; why the tensor comparison is uniform in degree

TRACE-1260, Part I (3), gives \(f=(1,-\sqrt2)\cdot d=\ell\cdot d\) and three fixed physical frequencies \(D'=L^{\mathsf T}\{e_1,e_2,e_1+e_2\}\) with \(|\widehat f(a)|\ge\gamma\). Every two members form a unimodular basis. In its small lift \(4\|d\|_\infty<1/100\) (in particular every individual coordinate has this bound). Continuity and Riemann sums at only these three frequencies imply \(|\widehat f_N(a)|\ge\gamma/2\) for all large \(N\), where \(f_N\) is sampled on the physical grid with Haar probability \(m_N\). For any two nontrivial subgroups \(G_0,H_0\le\Lambda_N\), at least one of the three characters is nontrivial on both: at most one can annihilate either nontrivial subgroup. Orthogonality on the groups and Parseval on the grid then give
\[
 {\mathbb E}_{r\in G_0,s\in H_0,x\sim m_N}
 |\Delta_r\Delta_s f(x)|^2\ \ge\ 4|\widehat f_N(a)|^2\ \ge\gamma^2. \tag{3}
\]
Here \(r,s\) independent and \(\Delta_r F(x)=F(x+r)-F(x)\). This is the one-site common-frequency witness of TRACE-1260/1850, not a new Fourier coefficient estimate.

Let \(A_{j,N}=\operatorname{AW}_N(e(v_j\cdot g))\), a contraction by positive frame compression. In the physical conjugate-leg convention the conjugate operator has the conjugate symbol on the reflected frame. Write \(U_j=W_j\otimes\bar W_j,\ B_j=A_{j,N}\otimes\bar A_{j,N}\). The actual fixed-winding TRACE-1318 endpoint estimate (equation (7)), with the tensor legs permuted, reads
\(\|U_j^{\otimes2}-B_j^{\otimes2}\|\le\epsilon_N\le C_0N^{-p}\) for the two fixed \(j\). There is no degree-uniform theorem presumed in this citation. On one balanced pair put \(\Omega=\operatorname{vec}(I)/\sqrt N\). Then \(U_j\Omega=\Omega\) and \(c_j=\langle\Omega,B_j\Omega\rangle=N^{-1}\operatorname{Tr}(A_{j,N}A_{j,N}^*)\in[0,1]\). Taking the \(\Omega,\Omega\) matrix element on the second pair gives \(\|U_j-c_jB_j\|\le\epsilon_N\). Since \(\|U_j\|=1\) and \(\|B_j\|\le1\), this also gives \(1-c_j\le\epsilon_N\). Thus \(\|U_j-B_j\|\le2\epsilon_N\), and telescoping contractions yields
\[
 \|R_{j,k}-\operatorname{AW}_{N}^{\otimes 2k}(F_{j,k})\|
     \le 2k\epsilon_N=:\kappa_{k,N},\qquad
 F_{j,k}(x)=e\left(v_j\cdot\left[\sum_{\rm out}g(x_i)-\sum_{\rm in}g(x_i)\right]\right).
                                                                    \tag{4}
\]
This derivation avoids any uncontrolled global phase of a single one-body holonomy.

## 2. Two graph translations and conditional independence at their overlapping outputs

Let \(\nu\) be the positive physical product Husimi probability of \(\rho\). Its marginal on \(O\) is the corresponding Husimi probability of \(\rho_O\); the marginal of \(I/N^q\) is \(m_N^{\otimes q}\). For each \(j\) choose a unit scalar \(z_j\) minimizing \(E_j=\int|F_{j,k}-z_j|^2\,d\nu\). By (4), \(E_j=2(1-|\int F_{j,k}d\nu|)\le2(\delta_j+\kappa_{k,N})\).

Take independent \(r\in G,s\in H\), uniform, and the same base \(x\sim\nu\). Write \(x_r=x+r\) componentwise in physical coordinates. Translation covariance and trace contraction show that the average of any test in \([0,4]\) at \(x_r,x_s,x_{r+s}\) differs from its unshifted average by at most \(4d_G,4d_H,4(d_G+d_H)\), respectively: the averaged states are \({\cal T}_G\rho,{\cal T}_H\rho,{\cal T}_G{\cal T}_H\rho\). The identity at each translate need not hold separately. The scalar four-corner product
\[
 F_{j,k}(x_{r+s}) F_{j,k}(x)\overline{F_{j,k}(x_r)F_{j,k}(x_s)}
  =\prod_{t\in O}e(v_j\cdot\Delta_{r_t}\Delta_{s_t}d(x_t))
  =:P_j(x,r,s)                                                     \tag{5}
\]
has no input contribution because the input supports are disjoint. At other outputs at least one of the two translations is identically zero. The identity part of \(g\) cancels on the torus. By the triangle inequality for four complex unit factors and Cauchy--Schwarz,
\[
 {\mathbb E}_{\nu,r,s}|P_j-1|^2\le
     4(4E_j+8(d_G+d_H))
     \le32(\delta_j+\kappa_{k,N})+32(d_G+d_H).                     \tag{6}
\]
This upper uses no positive independence within the outputs.

For the converse condition on \(r,s\), and replace the law of \(x_O\) by independent grid Haar coordinates. Each conditional test \(|P_j-1|^2\) lies in \([0,4]\), so this costs at most \(4m_O\) per \(j\), without a factor \(q\) or any independence assumption for \(r_t\) across outputs. Write
\[
 u_{jt}(x_t)= v_j\cdot\Delta_{r_t}\Delta_{s_t}d(x_t),\quad
 a_{jt}=\mathbb E_{x_t} e(u_{jt}(x_t)),\quad
 S_j=\sum_{t\in O}\mathbb E_{x_t}u_{jt}(x_t)^2 .
\]
Each real \(u_{jt}\) is centered for grid Haar. If \(x'_t\) is another independent coordinate, \(|u_{jt}(x_t)-u_{jt}(x'_t)|\le 8\cdot 7\|d\|_\infty<1/2\), solely a *one-output* bound. Therefore
\[
 1-|a_{jt}|^2=\tfrac12\mathbb E|e(u_{jt}(x_t))-e(u_{jt}(x'_t))|^2
   \ge 16\mathbb E u_{jt}^2,\qquad |a_{jt}|\le e^{-8\mathbb E u_{jt}^2}.
\]
Factorization of the \(q\) conditional coordinate expectations, not linearization of a \(q\)-term phase, gives
\[
 \sum_{j=1}^2 {\mathbb E}_{x_O}|P_j-1|^2
 =2\sum_j(1-\operatorname{Re}\prod_t a_{jt})
 \ge 2(1-e^{-8(S_1+S_2)}).
\]
Here \((1-z_1)+(1-z_2)\ge1-z_1z_2\) on \(0\le z_j\le1\). As \(|\ell\cdot w|^2\le3(|v_1\cdot w|^2+|v_2\cdot w|^2)\), (3) at each output gives \(\mathbb E_{r,s}(S_1+S_2)\ge q\gamma^2/3\). A uniform element of \(G\) projects to a uniform element of each projected subgroup; independence of \(r,s\) is preserved at every fixed output. Deterministically \(S_1+S_2\le qM\). For \(q>0\), concavity places \(1-e^{-8x}\) **above its chord** on \([0,qM]\); hence
\[
 \sum_j\mathbb E_{r,s,x_O\ {\rm Haar}}|P_j-1|^2
       \ge {2\gamma^2\over 3M}(1-e^{-8qM}).
\]
Combining (6) for the two holonomies and the two \(4m_O\) changes of law gives
\(32(\delta_1+\delta_2)+64\kappa_{k,N}+64(d_G+d_H)+8m_O\) at least this last lower bound. Dividing by 64 and enlarging nonnegative coefficients proves (1). When \(q=0\) it is immediate. The proof does not assume that one common native frequency works at all outputs.

## 3. Exact and approximate physical gates

For an input translation \(T_u\) on site \(a\), the conjugate input factor acts on \(\operatorname{vec}(C_N)\) by right multiplication by \(T_u^*\). If \(C_N T_u C_N^*\) equals an output product Weyl \(V_{\psi(u)}\) up to phase and \(\psi\) is a displacement homomorphism, the subgroup graph \(G=\{(\psi(u);u\ {\rm at}\ a)\}\) fixes the rank-one Choi density. Uniform probabilities on arbitrary subgroups of the input may be used. For approximate conjugacy put
\[
 e_G^2=\mathbb E_u\min_{|\theta|=1}
       \|C_N T_u C_N^*-\theta V_{\psi(u)}\|_{2,N^k}^2 .
\]
The projective vector distance is exactly the same centered normalized HS distance. For unit \(x,y\), \(\||x\rangle\langle x|-|y\rangle\langle y|\|_1=2\sqrt{1-|\langle x,y\rangle|^2}\le2\min_\theta\|x-\theta y\|\). Jensen gives \(d_G\le2e_G\), and likewise for the other input. Thus this is a quantitative obstruction to approximately routing two independent physical Weyl inputs through a common output, even for a non-Clifford gate satisfying just these partial routing tests. It does not assert that physical holonomies themselves normalize the Weyls.

For a Clifford on \(k\) sites, conjugating Weyls yields an invertible linear symplectic transformation \(S\) of \((\mathbb Z/N)^{2k}\), with possible extra scalar characters. Form its incidence graph with an edge \(a\to t\) when the \(2\)-by-\(2\) modular block \(S_{ta}\) is nonzero. If some output has at least two input neighbors, use those two full input Weyl groups in the preceding construction. Their image subgroups on that output are nontrivial, even for blocks of rank one or all entries divisible by \(41^{n-1}\), giving (2) by the unit vector identity \(\min_\zeta\|(R-\zeta)x\|^2=2(1-|\langle x,Rx\rangle|)\). If no output has two input neighbors, no row or column can be empty, by invertibility. There are exactly \(k\) edges constituting a permutation, with each surviving block invertible. The conjugation map sends each full on-site matrix algebra onto its matched matrix algebra by the Weyl basis; these star automorphisms are implemented by on-site unitaries (map a system of matrix units). After composing by their inverses and the permutation, the remaining unitary commutes with the full tensor product algebra and is scalar. Conversely a site wiring cannot have a mixed output. This argument uses neither dimension primality nor invertibility of any particular off-diagonal block.

In degree two a normalized perfect four-leg unitary tensor is maximally entangled in each balanced bipartition. Across the direct paired cut \(\operatorname{vec}(I)/N\) is a product and across the crossed paired cut \(\operatorname{vec}(\mathrm{swap})/N\) is a product. Hence each overlap of a perfect template with these two unit vectors is at most \(1/N\), by their respective Schmidt decompositions. Their mutual overlap is \(1/N\), so its degree-two Haar projection has squared norm at most \(2/[N^2(1-1/N)]\) from the two-dimensional Gram matrix. A perfect Clifford gate is entangling and (2) applies, even after normalizing its exact Haar-complementary subtraction, which changes its vector by \(O(1/N)\). More generally raw projective gap (2) implies the same positive **unphased** lower on its nonzero normalized Haar-complementary part: the collective minus identity annihilates Haar and normalization only increases this cost. One must not automatically infer the same projective transfer for arbitrary gates with nonnegligible Haar component. Both exact and approximate routing inequalities tolerate a small trace-distance perturbation of a tested density by contraction and the triangle inequality.

**Priority and boundary.** TRACE-1260 proves the three Fourier lower witnesses; TRACE-1318 supplies the actual four-leg operator comparison; TRACE-1850 used a single shared physical vertex for two synchronized pair translations. Here an arbitrary number of *shared outputs* can move by different correlated vectors under each graph, individual frequencies can differ, and only the overlap marginal must factor. Conditional phase factorization gives a quantitative saturating overlap count and degree-uniform theorem, not just a pairwise application of TRACE-1850. In particular a perfect stabilizer Choi state has no necessary nontrivial two-leg stabilizer at all. The archived one-body centered-Clifford time-spectral separation concerns a different degree and different unitary. This proof assumes neither that a near-invariant vector is Clifford nor that all quantum channels approximately route Weyls this way; the actual general two-copy Haar-complement gap, resonance spectrum and unmonitored form factor are not settled. No new external theorem is load-bearing.
