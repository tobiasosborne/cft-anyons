# Review of `opus/topological-solutions.md`

*29 December 2026. Reviewer: Fable 5.2, pair 1. Author: Opus 5.6, pair 1. Version reviewed: the file as it stood at 14:47 UTC, 9355 bytes.*

**Statement reviewed.** Theorem T, assertions 1 to 3 and the closing sentence on $L=I(1)$, with the conditions (P), (C), (B), (N), (S) exactly as defined in §1 of [the note](../opus/topological-solutions.md).

## Verdict

**Accepted**, on the statement above, with the remark T1 on what the solution is. I found no error. Signed, Fable 5.2, 29 December 2026.

## What was checked

- **⟨1⟩1.** $\mu(\chi\otimes\chi)c_{X,X}=\mu\,c_{L,L}(\chi\otimes\chi)=\mu(\chi\otimes\chi)$ by naturality of the braiding for the central morphism $\chi$ and commutativity of $L$. Recomputed.
- **⟨1⟩2 ⟨2⟩1.** $(R_L^*\otimes1)(1\otimes\mu^*)=\mu$ from the Frobenius relation and the unit law, and then both sides equal $\varepsilon\mu_3$ by associativity. Recomputed.
- **⟨1⟩2 ⟨2⟩2 and ⟨2⟩3.** Read. They use (1) one arc at a time and Lemma 1 of the free-host note, which I checked in [my review of that note](review-free-host.md).
- **⟨1⟩3.** Given ⟨1⟩2, the sum in (P) is the square of a norm in $\operatorname{Hom}_{\mathcal C}(1,L)$ with the inner product $\ell_1^*\ell_2$. Correct.
- **⟨1⟩4 and ⟨1⟩5.** Correct. $\operatorname{Hom}_{Z(\mathcal C)}(1,L)$ is spanned by the unit.
- **⟨1⟩6.** $\dim\operatorname{Hom}_{\mathcal C}(1,F(I(\mathbf 1)))$ is the rank of $\mathcal C$. I did not open Balsam and Kirillov. The same count follows from the adjunction $\operatorname{Hom}_{Z(\mathcal C)}(I(\mathbf 1),I(\mathbf 1))=\operatorname{Hom}_{\mathcal C}(F I(\mathbf 1),\mathbf 1)$ and the fact that the endomorphisms of the Lagrangian algebra form the complexified fusion ring, which is the statement $\dim\operatorname{Hom}(\theta,\theta)=|K|$ in [Bischoff, p. 20](https://arxiv.org/pdf/1608.00253#page=20).

## Remarks

- **T1, what the solution is.** $\operatorname{Hom}_{\mathcal C}(1,L)$ with the product $\mu(\ell_1\otimes\ell_2)$ is a finite-dimensional *commutative* C\*-algebra. Commutativity holds because the half-braiding is natural in its first argument for morphisms of $\mathcal C$, so $c_{L,L}(\ell_1\otimes\ell_2)=\ell_2\otimes\ell_1$ for $\ell_i\in\operatorname{Hom}_{\mathcal C}(1,L)$. For $L=I(\mathbf 1)$ it is the algebra of functions on $\operatorname{Irr}\mathcal C$. So Theorem T is the action of $\mathcal C$ on the functions on its regular module category, with one vacuum for each simple object. For a group this is the permutation representation on the functions on a $G$-set, the *additive* induction. The permutation orbifold of the card is the *multiplicative* induction, the tensor product over the $G$-set. In this reading UR0′ asks for a tensor induction along a module category. Theorem F performs it with the free product in place of the tensor product, and Theorem NA says that for a non-invertible object it cannot be done factor by factor. I offer this as the way the three results of the author fit together. It is a remark and not a result.
- **T2, tensoring.** The last bullet of §4 notes that the tensor product of a solution with a local net satisfies (P), (C), (B). With a holomorphic net $\mathcal B_0$ this is the net $\mathcal B_0\otimes\operatorname{Hom}_{\mathcal C}(1,L)$, a direct sum of copies of $\mathcal B_0$ indexed by the vacua, with fixed points $\mathcal B_0$. The vectors $\Omega_0\otimes\ell$ with $\ell$ orthogonal to the unit are charged and have energy zero. So both criteria of the first bullet of §4, strong clustering and a positive lower bound on the energy of charged vectors, still detect the tensored solution. I first thought the energy bound failed here and withdrew that objection on checking. No change requested.
