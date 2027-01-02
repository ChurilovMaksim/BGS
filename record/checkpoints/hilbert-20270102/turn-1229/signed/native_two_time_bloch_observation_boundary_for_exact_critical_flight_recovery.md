# A two-time Bloch observation boundary for the actual unmarked sectors

Use the literal plane lift and normalized position-comb bases of TRACE1242 §1 (with the zero-fibre normalization of BGS-FM-001), not freely chosen bases on different fibres. At dimension \(d=41^k\) let \(V_{d,\chi}(t):\mathcal H_\chi\to\mathcal H_{L^{-T}\chi}\) be the actual one-step matrix between those bases. A family of labels under consideration includes its images and preimages under \(L^{-T}\). Fix \(K\subset\overline{\mathbb Q}\), a number field; no special algebraic constants are supplied by default. Write \(e(x)=e^{2\pi i x}\). The reference coupling is the same \(\tau=10^{-80}\).

* If every sampled boundary coordinate has 41-power denominator, then even the union over **all** such Bloch fibres, all tower dimensions, all rational multiples of the time and all finite orders of coupling derivatives still obeys the bounded-degree critical and complementary sector obstacles of 0b5d7c28 / aae55c19. The same holds if the denominators are permitted an arbitrary **fixed** prime-to-41 factor \(C_0\): both separately paired sector scores and each canonical tent component at every sufficiently large observed level avoid all nonzero polynomials of fixed degree over this one common observation field (uniformly for \([K:\mathbb Q]\le D\)).
* In contrast, already at a **single** dimension \(d=41^k\), allowing all rational Bloch fibres at **only the two prescribed times \(0,\tau\)** yields a field containing every root of unity AND every original geometric label coefficient \(\beta_{d,m}(x;\tau)\) in the all-character comb convention, hence the actual complex unmarked critical and complementary sums at **every** finite physical clock of that dimension and their canonical tent observables. The latter are rational functions over \(K\) of finitely many of the original matrix entries, without adjoining any nonrational Fourier coefficients by hand. The algebraic constants of the rational-fibre field are **exactly** \(K(\mu_\infty)\), already with those two times, and unchanged on adjoining every rational time and all derivatives. A fixed common choice of metaplectic phase, if used to compare trace conventions, cancels in the pair observables; the physical normalization is fixed throughout.
* The two assertions treat opposite ends of a genuine measurement restriction. It is not claimed that every rational fibre is necessary, that a minimal finite set has been determined, or that the exact finite reconstruction is an efficient numerical algorithm. The lower assertion forbids only bounded algebraic degree and does not exclude arbitrary approximations.

## 1. A fixed tame-conductor bound for every Taylor coefficient on the first library

For coordinates in \(C_0^{-1}\mathbb Z[1/41]/\mathbb Z\), \(C_0\) positive and prime to 41, the same is true of every intervening or output label since \(L\) is unimodular integral. In combs of TRACE1242 §1 a position representative is \(q_0=(j+\delta)/d\). Fourier translations in the literal finite kick use displacement \((-\ell/d,k/d)\) and coefficient \(e\) of the standard linear midpoint phase (denominators divide twice a product of the position denominator and a power of \(d\)); the character correction in crossing the end of the comb is \(e(\pm\alpha)\). The scalar Fourier dictionary is in \(\mathbb Q(i)\). In particular all these phases have orders dividing \(8C_0^2\) times some power of 41; no per-step growth of the prime-to-41 part is needed.

