# Sparse minorized native phase design under exact arbitrary linear conditioning

**Companion synthesis of the uniform affine total-hop calendar gap and the sparse minorized phase-marked design theorem.** Retain fixed tensor degrees p,q, actual native U_N, elementary phase Z and representation W=R_{p,q}(U_N), D=R_{p,q}(Z), and exact phase eigenspace projectors P_c. In the balanced case work on the orthogonal complement E of the permutation invariant span; in the unbalanced case E is the full space. The independently reviewed affine theorem gives uniform hard triple norm ≤1−g_{p,q,N} on E for every c_0,c_1,c_2, where one may take g≥c_r/log²N in balanced order r and g≥c_{p,q}>0 in unbalanced order. The following joint extension concerns phase experiments, not deterministic unmarked U_N^d.

## 1. Phase-twisted varying soft monitors

At each clock t choose independently a probability law \(\mu_t=\epsilon_t u_N+(1-\epsilon_t)\nu_t\) on \(\mathbb Z/N\), with u_N uniform, 0≤ε_t≤1 and arbitrary background law ν_t. For a character twist c the exact weighted one-clock representation average before W is
\[
        M_{t,c}=\sum_m\mu_t(m)e_N(-cm)D^m
                 =P_c+(1-\epsilon_t) C_{t,c}(I-P_c),
 \qquad C_{t,c}=\sum_m\nu_t(m)e_N(-cm)D^m .                               \tag{1}
\]
Indeed C is a contraction diagonal in the exact phase eigenspaces and equals the identity on ran P_c, since each factor e_N(-cm)D^m is identity there. It preserves its orthogonal complement. Thus M is a contraction and its squared norm loss on an input v is at least ε_t(2−ε_t) times the squared norm of (I−P_c)v by orthogonal Pythagoras. All these operators and W reduce E. In the balanced case their action on permutation vectors can be a scalar Fourier weight, not assumed identity for nonzero twists.

Consider three successive chronological factors at twists c_1,c_2,c_3 and minorization ε_1,ε_2,ε_3. Put \(z_0=y_0=x\in E\), \(\|x\|=1\), \(z_j=M_{j,c_j}Wz_{j-1}\), \(y_j=P_{c_j}Wy_{j-1}\), and \(d_j=\|(I-P_{c_j})Wz_{j-1}\|\). Their difference recursion is exactly
\[
     z_j-y_j=P_{c_j}W(z_{j-1}-y_{j-1})
                    +(1-\epsilon_j) C_{j,c_j}(I-P_{c_j})Wz_{j-1}.
\]
Hence \(\|z_{j-1}-y_{j-1}\|\le\sum_{k<j} d_k\), so the hard discarded norm for y at j is ≤\(\sum_{k\le j}d_k\). The hard three-clock product is \(P_{c_3}W P_{c_2}W P_{c_1}W\) and has norm ≤1−g on E by the affine triple theorem applied after the first W (unitary preserving E); therefore hard squared total loss is ≥\(1-(1-g)^2\ge g\). By Cauchy and summing the three squared hard discarded bounds,
\[
     g\le\sum_{j=1}^3\left(\sum_{k\le j}d_k\right)^2
                 \le6\sum_{k=1}^3d_k^2 .
\]
Soft squared loss is at least \(\epsilon_*\sum_{k=1}^3d_k^2\) where ε_* is the minimum of the three (ε(2−ε)≥ε). It follows that the actual soft twisted three-clock product norm on E is at most \(1-\epsilon_*g/12\). This is the exact previous soft-comparison argument with arbitrary affine hard projectors; its validity needs the uniform affine gap, not just the zero-residue theorem. It works for ε_*=0 as a trivial contraction and arbitrary backgrounds, without probability of three successful rare selections.

For any deterministic collection \(\mathcal B\) of disjoint consecutive clock triples let \(S(\mathcal B)=\sum_{B\in\mathcal B}\min_{t\in B}\epsilon_t\). Every other factor has norm≤1 on E, so every arbitrary twist calendar \(c=(c_t)\) satisfies
\[
    \left\|\prod_t M_{t,c_t}W\bigg|_E\right\|
                            \le\exp[-g_{p,q,N} S(\mathcal B)/12].          \tag{2}
\]
The product is chronological, and the bound is uniform over all twists even when the affine projectors at neighboring clocks are unrelated.

## 2. Arbitrary linear conditioning with the true event probability

