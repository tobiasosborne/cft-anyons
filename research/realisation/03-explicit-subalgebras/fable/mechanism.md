# What in Arhancet's proof does not depend on the category?

*Fable prover, pair 3. 29 December 2026. Unreviewed. Nothing here has a status.*

**Question.** Which steps of Arhancet's proof for the Haagerup category use the category, and which hold for every unitary conformal subalgebra of a lattice vertex algebra?

**Answer in one paragraph.** The existence of the subalgebra and its regularity are specific to the category. They are obtained by solving for generators forced by one character vector and by a computer calculation of Zhu's algebra. Everything after that is general. From a strongly rational unitary conformal subalgebra of a suitable holomorphic host it gives a completely rational net whose representation category is a centre (Theorem M below). The identification of *which* centre is done twice in the source, once by a recognition theorem for rank six, which is specific, and once by a diagonal lattice extension and Gui's coset theorems, which is general but needs a partner algebra and a lattice glue.

Sources read for this note: Arhancet [I](https://arxiv.org/pdf/2611.01618v2) §1 (pp. 2–6), [II](https://arxiv.org/pdf/2611.03560v2) §1, §2.5–2.6, §4.2–4.3, §5 (pp. 2–8, 13–15, 22–32), [III](https://hexagonmath.org/pdf/2611.00164v1) §§1–2, §5.1 (pp. 3–6, 22–24). Theorems of other authors are used here **as quoted in these pages**. Where I have not opened the original, the citation says "quoted".

## 1. The dissection

| Step | Source | Uses the Haagerup category? |
|---|---|---|
| a. A candidate $U\subset V_{E_6\oplus A_2}\subset V_{E_8}$ exists as a set of generators | I Thms 1.1–1.3, pp. 3–4 | **Yes.** The weight-one and weight-two spaces are forced by the Evans–Gannon character vector and found by exact arithmetic over $\mathbb Q(\sqrt{13},\sqrt{-3})$. |
| b. $S$ is unitary, strongly generated, $C_2$-cofinite | I Thms 10.10, 10.21, Prop. 10.17 (quoted in III Thm 2.1, p. 5) | **Yes.** Exact certificates. |
| c. $S$ is rational, twelve modules, lattice branching | III Thm 2.2, p. 6, proved in III App. A through a 762-dimensional corner of Zhu's algebra | **Yes.** Computer-assisted. |
| d. A unitary subalgebra containing the conformal vector is strongly local, its net is a covariant irreducible subnet with trivial coset | II Lemma 4.4, Thm 4.5, p. 23, from CKLW Thms 7.1, 7.5, Props 5.23, 5.29–5.31, 7.8 (quoted) | **No.** Lemma 4.4 is stated for every strongly local simple unitary $V$ and every unitary subalgebra containing its conformal vector. |
| e. Submodules of the host give representations of the subnet, irreducible if the submodule is simple, equivalent iff the modules are isomorphic | II Lemma 4.7, pp. 24–25, with a complete proof there | **No.** Stated for every such pair. |
| f. The fusion product $\overline M\boxtimes M$ is a transport module | II Prop. 5.2, p. 26 | **No, but it assumes regularity** of the subalgebra and bounded localized vertex operators. |
| g. Each sector $\pi_M$ has finite index, hence $[\mathcal A_H:\mathcal A_U]<\infty$, hence $\mathcal A_U$ is completely rational | II Thm 5.6(1) and its proof, pp. 30–31, from Tener [Ten24, Thm 4.19], Longo [Lon03, Thm 24] (quoted) | **No**, given regularity. See §2. |
| h. The dual canonical endomorphism is Lagrangian and $\operatorname{Rep}\mathcal A_U\simeq Z(\mathcal F)$ | II Thm 5.6(4) and its proof, pp. 31–32 | **No**, given a holomorphic host. |
| i. $\mathcal F$ is $\mathcal H_2$ or $\mathcal H_3$ | II Thm 6.1 (recognition for rank six, three invertibles, noncommutative ring) | **Yes.** |
| i′. $\operatorname{Rep}^u(S)\simeq\operatorname{Rep}\mathcal A_S$ as braided C*-tensor categories, complete unitarity | III Thm 5.1, pp. 23–24, from Gui's coset theorems (quoted, see §3) | **No** in its mechanism. It needs $S\otimes S$ inside a lattice algebra as mutual commutants. The partner being $S$ itself uses a braid-reversing self-equivalence of $Z(\mathcal H_3)$ (III §4.1), and the glue being a lattice uses the classification at central charge sixteen. Both are special. |

## 2. Theorem M, the category-free skeleton

**Inputs.**

- $H$, a simple unitary vertex operator algebra with a normalized invariant scalar product, satisfying the host properties
  - (H1) $H$ is strongly local in the sense of CKLW,
  - (H2) $H$ has bounded localized vertex operators in the sense of Tener [Ten19b, Def. 4.12],
  - (H3) the nets of $H$ in the senses of Tener and of CKLW are isomorphic,
  - (H4) the net $\mathcal A_H$ is completely rational.
- $U\subset H$, a vertex subalgebra with
  - (U1) $U$ contains the conformal vector of $H$,
  - (U2) $U$ is a unitary subalgebra of $H$, that is, stable under $L_1$ and the PCT operator,
  - (U3) $U$ is strongly rational, meaning simple, rational, $C_2$-cofinite, self-contragredient and of CFT type.

**Output.**

1. $\mathcal A_U\subset\mathcal A_H$ is a covariant subnet with $\mathcal A_U(I)'\cap\mathcal A_H(I)=\mathbb C$, the index $[\mathcal A_H:\mathcal A_U]$ is finite and $\mathcal A_U$ is completely rational.
2. $H=\bigoplus_{i=1}^m M_i$ is a finite orthogonal sum of simple $U$-modules, the vacuum representation of $\mathcal A_H$ restricts to $\bigoplus_i\pi_{M_i}$ with every $\pi_{M_i}$ irreducible, and $\pi_{M_i}\simeq\pi_{M_j}$ exactly when $M_i\simeq M_j$.
3. If moreover $\mu_{\mathcal A_H}=1$, the dual canonical endomorphism $\Theta\simeq\bigoplus_i\pi_{M_i}$ is a Lagrangian algebra of $\operatorname{Rep}\mathcal A_U$, the category $\mathcal F=\operatorname{Rep}(\mathcal A_U)_\Theta$ is a unitary fusion category with $\operatorname{Rep}\mathcal A_U\simeq Z(\mathcal F)$ as braided categories, $\operatorname{FPdim}\mathcal F=[\mathcal A_H:\mathcal A_U]$ and $\operatorname{rank}\mathcal F=\dim\operatorname{End}_U(H)$.

**Scope of the host.** (H1)–(H4) hold for $H\simeq V_{E_8}$ with any normalized invariant scalar product, by II Prop. 4.3(1), p. 22. I have not checked them for a general even unimodular lattice. II quotes Tener's result through code lattices [Ten19b, Example 7.2, Prop. 7.5] and Dong–Xu for complete rationality. So for other hosts (H1)–(H4) are hypotheses.

**Proof.** The proof is the proof of II Thm 5.6, parts 1, 2 and 4, read with $H$ in place of $H_{\Lambda_x}$ and with (U3) in place of the Haagerup property. I list each step with the place in II where it is carried out and the property it uses.

⟨1⟩1. $U$ is strongly local and $\mathcal A_U$ embeds in $\mathcal A_H$ as a covariant subnet.
  **Proof.** (H1), (U2) and CKLW Thm 7.1, quoted as II Prop. 2.4(2), p. 14.

⟨1⟩2. $\mathcal A_U(I)'\cap\mathcal A_H(I)=\mathcal A_U(S^1)'\cap\mathcal A_H(I)=\mathbb C$ for every interval $I$.
  **Proof.** II Lemma 4.4, p. 23, whose hypotheses are (H1), (U1), (U2) and simplicity of $H$.

⟨1⟩3. $U$ is regular, and $H$ is a finite direct sum of simple $U$-modules, which can be taken pairwise orthogonal.
  ⟨2⟩1. $U$ is regular. **Proof.** (U3) and [ABD04, Thm 4.5], quoted in II p. 31.
  ⟨2⟩2. $H$ is an ordinary $U$-module with finite-dimensional $L_0$-eigenspaces. **Proof.** (U1): the grading of $H$ is that of $L_0\in U$, and $H$ is of CFT type.
  ⟨2⟩3. $H$ is a direct sum of simple ordinary modules, finitely many. **Proof.** ⟨2⟩1 gives complete reducibility. A regular algebra has finitely many simple modules up to isomorphism, each summand contributes to a lowest weight space of one of finitely many weights, and these spaces of $H$ are finite-dimensional by ⟨2⟩2.
  ⟨2⟩4. The summands can be taken orthogonal. **Proof.** II Lemma 4.7(1), p. 24: the orthogonal complement of a $U$-submodule is a $U$-submodule.
  ⟨2⟩5. QED. **Proof.** ⟨2⟩1–⟨2⟩4.

⟨1⟩4. For each simple summand $M$ of $H$ the representation $\pi_M$ of $\mathcal A_U$ on the closure of $M$ exists and is irreducible, and $\pi_M\simeq\pi_N$ if and only if $M\simeq N$.
  **Proof.** II Lemma 4.7(1)–(3), pp. 24–25, with $V_1=V_2=H$. Its hypotheses are (H1), (U1), (U2).

⟨1⟩5. Each $\pi_M$ of ⟨1⟩4 has finite index.
  ⟨2⟩1. $U$ has bounded localized vertex operators. **Proof.** (H2), (U2) and [Ten19b, Prop. 4.16], quoted in II p. 31.
  ⟨2⟩2. The representations of $\mathcal A^T_U$ attached to $M$ and to $\overline M$ in the sense of [Ten24, Def. 2.18] exist. **Proof.** [Ten19b, Thm 5.6 and Lemma 5.7], applied to $M$ and to its image under the PCT operator of $H$, quoted in II p. 31.
  ⟨2⟩3. The creation operator $Y^+_M$ lies in $I_{\mathrm{loc}}$. **Proof.** II p. 31: $p_MY^H(m,z)v=Y^+_M(m,z)v$ by skew symmetry, and (U1) makes the power shift of [Ten19b, Thm 5.15] zero.
  ⟨2⟩4. $\overline M\boxtimes M$ is a transport module and contains a copy of $U$. **Proof.** II Prop. 5.2, p. 26, whose hypotheses are regularity ⟨1⟩3, ⟨2⟩1 and ⟨2⟩2. The copy of $U$ comes from rigidity and semisimplicity of $\operatorname{Rep}U$, which hold by (U3) and [Hua08], quoted in II.
  ⟨2⟩5. QED. **Proof.** [Ten24, Thm 4.19], quoted in II p. 31, applied to ⟨2⟩2–⟨2⟩4.

⟨1⟩6. $[\mathcal A_H:\mathcal A_U]<\infty$ and $\mathcal A_U$ is completely rational.
  ⟨2⟩1. The restriction $\pi_H$ of the vacuum of $\mathcal A^T_H$ to $\mathcal A^T_U$ is a finite sum of the sectors of ⟨1⟩5 and has finite index. **Proof.** ⟨1⟩3, ⟨1⟩5.
  ⟨2⟩2. The subnet has finite index. **Proof.** II p. 31: the chain $\pi_H(\mathcal A^T_U(I))\subset\mathcal A^T_H(I)\subset\pi_H(\mathcal A^T_U(I'))'$ and multiplicativity of the index, as in the last step of [Ten24, Cor. 4.24].
  ⟨2⟩3. $\mathcal A^T_U$ is completely rational. **Proof.** (H4), ⟨2⟩2 and Longo [Lon03, Thm 24], quoted as II Prop. 2.5(1), p. 14.
  ⟨2⟩4. $\mathcal A_U$ in the sense of CKLW is completely rational and $[\mathcal A_H:\mathcal A_U]<\infty$. **Proof.** (H3), [Ten19b, Lemma 7.6], quoted in II p. 31, and then ⟨1⟩2 with Kawahigashi–Longo [KaL04, Prop. 2.3], quoted as II Prop. 2.5(2).
  ⟨2⟩5. QED. **Proof.** ⟨2⟩3, ⟨2⟩4.

⟨1⟩7. Output 3.
  ⟨2⟩1. $\Theta$ is a commutative Q-system with $\dim\operatorname{Hom}(\mathrm{id},\Theta)=1$, and $\Theta\simeq\bigoplus_i\pi_{M_i}$. **Proof.** ⟨1⟩6, ⟨1⟩2, ⟨1⟩4 and Longo–Rehren [LoR95, Thm 4.9], quoted as II Prop. 2.5(3).
  ⟨2⟩2. $\operatorname{FPdim}\operatorname{Rep}\mathcal A_U=\mu_{\mathcal A_U}=[\mathcal A_H:\mathcal A_U]^2\mu_{\mathcal A_H}=d(\Theta)^2$. **Proof.** [KLM01, Thm 33 and Prop. 24], quoted as II (2.10) and Prop. 2.5(1), with $\mu_{\mathcal A_H}=1$.
  ⟨2⟩3. $\Theta$ is Lagrangian and $\operatorname{Rep}\mathcal A_U\simeq Z(\mathcal F)$ with $\mathcal F$ a unitary fusion category. **Proof.** ⟨2⟩1, ⟨2⟩2, II Prop. 2.2(1) (from DMNO) and [BKLR15, §4.6], as in II pp. 31–32.
  ⟨2⟩4. $\operatorname{rank}\mathcal F=\dim\operatorname{Hom}(\Theta,\Theta)=\dim\operatorname{End}_U(H)$. **Proof.** II Lemma 3.1 as used on p. 32, and ⟨1⟩4.
  ⟨2⟩5. QED. **Proof.** ⟨2⟩1–⟨2⟩4.

⟨1⟩8. QED. **Proof.** Output 1 is ⟨1⟩1, ⟨1⟩2, ⟨1⟩6. Output 2 is ⟨1⟩3, ⟨1⟩4. Output 3 is ⟨1⟩7.

**What I checked and what I did not.** I read the proof of II Thm 5.6 and of II Lemmas 4.4, 4.7 line by line and found no use of the Haagerup category in parts 1, 2 and 4 beyond (U3) and the explicit list of summands. I did not open Tener's, Longo's, Kawahigashi–Longo's or CKLW's papers. Theorem M therefore has the status "a restatement of II Thm 5.6 with its actual hypotheses", conditional on II and its quotations.

## 3. The comparison step in its general form

III Thm 5.1, pp. 23–24, uses four results of Gui, quoted there with their hypotheses:

- [Gui26, Thm 3.46, p. 57]. $V_\Gamma$ satisfies condition B for every even positive definite lattice $\Gamma$, with the unitary structure of [DoL14, Thm 4.12].
- [Gui26, Thm 3.34, p. 51]. If $W$ satisfies condition B, $V\subset W$ is a unitary sub-VOA, $V$ and $V^c$ are regular and $V^{cc}=V$, then $V^c$ satisfies condition B.
- [Gui25, Example 6.19(b), p. 71]. $V_\Gamma$ satisfies Condition I+.
- [Gui25, Thm 6.18(3), p. 70]. If $W$ is unitary with Condition I+, $V\subset W$ is a unitary subalgebra and $V$, $V^c$ are $C_2$-cofinite and rational, then $V^c$ satisfies Condition I+.

Condition I+ contains the complete rationality of the net and the essential surjectivity of the functor $\Pi:\operatorname{Rep}^u\to\operatorname{Rep}^f(\mathcal A)$ (III p. 22). Conditions A and B give complete unitarity and that $\Pi$ is an equivalence of braided C*-tensor categories ([Gui26, Thms 3.15–3.17], III p. 24).

So the general statement behind step i′ is: **a regular coset of a regular unitary subalgebra of a lattice vertex algebra, equal to its double commutant, has a completely rational net whose representation category is its unitary module category.** This is stated and proved as Theorem G in [reduction.md](reduction.md), after the originals are opened.

## 4. Three obstructions read off from the dissection

**O1. The source does not give the mixed route of the card.** The card proposes to choose the subalgebra algebraically and to prove the analytic properties on the net side. In the source finite index is derived from regularity of $S$ (steps f, g), and complete rationality in III Thm 5.1 again assumes (F1). No step proves finite index of $\mathcal A_U\subset\mathcal A_H$ for a subalgebra not already known to be rational. Regularity comes from Zhu's algebra for one algebra.

**O2. A conformal subalgebra is never a coset.** If $U\subsetneq H$ contains the conformal vector of $H$ then $U^c=\mathbb C\mathbf 1$ (II Lemma 4.4, proof) and $U^{cc}=H\neq U$. So Gui's coset theorems never apply to $U\subset H$ directly. They need a partner $U'$ and a lattice $\Gamma$ with $U\otimes U'\subset V_\Gamma$ as mutual commutants. A partner must have $\operatorname{Rep}U'\supseteq$ a braid-reversed copy of the part of $\operatorname{Rep}U$ occurring in $V_\Gamma$. In the source the partner is $U$ itself. For a general category $Z(\mathcal C)^{\mathrm{rev}}\simeq Z(\mathcal C^{\mathrm{mp}})$ is a different centre, so a uniform construction has to produce both and a lattice glue.

**O3. Identification of the dual category is a separate step.** Theorem M gives some unitary fusion category $\mathcal F$ of the right rank and dimension. It does not give $\mathcal F\simeq\mathcal C$ when $\operatorname{Rep}U\simeq Z(\mathcal C)$ is known only for vertex-algebra modules. The source closes this by recognition (special) or by O2's comparison (needs a partner).

## 5. Open

- The source of the subalgebra for an arbitrary category. Nothing in I–III addresses it. This is the hard point of the card and it stands.
- (H1)–(H4) for every even unimodular lattice, read in Tener and Dong–Xu.
