# A general resonant Jacobi family: block component at two observations, full group at three

**General companion to TRACE-2037.** This statement concerns an enlarged class of quantum Jacobi systems. It does not replace the prescribed map in a BGS comparison. Let \(L\ge3\) and \(h\ge3\) be odd integers, \(N=Lh\), \(v=2^{-1}\pmod N\), \(z_j=e_N(j+v)\), and let \(D=Z^h\) in the raw Weyl convention. Suppose \(M\) is an algebraic-entry unitary with **no zero entry** and
\[
             MDM^*=\eta T_N(Bh,Ch),\qquad \gcd(B,L)=1.
\]
Only this one exact covariance is required; ordinary flat metaplectics satisfying it are examples. Here \(\eta^L=1\), since both raw matrices have \(L\)-th power identity. Take any Hermitian algebraic-entry Jacobi matrix \(A\) on the cycle, with arbitrary real algebraic diagonal, and forward bonds
\[
 A_{j,j+1}=g(z_j)\sum_{\nu=-1}^1 c_\nu z_j^\nu,\qquad
 g(z)=2-z^L-z^{-L},\qquad c_{-1}c_0c_1\ne0,
\]
where the \(c_\nu\) are algebraic; put the Hermitian conjugate on the reverse bonds and zero elsewhere. For nonzero real algebraic \(s\) put \(T_i=e^{isA}MZ^{b_i}\) with arbitrary integer offsets. The first pair \(D,T_0^*DT_0\) has identity component conjugate to \(\mathcal H=SU(h)^L\). Writing \(\ell=L/\gcd(L,h^2)\), its component group has order \(L\ell^2\), with the exact normal forms below. Adding \((T_1T_0)^*D(T_1T_0)\) gives a dense subgroup of \(SU(N)\).

**Proof.** In the physical frame \(MZ^{b_0}\), the two generators are \(D'=MDM^*\) and \(E_s'=e^{-isA}De^{isA}\), as in [TRACE-2037](native_seven_letter_third_observer_restoration.md). At each bond with \(z_j^L=1\), \(g(z_j)=0\), giving \(L\) equally spaced cuts and hence \(L\) consecutive coordinate blocks of size \(h\). The forward coefficient might have *additional* zeros from the trigonometric factor; the argument only needs that the indicated coarse blocks are preserved. \(E_s'\) fixes these blocks and \(D'\) cycles them by \(-B\), so the entire parameter family normalizes \(\mathcal H\).

On raw Weyl labels \((a,d)\) the two Fourier characters of the commutator jet are \(Bd-Ca,-a\bmod L\). The second kills the diagonal and separates the two shifts \(a=\pm1\). On the forward shift, a lane \(\nu=-1,0,1\) contributes exactly \(c_\nu z_j^\nu g(z_j)\); its powers \(\nu,\nu\pm L\) all lie in that same residue. These three lane residues are distinct even at \(L=3\). Since \(B\) is invertible modulo \(L\), the first difference kills at most one of them. Thus the Lie jets contain two independently scaled forward shifts with weights \(z_j^{u}g(z_j)\), \(z_j^{u+e}g(z_j)\), \(e=1\) or \(2\), and their adjoints; the scalar multipliers and the nonzero \(c_\nu\)'s have been removed separately. This derivation is valid even if the unsplit bond coefficient cancels at another site.

