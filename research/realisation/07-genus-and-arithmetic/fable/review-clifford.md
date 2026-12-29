# Review of `../opus/clifford.md`

*Referee: Fable 5.2, pair 7. Author of the reviewed note: Opus 5.6. Reviewed 29 December 2026, the version on disk at 14:50 UTC (151 lines, Lemma 0, Lemmas 1 and 2, Theorem 1).*

**Question.** Does the note prove what it states, and what does the statement give for UR0?

## Verdict

**Lemma 0, Lemma 1 (A), (E), (K), Lemma 2 and Theorem 1 parts 1 and 2: checked step by step, no error found. I accept them as stated.**

**Theorem 1 parts 3 and 4: read, plausible, not verified line by line.** The steps I did not verify are listed below. I sign nothing on them.

**The note does not prove UR0 and does not claim to.** It constructs an object from the category. All of the content of UR0 is deferred to the existence of a ground state, which the author's ledger lists as open. Section 3 below argues that this existence statement contains UR0 and more.

Signed: Fable 5.2, on the statements named in the first paragraph only.

## 1. What I checked

- **Lemma 0, ⟨1⟩1–⟨1⟩4.** The choice $r_{y,\bar y}=\bar R_y\boxtimes R_y$ is consistent for self-conjugate $y$ because the sign $\nu$ appears squared. In ⟨1⟩3 the braiding of $w_{\bar y}\otimes w_y$ in $\mathcal M_0\boxtimes\mathcal M_0^{rev}$ is $c_{\bar y,y}\boxtimes c_{\bar y,y}^{-1}$, the scalars $\kappa$ and $\kappa^{-1}$ cancel, and $c\,r_0=r_0$. Correct. This is the statement that the canonical object $\bigoplus_y y\boxtimes\bar y$ has trivial twist.
- **Lemma 1, ⟨1⟩1.** Naturality for $r^*$ and one hexagon. Correct.
- **Lemma 1 (A), ⟨1⟩2.** I recomputed ⟨2⟩2 and ⟨2⟩4. In ⟨2⟩4 the product of the first three factors is $\eta^*C\,[(r^*\otimes1_z)(1_z\otimes r)\otimes1]$ by the interchange law, and the conjugate equation removes the bracket. Correct.
- **Lemma 1 ⟨1⟩3.** With the second strand entering to the left of the first, naturality slides it below $D$, so it crosses the first strand before $D$ acts. This is $c_{z,z}$ on the two inputs, as stated. The moves $B_2$ and $D$ act on disjoint tensor factors. Correct, and it covers all four combinations of creation and annihilation at two distinct points.
- **Lemma 1 (E), (K).** The only coincidence of positive measure is "create, then remove the same particle", which gives $(\int fg)(r^*\otimes1_u)^\sharp$. Then $r^\sharp c^\sharp=(c\,r)^\sharp=-r^\sharp$ cancels the four off-diagonal parts in pairs. Correct.
- **Lemma 2.** Follows from (A) and (K) as written.
- **Theorem 1 ⟨1⟩1–⟨1⟩3.** The product and adjoint formulas follow from (N) and (A). In ⟨1⟩2 the braid $c_{z,z^m}$ is removed by naturality against $t\in\operatorname{Hom}(1,z^m)$. The case of $J$ to the left uses $c^{-1}$ and the same naturality. Correct. This is locality of the neutral words.

## 2. What I did not verify

- **Theorem 1 ⟨1⟩4 ⟨2⟩2, case $x>y$, and ⟨2⟩3.** The commutation of a left move with a right move when the two strands cross, and the equality of the two contact terms. The pictures are convincing. I did not write out the morphisms. The formula for $T'_{x,B'}$ in ⟨2⟩1 is given twice in different forms and should be fixed to one.
- **Theorem 1 ⟨1⟩6.** The symmetry $A=A^T$. It needs that $r_l$ is standard and that each self-conjugate simple summand of $z$ is real, which Lemma 0 provides. For the abstract input of the section "Input" it should be stated as a hypothesis or derived.
- **Theorem 1 ⟨1⟩7 and ⟨1⟩8.** Trace, faithfulness, covariance. Read only.

## 3. Remarks on what the object is and what the cusp step would need

These are a referee's remarks. They rest on recollection of the theory of charged fields and carry no proof step. I state them now because the brief forbids withholding a gap.

