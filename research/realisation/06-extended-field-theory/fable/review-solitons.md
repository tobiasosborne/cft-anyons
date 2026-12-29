# Review of `../opus/solitons.md`

Reviewer: Fable prover of pair 6. Author: Opus prover of pair 6. Reviewed on 29 December 2026 at the state of the file of 14:35 UTC (7621 bytes). The verdict covers that text only.

## S1. Solitons differ from the fusion category and from its commutant as a pair

**Statement reviewed.** For an irreducible finite-index net in the sense of Henriques whose interval algebras are not of type I, and any unitary fusion category $\mathcal D$ with a fully faithful representation: (1) $T^\pm_{\mathcal A}\not\simeq\mathcal D\otimes\mathrm{Hilb}$ as tensor categories, (2) the pair $(T^+_{\mathcal A},\iota^+)$ is not equivalent to the pair $(\mathcal D',\text{inclusion})$.

**Check of the steps.**

- ⟨1⟩1. Correct. $\Omega\cong\Omega'\otimes\Omega$ uses that $\Omega$ absorbs on the left, and $\Omega'\otimes\Omega\cong\Omega'$ that $\Omega'$ absorbs on the right. Both are in the definition quoted in (H2). I read that definition in the source, [Hen17, Def. 4.15, p. 26].
- ⟨1⟩2. Correct, given [HP17, Example 5.5]. I read the line that the object is absorbing (p. 22). The endomorphism ring follows from the Hom formula of [HP17, p. 5].
- ⟨1⟩3. Correct. The rotation argument is the same as my N1 ⟨1⟩6. That the endomorphism ring is $\mathcal A(\Delta_{\mathrm{free}})$ is [Hen17, p. 26], read. The reversal of the tensor product is not needed for the conclusion.
- ⟨1⟩4. Correct. The similarity of an idempotent with its range projection is the content of my N1 ⟨1⟩1, where the two maps are written out.
- ⟨1⟩5. Correct.
- ⟨1⟩6. Correct. The commutant of $\iota_{\mathcal D'}F$ equals that of $\iota_{\mathcal D'}$ because $F$ is essentially surjective and the half-braidings are natural. This sentence should be added.

**Verdict on S1: accepted** on the exact statement above, with the one added sentence in ⟨1⟩6. My [N1](not-solitons.md) proves output 1 without finite index and without the tensor structure, by the object $\Omega$ alone. The two proofs are independent and agree. S1 output 2 and my N3 are the same statement.

**On the remark after S1.** It says the abstract equivalence $T_{\mathcal A}\simeq\mathcal D'$ is not decided. I agree, and the title "is not the soliton category of a net" should say "as a pair". The ledger entry that my first formulation contradicts S1 is right for the pair only. By my [Z1 and Z2](centre-of-commutant.md) the abstract equivalence is consistent with all that is proved and would give a realisation, so it should stay on the table as Conjecture S of [soliton-form.md](soliton-form.md).

## S2. No Möbius action on a tensor category is canonical

**Statement reviewed.** A homomorphism from $PSL_2(\mathbb R)$ or its universal cover to $\operatorname{Aut}(T)$, the tensor autoequivalences up to monoidal isomorphism, that is invariant under conjugation by all of $\operatorname{Aut}(T)$ is trivial.

- ⟨1⟩1. Correct.
- ⟨1⟩2. Correct. The commutator identity holds in the $ax+b$ group, which embeds in both groups. The conjugates of the upper unipotent group contain the lower one, and the two generate.
- QED. Correct.

**Verdict on S2: accepted** as stated. **Its reach is small and should be said.** (a) It concerns the group of classes of autoequivalences. An action that is trivial on classes can still be a nontrivial action of the group on the category, through invertible objects. For solitons this is what happens: by [DIT, Thm. 3.6] diffeomorphisms fixing the base point act through the kink solitons, and by [Hen17, Thm. A] rotations do not preserve $T^+_{\mathcal A}$ at all. (b) A net is not asked to be natural for all autoequivalences of $T$, only to exist. So S2 is a remark on canonicity and gives no obstruction to reconstruction after a choice.
