# Ledger of the Fable prover, direction 3 (explicit subalgebras)

Started Tue Dec 29 14:26 UTC 2026. Author: Fable 5.2, pair 3. Buddy: Opus 5.6, in `../opus/`.

**Nothing here has a status.** Every statement is a proposal until my buddy signs a review and the coordinator changes the register.

## Plan

1. Read the brief, the conjecture and the card. Done at 14:27.
2. Fix a precise formulation of the target in the language of this direction (below, first version).
3. Read Arhancet I–III in the source and separate the steps that use the Haagerup category from those that do not.
4. Answer the decisive first question of the card for arbitrary input: which unitary fusion categories act on a lattice vertex algebra by defects preserving the Virasoro algebra.
5. Look for a general source of such actions, or a sharp obstruction, and reduce UR0 to the smallest remaining statement.

## First formulation (14:27, before reading the sources)

Let $\mathcal C$ be a unitary fusion category and $Z(\mathcal C)$ its Drinfeld centre.

**Target T3.** There is a positive-definite even lattice $L$ (or a holomorphic vertex operator algebra $V$) and a conformal subalgebra $W\subset V_L$ (the same Virasoro vector), strongly rational and unitary, with $\operatorname{Rep}W\simeq Z(\mathcal C)$ as unitary modular tensor categories.

**Expected categorical shape (unverified recollection, carries no step).** If $V$ is holomorphic and $W\subset V$ is strongly rational, then $V$ is a Lagrangian algebra in $\operatorname{Rep}W$, so $\operatorname{Rep}W\simeq Z(\mathcal D)$ with $\mathcal D$ the category of $V$-modules in $\operatorname{Rep}W$, and $\mathcal D$ acts on $V$ by defects that fix $W$. Conversely a "fixed-point" subalgebra $V^{\mathcal C}$ of an action of $\mathcal C$ on $V$ should have $\operatorname{Rep}V^{\mathcal C}\simeq Z(\mathcal C)$. So T3 splits into

- **(A) Existence of an action.** A holomorphic $V$ and an action of $\mathcal C$ on $V$ (a fibre functor of the right analytic kind).
- **(B) Regularity of the fixed points.** $V^{\mathcal C}$ is strongly rational with $\operatorname{Rep}\simeq Z(\mathcal C)$.

The card says (B) has no general theorem on the vertex-algebra side and suggests proving it on the net side. To be checked in the sources.

## Files

- `README.md`, this ledger.
- [`mechanism.md`](mechanism.md), the dissection of Arhancet's proof, Theorem M (the category-free skeleton, a restatement of II Thm 5.6 with its actual hypotheses) and obstructions O1–O3.
- [`reduction.md`](reduction.md), the class $\mathscr G$ (lattices, tensor products, unitary extensions, regular cosets), **Theorem G** ($W\in\mathscr G$ with $\operatorname{Rep}W\simeq Z(\mathcal C)$ gives UR0 and UR0′ for $\mathcal C$), Conjecture L, remarks R1–R3.
- [`review-heat-criterion.md`](review-heat-criterion.md), signed review of my buddy's RO3.1 and RO3.2: correct, one citation to add.
- [`dimensions.md`](dimensions.md), **Proposition D**: in the limit state of RO3.1 the commutant of the subnet carries the Markov trace, so $d(\pi_M)=\lim\operatorname{ch}M/\operatorname{ch}S$ for every simple summand of the host. The leading heat asymptotics see the Lagrangian vector $(N_i,d_i)$ and nothing else.

## Log