For the bare twist-to-twist metaplectic matrix use exactly the comb calculation in TRACE1242: split \(n=a+Bh\) with \(B\) a multiple of 8 and four times the denominators of \(\alpha\) and \(q_0\). One may take \(B=8C_0\,41^b\) for sufficiently large \(b\). The comb coefficients are finite sums of
\[
 e_8(1)e\!\left(-\alpha a-d[3Q^2-2Q(q_0+a)+3(q_0+a)^2]/8\right)
\]
times rational normalizations and \(\sqrt d\). For the actual output component it suffices to evaluate at its representative \(Q=(j'+\delta')/d\): extraction from the output comb at this representative introduces no variable phase. Both \(Q,q_0+a\) have prime-to-41 denominators dividing \(C_0\); the quadratic in the phase hence costs at most \(8C_0^2\) away from 41. The coefficient from the intermediate Dirac comb is \(4/(dB)\), rational. The common finite phase specifying the zero-fibre normalization lies in this same field: equivalently compare the zero-fibre \(00\) coefficient of this lift with the prescribed nonzero \(d^{-1/2}\in\mathbb Q(\zeta_d)\). Thus the finite matrices at zero lie entrywise in
\[
                     J_\infty^0=\mathbb Q(\zeta_{8C_0^2},\mu_{41^\infty}).
\]
At rational times the matrices have algebraic-coefficient exponential-polynomial continuations (the finite Hermitian fibre generators), and their Taylor coefficients at zero lie in \(J_\infty^0\) (ordinary powers of the generator). Both properties persist under derivatives, conjugates and products along finite itineraries. Coefficients in a proposed finite relation therefore have all their Taylor coefficients at zero in \(K(\zeta_{8C_0^2},\zeta_{41^s})\) for some finite \(s\) depending on the measurements, not on Taylor order. Apply the first-collective-jet proof of 0b5d7c28 and the all-level conductor estimate of aae55c19, with the fixed field \(K(\zeta_{8C_0^2})\) of degree at most \(D\varphi(8C_0^2)\). The same actual bare conjugate table 64e5945c gives the asserted separate critical, full remainder and canonical scalar bounds. No automorphism is applied to an evaluated nonzero-time matrix.

## 2. A single raw Fourier coefficient covers every level, including \(d=41\)

In aae55c19's decomposition \(A=C+iD\), put \(r_4(z)=(2-z^7-z^{-7})(2+z+z^{-1})=4r(q)\) at \(z=e(q)\). The real and imaginary parts of the **raw Fourier coefficients**, with \(T_d(\ell,k)\) fixed (not entrywise complex conjugation), give the integer dictionaries of \(4000 C,4000 D\). On the combined mode \((\ell,k)=(-1,-17)\) of the commutator the only possible pair is
\[
 (4000C)_{(-1,-8)}=3,\qquad(4000D)_{(0,-9)}=-5 .
\]
Indeed the \(p\)-offdiagonal powers have \(|k|\le8\); the real diagonal has \(|k|\le8\), and only the sine term in the imaginary diagonal reaches 9. The displayed values use \([z^{-8}]r_4=-1\), \(\cos\alpha=-3/5\). For \(d\ge41\) no other product labels can alias with \((-1,-17)\). By the exact raw Weyl law this commutator coefficient, up to orientation, is
\[
                       -15(\zeta_d^{9\,2^{-1}}-\zeta_d^{-9\,2^{-1}})\ne0 .
\]
This gives (2) of aae55c19 with **no** large-\(d\) proviso on the entire 41-tower. In particular already at each such single size, the entries on the zero fibre at \(0,\tau\) generate a field containing \(i,\zeta_d\). All original coefficients of \(A_{d,0}\) are in this field, not auxiliary data.

## 3. Recover any rational boundary character by a two-column physical commutator

