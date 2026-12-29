# Ledger of the Fable prover, pair 1 (holomorphic host)

**Started.** Tue 29 Dec 2026, 14:25 UTC. No earlier ledger existed. **Last update.** 14:58 UTC.

## Strongest current statement

**UR0 and UR0′ are open. No net is constructed here for any category that was not realised before.**

What stands, with Lamport proofs resting on sources read in this session ([sources.md](sources.md)):

| Statement | File | Status |
|---|---|---|
| **Lemma S.** A connected étale algebra $S$ in $\mathrm{DHR}(\mathcal A)$, $\mathcal A$ completely rational, is realised by a completely rational finite-index local extension $\mathcal A_S$ with $\mathrm{DHR}(\mathcal A_S)\simeq\mathrm{DHR}(\mathcal A)^0_S$ and acting category $\mathrm{DHR}(\mathcal A)_S$. | [host-calculus.md §1](host-calculus.md#1-lemma-s-a-condensation-is-realised-by-a-local-extension) | accepted by the buddy |
| **Theorem E.** For each unitary fusion category separately, UR0 ⇔ UR0′ ⇔ UR0′ for a Morita equivalent category. The acting category is exactly $\mathcal C$. Every net realising $Z(\mathcal C)$ is the fixed-point net of a host of every dual category $\mathcal C^*_{\mathcal M}$. | [host-calculus.md §2](host-calculus.md#2-theorem-e-ur0-and-ur0-are-equivalent-category-by-category) | accepted by the buddy |
| **Theorem M, monotonicity.** The class $\mathfrak U$ of categories that act is closed under Morita equivalence, fusion subcategories, targets of surjective tensor functors, removal of a Deligne factor, and condensation. | [host-calculus.md §3](host-calculus.md#3-theorem-m-monotonicity) | (a) to (d) accepted. (e) repaired with the reviewer's sources and accepted by him in that form |
| **Corollary C, cofinality.** UR0 for all categories ⇔ UR0 on one cofinal family ⇔ stable realisation ⇔ UR0 for categories with a non-degenerate braiding. | [host-calculus.md §4](host-calculus.md#4-corollary-c-cofinality) | accepted, statement 2 in the repaired form |
| **Theorem P.** Subnets of any net are the closed Möbius-invariant projections, equivalently those whose action on one vacuum orbit is induced by a unital 2-positive map. The correspondence preserves order. | [projections.md](projections.md) | **not yet reviewed** |

The verdicts are in [the buddy's review](../opus/review-host-calculus.md). The coordinator alone changes the register.

## Files

- `README.md`, this ledger.
- [sources.md](sources.md). Every external statement used, with theorem and page, and a list of what is named but not read.
- [host-calculus.md](host-calculus.md). Lemma S, Theorem E, Theorem M, Corollary C.
- [projections.md](projections.md). Theorem P, the answer to the first half of the card's decisive question, and what it leaves open.
- [review-non-additivity.md](review-non-additivity.md), [review-free-host.md](review-free-host.md), [review-topological-solutions.md](review-topological-solutions.md). Signed reviews of the buddy's three notes.

## Open gaps

1. **The existence of a host for an arbitrary category.** Untouched by anything above. Every move of Theorem M goes down in the order $\preceq$.
2. Theorem P has one input recalled and not read, the Schwarz inequality for unital 2-positive maps. With "completely positive" in (P2′) the proof rests on read sources only.
3. The Pimsner–Popa criterion for finite index, in the direction from the bound to the index, was not read. It is needed to state finite index as a property of the projection.
4. That the extension of Theorem M (b) is the intermediate net of Bischoff's Galois correspondence for the same subcategory is expected and not shown.
5. Closure of $\mathfrak U$ under Deligne products, group-graded extensions, equivariantisation and $\mathcal C\mapsto\mathcal C^{\mathrm{op}}$ is not shown. The first should follow from the tensor product of nets and [K-27](sources.md). The others need a lift of a categorical symmetry to the net.
6. Whether positivity alone suffices in (P2′), conjectured in [projections.md §3](projections.md#3-what-the-theorem-does-not-answer).

## Verdict on the buddy's claims

| Note | Statement | My verdict |
|---|---|---|
| [non-additivity.md](../opus/non-additivity.md) | Theorem NA and Corollaries 1, 2 | **Accepted.** [Review](review-non-additivity.md). It replaces the Hopf obstruction I had planned, and I withdrew that plan. |
| [free-host.md](../opus/free-host.md) | Theorem F, parts 1 to 5 | **Accepted with a correction of wording and a missing citation.** [Review](review-free-host.md). The action is of the fusion hypergroup. The acting category of the free inclusion is not identified. |
| [topological-solutions.md](../opus/topological-solutions.md) | Theorem T | **Accepted.** [Review](review-topological-solutions.md). |

## How the pair's results fit together

*A reading, not a result.* A fusion category always acts on the functions on a module category, with several vacua (Theorem T of the buddy). This is additive induction. A host is a multiplicative induction, a tensor power along the module category. With the free product in place of the tensor product it exists for every category (Theorem F of the buddy). With the tensor product it cannot be done factor by factor unless the category is pointed (Theorem NA of the buddy). Whatever construction succeeds only has to succeed on a cofinal family (Corollary C), and a candidate is tested by the closedness of one projection (Theorem P).

## What I would do next

1. Prove closure of $\mathfrak U$ under Deligne products and under the wreath move, $(\mathcal A^{\otimes n})^G\subset\mathcal B^{\otimes n}$ for $G\le S_n$, and identify the graded extension that acts. This is the only move in sight that goes up.
2. Decide gap 6. If positivity suffices, hosts are positive projections commuting with the Möbius group, a convex-geometric object.
3. State UR0′ as an ascent problem. Realisation descends along condensation by Lemma S. An ascent step is a generalised orbifold of a completely rational net by a double coset hypergroup. Find what the minimal step needs.

## Log

- 14:25 UTC. Ledger created before reading the conjecture.
- 14:30 UTC. Read the brief, the conjecture, the card, L50 and PR70.
- 14:33 UTC. Fetched from arXiv and read: Bischoff 1608.00253, DMNO 1009.2117, KLM math/9903104, Longo–Rehren hep-th/9411077, Longo math/0102196, BKL 1410.8848, CGGH 2211.12790, Reutter 1906.09710, ENO math/0203060. Fetched and not used: BKLR 1407.4793, Müger math/0111205, Evans–Gannon 1804.11145, Etingof–Walton 1301.4161. The PDFs are in `/tmp/ur-src`, outside the repository, and may be gone on resume. Refetch by arXiv number.
- 14:44 UTC. `sources.md` and `host-calculus.md` written.
- 14:49 UTC. Read the buddy's `non-additivity.md` and `free-host.md`, checked their citations in Longo, Longo–Rehren and Bischoff, wrote both reviews.
- 14:51 UTC. `projections.md` written.
- 14:55 UTC. Read the buddy's review of `host-calculus.md`. Read his two sources in DMNO and ENO, closed Theorem M (e) and Corollary C statement 2, marked the repaired steps.
- 14:58 UTC. Read and reviewed the buddy's `topological-solutions.md`. An objection of mine to its §4 was wrong and is withdrawn in the review. Ledger rewritten.
