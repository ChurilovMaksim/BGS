# At an actual fixed-map dimension the unnormalized forward renewal determinant has an interior zero

**BGS-TRACE-480 (scoped).**

The positive singular-gap comparison for the [marginally normalized transport](physical_native_resolvent_transport_gap.md) does not make the **unnormalized** renewal I+T⁺ zero-free. In fact even the previously open-looking finite-dimensional implication fails for the exact fixed-τ operator, not just for an artificial comparator.

Let N=3, z=−ir and w=conjugate(z). Write X=z U₃(I−z U₃)⁻¹. By the definition of the two-variable gap transfer, T⁺(z,w)_ij=|X_ij|². The matrix I+T⁺ is real but need not be symmetric. For the genuine τ=10⁻⁸⁰ there is some r*∈(0,4/5) with
~~~
                 det[I+T⁺(−ir*,ir*)]=0 .
~~~
Already at r=4/5 the real unit vector f=(0,1,−1)/√2 has fᵀ[I+T⁺]f<−1/2. This statement concerns an actual finite native dimension. It does not characterize zeros for all large N, or imply failure of accretivity in the asymptotic fixed-radius regime.

To prove this, the bare M₃ in native convention is exactly the positive DFT: M_xy=exp(2πi xy/3)/√3. Hence M² interchanges indices 1,2, M⁴=I, and Mf=i f. For the bare X₀=zM(I−zM)⁻¹=(zM+z²M²+z³M³+z⁴I)/(1−z⁴), direct addition of entries gives
~~~
  X₀,11−X₀,12 = r/(1−r),                X₀,11+X₀,12=(i r/√3−r²)/(1+r²),
  X₀,01=−i r/[√3(1+r²)] .
~~~
Thus f is an eigenvector of I+|X₀|^(∘2) with eigenvalue 1−r³/[(1−r)(1+r²)], equal to −23/41 when r=4/5. In the real orthonormal basis e₀,(e₁+e₂)/√2 its complementary block has diagonals at least one, and off-diagonal √2|X₀,01|²≤√2/12 because r²/(1+r²)²≤1/4. Both remaining eigenvalues exceed 7/8. The bare real determinant is negative and its smallest singular value is ≥23/41.

The needed generator estimate can be checked directly at dimension three: 7≡1 (mod 3), so r(j/3)=1−cos²(2πj/3) is either 0 or 3/4. The diagonal of A₃ is 9/10 or −21/40±3√3/800, of absolute value at most 9/10, and each of the two off-diagonals has absolute value at most (5/1000)(3/4)=3/800. Thus ||A₃||≤363/400<1 by its Hermitian row-sum bound, and ||U₃−M₃||≤3τ||A₃||<4τ. Both spectra lie on the unit circle. The exact resolvent identity yields ||X−X₀||≤r||U₃−M₃||/(1−r)²≤80τ at r=4/5. Both X matrices have norm ≤4, so each squared-entry difference has modulus ≤640τ, and the difference of the two real 3×3 renewal matrices has operator norm ≤1920τ. The perturbed Rayleigh quotient is still <−1/2. The real line segment connecting the two renewal matrices stays invertible by the bare singular-value margin, so the determinant of the actual one is strictly negative. At r=0 it is +1; continuity along the genuine fixed-map radial line gives the claimed zero. This uses the bare algebra only to certify the sign margins of the literal matrix, not as a substitute for its resolvent.

An exact rational bisection of the bare cubic narrows the actual sign bracket to width <1.1×10⁻⁴⁸, centered near 0.738983621504506237323462540671087550723774776. At each rational endpoint the absolute bare f-eigenvalue still exceeds 1920τ, and the same positive complementary-block and perturbation estimates hold uniformly for r≤4/5. Thus the rational endpoints in the receipt rigorously bracket an actual zero, independently of the printed 145-digit determinant check. No uniqueness for the perturbed zero is asserted.