Let marks m_t be independent with the respective μ_t laws and \(Y=\prod_t Z^{m_t}U_N\). Let Λ:\((\mathbb Z/N)^d\to(\mathbb Z/N)^k\) be any integer linear map, not necessarily surjective for this conditional statement, and t0 a target with positive event probability \(p_0=\Pr(\Lambda m=t_0)>0\). Exact finite character orthogonality gives
\[
  \mathbb E[R_{p,q}(Y)\mid\Lambda m=t_0]
    =\frac1{N^k p_0}\sum_{\xi\in(\mathbb Z/N)^k}
                    e_N(\xi\cdot t_0)\prod_t M_{t,(\Lambda^T\xi)_t}W .    \tag{3}
\]
Unlike the uniform surjective case, event probability is **not** replaced by N^-k. This is simply the Fourier expansion of the normalized event indicator followed by independence in the original unconditioned experiment; no independence after conditioning is assumed. The balanced invariant span is fixed by every realization and reduces every expectation, so its conditional operator is identity there exactly. On E, (2) and the N^k Fourier terms cancel the N^-k prefactor to give
\[
  \boxed{\left\|\mathbb E[R_{p,q}(Y)\mid\Lambda m=t_0]-\Pi_{p,q}\right\|
                \le p_0^{-1}\exp[-g_{p,q,N} S(\mathcal B)/12],}            \tag{4}
\]
where Π is the Haar balanced permutation projector for p=q and zero for p≠q. For mixed trace moments the prefactor is at most \(N^{p+q}\) times (4), the full tensor dimension (soft averages need not have low rank). Therefore if \(S(\mathcal B)/(\log N)^3\to\infty\) and \(\log(1/p_0)=o(S(\mathcal B)/(\log N)^2)\), all fixed mixed trace moments converge to circular complex Gaussian values under this conditioning. Tightness, higher-moment uniform integrability and characteristic Taylor argument imply the same weak law as before. This is uniform in all conditional experiments satisfying these bounds. There is no assumption of independence or positivity of a weighted representation after conditioning.

## 3. Sparse deterministic-background example with growing exact constraints

At d\(\asymp N\) choose a constant minorization ε_N=(log N)^4/d (eventually <1), deterministic background marks h_t arbitrary, and at each clock choose h_t with probability 1−ε_N or an independent uniform mark with probability ε_N. Let Λ be **any** integer k-row map and condition on the target Λh, with k=o(log N). Subtracting h coordinatewise, each shifted mark has law (1−ε_N)δ_0+ε_N u_N (uniform law invariant under shifts). Every Fourier coefficient of this law is real nonnegative: 1 for c=0, 1−ε_N for c≠0. Finite character orthogonality then gives
\[
       p_0=\Pr(\Lambda(m-h)=0)
        =N^{-k}\sum_\xi\prod_t \widehat\mu'_t((\Lambda^T\xi)_t)
        \ge N^{-k} >0,
\]
since all terms nonnegative and ξ=0 contributes 1. Disjoint consecutive clock triples give S≥(d/3−1)ε_N\(\asymp(\log N)^4\). Thus p_0^-1≤N^k and its log o(log²N), meeting (4)'s conditions for every fixed tensor degree. Consequently the conditional product has all fixed mixed trace moments and weak circular Gaussian trace law, even with k=o(log N) arbitrary linear homogeneous constraints relative to the background mark vector.

Moreover the number B of selected uniform marks (including accidental equality to background) is binomial(d,ε_N) in the unconditioned experiment. Let M=d ε_N=(log N)^4. By the elementary Chernoff inequality \(\Pr(B>\lceil3M\rceil)\le e^{-(4-e)M}\) using \(\mathbb E e^B\le e^{(e-1)M}\). After the linear conditioning this removed probability is at most \(e^{-(4-e)M}/p_0\le N^k e^{-(4-e)M}\), still superpolynomially small. Conditioning further on B≤⌈3M⌉ preserves each fixed trace moment by the bound \(|\operatorname{Tr}Y|^{p+q}\le N^{p+q}\) (conditional expectation difference bounded by twice that norm times the removed conditional probability) and preserves weak law. The resulting ensemble has a deterministic O(log⁴N) budget of altered clocks, arbitrary deterministic background h, and all specified exact linear constraints; it still has the same Gaussian trace law. This is an actual marked product theorem, not an inference that a deterministic phase calendar within its support, in particular the no-mark word U_N^d, has any prescribed trace magnitude. The comparison (4) explicitly fails to control conditioning of probability too small; in this example the no-selected-mark event probability is approximately e^-M, far below the inverse loss budget. No unmarked static or BGS result is asserted.
