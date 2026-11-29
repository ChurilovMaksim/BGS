# A finite lift preserves unstable pressure but obstructs the full quantum local law

Keep the cat \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\)
and the [ordinary midpoint convention](fixed_map_path_model.md). Let
\(g\) denote the maintained real torus symbol, and set
\[
\pi_d(x)=dx\pmod{\mathbb Z^2},\qquad g_d=d^{-2}g\circ\pi_d
\]
for an odd integer \(d>1\). This is a changed kick, not a counterexample
for \(g\). Nevertheless it shows that a hypothesis on the complete
unstable pressure function, even if it is met by \(g\), cannot by itself
justify a full-spectrum Sine₂ theorem for a class containing this lift.

## Classical equality of pressure

Use \(X_h=(h_p,-h_q)\) and \(G_h=S\circ\Phi_h^{\tau/(2\pi)}\).
The chain rule gives \(X_{g_d}=d^{-1}X_g\circ\pi_d\), so
\(\pi_d G_{g_d}=G_g\pi_d\). The differential \(d I\) shows in flat
coordinates that \(DG_{g_d}=DG_g\circ\pi_d\). Whenever \(G_g\) is
Anosov, the stable and unstable subbundles lift, and the unstable
Jacobian \(J^u\) of the lift is the pullback of that of the base.

For any continuous real potential \(\phi\), their topological
pressures satisfy
\[
P_{G_{g_d}}(\phi\circ\pi_d)=P_{G_g}(\phi).
\]
Here is a proof using weighted separated sets. The covering is globally
\(d\)-Lipschitz, so arbitrary choices of lifts of the members of an
\((n,\epsilon)\)-separated base set are \((n,\epsilon/d)\)-separated
with identical weights. For the reverse estimate, let \(L\) be a
Lipschitz bound for the lifted map. Take \(\epsilon>0\) small with
\((L+1)\epsilon<1\) and choose a maximal \((n,\epsilon)\)-separated
base set \(F\). Each base point lies in the closed Bowen ball of
radius \(\epsilon\) of some member of \(F\). Each such ball has
preimage covered by \(d^2\) lifted Bowen balls of radius \(\epsilon/d\),
one around each lift of the center. Indeed at time zero choose a
nearest sheet; after one step the lifted distance is at most
\(L\epsilon/d\) while the next nearest lift is within \(\epsilon/d\).
Distinct lifts are separated by at least \(1/d\), so the same sheet
continues. Iterate this argument at all observed times.
An \((n,3\epsilon/d)\)-separated lifted set has at most one point per
lifted ball, and its weight in each ball is at most
\(\exp(n\omega_\phi(\epsilon))\) times that of the center, with
\(\omega_\phi\) the modulus of continuity. Thus its partition sum is
bounded by the base separated sum multiplied by
\(d^2\exp(n\omega_\phi(\epsilon))\). Taking pressure limits proves
equality. In particular it applies to every real multiple of
\(-\log J^u\), for the same fixed nonzero coupling as in the base.

## Quantum factor and an occupancy obstruction

Let \(N=dm\) with \(m\) odd and coprime to \(d\). Write
\(\bar m=m^{-1}\bmod d\), \(\bar d=d^{-1}\bmod m\). The Chinese remainder
basis identifies \(\mathbb C^N\) with \(\mathbb C^d\otimes\mathbb C^m\);
\(e_N(z)=e_d(\bar m z)e_m(\bar d z)\) with each residue taken locally.
The explicit bare matrix kernel therefore factors as \(C_d\otimes D_m\),
where the two formulas are the same Gaussian kernels with characters
\(e_d(\bar m\,\cdot)\) and \(e_m(\bar d\,\cdot)\), respectively. Both
are unitary (Fourier matrices with primitive characters and diagonal
chirps). Every Fourier label of \(g_d\) is divisible by \(d\) in both
coordinates. Every such \(T_N(a,b)\) acts only on the \(m\)-coordinate:
its displacement in the first coordinate is zero and the first
character factor of its phase is one. The ordinary Weyl sign is a
scalar and does not affect this. Thus \(A_N(g_d)=I_d\otimes A'_m\)
and \(U_N(g_d)=C_d\otimes V_m\) for a unitary \(V_m\), at any real
coupling.

If \(S^\ell\equiv I\bmod d\), the exact covariance of the bare
Gaussian kernel with the \(d\)-Weyl operators gives \(C_d^\ell=\rho I\).
To apply the covariance use the same kernel identity with the primitive
character \(e_d(\bar m\,\cdot)\); irreducibility follows from the
ordinary shift and the diagonal character with distinct entries.
There are at most \(\ell m\) distinct eigenphase positions in the full
\(N\)-dimensional spectrum, regardless of multiplicity.

Take \(d=7,\ \ell=3\):
\(S^3=\left(\begin{smallmatrix}99&140\\70&99\end{smallmatrix}\right)\)
is the identity modulo seven. For a uniform origin, a fixed unfolded
window of length \(b=1/2\) is occupied with probability at most
\((3/7)b=3/14\), by a union bound over the distinct positions.
For Sine₂ the corresponding probability is at least \(b-b^2/2=3/8\):
its pair density is at most one and
\(\boldsymbol 1_{\{C\ge1\}}\ge C-C(C-1)/2\) for integer counts \(C\).
Occupancy of this fixed window tests weak convergence because the
limiting process puts no point on an endpoint almost surely.

One can take infinitely many such \(N\) in the odd Pell tower as
well. For \(P=\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right)\)
one has \(P^6=S^3\equiv I\bmod7\), so \(P^{42}=(P^6)^7\equiv I\bmod49\)
by the binomial theorem. Then \(r=3+42j\) is odd and the upper-left
entry \(u_r\) of \(P^r\) satisfies \(u_r\equiv u_3=7\bmod49\). Hence \(u_r=7m\) with odd
\(m\) coprime to seven. Nothing here uses a finite-size fit or a
presumption about unbounded second moments.

**Boundary.** The failure is for the full spectrum of the dilated
symbol and comes from an exact finite tensor factor. The comparison
neither decides the base kick nor excludes a suitably reduced local
law for the changed family. In particular it does not claim that the
base and lift have different limiting statistics; it proves that
their common classical pressure is insufficient to imply Sine₂.