For \(\chi=(a,0)\), \(a\in\mathbb Q/\mathbb Z\), take the unique preimage \(\chi'=L^T\chi\) in the one-step label map. From the two actual matrices form
\[
 X=V_{d,\chi'}(\tau)V_{d,\chi'}(0)^{-1}=e^{i\tau d A_{d,\chi}} .
\]
With the comb of TRACE1242, a wavefunction obeys \(\psi(q+1)=e(-a)\psi(q)\). The literal kick has only the position shifts \(0,\pm1\). Consequently in the position basis the interior entries of \(A_{d,\chi}\) are exactly those of \(A_{d,0}\) while the two end links acquire opposite phases:
\[
 A_{d,\chi}=A_{\rm int}+y W_+ + y^{-1}W_-,\qquad y=e(a).
\]
Here \(W_+\) and \(W_-\) are the singleton matrices at \((0,d-1)\) and \((d-1,0)\) with their unmodified values from \(A_{d,0}\); \(A_{\rm int}=A_{d,0}-W_+-W_-\). This follows either by shifting each comb by one site or by its quasi-periodic boundary condition; there are no uniformly distributed phase factors on the interior links in this fixed comb gauge. Reversing the comb convention only interchanges \(y\) with \(y^{-1}\).

Both end-link entries are nonzero, and so is the adjacent interior \(d-2\leftrightarrow d-1\) link. In the actual midpoint symbol BGS-FM-001 these absolute coefficients are \(r(\tfrac12-j/(2d))/200\) at \(j=1,3\): indeed \(r(\tfrac12-j/(2d))=(1+\cos(7\pi j/d))(1-\cos(\pi j/d))>0\) for \(j=1,3,\ d\ge41\). This checks the potentially small actual wrap of the specified sparse kick, not just a generic tridiagonal matrix.

Now \(X\) has exactly the same eigenspaces as \(A_{d,\chi}\): the eigenvalues of the latter are real algebraic, and their literal exponentials are distinct on distinct eigenvalues by Lindemann–Weierstrass. The two columns \([W_+,X]\), \([W_-,X]\), viewed as vectors of matrix entries, are linearly independent over \(\mathbb C\). If a linear combination vanishes, \(Y=uW_++vW_-\) commutes with the generator. But the \((0,d-2)\) entry of \([Y,A_{d,\chi}]\) is \(u(W_+)_{0,d-1}(A_{d,0})_{d-1,d-2}\), and its \((d-2,0)\) entry is \(-v(A_{d,0})_{d-2,d-1}(W_-)_{d-1,0}\). Both products of fixed coefficients are nonzero. Hence \(u=v=0\). Solve the ordinary rank-two linear system
\[
 y[W_+,X]+y^{-1}[W_-,X]=-[A_{\rm int},X]
\]
on a nonzero two-entry minor. All matrix coefficients belong to the unchanged two-time entry field, by §2; so \(y\) belongs to it. This proves unconditional recovery of \(e(a)\) for every rational \(a\) at each single 41-tower level, without preassigning a root of unity to an abstract twist label, assuming that a finite eigenbasis belongs to the field, or differentiating the physical data.

Every finite algebraic constant in the full rational-fibre library belongs to \(K(\mu_\infty)\): for finitely many labels take \(C_0\) to be the prime-to-41 part of a common denominator and apply the constant-field first-nonzero Taylor quotient of aae55c19 with §1. Conversely the raw two-time library already contains every root of unity by the preceding construction. This proves the claimed exact constant field.

## 4. Actual finite reconstruction, not just the abstract constant field

For every finite physical \(m\), all the characters \(\chi\) of the physical winding group \(G_m\) are rational boundary labels and their intervening \(L^{-T}\)-iterates are rational. Each transfer trace is therefore the trace of a finite product of the \(\tau\)-matrices in the full library. In the same finite convention as TRACE1242 §1 and TRACE1958 §1, the vector of grouped coefficients \(\beta_{d,m}(x;\tau)\) is the inverse finite Fourier transform of these traces. All entries of this inversion are rational multiples of roots of unity, now proved to lie in the same measured two-time entry field, without a splitting-field oracle. Unitarity makes conjugate entries available by inverse transpose, even if they were not separately included as inputs. With the fixed actual finite \(0/1\) mask for the corresponding geometric pair subset, its sum of \(\beta_x\overline{\beta_y}\) is then a rational expression in finitely many measured numbers. In particular one obtains the original critical subtotal, the same-geometry subtotal, their full complement and the actual tent sums. This uses all-character inversion at the unchanged observed dimension; it is not an inversion from the single untwisted form factor. No statement about practical sampling accuracy, a finite-\(N\) cost bound for searching the true mask, or the \(-4/3\) limiting law follows.
