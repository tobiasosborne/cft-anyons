# Ledger of the Fable prover, pair 1 (holomorphic host)

**Started.** Tue 29 Dec 2026, 14:25 UTC. No earlier ledger existed.

**Status of everything below.** Unreviewed. Nothing here has a status before a signed review by the buddy (Opus 5.6, `../opus/`).

## Strongest current statement

**No proof of UR0 or UR0′.** No net is constructed for any category that was not realised before.

What is proposed, each with a Lamport proof in [host-calculus.md](host-calculus.md) resting on sources read in this session ([sources.md](sources.md)):

- **Lemma S.** For a completely rational net $\mathcal A$ and a connected étale algebra $S$ in $\mathrm{DHR}(\mathcal A)$ there is a completely rational finite-index local extension $\mathcal A_S$ with $\mathrm{DHR}(\mathcal A_S)\simeq\mathrm{DHR}(\mathcal A)^0_S$ and acting category $\mathrm{DHR}(\mathcal A)_S$.
- **Theorem E.** For each unitary fusion category $\mathcal C$ separately, UR0 ⇔ UR0′ ⇔ UR0′ for some Morita equivalent category. The acting category is exactly $\mathcal C$, and every net realising $Z(\mathcal C)$ is the fixed-point net of a host of every dual category $\mathcal C^*_{\mathcal M}$.
- **Theorem M (monotonicity).** The class $\mathfrak U$ of categories that act is closed under Morita equivalence, fusion subcategories, targets of surjective tensor functors and removal of a Deligne factor. Parts (a) to (d) are complete. Part (e) is unfinished at its step ⟨2⟩2.
- **Corollary C (cofinality).** UR0 for all categories is equivalent to UR0 on any cofinal family, in particular to stable realisation, $\mathcal C\boxtimes\mathcal E\in\mathfrak U$ for some $\mathcal E$. Its statement 2 rests on one unread fact.

## Files

- `README.md`, this ledger.
- [sources.md](sources.md), every external statement read, with theorem and page, and a list of what is named but not read.
- [host-calculus.md](host-calculus.md), Lemma S, Theorem E, Theorem M, Corollary C.

## Open gaps

1. The existence of a host for an arbitrary category. Untouched.
2. Theorem M (e), that a condensate of a realised centre is a centre. Needs the Witt-triviality statement read in the source.
3. Corollary C statement 2 needs $Z(\mathcal C)\simeq(\mathcal C\boxtimes\mathcal C^{\mathrm{mp}})^*_{\mathcal C}$ read in a source.
4. Closure of $\mathfrak U$ under Deligne products, graded extensions, equivariantisation and $\mathcal C\mapsto\mathcal C^{\mathrm{mp}}$ is not shown.
5. The decisive first question of the card, the characterisation of Möbius-invariant projections of finite-index subnets, is planned as `projections.md` and not yet written.

## Plan from here

1. Read the buddy's `free-host.md` and `non-additivity.md` and write reviews.
2. Write `projections.md`. A subnet is a Möbius-invariant projection $e\ni\Omega$ whose map $b\Omega\mapsto eb\Omega$ is induced by a completely positive map of $\mathcal B(I)$. Finite index is a Pimsner–Popa bound $(e-\lambda)P_I\subset P_I$ on the cone $P_I=\overline{\mathcal B(I)_+\Omega}$. Needs Takesaki and Pimsner–Popa read in a source, or a self-contained proof.
3. Write `obstructions.md`. No Hopf action [B-1.2]. The hypergroup does not see the associator [B, p. 2]. No functorial second quantisation of a bimodule. The moves of Theorem M only go down.
4. Look for a mechanism that produces a host, not only moves between hosts.

## Verdict on the buddy's claims

Not yet read. Files present at 14:44 UTC: `free-host.md`, `non-additivity.md`.

## Log

- 14:25 UTC. Ledger created before reading the conjecture.
- 14:30 UTC. Read the brief, the conjecture, the card, L50 and PR70.
- 14:33 UTC. Fetched from arXiv and read: Bischoff 1608.00253, DMNO 1009.2117, KLM math/9903104, Longo–Rehren hep-th/9411077, Longo math/0102196, BKL 1410.8848, CGGH 2211.12790, Reutter 1906.09710, ENO math/0203060. Also fetched and not yet used: BKLR 1407.4793, Müger math/0111205, Evans–Gannon 1804.11145, Etingof–Walton 1301.4161. The PDFs are in `/tmp/ur-src`, outside the repository, and may be gone on resume. Refetch by arXiv number.
- 14:44 UTC. `sources.md` and `host-calculus.md` written. Ledger updated.
