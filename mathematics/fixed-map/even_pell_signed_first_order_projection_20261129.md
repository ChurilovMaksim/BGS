# The 2-adic part of the even Pell return selects the Fourier modes

For odd \(r\ge7\), let \(N=2^s u_r\), \(s\ge1\), and \(T=2^s r\). Let \(B=\sum_{j<T}M_N^j A_N M_N^{-j}\), the first-order generator of the scalar bare return. The exact squared normalized Hilbert–Schmidt norm is
\[
 \|B\|_2^2=r\,2^{2s}\sum_{k\in\mathcal K_s}|c_{k,0}|^2/h_s(k),
 \qquad h_s(k)=
 \begin{cases}
  1, & s\le \nu_2(k)+1,\\
  2^{\max(1,s-\nu_2(k)-2)}, & s>\nu_2(k)+1.
 \end{cases}
\]
Here \(\mathcal K_s\) is the set of nonzero \(k\) with \(c_{k,0}\ne0\) if \(s=1,2\), and its even members if \(s\ge3\). The indexing convention in \(c_{k,0}\) is the Fourier mode \(e(kq+0p)\), i.e. Weyl label \((0,k)\). Thus all \(\ell=\pm1\) modes cancel in this first-order generator at every even size on the tower. At \(8\mid N\) the odd \(k\) modes also cancel, including the dominant \(0.9\cos(14\pi q)\) term. This is a statement about \(B\), the derivative at zero matrix kick after extracting the bare return phase.

## Proof of the signed projection

Write \(w=(\ell,k)\) and \(d=2^s\). The ordered average over \(T\) times groups into \(r\) translates of
\[
 \sum_{a=0}^{d-1} W_N(S^{ra}w).
\]
The residue label returns modulo \(u_r\) automatically in this inner sum, so its smallest residue period \(h\) is determined modulo \(d\). The sign at the first return is \((-1)^{\ell z_2+kz_1}\), where \(Nz=(S^{rh}-I)w\). This ratio can be read 2-adically since \(u_r\) is odd and every component is divisible by \(u_r\). If the sign is negative, cancellation in the inner sum follows by shifting by \(h\). If positive, the inner sum has \(h\) distinct orthogonal labels, each repeated \(d/h\) times with the same sign.

If \(\ell=\pm1\) and \(s=1\), \(h=1\) and \(S^r-I=2u_rP^r\) with \(P^r\equiv\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\bmod2\) gives return sign \((-1)^\ell\). For \(\ell=\pm1\) and \(s\ge2\), odd indices have displacement of minimum 2-adic valuation 1, and an even power \(m\) has \(S^m-I=2v_mP^m K\), with \(P^m\equiv I\bmod2\), \(K(\ell,k)=(2k,\ell)\), and \(\nu_2(v_m)=\nu_2(m)\). Thus \(h=2^{s-1}\), and dividing by \(N\) at \(m=rh\) gives \(z\equiv(0,\ell)\bmod2\). The sign is again negative.

If \(\ell=0\) and \(k\ne0\), put \(e=\nu_2(k)\). For odd \(m\) the minimum displacement valuation is \(e+1\), from \(2u_mP^m(0,k)\). For even \(m\) it is \(e+2+\nu_2(m)\) from \(2v_mP^m(2k,0)\). This gives the displayed formula \(h=h_s(k)\). For even \(k\) the sign is positive because both input coordinates are even. For odd \(k\) and \(s=1\), \(h=1\) and the first coordinate of \(P^r(0,k)\) is even. For odd \(k\) and \(s=2\), \(h=2\) and the even-time displacement is divisible by \(2N\). For odd \(k\) and \(s\ge3\), \(h=2^{s-2}\) and \(z\equiv(k,0)\bmod2\), giving cancellation.

For the surviving labels, the \(r\) modular positions \(S^j(0,k)\bmod u_r\) are distinct: a proper period \(d\mid r\), \(d\le r/3\), would require \(u_r\mid k u_d\) by the odd power factorization. Since \(r-d\ge4\), the Pell recurrence gives \(u_r>16u_d\), while \(0<|k|\le9\). Orbits for different values of \(|k|\) are disjoint, since \(S\) preserves \(\ell^2-2k^2\) and \(u_r\) is larger than all nonzero pair differences among these small integer norms. Opposite \(k\) also lie in disjoint orbits. An equality \(S^j(0,k)\equiv(0,-k)\) would make \(r\mid2j\) and hence \(r\mid j\), and \((0,k)\) and \((0,-k)\) are distinct modulo \(u_r\). Consequently the \(r h_s(k)\) surviving labels per \(k\) are jointly orthogonal across all \(k\), each of coefficient modulus \((d/h_s(k))|c_{k,0}|\). Summing their squares proves the identity.

## Literal variances

The integer weights \(4000^2|c_{k,0}|^2\) summed over both signs of each \(|k|\) are
\[
\begin{array}{c|rrrrrrr}
|k|&1&2&5&6&7&8&9\\ \hline
\text{weight}&80800&200&50&20200&6480000&20200&50 .
\end{array}
\]
It follows that the exact coefficients of \(r\) in \(\|B\|_2^2\) for \(s=1,2,3,4,5\) are respectively \(1.650375\), \(3.32105\), \(0.1216\), \(0.4864\), and \(0.9728\). For every \(s\ge6\) the exact coefficient is \(0.0506\,2^s\). For \(s=1,r=205\) it gives \(5413230000/4000^2\), independently of the direct signed modular aggregation. The [independent replay](../../computations/verification/even_pell_projection_replay.py) compares the formula to integer Weyl aggregation on 64 cases, including both finite certificate dimensions. The cancellation at \(s=3\) does not by itself bound the nonlinear time-ordered return or imply a fixed-coupling spectral deviation. [Canonical even signs and periods](even_pell_return_void_certificate_20261129.md) [Literal coefficients](fixed_map_path_model.md) [Second finite even certificate](even_pell_r205_grouped_return_20261129.md)

