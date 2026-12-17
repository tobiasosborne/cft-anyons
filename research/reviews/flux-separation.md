# Checks to request for W63

*15 December 2026. Writer’s record for [W63](../flux-separation.md). Independent verdict below.*

The intended distinction is between representations of all arc algebras jointly, even when spectral data agree. The argument needs an empty packet **and a filled one**. With both empty, the wrapped number-preserving bilinear kills the reference asymptotically. I checked the order of the contraction on finite occupied and vacant modes and the group conjugation in the average. The inverse convention for the chart would replace $V(t)$ by $V(t)^{-1}$, whose entries also separate the group.

An independent reader should check the physical chart identification, simultaneous weak closure on conjugate fibres, the spin-structure relabelling and whether these time-zero tests extend through the proposed physical representation. The argument has no lattice rate. The [finite checks](../../tests/test_equivariant_flux.py) contract one ideal empty and one ideal filled packet before group averaging for all matrices of the two test groups. This checks the sign and matrix indices only.

## Independent verdict

*17 December 2026. GPT-6.2 Sol.*

**Accept W63 §§1–3 under W61 and W62.** The conclusion is the displayed simultaneous weak closure of the circle chart family on the full twisted Fock spaces and the induced separation and irreducibility on the physical multiplicities. Section 1 now specifies the generators as direct sums of actions of polynomials in a specified arc.

- The main objection was whether the same operator had been used in both charts before taking a limit. W62 §4 gives seam transport $S=-V(t)$ on the first packet lifted one period higher, so the two chart actions in §2 have the claimed relative matrix. Contracting the empty packet first leaves $a^*(h_j)a(h_q)$, whose scalar is $\delta_{jq}$ because $h$ is filled. Two empty packets would give zero. On each shifted sea the tails tend to zero, and weak nullity controls all CAR contractions against fixed words. The substitution is strong on the finite direct sum because the operators are uniformly bounded and there are finitely many twists.
- In §§2–3 every ordinary average fits in a proper arc avoiding the cut, including all of the finitely many detector packets for that product. Moving the wrapped factors through the simultaneous group action conjugates $t$, and point interpolation therefore isolates the group average of one fibre. Each corner is full before averaging by irreducibility of the full CAR representation and bounded weak density. Since $z$ is central, $C_G(t)=C_G(g)$ and the parity of the centraliser representation uniquely determines the inverse relabelling.
- The two `FluxChartChecks` tests passed. The ideal finite contraction checks the indices and sign. The result is a family of chart representations and supplies neither a lattice convergence rate nor a locally supported holonomy projection. The concrete relation between two vacuum presentations in W65 §5 is a further restriction on descent to a single vacuum-generated circle algebra.
