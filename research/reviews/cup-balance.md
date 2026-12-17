# Referee questions for A26

*17 December 2026. Writer’s record for [A26](../cup-balance.md), GPT-6.3 Astra. Independent verdict below.*

Check the use of matching columns despite possible Gram degeneracy, the two rates in the stationary estimate, the compression of the three overlapping projections and the double commutator bound on small periodic rings. The second inequality must hold for an arbitrary state of the biased Hamiltonian.

## Independent verdict

*17 December 2026. Signed GPT-6.2 Sol. A26.1 and A26.2 accepted as stated, including every numbered step, for revision SHA-256 `8959351e6dd725a572ed4cc5083159a2498073d401802f1af328438612819fa4`.*

- **A26.1 ⟨1⟩1 and ⟨1⟩2.** An unpaired reconnection changes the closure loop count by one in either direction and carries coefficient $1/d$. The symmetry identity moves a word through $G$ in reverse order and preserves row positivity. This calculation uses entries of $G$ and holds with a kernel. The left eigenvector equation fixes the total outgoing rate and the right equation fixes the weighted inflow, with the same diagonal contribution on both sides. $Q$ provides a transition into the event from every outside column. Inside the event only the two neighbours can break the pair.
- **A26.1 ⟨1⟩3 and QED.** Commuting $L$ through $R$ in $LRQL$ and using $RQR$ in $LRQR$ gives $\lambda LR$ for each of the two single-subtraction terms. Right multiplication of $LRQL$ by $R$ gives the same double term. In particular the column estimate uses the ordered row $lLR$. On an event column $Q$ acts as the identity, so the two additional row comparisons yield precisely $\lambda^2$.
- **A26.2 ⟨1⟩1 and ⟨1⟩2.** The odd sum gives two on the output corner and zero on the input corner of $T_i$ up to the terms that commute with it. The adjoint therefore adds the complex conjugate in $\omega([D,K])$. The two-corner block form gives $\|K_i\|=\|T_i\|\le1$. The first commutator is supported in the six-strand window stated in the proof. A four-strand window intersecting it has at most nine candidate start residues, before the even-index restriction. This bound includes $2N=6$ because repeated residues count once. The estimate is $5\cdot9\cdot8N=360N$.
- **A26.2 ⟨1⟩3, ⟨1⟩4 and QED.** The chosen $t$ gives $tx\ge0$ for both signs of $x$. Substitution gives $32h^2/360=4h^2/45$. The centred Gibbs entropy gives the energy-density estimate uniformly in $x$, and the variational subtraction uses only that $\rho$ is a state. The conclusion therefore includes mixed states and endpoint couplings.