Their three diagonal commutators as in TRACE-2037 §1 give second-difference edge eigenvalues for \(g^2,z^e g^2,z^{-e}g^2\). In the same characteristic-two primitive-root reduction, write \(\gamma\) for the primitive \(N\)-th root and \(t=z^{2L}\). The triple is
\[
 A_0(t+t^{-1}),\qquad z^e(A_+t+A_-/t),\qquad z^{-e}(A_+/t+A_-t),
\]
where \(A_0=\gamma^{2L}+\gamma^{-2L}\), \(A_\pm=\gamma^{2L\pm e}+\gamma^{-(2L\pm e)}\). Here \(A_0\ne0\) because \(N\nmid4L\) (\(h\) is odd and at least three); \(A_+\ne A_-\) because \(N\) divides neither \(4L\) nor \(2e\). Exactly as before the first value fixes \(t\) up to reciprocal, and the two linear expressions in \(t,t^{-1}\) cannot vanish together. On each admissible \(t\) the remaining triple therefore singles out \(z^e\), hence \(z\) since \(N\) is odd and \(e\in\{1,2\}\). Any joint fibre in characteristic zero likewise has at most two labels. The ratio \(z^e\) of the two forward weights separates every pair of uncut edges in it. Thus each nonzero-\(g\) forward and reverse matrix unit lies in the jet algebra. The \(L\) paths give \(\bigoplus\mathfrak{sl}_h\).

TRACE-2037 §2 applies word for word to this block normalizer: the fixed block-group tensor space is invariant for all \(s\); its orthogonal complement is rational in the coordinate basis by the integer block Lie equations. On that fixed complement the infinitesimal contradiction gives a nonzero exponential-polynomial rank minor. The Hermitian algebraic \(A\) has algebraic spectral projectors, so the same Lindemann–Weierstrass transfer (EXT-POPESCU-2023, Theorem 3.2) and left-Haar-translation argument put all of \(\mathcal H\) inside the two-date closure at every specified \(s\). No trace condition on \(A\), nor determinant convention for \(M\), is needed: the observable generators themselves are conjugates of determinant-one \(D\).

In the quotient by \(\mathcal H\) record source-block determinants and the block permutation. With blocks indexed from the cut \(c=-v\), the diagonal image \(e_0\) of \(E_s'\) has entries
\[
    (e_0)_j=e_L\!\left(hc+h(h+1)/2+jh^2\right)
           =e_L\!\left(h^2(j+2^{-1})\right),
\]
where the inverse of two on the far right is modulo \(L\). This follows by summing \(h\) consecutive coordinate labels and cancelling both restricted kick determinants. Thus \(e_0^\ell=1\) and the slope has order exactly \(\ell\). The image \(d_0\) of \(D'\) cycles the blocks by \(-B\) and has order \(L\). The commutator \(c_*=[d_0,e_0]\) is the central constant \(e_L(Bh^2)\) in every block determinant, of order \(\ell\). Every element is \(d_0^i e_0^j c_*^k\), distinct for \(i\bmod L,\ j,k\bmod\ell\), as witnessed respectively by its permutation, slope after removing \(d_0^i\), and constant. The finite image is closed, establishing the component and the order, including composite alphabets and intermediate \(1<\ell<L\).

At the third chronological date §4 of TRACE-2037 yields both \(\mathfrak h_\mathbb C\) and its \(M Z^{b_1}\)-conjugate after undoing the block-preserving kick. Every diagonal root difference from two ordered edges carries at most two positive and two negative units, so cannot be a nonzero constant on any block of size at least three. A generic block-traceless diagonal separates all ordinary off-diagonal weights. The conjugate of one within-block matrix unit has all entries nonzero by the assumed support of \(M\), even after the offset. Interpolating in that diagonal adjoint again gives all of \(\mathfrak{sl}_N\), hence the full \(SU(N)\) closure.

**Specialization and boundaries.** The literal seven-frequency native operator has \(L=7,\ B=4,\ C=3,\ c_0=e^{-i\alpha}/400,\ c_{\pm1}=e^{-i\alpha}/800\), with its prescribed algebraic diagonal. Its previously proved finite \(N=7\) exception uses that its diagonal at \(h=1\) is scalar; no three-date conclusion for an arbitrary different diagonal at \(h=1\) is claimed. The general construction changes the kick when \(L\) changes, and does not ascribe these block obstructions to the original seven-frequency kick at other alphabets. Neither density result is a dimension-uniform gap.
