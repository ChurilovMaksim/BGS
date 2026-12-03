# Spectral readout by a nonzero physical winding

For each odd \(N\ge3\), some nonzero integer charge determines every
eigenphase of the [physical propagator](fixed_map_path_model.md), with
exact multiplicities. The input is the whole time series on the
compatible Bloch fibres, which change with time. The charge depends on
\(N\) and can be large. This gives neither a Heisenberg-time readout
bound nor the pair law.

Let \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), and \(P_s,P_u\) denote the
stable and unstable projections for \(S\). Use
\(\Omega(x,y)=x_1y_2-x_2y_1\), \(e(x)=e^{2\pi ix}\), and the plane
Weyl convention
\[
 W(v)f(x)=e(Nv_2(x-v_1/2))f(x-v_1),\qquad
 W(v)W(w)=e(-N\Omega(v,w)/2)W(v+w).
\]
Write \(K(a)=\exp(iN\tau\operatorname{Op}_N(g(\cdot+a)))\) for real
phase-space translations \(a\), \(V(a)=K(a)M_N\), and \(U=V(0)\).
The common metaplectic phase is chosen as in
the [translated Bloch word](physical_bloch_cross_interference_20261203.md).

## Factorization and continuation in time

For \(k\in\mathbb Z^2\) and \(m\ge1\), set \(v=(S^m-I)^{-1}k/N\).
By the [exact plane character formula](physical_dense_winding_mass_and_sign_20261202.md),
\(W(v)\) maps the untwisted fibre to the lattice character
\(n\mapsto e(-N\Omega(n,v))\), in the lattice convention
\(R_n=(-1)^{Nn_1n_2}W(n)\). This fibre is preserved by the \(m\)-step
return since \(N(L^m-I)v=-L^m k\) is integral. Let \(T_{m,k}\) be
the return trace there. Conjugate the plane word by \(W(v)\): its kick
translations are \(S^jv\), and its final metaplectic factor becomes
\(e(N\Omega(v,L^m v)/2)W((L^m-I)v)M_N^m\), where the operator computation
is made on the plane before restricting. Moving the Weyl insertion
to the right by exact covariance gives
\[
 T_{m,k}=\epsilon_{m,k}\operatorname{Tr}
   [V(v)V(Sv)\cdots V(S^{m-1}v)W(-k/N)],\quad
 \epsilon_{m,k}=e(N\Omega(v,L^m v)/2).
\]
The insertion \(W(-k/N)\) preserves the untwisted fibre; no replacement
by an integer lattice generator is made.

Put \(s_j=-\lambda^{-j}P_s k/N\), \(u_j=\lambda^{-j-1}P_u k/N\).
Then \(S^jv=(s_j+u_{m-1-j})/(1-\lambda^{-m})\). Unitary Duhamel
and the finite Weyl expansion give
\(\|V(a)-V(b)\|\le C_g N|\tau|\,|a-b|\).
For \(r=\lfloor m/2\rfloor\), retain only \(s_j\) on the first \(r\)
factors and only \(u_{m-1-j}\) on the rest. The sum of the discarded
translation sizes, including the denominator correction, is
\(O_S(|k|\lambda^{-r}/N)\).

Define unitary endpoint factors by norm limits, with finite products
taken in the indicated orders:
\[
 B_s(k)=\prod_{j\ge0}^{\nearrow} U^j[V(s_j)U^*]U^{-j},
 \qquad
 B_u(k)=\prod_{j\ge0}^{\searrow} U^{-j}[U^*V(u_j)]U^j.
\]
The factor differences from identity are summable, with tail
\(O_{g,S}(|\tau||k|\lambda^{-R})\) beyond index \(R\).
Factoring the truncated halves and cyclically moving factors inside
the trace proves
\[
 |\epsilon_{m,k}^{-1}T_{m,k}-\operatorname{Tr}(U^mD_k)|
 \le C_{g,S}N|\tau||k|\lambda^{-\lfloor m/2\rfloor},
 \qquad D_k=B_u(k)W(-k/N)B_s(k).
\]
In particular \(D_k\) is independent of \(m\). It also satisfies
\(UD_{Sk}U^*=D_k\) exactly. Indeed put \(a=-P_s k/N\), \(b=P_u k/N\),
and \(E(x)=V(x)U^*\). Reindex the products to get
\(UB_s(Sk)U^*=E(a)^*B_s(k)\) and \(UB_u(Sk)U^*=B_u(k)E(b)\).
The remaining middle factor is \(K(b)W(-k/N)K(a)^*=W(-k/N)\),
by \(b=a+k/N\) and exact Weyl translation covariance.

