# UR0 as a statement about one vector and one subalgebra

**Question.** Which operator-algebraic structure on the subfactor data is equivalent to UR0?

**Answer.** Fix the Longo–Rehren inclusion $N\subset M$ of $\mathcal C$ on the hyperfinite factor of type III$_1$. It is unique. UR0 asks for a vector and a half-sided modular subalgebra, compatible with the expectation, standard, split and dual on two intervals. The equivalence is a translation of published theorems and has no depth of its own. Its use is that [Theorem F](free-vacuum.md) can be compared with it clause by clause.

Written 29 December 2026. Status: proposed, unreviewed.

## Definition

A **local vacuum** is $(N\subset M\supset M_1,\Omega)$ on a separable Hilbert space such that, with $M_{01}=M_1'\cap M$,

- (V1) $(M_1\subset M,\Omega)$ is a $+$half-sided modular inclusion of factors, and it is standard, meaning that $\Omega$ is cyclic for $M_{01}$,
- (V2) $N\subset M$ is an irreducible subfactor of finite index. The conditional expectation $E\colon M\to N$ preserves the state of $\Omega$ and maps $M_1$ into $M_1$ and $M_{01}$ into $M_{01}$,
- (V3) the strongly additive net $\mathcal B$ with $M=\mathcal B(0,\infty)$ and $M_1=\mathcal B(1,\infty)$ is split, and $\mathcal B(E)'=\mathcal B(E')$ for a union $E$ of two intervals with disjoint closures.

## Theorem E

*(a) A local vacuum determines a holomorphic net $\mathcal B$, a completely rational subnet $\mathcal A\subset\mathcal B$ with $\mathcal A(0,\infty)=N$, and a unitary fusion category $\mathcal F$ with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal F)$ as braided categories. (b) For a unitary fusion category $\mathcal C$, UR0 holds if and only if there is a local vacuum with $Z(\mathcal F)\simeq Z(\mathcal C)$ as braided categories.*

**Inputs.** All read in the source on 29 December 2026.

