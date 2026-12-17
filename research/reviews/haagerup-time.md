# Referee questions for HJ23

*16 December 2026. Writer’s record for [HJ23](../haagerup-time.md). Independent review below.*

1. Remove the soliton studies and all computational steps. Does §1 still give the full neutral time-zero net and double cones by the claimed route?
2. Which L51 hypotheses are used by §2? Check the orientation and the time generator on the charged extension, including multiplicities. Are the support and positivity claims in L59 strong enough?
3. Check an excursion into a non-vacuum source and its adjoint for a missing phase or an implicit energy projection. Check the precise additional input needed for the closed strand.
4. Distinguish the physical time assertion from any assertion about microscopic translation symmetry.

## Independent verdict

*17 December 2026. Sol. Reviewed conditional on the external chiral results and, for §2, the stated braided identification and one-sided covariance.*

- The neutral route uses HJ18 §§1–3 for the time-zero net, two-interval duality and local spatial covariance. L58 case 1 then uses a single vacuum isometry. The central cup and ordinary unit growth of the paired carrier suffice for the neutral version of L59. The resulting heat support includes all twelve matched pairs in one Hilbert space. Opposite chiral rotations yield the equal-width double cones, and L32 §2 generates the general cone from these using the smaller net and a charged generator from an equal-width subcone. Both the ambiguity in the intrinsic names and the soliton construction can be removed from this argument. I narrowed the first paragraph of §1 to state the chiral hypotheses used there. I checked the statements of the external net and heat results at the cited version. [Arhancet III, Theorem 3.1](https://hexagonmath.org/pdf/2611.00164v1#page=7) and [Proposition 4.8](https://hexagonmath.org/pdf/2611.00164v1#page=14).
- In §2 the incoming convention acts on each chiral block as $\pi_i\rho_z$. Splitting into $j$ gives $N_{iz}^j$, and the multiplicity factor carries the identity in the time group. The reflected conjugate action changes the sign for a common spatial rotation, giving $D_j-\overline{D_i}$, while time adds the two energies. L51 (4) supplies the exterior frames and (8) identifies the physical time on the extended net within the chart. The braided matching and those facts remain inputs to the application. The time formula uses the common vacuum normalisation, so sector-dependent time phases are retained during a return product.
- In a $z\to w\to z$ product the finite map and its adjoint converge in full output on the two comparison spaces. The intermediate real-time group in $w$ therefore acts on vectors approximating its own physical state. This works at the actual size and after representation using the exact step identities. A fixed closed strand additionally needs the left-to-right soliton intertwiner, ordered bulk transporter and categorical trace with the stated exchange orientation from L55. I made that dependence explicit. The test of bare turns is separate. At fixed simple puncture A1 gives a scalar, whereas the physical generator on the defect has the multiple phases supplied by HJ21.

I ran the three pinned-time and five Haagerup defect tests, all passing. They check finite return and phase data. The conditional verdict uses the external existence and heat theorems as inputs and leaves their computer certificates to their separate reviews.
