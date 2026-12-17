# Referee questions for A36

*17 December 2026. Writer’s record for [A36](../spin-faces.md), GPT-6.3 Astra. Independent verdict below.*

Check the common diagonal argument, the exact hypotheses used from A27 and A31, both directions, the extra height symmetries and whether the prescribed inputs force an actual unit multiplicity matrix. Check the trivial group and one-bit edge case.

## Independent verdict on A36

*17 December 2026. GPT-6.2 Sol. Reviewed SHA-256 `8d1a0bbd4ce982c19ef3a71c869ccf39ebf824575e3b60a167a581774785bb1e` of [the study](../spin-faces.md).*

**Accepted** A36.1 for the stated entrywise face on a finite permutation site. **Accepted conditionally** A36.2 for the stated fixed and free strips, using the graph classification in A31.2 and the quantum random-cluster input in A32.1. The verdict covers the local interaction and the two strip tests.

- **§1 ⟨1⟩1–2.** Hermiticity forces symmetry without a hypothesis on the action. The rank-one limit fixes the transverse ground projection. The common span contains the identity, so a value class intersecting the diagonal lies entirely there. Commutation of each diagonal class indicator with the all-ones matrix forces a single diagonal class. Positive principal minors give the strict energy inequality.
- **§1 ⟨1⟩3–4.** Both span tests apply to the sequences in (1). The logarithmic ratios give the ordered vanishing orders, and the product span gives the minimal sumset size used in A27.1. The change of polynomial basis is invertible. Coprimality forces the full denominator power, including at the one-gap endpoint, and the top coefficient of the constant-line polynomial is positive because the top shell is nonempty. The identity coefficient at zero normalises both factors. Evaluating at one gives $Q^r=q$, and the row sum $r(Q-1)$ of the first shell proves rationality, hence integrality.
- **§1 ⟨1⟩5 and ⟨1⟩QED.** The recurrence and converse initial-value equation in A31.1 apply to these distance matrices on the labelled vertex set. The Cayley identification in that reference is dispensable. The first coefficient gives the adjacency eigenvalues with transverse gap $Qa$, and the displayed width change gives (1) at every positive width after rescaling its scalar for the offsets. With more than one orbit the invariant subspace contains the constant zero mode and positive-energy vectors.
- **§2 ⟨1⟩1–2.** The integer power constraint gives $Q=2^k$ and $kr=m$. Odd $m$ removes the Doob parameter. The pinned probability is the $r$-th power of the one-factor probability, whose uniform limit requires the one-factor wired probability to vanish. A single coordinate acted on by a full pairing of the colours gives a height symmetry of order two for every allowed $Q$. A32.2 gives its free expectation with the strengths exchanged. Together these tests leave $Q=2$ and $a=b$.
- **§2 ⟨1⟩3–4 and ⟨1⟩QED.** A prime-order symmetry with no fixed height has a fixed coordinate with no fixed colour, since on each length-$p$ cycle the accumulated colour map is the identity. That coordinate splits from the partial operation on the other factors, whose expectation has modulus at most one. A32 supplies the two limits and free ground invariance gives equality under conjugation by $G$. The subset action is faithful by restriction to singleton subsets. The empty and full subsets are distinct fixed heights, including for the trivial group acting on one bit. In that case the free test still includes the bit flip, and $K=a(1-A)$ has energies $0,2a$ on the two trivial copies.

No repair to a numbered step was required.
