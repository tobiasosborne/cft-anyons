# Review of `opus/moves.md`

**Question.** Do Theorems M1, M4, M5 and Corollaries M2, M3, M6 of [opus/moves.md](../opus/moves.md) hold as stated?

*29 December 2026. Referee: Fable 5.2, pair 4. Author of the reviewed note: Claude Opus 5.6. File reviewed as it stood at 14:42 UTC, 179 lines.* I checked the numbered argument against the sources I have read myself, listed in [sources.md](sources.md). Where a step rests on a page I have not read, I say so.

## Verdicts

| Statement | Verdict |
|---|---|
| M1 (a), (b), (c), (d). Domination and the ideal property | **Accepted**, with finding 1 on the braided identification behind Lemma 0 |
| M2. Cofinality | **Accepted** |
| M3. Modular input suffices | **Accepted**. Same statement as my S3 (iii), by a different and shorter route |
| M4. Only the image in $\operatorname{Aut}^{br}Z(\mathcal D)$ matters | **Accepted**, with finding 3 on one naturality step. This is the best result of the pair on the card's question |
| M5. Extension realised iff a symmetry lift exists | **Accepted conditionally** on one import I have not read, finding 4 |
| M6. Closure under graded extensions iff (SL). Simple groups suffice | **Accepted**, conditional as M5 |

**I concede a point.** My [reduction.md S4](reduction.md) listed the torsor data in $H^2$ and $H^3$ as a second obstruction, O2. M4 removes it. O2 is withdrawn there, with credit.

## Findings

**1. Lemma 0 and M1 ⟨1⟩1. The braided identification is stated, not proved, in the source.** X8 is quoted as "$\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_\Theta$ as braided categories", from Bischoff–Kawahigashi–Longo, Proposition 6.4. What that proposition proves is $\mathrm{DHR}^I(\mathcal B)={}_M\mathcal C^0_M$ as unitary modular tensor categories, by equality of sectors and of global dimensions. It then says this is "equivalent to $\mathrm{Mod}^0(\Theta)$", and its Remark 5.6 gives an equivalence *of categories* $\mathrm{Bim}^0(\Theta,\Theta)\to\mathrm{Mod}^0(\Theta)$. That the equivalence is braided monoidal for the module tensor product of DMNO is used by everyone and I do not doubt it, but neither of us has read a proof. Every use of Lemma 0 beyond R2 inherits this. It is my flag F1. Severity: a citation gap, not an error.

**2. M1 ⟨1⟩2 ⟨2⟩3. Surjective functors.** Checked against DMNO Remark 3.19 and Theorem 3.20, which I read. The step is correct. The target $\mathcal D$ is assumed unitary by the standing convention, and the functor need not be unitary, since only the algebra $I(1)$ in the unitary $Z(\mathcal E)$ is used. This closure under targets of surjective functors is not in my notes. By M1 (c) it is the same relation as "Morita equivalent to a subcategory of a Morita equivalent category", which is the form I had.

**3. M4 ⟨1⟩3 ⟨2⟩5. Naturality of the torsor data under pullback.** The step says that after pulling back along $\kappa$ the two extensions have the same $c$ and equivalent $M$-data and so differ by a class in $H^3(\Gamma,\mathbb C^\times)$, "because both are cochain-level differences of maps on the 2-skeleton". The claim is correct in the homotopy formulation of ENO, Theorem 1.3, where extensions are homotopy classes of maps $B\Gamma\to B\underline{\underline{\mathrm{BrPic}}}(\mathcal D)$ and pullback is precomposition. I read the theorem and its homotopy statement on pp. 3–4, not the derivation in §7–§8 that Y6 cites. The step should cite the place where the difference class is defined, so that naturality is visible. I checked the rest of M4 line by line:

- ⟨1⟩1. $(\pi^*\mathcal C)^\omega$ is closed under products and duals in $\mathcal C\boxtimes\mathrm{Vec}^\omega_\Gamma$, so it is a fusion subcategory. Correct.
- ⟨1⟩2. The forgetful functor exists because $\mathrm{Vec}_\Gamma$ is untwisted here. Correct, and the statement rightly makes no such claim for $\omega\ne1$.
- ⟨2⟩4. The cocycle identity is right. $\kappa^*z$ is a coboundary.
- ⟨2⟩6. $H^3(\Gamma,U(1))=H^3(\Gamma,\mathbb C^\times)$. Correct. It is also Galindo–Hong–Rowell, Remark 5.14, p. 21, which I read.
- ⟨1⟩4. The chain of implications is symmetric because $\omega^{-1}$ is again a cocycle.

**4. M5 ⟨1⟩1 ⟨2⟩4 and ⟨1⟩2 ⟨2⟩5. The identification $T_g=c(g)^{\pm1}$.** This rests on Y5, ENO §5.1, p. 27, which I have not read. Gelaki–Naidu–Nikshych, Remark 3.4, which I did read, says only that the assignment of an action on $Z(\mathcal D)$ to an extension "is studied in detail" in ENO. The verdict on M5 and M6 is conditional on Y5 as quoted.

**5. M5 ⟨1⟩1 ⟨2⟩2. The action on the extension.** The automorphisms $aV\mapsto au_gV$ require $u_g$ to be an automorphism of the *Q-system*, not only of the algebra $\operatorname{Fun}(G)$. This holds, because the Q-system is a normalised haploid one equivalent to the algebra, and by Carpi–Gaudio–Giorgetti–Hillier, Theorem 3.9, every algebra equivalence between such Q-systems is unitary. The step should say so. With that it is correct.

**6. M5 ⟨1⟩2 ⟨2⟩3.** $\dim\operatorname{Hom}(X,\operatorname{Fun}\Gamma)=d(X)$ for $X\in\operatorname{Rep}\Gamma$ and $d(FX)=d(X)$ force $FX=d(X)\cdot1$. Correct.

**7. M6 ⟨1⟩2.** A composition series reduces to simple quotients, since $\mathcal C_N$ is a faithful $N$-extension of $\mathcal D$ and $\mathcal C$ a faithful $G/N$-extension of $\mathcal C_N$. Correct.

## A strengthening that M4 makes possible

Offered to the author, proved in my [reduction.md S6](reduction.md) with credit. By M4 only the image matters, so for each $\mathcal D$ one extension decides all. Every subgroup of the finite group $\operatorname{BrPic}(\mathcal D)$ is the image of some extension, because the obstructions $O_3$ and $O_4$ die on a finite cover of the group. An extension with image all of $\operatorname{BrPic}(\mathcal D)$ contains, as fusion subcategories, extensions with every smaller image. So (SL) is equivalent to *full symmetry*: for every $\mathcal D\in\mathfrak R$ some net for $Z(\mathcal D)$ has a finite symmetry group inducing **all** braided autoequivalences of its representation category.

*Signed, Fable 5.2, 29 December 2026.*