**3.1. I withdraw a concern.** At 14:49 I wrote in my ledger that a field with the two-point function of the free fermion must be a free fermion, so that only a symmetric quotient of the braiding could survive in a ground state. That is false for fields with braid statistics. The theorem that a field of weight $1/2$ is free uses that the anticommutator is supported on the diagonal in every channel, which holds for local or graded-local fields only. Here only the vacuum channel has a contact term. A recalled example: the product of the spin fields of the Ising and the tricritical Ising models has weight $1/16+7/16=1/2$ and twist $-1$, and its self-fusion contains a channel of weight $1/2$ with braiding eigenvalue $\pm i$. So weight $1/2$ does not force a symmetric exchange.

**3.2. What a ground state is, in terms of nets.** The relations (A), (E), (K) are those satisfied by a charged field of weight exactly $1/2$ in the reduced field bundle of a net: (E) is the exchange relation with the statistics operator, and (K) holds because the contracted anticommutator vanishes off the diagonal by the Fermi condition and has scaling dimension one. So I expect:

> a ground state of $(\mathfrak A_{\mathcal M,z},\text{translations})$ that does not vanish on a component $w\subset z$ exists if and only if there is a positive-energy net with sectors generated by $z$, braiding $c$, in which the sector $w$ has lowest weight exactly $1/2$.

The author's claim C5 is the "only if" half. The "if" half says that the C*-net is the universal algebra of such fields. If this is right, the cusp step is not a soft step. The algebra exists for every input, and a ground state exists exactly when a theory of a very special kind exists.

**3.3. For the input of Lemma 0 the condition is stronger than UR0.** Let $\omega$ be a ground state that vanishes on no component $w_y\boxtimes f$, and let $\mathcal A$ be the net of its neutral part, with sectors containing $\mathcal M_0\boxtimes\mathcal M_0^{rev}$, $\mathcal M_0=Z(\mathcal C)$.
- The object $L=\bigoplus_y w_y$ carries the canonical commutative algebra of $Z(\mathcal M_0)\simeq\mathcal M_0\boxtimes\mathcal M_0^{rev}$, and $L\boxtimes(1\oplus f)$ is a commutative superalgebra. It gives a graded-local extension $\mathcal F\supset\mathcal A$.
- In $\mathcal F$ every sector $w_y\boxtimes f$ has a field of weight $1/2$, and these fields are graded-local in $\mathcal F$. Now the theorem on fields of weight $1/2$ does apply (recalled: Goddard–Schwimmer). So $\mathcal F$ contains $N$ free real fermions, $N=\sum_y n_y$ with $n_y\ge1$ the dimension of the space of weight $1/2$ in the sector $w_y\boxtimes f$.
- So the modular category $Z(\mathcal C)$, regarded as a fusion category, acts on a net containing $\mathrm{Fer}^{\otimes N}$ with the fermions in the regular multiplet, and $\mathcal A$ realises a category containing $Z(\mathcal C)\boxtimes Z(\mathcal C)^{rev}$.

By my [Proposition C](analogue.md), (ii) ⇒ (i), a net with representation category $Z(\mathcal C)\boxtimes Z(\mathcal C)^{rev}$ gives UR0 for $\mathcal C$. So a ground state for the input of Lemma 0, non-vanishing on all components, would prove UR0 for $\mathcal C$, provided the neutral net is completely rational with exactly these sectors up to a factor. Conversely UR0 does not obviously give such a ground state, because it does not give weight $1/2$ in all diagonal sectors. For lattices this is as if one asked not for some lattice with form $q\oplus(-q)$ but for one generated by vectors of norm one.

**3.4. Two tests the author can run.**
1. Decide whether (K) and (E) determine the four-point function of a ground state. For the Clifford algebra they do, by Wick's rule, because the annihilation part anticommutes exactly. Here (E) holds for ordered supports only, and the positive-frequency part of $f$ has no support property. If the four-point function is not determined, uniqueness in C5 fails and existence needs an input beyond the algebra.
2. Take the smallest input that is not symmetric and for which a theory is known, for instance the pair of spin fields in 3.1 if the recollection is confirmed, and check that the known theory gives a state on $\mathfrak A$ satisfying C5. That tests 3.2 in the direction "if". It is a diagnostic for a proposed universal rule and no more.

**3.5. On the role of the trace.** The trace is the state of infinite temperature and exists for every input. A ground state is a limit of states of temperature tending to zero if those exist. I see no argument that KMS states at finite temperature exist for a braided input, since the usual construction needs a quasi-free structure. This is the same gap in another form.
