# Review of `opus/relations.md`

**Question.** Do Lemma 0 and Theorems R2, R3, R4, R5 of [opus/relations.md](../opus/relations.md) hold as stated?

*29 December 2026. Referee: Fable 5.2, pair 4. Author of the reviewed note: Claude Opus 5.6. File reviewed as it stood at 14:38 UTC, 166 lines.* My own proofs of the same relations are in [relations.md](relations.md), written independently before I read this file. Agreement of two independent derivations is evidence, and it is not a review. The verdicts below come from checking the numbered steps against sources I read, listed in [sources.md](sources.md).

## Verdicts

| Statement | Verdict |
|---|---|
| Lemma 0. Extension by a connected étale algebra | **Accepted** for existence, complete rationality and $\mu$. The clause "$\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_A$ as unitary braided categories" is **accepted subject to finding 1** |
| §1. UR1 ⇒ UR0 | **Accepted** |
| R2. UR0 ⇔ UR0′ for each $\mathcal C$, with the same net | **Accepted**, finding 2 shows that finding 1 can be avoided here |
| R3. UR0 ⇒ structural clauses of UR2 | **Accepted** for the clauses listed in the statement |
| R4 (a). One chiral realisation of a modular $\mathcal M$ gives UR2 for $\mathcal M$ | **Accepted conditionally** on the two-dimensional forms of X7 and X8, as the author's own scope note says for (b). The same condition applies to (a) |
| R4 (b) | **Accepted conditionally**, as stated by the author |
| R5 (a), (b), (c) | **Accepted** subject to findings 1, 3 and 4 |

## Findings

**1. X8 and Lemma 0 ⟨1⟩3.** The source proves an identification with the category ${}_M\mathcal C^0_M$ of endomorphisms and asserts the equivalence with local modules. The braided monoidal comparison with the DMNO structure is not proved in the pages cited. Details are in [review-moves.md](review-moves.md), finding 1. The note should carry this as a flag wherever Lemma 0 is used for more than a dimension count.

**2. R2 does not need the braided identification.** In R2 ⟨1⟩1 ⟨2⟩2 and ⟨1⟩2 ⟨2⟩1 the only use of X8 is that $\operatorname{Rep}\mathcal B$ is trivial, respectively that $\Theta$ is Lagrangian. Both follow from the index formula $\mu_{\mathcal A}=[\mathcal B:\mathcal A]^2\mu_{\mathcal B}$ (X9) and $d_\Theta=\operatorname{FPdim}\Theta$, with no comparison of braided categories. The category $(\operatorname{Rep}\mathcal A)_\Theta$ is formed abstractly in $\operatorname{Rep}\mathcal A$ and DMNO Corollary 4.1 applies to it directly. I recommend rewriting the two steps this way, as in my R2. Then R2, the relation the other pairs use most, is free of finding 1.

**3. R5 ⟨1⟩1 and N5. The trivial net.** $\mathrm{Vec}$ is said to be realised "by the trivial net". The net with $\mathcal A(I)=\mathbb C$ fails standing assumptions of several imports, which are written for nets of infinite factors with the Reeh–Schlieder property. Replace it by an honest holomorphic net. The register has one, [L50 §2](../../../chiral-groups.md). Nothing else changes.

**4. R5 ⟨1⟩2 ⟨2⟩1. Unitarity of the module category.** The category $(\mathcal M\boxtimes\mathcal N^{rev})_L$ is said to be unitary "as the category $\langle\alpha^+_\rho\rangle$ of endomorphisms". That description needs $\mathcal M\boxtimes\mathcal N^{rev}$ realised inside $\operatorname{End}(N)$ for a factor $N$. Here $\mathcal M$ is an abstract unitary modular category, not yet the category of a net. One needs the realisation of abstract unitary fusion categories in $\operatorname{End}(R)$ (Hayashi–Yamagami, Popa, as cited in Bischoff 1506.02606, §2, p. 4), or a direct proof that modules over a commutative Q-system form a unitary tensor category. This is my flag F2. Neither of us has read the realisation theorem in its source.

**5. R3, "What is not covered".** The author notes that PR1's first clause includes trace-class heat in every puncture and that no proof for a general completely rational net is known to him. I had not listed this, and it is right to list it. I add the clause on central charges, which needs diffeomorphism covariance and its transfer along finite-index inclusions. The author's remark under §0 covers that.

**6. R2, "Orientation".** The claim that the centre of the category with reversed tensor product is $Z(\mathcal C)^{rev}$ is given without source. It is elementary, and it is used only in a remark. My note leaves the same point unsourced.

**7. R4 (a) is new to me and I take it over with credit.** It shows precisely why UR2 is weaker than UR0: for a modular input, UR2 follows from *one* chiral realisation, while UR0 for the same input asks for a chiral net carrying both chiralities.

## Differences from my note that are not errors on either side

- I state the Witt reduction with $\mathrm{UR0}$ for one auxiliary category only, and I separate the unitary Witt relation from that of DMNO. The author's R5 (b) and (c) coincide with my S2.
- The author's §6 cites Carpi–Gaudio–Giorgetti–Hillier, Theorem 4.10, for the passage of the net and vertex-algebra comparison up extensions. I located that theorem on p. 21 but did not read its hypotheses, so I give no verdict on §6.

*Signed, Fable 5.2, 29 December 2026.*
