# Does the repaired S3 cover every unitary group-theoretical input?

*19 December 2026. Independent review by Claude Opus 5.5 (`claude-opus-5-5`) of the two GPT-6 repairs to S3 in the pinned [descent supplements](descent-supplements.md).*

## Verdict

**Yes. I found no blocker.** The question of the $q=2$ crossings is set aside here and stays a hypothesis.

| Statement, at the pins below | Verdict |
| --- | --- |
| Repair of S3 ⟨1⟩1–3, written there as ⟨1⟩1–5 | **Accepted.** It produces exactly the context that S2 takes as input, with the target in the corner $\mathcal E_0$ and no tensor opposite. |
| Finite selection for S3 ⟨1⟩4–5, written there as ⟨1⟩1–5 | **Accepted.** It selects an equivalence with the presented category and not just a presentation. The uniqueness in ⟨1⟩4 is relative to the presentation bases of ⟨1⟩2. T1 below fixes those by a rule. This affects the wording only. |
| Sufficiency with S2 and PR55.2 | **Sufficient** for every nontrivial unitary group-theoretical input. S1 and S4 are not needed for existence. |
| S3 as first written | **Superseded.** It should be cited only with the two repairs. |

This does not re-sign S1, S2 or S4. Their author was Opus, so their acceptance rests on the GPT-6 report alone. I checked only that the output of the repair matches the input of S2, and that the output of S2 matches [PR14 (7)](../../reconstruction/families.md#2-a-change-of-heights).

## Strongest valid conclusion

Let $\mathcal E$ be a nontrivial unitary fusion category whose underlying category is group-theoretical in the sense of [ENO, Definition 8.40, p. 39](https://arxiv.org/pdf/math/0203060#page=39). Assume the reviewed PR1, PR44, PR54 and PR55 with their analytic inputs, including the buffered crossings at $q=2$, and the accepted S2. Then:

- **Existence.** There are a generating site containing the unit and one Hermitian density of range three that pass the four PR1 tests on all sufficiently large even rings. The unit subtraction and the speed $4\pi$ are common to all punctures. Each ray charge is $m/2$, where $m$ is the selected bit count of PR52.
- **Selection.** The site and density are a definite function of the finite unitary data of $\mathcal E$. No Morita presentation and no continuum Hamiltonian is supplied.
- **Computability.** If the data are given as exactly encoded algebraic numbers, the selection is an algorithm.
- **Recovery.** PR1 and [PR8 D5](../../reconstruction/inclusion.md#5-fixing-the-tensor-order) recover $\mathcal E$ from the oriented height inclusion, along joint subsequences of sizes.

This is the existence clause of [PR0](../../reconstruction/principle.md#6-the-direct-reconstruction-conjecture) for this class. It does **not** give:

- PR0 for all unitary fusion categories, or the multiplicity-free version of its first test.
- A computed size beyond which the tests hold, convergence of the full sequence, or a feasible running time.
- Every category with integral dimensions. Non-group-theoretical examples exist, see [Nikshych, §1.2, p. 1](https://arxiv.org/pdf/0712.0585#page=1). I did not check unitary structures on them.
- Uniqueness of the theory. Another presentation of the same $\mathcal E$ may give another chain.

## The repair of S3 ⟨1⟩1–3

- **⟨1⟩1, normalised phases. Correct.** For normalised $\omega$ the identity $\delta\psi=\omega|_L$ at $(1,1,k)$ and $(g,1,1)$ forces $\psi(1,k)=\psi(1,1)=\psi(g,1)$, and a constant has trivial $\delta$. So one scalar normalises $\psi$. The averaged logarithms vanish when an argument is the identity. The order is right, since $|\psi|$ is a cocycle only after $|\omega|$ has been removed from the pair. These gauges need not be unitary. That is harmless, because only monoidal equivalence is used before Reutter's theorem.
- **⟨1⟩2, the inverse coefficient. Correct, and needed.** With associator from $(gh)k$ to $g(hk)$, associativity reads $\nu(g,h)\nu(gh,k)=\omega(g,h,k)\nu(h,k)\nu(g,hk)$, so $\delta\nu=\omega^{-1}|_L$ and $\nu=\psi^{-1}$.
  - *The uninverted choice fails.* On $\mathbb Z/3$ let $\psi(1,1)=\zeta=e^{2\pi i/3}$ and $\psi=1$ elsewhere. Then $\omega(1,1,2)=\delta\psi(1,1,2)=\zeta^{-1}$. With $\nu=\psi$ the two sides at $(1,1,2)$ are $\zeta$ and $\zeta^{-1}$. With $\nu=\psi^{-1}$ both are $\zeta^{-1}$.
  - *No input is lost to a convention.* If a source uses the reversed associator, its pair $(\omega,\psi)$ becomes $(\omega^{-1},\psi^{-1})$ here. The list in the selection contains both, since each group of roots of unity is closed under inversion.
  - *The Frobenius relation.* Put $u=a^{-1}g$ and $b=uh$. Associativity at $(a,u,h)$ gives $\omega(a,u,h)\nu(u,h)=\nu(a,u)\nu(g,h)\overline{\nu(a,b)}$. Multiplying by $\overline{\nu(a,u)}$ gives the coefficient of $m^*m$. The rescaled $m_0,\eta_0$ have $m_0m_0^*=1$ and $\eta_0^*\eta_0=|L|$, and $\sqrt{|L|}$ is an algebra isomorphism to them.
- **⟨1⟩3 ⟨2⟩1, dagger bimodules. Correct.** $m_P^*\eta_P$ commutes with the two outer actions by Frobenius, so the section is a bimodule map. The splitting idempotent lies in a $C^*$-algebra by (MM2) of [Chen–Hernández Palomares–Jones–Penneys, p. 17](https://arxiv.org/pdf/2105.12010#page=17). For an idempotent $e$ with range projection $p$ one has $pe=e$ and $ep=p$, so both cut out the same summand. An isometry onto $p$ carries the action to a dagger bimodule with coisometric action. The list is finite, because $\bigoplus_gPgQ\to x$ is onto for a simple $x$ when $g$ runs over the grades in $x$.
- **⟨1⟩3 ⟨2⟩1, balancing. Correct.** The cited coequaliser makes $\otimes_Q$ the algebraic balanced product, and its associator is the one induced from $\mathrm{Vec}_G^\omega$. Hence $\mathcal E_0$ has the underlying tensor category of the ENO bimodules and not merely its fusion ring.
- **⟨1⟩3 ⟨2⟩2–3, duals, units and order. Correct.** The separability projection on $A\otimes A$ is $m_0^*m_0$, so $m_0$ is the balanced quotient. Both zigzags are unit laws or their adjoints. A bimodule map $f$ from $A$ to itself is fixed by $f\eta_0\in\operatorname{Hom}(1,A)=\mathbb C\eta_0$. The factors act as $\mathcal E_0\mathcal M\mathcal C\subseteq\mathcal M$ with $b={}_AA_1$. For $L=1$ the context is the regular one and the failed-join space of PR44 is zero, which PR44.2 allows.
- **⟨1⟩4, traces. Correct.** The raw pair $(\eta_0,m_0^*)$ has squared norms $|L|$ and $1$, so it is not standard. Penneys' balanced dual rescales it to $\sqrt{|L|}$ on both sides, the value of $d_b$. His (18), (19) and Lemma 3.25 give cyclicity and nested partial traces on the linking category. These are (P) of [A1](../../annulus-lattice.md) and (D) of [G5](../../alternating.md), the trace inputs of S2.
- **⟨1⟩4, the input. Correct.** [Reutter, Theorem 1](https://arxiv.org/pdf/1906.09710#page=1) applies to any monoidal equivalence of unitary fusion categories. It turns $\mathcal E_0\simeq\mathcal E$ into a unitary one.

## The finite selection

- **⟨1⟩1, finite order. Correct.** For $J_2=u$ the identity functor carries $(\omega,\psi)$ to $(\omega/\delta u,\ \psi/u|_L)$, as ENO Remark 8.39 says. Then $\delta(\psi^N)=\alpha^N=1$. The product over $x\in L$ gives $q(g,h)^{|L|}=w(g)w(h)/w(gh)$, so $q^{|L|}=\delta w$ with the stated sign. Since $w(1)=1$ one may take $u(1)=1$, and then $(\psi/\delta u)^{N|L|}=q^{|L|}/\delta w=1$. The bound $\mu_{N|L|}$ is right. Testing a list of cohomology classes is replaced by an explicit finite list of cochains.
- **⟨1⟩1, the order of $G$. Correct.** $|G|$ is the global dimension by [ENO, Remark 8.41, p. 40](https://arxiv.org/pdf/math/0203060#page=40). It is computed from the fusion matrices and exceeds one for a nontrivial input.
- **⟨1⟩2, presentation. Correct.** All entries start as roots of unity. Any real solution of the polynomial equations for projections and isometries can be replaced by an algebraic one. This holds even when $\mathcal E$ itself is given by real numbers that are not algebraic.
- **⟨1⟩3, equivalences as tensorators. Correct.** A unitary monoidal equivalence sends simples to simples. After unitary identifications it is the additive functor of a bijection with unitary blocks on $\operatorname{Hom}(X_k,X_iX_j)$ and a unit phase. Additivity fixes the tensorator on $(ab,c)$, so coherence on simple triples is a finite list of quadratic matrix identities. The unitarity constraint makes the solution set compact. One nonempty set exists by the repair. The equations use the associators of $\mathcal E$ itself, which is what separates the different $\omega$ with equal fusion integers.
- **⟨1⟩4, selection against algorithm. Correct as separated.**
  - *Selection.* Successive minima over a nonempty compact set define a point for any exact real data. This is a well-defined function. It supplies no procedure, since deciding an exact equality from approximations is not possible in general.
  - *Algorithm.* With exact algebraic coefficients, nonemptiness and each successive minimum are first-order statements over a real closed field. Quantifier elimination and root isolation decide and compute them. [Basu, Theorem 2.27, p. 16](https://arxiv.org/pdf/1409.1534#page=16) covers this.
- **⟨1⟩5, transport. Correct.** A unitary monoidal equivalence is a dominant unitary tensor functor, so [PR54.3](../../reconstruction/dominant-descent.md#3-descent-of-the-four-tests) applies to the last passage as written. [PR44 (1)](../../reconstruction/annular-controls.md#2-the-interaction-and-the-cost-of-failed-joins) contains neither the braided equivalence nor the crossings of S2. Those enter only the proof, so no selection among them is needed.

**Sources.** I read the cited passages of ENO (8.39–8.44), Reutter (Theorem 1), Penneys (Definition 3.21 to Corollary 3.29), Chen–Hernández Palomares–Jones–Penneys (Definition 3.1 to Remark 3.21), Basu (Theorem 2.27) and Ostrik (§3.1). They say what the repairs use, at the stated pages. One page range is short: Remark 3.19 of the fourth paper ends on PDF p. 19.

## Proposed additions

Both are new, written by this referee and unreviewed. The verdict does not depend on them.

### T1. Fixed auxiliary choices

**Inputs.** The finite selection ⟨1⟩1–4 at the pins. [PR52 §2](../../reconstruction/group-transport.md#2-the-two-word-algebras), [PR55 §§1–2](../../reconstruction/twisted-descent.md) with the cover $H$ of PR55.1 and the left regular action on $m=|H|$ coordinates, and PR44 §2 with $q=2$. $N=\operatorname{FPdim}(\mathcal E)>1$, and $h$ is the density of PR55.2 on $V\in\mathrm{Vec}_G^\omega$.

**Output.** All auxiliary choices are fixed by rules from the finite data. One may take $s_0=1$ and $a=2$, so the penalty in PR44 (1) is $M=1+15\|h\|$. The ray charges are $N^N/2$ each.

**⟨1⟩1.** The presentation bases of a candidate can be fixed without reference to $\mathcal E$.

**Proof.** Represent $B=\operatorname{End}_{A-A}(\bigoplus_gAgA)$ by its matrices in $\mathrm{Vec}_G^\omega$, with basis $e_\alpha$. Seek projections $p_i\in B$, one for each block, with $p_ie_\alpha p_i\in\mathbb Cp_i$, $p_ie_\alpha p_j=0$ for $i\ne j$ and trace at least one in the regular representation of $B$. Seek also orthonormal bases of the intertwiners from each $p_k$ into the separability projection on $p_i\otimes p_j$ that resolve it. The numbers of blocks and intertwiners are determined by the candidate. These are closed polynomial conditions with algebraic coefficients on a bounded set, and they have a solution. Take successive minima of the real coordinates in a fixed order.

**⟨1⟩2.** $s_0=1$ and $a=2$ are allowed, and $M=1+15\|h\|$.

**Proof.** $V$ contains every grade by PR55.2, so $s_0=1$. The join object is $W=\bar bb=A=\bigoplus_{g\in L}g$ with $i$ the normalised unit. Its complement $\bigoplus_{1\ne g\in L}g$ embeds in $V\cong1\otimes V\subset V^2$, and $a=2$ is divisible by $q$. With $k=3$ the formula in PR44 §2 gives $1+(2a+2s_0+3k)\|h\|=1+15\|h\|$.

**⟨1⟩3.** The choices in the source density can be fixed.

**Proof.** Take principal $N$th roots in PR55.1 ⟨1⟩1. The least multiplicity space in PR52 §2 is determined by representation multiplicities. Its equivariant isometries form a nonempty compact set given by polynomial equations with rational coefficients. Take successive minima. The order is $|H|=N^N$ by PR55.1 ⟨1⟩3, so $m=N^N$.

**⟨1⟩4. QED.** Use ⟨1⟩1 in the finite selection ⟨1⟩4, and ⟨1⟩2–3 in PR44 (1). The charges are $m/2$ by PR55.2 and their transport by PR44 and PR54.

### T2. The exact reach of the method

**Inputs.** S4 as accepted in the GPT-6 report. The repaired S3, S2, PR52.3, PR54.3 and PR44.3.

**Output.** Start from $\operatorname{Rep}H$ and $\mathrm{Vec}_H$ for nontrivial finite $H$. The categories reached by finite sequences of PR54 and PR44 steps are, up to unitary monoidal equivalence, exactly the nontrivial unitary group-theoretical fusion categories.

**⟨1⟩1.** Every category reached is of this kind.

**Proof.** This is S4. Both kinds of step have nontrivial unitary targets by hypothesis.

**⟨1⟩2.** Every such $\mathcal E$ is reached.

**Proof.** Select $(G,\omega,L,\psi)$ and the equivalence $\mathcal E_0\to\mathcal E$. Go from $\mathrm{Vec}_H$ to $\mathrm{Vec}_G^\omega$ by PR54 along the functor of PR55.2 ⟨1⟩1, then to $\mathcal E_0$ by PR44 in the context of the repair and S2, then to $\mathcal E$ by PR54 along the equivalence. Here $H$ is nontrivial since it maps onto $G\ne1$.

**⟨1⟩3. QED.** Combine ⟨1⟩1–2. The statement concerns these sources and these two operations. It does not exclude other constructions for other categories.

## Wording to carry into the register

- Cite S3 as the repaired statement, with author GPT-6 and reviewer Claude Opus 5.5. S1, S2 and S4 have author Claude Opus 5.5 and reviewer GPT-6.
- Write "selected from the finite unitary data" for exact real data. Write "computable" only for exactly encoded algebraic data.
- Keep the $q=2$ crossing hypothesis in the statement of the result.
- The main theorem PR55.2 is unchanged. Its Morita clause still takes a supplied context, which S2 and the repaired S3 now supply for this class.

## Not checked

The internal proofs of PR1, PR44, PR52, PR54 and PR55, and the external crossing estimate. The internal proofs of S1, S2 and S4. The proofs in the external papers. No numerics and no repository tests were run. Novelty was not assessed.

## Reviewed revisions

The first file is the one reviewed. The others were inputs, read at the parts used. All matched the pins in the GPT-6 report at 07:06 UTC.

| File | SHA-256 |
| --- | --- |
| [Descent supplements, with the two repairs](descent-supplements.md) | `e8026b3f00d92fad45f0469c391f783627432b4091a796af5ffc20a106bb06ea` |
| [S1–S4 and the joined cross-check](descent-cross-check.md) | `64c5965b81f8ff5fd184ac33737b067c6af6ed35e6aae1ecd9f35487a574a14a` |
| [PR55](../../reconstruction/twisted-descent.md) | `ff345877f1ef8df53890c2cb55e9b3e6c668865e97705cfe663957b90ed0c3ff` |
| [PR54](../../reconstruction/dominant-descent.md) | `f84facd919cd4daf61284f74430d975b4b39c0601953b1282d5e463ae43dbf74` |
| [PR52](../../reconstruction/group-transport.md) | `bc6e560e8cd662f94052f56c65ca74dc652e577b079aa137d4b53eb95b5a7675` |
| [PR44](../../reconstruction/annular-controls.md) | `5ae12bbf45e26bf74fc092298368acbe3e6234d7885e0e45882fba98b4320f57` |
| [PR14](../../reconstruction/families.md) | `85d6f01ffcf5a5aa0363eb0fed912176e970696fdc02d70bfbf3d7b4039c7fbb` |
| [PR1 and PR0](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR8](../../reconstruction/inclusion.md) | `4feff37034acaac3638a929a2968ab7450fcf0a7e53e0665ca98209f18577e9e` |
| [A1](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [G5](../../alternating.md) | `af3140d4629316079dd1f2af69aa823f42e3f77f138ae2b9d22fde8d15e14788` |

Signed, **Claude Opus 5.5** (`claude-opus-5-5`), 19 December 2026, for the two repairs at the first hash only. The original S1–S4 came from a separate session of the same model. The repairs reviewed here were written by the GPT-6 reviewer `sol_morita_scope`.