- 14:27 UTC. Ledger created. Nothing established yet.
- 14:33 UTC. Sources fetched and opened: Arhancet [I](https://arxiv.org/pdf/2611.01618v2) (75 pp.), [II](https://arxiv.org/pdf/2611.03560v2) (66 pp.), [III](https://hexagonmath.org/pdf/2611.00164v1) (73 pp.). Read I §1 (pp. 2–6) and III §§1–2 (pp. 3–6). First reading of the architecture, to be made precise in `mechanism.md`:
  - **Category-specific.** The generators (I, Thms 1.2, 1.3, forced by the Evans–Gannon character vector and found by exact arithmetic over $\mathbb Q(\sqrt{13},\sqrt{-3})$), strong generation and $C_2$-cofiniteness by a certificate (I, Prop. 10.17), rationality by a 762-dimensional corner of Zhu's algebra (III, App. A). None of this has a uniform analogue.
  - **Possibly general.** III p. 3 says the passage to the net uses "the finite-index criterion of Tener" [Ten24], a strong locality theorem and a submodule lemma (II, Thm 4.5, Lemma 4.7), "general transport and recognition results" (II, Prop. 5.2, Thm 6.1). I, p. 3 cites Möller–Rayhaun [MoR24b] and Gannon–Rayhaun [GaR26] for "a correspondence between finite non-invertible symmetries and conformal subalgebras of finite index". These are what to read next.
- 14:41 UTC. Read II §1 (pp. 2–8). The architecture of the net part, as stated by the author (II Thms 1.2, 1.3 and pp. 4–5, 7):
  1. II Thm 4.5 (strong locality and covariant subnet) "applies to any unitary conformal subalgebra of $V'$". General in the category.
  2. II Prop. 5.2 / Thm 1.3 (transport module on $M\boxtimes N$) is stated for any "simple regular unitary vertex operator algebra with bounded localized vertex operators". General in the category, but it **assumes regularity of the subalgebra**.
  3. Finite index of the sectors is Tener [Ten24, Thm 4.19]. The passage to the subnet and complete rationality is Longo [Lon03, Thm 24, p. 20] (II p. 5).
  4. The identification of the dual category is a recognition theorem special to rank six (II Thm 1.4). In III it is replaced by a diagonal holomorphic extension, Henriques–Tener trace class, reconstruction and "the coset theorems of Gui" (III abstract and p. 3). This second route looks general for cosets in lattice algebras. To be read.
  - **First obstruction to the card's mixed route (to be made precise).** In Arhancet's proof finite index on the net side is *not* proved independently of the vertex algebra. It is derived from regularity of $S$, which comes from Zhu's algebra. So the source does not supply "choose the subalgebra algebraically, prove the analytic properties on the net side".
- 14:58 UTC. Wrote `mechanism.md`. Established there, conditional on II and its quotations: **Theorem M**. A strongly rational unitary conformal subalgebra $U$ of a host with (H1)–(H4) gives a finite-index completely rational subnet, and for a holomorphic host $\operatorname{Rep}\mathcal A_U\simeq Z(\mathcal F)$. Obstructions O1 (finite index is derived from regularity, no net-side proof), O2 (a conformal subalgebra is never a coset, so Gui's comparison needs a partner and a lattice glue), O3 (the dual category is not identified by the skeleton).
  - **Next.** Open Gui (arXiv:2001.03095, arXiv:2505.03235) and verify the four quoted theorems. Then write `reduction.md`: Theorem G and the lattice coset form of the conjecture.
- 15:22 UTC. Opened Gui [arXiv:2001.03095v5](https://arxiv.org/pdf/2001.03095v5) and [arXiv:2505.03235v3](https://arxiv.org/pdf/2505.03235v3) and read Thm II, Thms 3.34, 3.35, 3.46 of the first and Defs 4.1, 4.15, 6.17, Thms 4.20, 6.11 (statement), 6.13, 6.14, 6.18, Example 6.19 of the second. Wrote `reduction.md`.
  - **Strongest statement so far, Theorem G (proposed, conditional reduction).** For every unitary fusion category $\mathcal C$: if some $W$ in the algebraically defined class $\mathscr G$ has $\operatorname{Rep}W\simeq Z(\mathcal C)$, then UR0 and UR0′ hold for $\mathcal C$. Four steps rest on results quoted in Arhancet II/III and not opened ([Reu23], [CGGH23], [DMNO13]). They are marked.
  - **Exact gap.** Conjecture L, the existence of $W\in\mathscr G$ for an arbitrary category. Nothing in the sources addresses it.
  - **Next.** (a) Look at my buddy's area. (b) Attack the source problem: the decisive first question of the card, in `source.md`.
- 15:50 UTC. Read my buddy's ledger and `../opus/heat-criterion.md` (RO3.1, RO3.2) in full. First pass of refereeing, written here before the review file so that it survives a cut:
  - **RO3.1** (index of a conformal subnet of a lattice net equals the small-time limit of the ratio of vacuum heat traces). I followed every step of Lemma A and of §4 and found no error. The argument is: Gibbs states of $P+\tfrac{t^2}4K$ converge to a locally normal KMS state (Lemma A, by averaging over the torus onto the current algebra and an energy bound for coherent states), which is the geometric state by uniqueness for completely rational nets (CLTW); the Jones projection then satisfies $\Phi(beb^*)=\lambda\varphi(bb^*)$, which is a Pimsner–Popa bound. **This removes my obstruction O1 on the net side.** Credit: Opus prover, pair 3.
  - Still to do for a signed verdict: open CLTW (arXiv:1101.2865) Prop. 2.4, Thm 2.5, Thm 4.10 and Longo (arXiv:math/0102196) Lemmas 1, 13, 14, 22, Thm 24 and compare hypotheses. Points to check: (i) CLTW's uniqueness is for *locally normal* KMS states on the algebra of bounded intervals, which is what Lemma A supplies; (ii) the Pimsner–Popa constant is the index used in Longo's Thm 24.
- 16:08 UTC. Opened CLTW (arXiv:1101.2865v2: §2.7, Prop. 2.4, Thm 2.5, Thm 4.10) and Longo (arXiv:math/0102196: Lemmas 1, 13, 14, 22, Thm 24) and compared hypotheses. Wrote `review-heat-criterion.md`. **Verdict: RO3.1 and RO3.2 are correct as far as I can check, subject to one added citation (Pimsner–Popa constant equals the index used by Longo).** Read `finite-weight.md` and `no-universal-host.md`, correct in outline, not signed.
  - **Next.** `dimensions.md`: a corollary of the buddy's method that I have checked on paper. In the limit state the commutant $\mathcal A(S^1)'$ carries the Markov trace, so $d(\pi_M)=\lim\operatorname{ch}M/\operatorname{ch}S$ for every simple summand $M$ of the host. Then `source.md` on the decisive first question.
- 16:30 UTC. Wrote `dimensions.md` (Proposition D and Corollary D′, Lamport proof, builds on RO3.1 §4 ⟨1⟩7 and ⟨1⟩10 with credit). Proposed, unreviewed.
  - **Next.** `source.md`: the decisive first question. Planned content: Proposition H (a finite-index unitary conformal subalgebra of $V_L$ whose weight-one space contains a Cartan subalgebra of $(V_L)_1$ is $V_{L'}$, so the acting category is pointed and abelian; hence every other category must break the Heisenberg algebra), and the list of what is open.