- **G.** [Guido–Longo–Wiesbrock](https://arxiv.org/abs/hep-th/9703129), Corollary 1.7, p. 10, and Theorem 1.2 with the definitions, pp. 5 and 6. A $+$hsm standard inclusion determines a unique strongly additive local conformal precosheaf on the circle with the two given half-line algebras, and $\mathcal B(0,1)=M_{01}$.
- **B1.** [Bischoff](https://arxiv.org/abs/1608.00253), Theorem 3.8 and Lemma 3.9, p. 16. A compatible family of normal vacuum-preserving expectations defines a conformal subnet. The fixed points of a completely rational net under a proper hypergroup action are completely rational.
- **B2.** Same source, Theorem 4.22, p. 24. A finite-index subnet is the fixed-point net of a proper hypergroup action.
- **B3.** Same source, Theorem 1.7, p. 4, and Theorem 5.16, p. 31. For $\mathcal B$ holomorphic, $\operatorname{Rep}\mathcal B^K\simeq Z(\mathcal F)$ for a unitary fusion category $\mathcal F$. Conversely, if $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ with $\mathcal A$ completely rational, there are a holomorphic $\mathcal B$ and a hypergroup action with $\mathcal A=\mathcal B^K$.
- **K.** [Kawahigashi–Longo–Müger](https://arxiv.org/abs/math/9903104), Definition 8, p. 10 of the PDF. For the restriction of a conformal net, complete rationality is strong additivity, the split property and finite index of $\mathcal B(E)\subset\mathcal B(E')'$. Index one is the condition in (V3). Holomorphic means completely rational with index one, as in Bischoff, p. 3.

## Proof

⟨1⟩1. (V1) and (V3) give a holomorphic net $\mathcal B$ with $\mathcal B(0,\infty)=M$, $\mathcal B(1,\infty)=M_1$ and $\mathcal B(0,1)=M_{01}$.
**Proof.** G, then K.

⟨1⟩2. Let $e$ be the projection onto $\overline{N\Omega}$. It commutes with the representation $U$ of the Möbius group.
**Proof.**
 ⟨2⟩1. $e\,x\Omega=E(x)\Omega$ for $x\in M$. **Proof.** $E$ preserves the state.
 ⟨2⟩2. Let $P$ be one of $M,M_1,M_{01}$. Then $E|_P$ is a state-preserving normal conditional expectation onto $N\cap P$, and $\overline{(N\cap P)\Omega}=eH$. **Proof.** $E(P)\subset P\cap N$ by (V2), and $E$ is the identity on $N\cap P$. The closure of $E(P)\Omega=eP\Omega$ is $eH$, since $\Omega$ is cyclic for $P$ by (V1).
 ⟨2⟩3. $e$ commutes with $\Delta_P^{it}$. **Proof.** By Takesaki's theorem $N\cap P$ is invariant under the modular group of $(P,\Omega)$. This is used in the same form in the proof of B1, Lemma 3.9.
 ⟨2⟩4. **QED.** **Proof.** The modular groups of $(0,\infty)$, $(1,\infty)$ and $(0,1)$ are the dilations of these intervals. They generate the Möbius group.

⟨1⟩3. $E$ extends to a compatible family of normal vacuum-preserving expectations $E_I$ of $\mathcal B(I)$, for all proper intervals $I$, with $E_{(0,\infty)}=E$, and all indices are equal and finite.
**Proof.** Choose $g$ with $gI=(0,\infty)$ and put $E_I=\operatorname{Ad}U(g)^{-1}\circ E\circ\operatorname{Ad}U(g)$. By ⟨1⟩2 $E_I(x)\Omega=ex\Omega$ for $x\in\mathcal B(I)$. As $\Omega$ is separating, $E_I$ does not depend on $g$. For $I\subset J$ both $E_I(x)$ and $E_J(x)$ lie in $\mathcal B(J)$ and agree on $\Omega$, so they are equal.

⟨1⟩4. (a) holds.
**Proof.** By ⟨1⟩3 and B1 $\mathcal A(I)=E_I(\mathcal B(I))$ is a finite-index subnet. By B2 it is a fixed-point net, so it is completely rational by B1. B3 gives $\mathcal F$.

⟨1⟩5. If there is a local vacuum with $Z(\mathcal F)\simeq Z(\mathcal C)$, then UR0 holds for $\mathcal C$. **Proof.** ⟨1⟩4.

⟨1⟩6. If UR0 holds for $\mathcal C$, there is such a local vacuum.
**Proof.** Take $\mathcal A\subset\mathcal B$ from B3. Put $M=\mathcal B(0,\infty)$, $M_1=\mathcal B(1,\infty)$, $N=\mathcal A(0,\infty)$ and $\Omega$ the vacuum. $\mathcal B$ is strongly additive, so $M_1'\cap M=\mathcal B(0,1)$ by Lemma 1.3 of G's source, p. 7, and $\Omega$ is cyclic for it. The modular group of $M$ is geometric, so the inclusion is half-sided modular, with the sign fixed by the orientation. The compatible family of expectations gives (V2). Irreducibility is in Bischoff, p. 16. (V3) is holomorphy. Finally $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$.

⟨1⟩7. **QED.** **Proof.** ⟨1⟩4, ⟨1⟩5 and ⟨1⟩6.

## Comparison with Theorem F

For every $\mathcal C$ the system of [Theorem F](free-vacuum.md) has $\Omega$ cyclic and separating for $M$ and $M_1$, the half-sided modular inclusion, positivity, and all of (V2), with a Q-system of the required type. It violates (V1) by $M_{01}=\mathbb C$, and (V3) then has no content. It also is not claimed to be hyperfinite.

So the clauses that carry the difficulty are the cyclicity of $\Omega$ for $M_1'\cap M$ and the split property. The modular geometry and the category are compatible for every input.

## Two remarks

- **Uniqueness of the inclusion.** For a local vacuum $M$ is hyperfinite of type III$_1$ and $N\subset M$ is a Longo–Rehren inclusion, by Bischoff, Corollary 1.5, p. 3, and Kawahigashi–Longo–Müger, proof of Corollary 35, p. 25, which quotes Popa. So the inclusion can be fixed once for all, and only $M_1$ and $\Omega$ are unknown.
- **The inclusion forgets the orientation.** The Longo–Rehren inclusions of $\mathcal C_1\boxtimes\mathcal C_2$ and of $\mathcal C_1\boxtimes\mathcal C_2^{\mathrm{op}}$ are isomorphic, since that of $\mathcal C_2$ lives on $P\otimes P^{\mathrm{op}}$ and the flip exchanges the factors. The centres are $Z(\mathcal C_1)\boxtimes Z(\mathcal C_2)$ and $Z(\mathcal C_1)\boxtimes Z(\mathcal C_2)^{\mathrm{rev}}$. So the inclusion alone does not say which centre the net will have. This is why (b) mentions $\mathcal F$. A sketch, not used above.