A direct stable/unstable computation gives
\(\Omega(v,L^m v)=-\frac{1+\lambda^{-m}}{1-\lambda^{-m}}\Omega(P_u k,P_s k)/N^2\).
Thus the scalar has an exponential limit
\(\epsilon_{\infty,k}=e(-\Omega(P_u k,P_s k)/(2N))\).
The difference between \(\sum_{m\ge1}z^m T_{m,k}\) and
\(\epsilon_{\infty,k}\operatorname{Tr}(D_k zU(I-zU)^{-1})\)
extends holomorphically to \(|z|<\sqrt\lambda\), by the exponential
coefficient bound. Its only possible poles are therefore inverse
eigenphases of \(U\).

## A charge with no missing poles

For \(t\in\mathbb Z^2\), \(W(-2t)=I\) on the untwisted fibre. Put
\(a_i(t)=-2S^iP_st=2S^iP_ut\bmod\mathbb Z^2\), using the stable
representative at \(i\ge0\) and the unstable one at \(i<0\).
Its circular distance to zero is \(O(|t|\lambda^{-|i|})\).
The endpoint definition gives the chronological word
\[
 D_{2Nt}=\prod_{i\in\mathbb Z}^{\nearrow} U^i V(a_i(t)) U^{-i-1}.
\]
For increasing integers \(d_\ell\) separated by more than \(2R\),
take \(t_*=\sum_{\ell=1}^{b} S^{-d_\ell}t\). Then
\(a_i(t_*)=\sum_\ell a_{i-d_\ell}(t)\) on the torus. Truncate each
translated pulse to \(|i-d_\ell|\le R\); they are then disjoint.
Unitary telescoping to truncate and then restore individual tails gives
\[
 \left\|D_{2Nt_*}-\prod_{\ell=1}^b
    U^{d_\ell}D_{2Nt}U^{-d_\ell}\right\|
 \le C_{g,S} bN|\tau||t|\lambda^{-R}.
\]
Given \(\eta>0\) and \(t\ne0\), choose a recurrent power \(b\) with
\(\|D_{2Nt}^b-I\|<\eta/3\), using simultaneous recurrence of finitely
many eigenphases. Choose \(R\) for a tail \(<\eta/3\). Then choose
arbitrarily large recurrent \(p>2R\) with \(Cb^2\|U^p-I\|<\eta/3\)
and take \(d_\ell=\ell p\). Conjugation telescoping yields
\(\|D_{2Nt_*}-I\|<\eta\). The vector is nonzero since its unstable
projection is \((\sum_\ell\lambda^{-d_\ell})P_ut\ne0\).

Take \(\eta<1/(2N)\) and \(k=2Nt_*\). For every spectral projection
\(\Pi_\zeta\) of \(U\), the trace \(\operatorname{Tr}(\Pi_\zeta D_k)\)
differs from \(\operatorname{rank}\Pi_\zeta\) by less than \(1/2\).
Hence every eigenvalue yields a visible simple pole at \(1/\zeta\)
with residue \(-\epsilon_{\infty,k}\operatorname{Tr}(\Pi_\zeta D_k)/\zeta\).
After removing the known scalar and residue factor, round its real part
to the nearest integer to recover multiplicity. Finally, for each fixed
\(k\ne0\) the compatible character is eventually nontrivial: if
\((S^m-I)^{-1}k\) were integral infinitely often it would converge to
an integer on the irrational stable line, whereas its limit
\(-P_sk\ne0\) is not integral. The proof uses all times and says
nothing about the spacing between the recovered poles.
