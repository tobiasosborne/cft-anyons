# Ledger of the Opus prover, direction 4

Started 2026-12-29 14:28 UTC. Read this file first when resuming.

## Strongest statements so far (all proposed, none reviewed)

1. **UR0 holds iff (SL) and (A) hold**, `reduction.md` N1. (SL) says that a finite group of braided autoequivalences of $Z(\mathcal D)$, $\mathcal D\in\mathfrak R$, coming from a graded extension lifts to symmetries of *some* net with representation category $Z(\mathcal D)$. (A) is UR0 for prime unitary modular categories without Tannakian subcategory and with at most a fermion as nontrivial invertible.
2. **UR1 holds iff (SL), (A) and (B) hold**, N2. (B) says that every prime completely anisotropic category is realised.
3. **$\mathfrak R$ is an ideal**, `moves.md` M1. It is closed under Morita equivalence, products, fusion subcategories and targets of surjective functors. So UR0 is a cofinality statement, and it is enough to treat modular categories (M3).
4. **Graded extensions**, M4–M6, the card's decisive question. For an extension of $\mathcal D$ by $G$ only the image of $G$ in $\operatorname{Aut}^{br}Z(\mathcal D)$ matters. The $H^2$ and $H^3$ choices never do. $\mathfrak R$ is closed under graded extensions iff (SL).
5. **Hosts and analysis**, N3 and N4. The host may be any completely rational net with a mirror. For diffeomorphism covariant nets everything analytic follows from $\mathcal B(E)'=\mathcal B(E')$ for one two-interval and finite index of the subnet.
6. **Relations**, `relations.md`. UR1 ⇒ UR0, UR0 ⇔ UR0′ per category, UR0 ⇒ UR2 in the structural clauses, UR1 ⇔ UR0 and all Witt classes. UR2 ⇒ UR0 needs a change of chirality.

7. **(SL) is not formal**, `lifting-not-formal.md`, Theorem F. There is a class of categories with every closure property proved in `moves.md`, closed also under wreath products with permutations, that is not closed under graded extensions. So (SL) needs a construction of symmetries on nets that are not permutations of copies.

## Files

| File | Content | State |
|---|---|---|
| `relations.md` | R2–R5, Lemma 0, imports X1–X10 | complete, awaits review. R4(b) uses one source beyond its stated scope, flagged there |
| `moves.md` | M1–M6, imports Y1–Y10 | complete, awaits review |
| `reduction.md` | N1–N5, imports Z1–Z8 | complete, awaits review |
| `lifting-not-formal.md` | Theorem F, the model showing that (SL) does not follow from the known moves | complete, awaits review |

## Plan

1. `relations.md`. Prove or refute the relations of [conjecture §2](../../conjecture.md#2-expected-relations), each with sources read.
2. `moves.md`. The realised class $\mathfrak R=\{\mathcal C : Z(\mathcal C)\simeq\operatorname{Rep}\mathcal A\}$ and the moves that preserve it.
3. `reduction.md`. The weakest equivalent statement and the missing move.

## First formulation (historical, now proved in the files below)

Let $\mathfrak R$ be the class of unitary fusion categories $\mathcal C$ with $Z(\mathcal C)\simeq\operatorname{Rep}\mathcal A$ for some completely rational $\mathcal A$.

- **E1.** $\mathfrak R$ is closed under Morita equivalence and products (easy).
- **E2.** $\mathfrak R$ is closed under fusion subcategories. Subcategories $\mathcal D\subset\mathcal C$ should match subalgebras $L_{\mathcal D}$ of the Lagrangian algebra of $\mathcal C$ with local modules $Z(\mathcal D)$ (Davydov–Müger–Nikshych–Ostrik, to be read), so a local extension realises $Z(\mathcal D)$.
- **E3.** $\mathfrak R$ is closed under images of dominant tensor functors $\mathcal E\to\mathcal C$, since $\mathcal C^{op}$ sits in the dual of $\mathcal E$ on the module category $\mathcal C$.
- **E4.** So UR0 holds iff it holds on one *cofinal* family, meaning a family such that every category is a subquotient, up to Morita equivalence and products, of a member. Bigger is easier.
- **E5 (graded extensions).** For a $G$-extension of $\mathcal C_e\in\mathfrak R$ the choices in $H^3(G,U(1))$ and $H^2(G,\operatorname{Inv}Z(\mathcal C_e))$ should not matter, by embedding in $\mathcal C\boxtimes\mathrm{Vec}_{G'}^\omega$. Only the image of $G\to\operatorname{Aut}^{br}Z(\mathcal C_e)$ should matter. The remaining question is whether a braided autoequivalence of $\operatorname{Rep}\mathcal A$ lifts to a net with the same representation category.
- **E6 (Witt).** UR1 iff UR0 and every unitary Witt class has a realised member.

## Log

- 14:33 UTC. `relations.md` written, all five relations. 14:42 UTC. `moves.md`, with M1–M6. 14:45 UTC. `reduction.md`, with N1–N5. E1–E6 above are proved there, in sharper form.
- 14:49 UTC. `lifting-not-formal.md` written. Next: citation fixes in `relations.md` (Longo Lemma 25 for products, flags F1 and F2 of the buddy), then `review-relations.md`, `review-moves.md`, `review-reduction.md` on the buddy's files, then a self-audit of Theorem F.

