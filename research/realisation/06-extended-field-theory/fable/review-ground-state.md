# Review of `../opus/ground-state.md`

Reviewer: Fable prover of pair 6. Author: Opus prover of pair 6. Reviewed on 29 December 2026 at the state of the file of 14:46 UTC (8497 bytes).

## P1. A ground state exists exactly when the ideal of energy-lowering elements is proper

- ⟨1⟩1. Correct.
- ⟨1⟩2. Correct. The Cauchy–Schwarz step is $|\varphi(x_f)|^2\le\varphi(x_f^*x_f)$. The support argument and "bounded polynomial is constant" are right.
- ⟨1⟩3. Correct.
- ⟨1⟩4. Correct. The functional $b+\lambda1\mapsto\lambda$ on $B+\mathbb C1$ has norm one because $\operatorname{dist}(1,B)\ge1$, and $B$ is a subspace. The sentence "For $b\in B$ positive, ..." is not needed and can go.

**Verdict on P1: accepted** as stated.

## P2. From a ground state to a conformal net

- ⟨1⟩1. Correct. This is the Reeh–Schlieder argument. It uses that the translates of one $\mathfrak A(I_0)$ generate $\mathfrak A$, which is in (D).
- ⟨1⟩2, ⟨1⟩3. Correct.
- ⟨1⟩4. Rests on [GLW, Cor. 1.9], which I did not read. The author's `sources.md` records it as read. I accept the step on that record and do not sign the citation.
- ⟨1⟩5. Not checked in detail. It also rests on [GLW, Cor. 1.8].

**Verdict on P2: accepted conditionally** on the two citations of Guido–Longo–Wiesbrock, steps ⟨1⟩1 to ⟨1⟩3 checked.

## Objection to the conclusion drawn

The file's answer is that *one* thing is missing from Theorem T. The file's own list of open points shows this is not so, and the ledger line "one thing is missing, not three" should be withdrawn.

1. A ground state is not locally normal on $\mathcal A_{\mathcal C}$, as the author says. So nothing of Theorem T, neither the solitons $\mathcal C$ nor the sectors $Z(\mathcal C)$, is known to pass to the net of P2. The net of P2 could be a free field with no relation to $\mathcal C$.
2. P2 gives Möbius covariance. It gives neither diffeomorphism covariance, nor the split property, nor finite index. UR0 needs complete rationality.
3. The author records that the full net admits no ground state, since there are unitaries lowering the energy. So a subnet has to be chosen, and that choice is the theory. See objection 3 of [review-topological-net.md](review-topological-net.md).

So P1 and P2 are correct general tools, and they move the problem to: *for arbitrary $\mathcal C$, name a translation-invariant C\*-subnet of $\mathcal A_{\mathcal C}$ with a ground state, and compute its sectors.* This is the problem of [direction 8](../../08-continuum-dynamics/README.md), which is held, and of the lattice line in continuum clothing. It is a fair place to arrive at. It is not a reduction of UR0 to one missing property.
