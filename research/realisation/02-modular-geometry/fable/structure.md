# The exact structure on modular data

**Question.** Which structure on von Neumann algebras and one vector is equivalent to the realisation conjecture for a given unitary fusion category?

Author: Fable 5.2, 2026-12-29. Status: proposed, unreviewed. Theorem S is an exact translation of [UR0′](../../conjecture.md#1-statements). It proves no existence. Sources are cited as in [sources.md](sources.md).

## Definition

Let $\mathcal C$ be a unitary fusion category. An **S-structure for $\mathcal C$** is a separable Hilbert space $\mathcal H$, a unit vector $\Omega$, von Neumann algebras $N\subset M$ and $P\subset M$ on $\mathcal H$ such that

- **(S1)** $(N\subset M,\Omega)$ is a standard $+$hsm inclusion of factors and $M\ne\mathbb C$. Let $\mathcal B$ be the strongly additive local conformal precosheaf with $\mathcal B(0,\infty)=M$, $\mathcal B(1,\infty)=N$ and vacuum $\Omega$, and $U$ its representation of $PSL(2,\mathbb R)$ (GLW Corollary 1.7).
- **(S2)** $\mathcal B$ has the split property, and $\mathcal B(E)'=\mathcal B(E')$ for every union $E$ of two intervals with disjoint closures.
- **(S3)** $U(g)PU(g)^*\subset P$ for every $g\in PSL(2,\mathbb R)$ with $g(0,\infty)\subset(0,\infty)$.
- **(S4)** $P\subset M$ has finite index.
- **(S5)** Let $\mathcal A$ be the conformal net defined by $\mathcal A(g(0,\infty))=U(g)PU(g)^*$ on $\overline{P\Omega}$ (step ⟨1⟩4 below). The fusion category of modules of the Q-system of $\mathcal A\subset\mathcal B$ in $\operatorname{Rep}\mathcal A$ is equivalent to $\mathcal C$.

(S1) and (S3) are statements about modular groups, see the remark after the proof. (S2) and (S4) are statements about positions of algebras. Only (S5) names the category.

## Theorem S

**Inputs.** A unitary fusion category $\mathcal C$. The notions of conformal net (GLW properties A to E, irreducible), complete rationality (KLM Definition 8), holomorphic net (completely rational with $\mu=1$), conformal subnet (Bis p. 13) and UR0′ as in [the conjecture file](../../conjecture.md#1-statements).

**Output.** UR0′ holds for $\mathcal C$ if and only if an S-structure for $\mathcal C$ exists.

**Proof.**

⟨1⟩1. Let $(\mathcal H,\Omega,N\subset M)$ satisfy (S1). Then $\mathcal B$ is an irreducible strongly additive conformal net.
  **Proof.** Existence, uniqueness and strong additivity are GLW Corollary 1.7. Irreducibility is equivalent to factoriality of $N$ and $M$ (GLW p. 10, the paragraph before Corollary 1.8).

⟨1⟩2. Under (S1), (S2) holds if and only if $\mathcal B$ is holomorphic.
  **Proof.** By ⟨1⟩1 and KLM Definition 8, where for a conformal net Haag duality on $\mathbb R$ is equivalent to strong additivity, $\mathcal B$ is completely rational iff it is split with $[\hat{\mathcal B}(E):\mathcal B(E)]<\infty$. The second clause of (S2) says $\hat{\mathcal B}(E)=\mathcal B(E')'=\mathcal B(E)$, that is $\mu_{\mathcal B}=1$.

⟨1⟩3. Let $G_0=\{g\in PSL(2,\mathbb R):g(0,\infty)=(0,\infty)\}$ and $S_0=\{g:g(0,\infty)\subset(0,\infty)\}$. Then $G_0\subset S_0$, $G_0$ is a group, and $g_1(0,\infty)\subset g_2(0,\infty)$ iff $g_2^{-1}g_1\in S_0$.
  **Proof.** Immediate from the definitions.

⟨1⟩4. Assume (S1) and (S3). Then $\mathcal A(g(0,\infty)):=U(g)PU(g)^*$ is well defined on all proper intervals and is a subnet of $\mathcal B$ in the sense of Bis p. 13. Its restriction to $\overline{P\Omega}$ is a conformal net.
  ⟨2⟩1. $U(h)PU(h)^*=P$ for $h\in G_0$.
    **Proof.** Both $h$ and $h^{-1}$ lie in $S_0$ by ⟨1⟩3, so (S3) gives both inclusions.
  ⟨2⟩2. $\mathcal A(I)$ is well defined for every proper interval $I$.
    **Proof.** $PSL(2,\mathbb R)$ acts transitively on proper intervals (GLW p. 5). If $g_1(0,\infty)=g_2(0,\infty)$ then $g_2^{-1}g_1\in G_0$ and ⟨2⟩1 applies.
  ⟨2⟩3. Isotony and covariance hold, and $\mathcal A(I)\subset\mathcal B(I)$.
    **Proof.** Isotony by ⟨1⟩3 and (S3). Covariance by construction. The inclusion because $P\subset M=\mathcal B(0,\infty)$ and $\mathcal B$ is covariant.
  ⟨2⟩4. **QED.** ⟨2⟩2 and ⟨2⟩3 are the definition of a subnet, and Bis p. 13 states that $e\mathcal A(I)$ is then a conformal net on $e\mathcal H$ with $e$ the projection onto $\overline{\mathcal A(I)\Omega}$.

⟨1⟩5. Conversely, let $\mathcal A\subset\mathcal B$ be a conformal subnet of a net $\mathcal B$ as in (S1). Then $P:=\mathcal A(0,\infty)$ satisfies (S3) and $\mathcal A$ is the subnet of ⟨1⟩4.
  **Proof.** For $g\in S_0$, covariance and isotony of $\mathcal A$ give $U(g)PU(g)^*=\mathcal A(g(0,\infty))\subset\mathcal A(0,\infty)$. Covariance gives $\mathcal A(g(0,\infty))=U(g)PU(g)^*$.

⟨1⟩6. *If.* Let an S-structure be given. Then UR0′ holds for $\mathcal C$.
  **Proof.** $\mathcal B$ is a holomorphic net by ⟨1⟩1 and ⟨1⟩2. $\mathcal A$ is a conformal subnet by ⟨1⟩4. Its index $[\mathcal B(I):\mathcal A(I)]$ is that of $P\subset M$ for every $I$ by covariance, finite by (S4). (S5) is the last clause of UR0′.

⟨1⟩7. *Only if.* Let $\mathcal A\subset\mathcal B$ witness UR0′ for $\mathcal C$. Then an S-structure exists.
  ⟨2⟩1. $\mathcal B$ is strongly additive, and with $M=\mathcal B(0,\infty)$, $N=\mathcal B(1,\infty)$ the triple $(N\subset M,\Omega)$ is a standard $+$hsm inclusion of factors whose net is $\mathcal B$.
    **Proof.** Strong additivity is part of complete rationality. $(\mathcal B(-\infty,0),\mathcal B(0,1),\mathcal B(1,\infty),\Omega)$ is a $+$hsm factorization by the remark after GLW Theorem 1.2, so $(N\subset\mathcal B(-\infty,0)'=M,\Omega)$ is $+$hsm, using Haag duality. $N'\cap M=\mathcal B(0,1)$ by GLW Lemma 1.3 (iii), and $\Omega$ is cyclic for it by Reeh–Schlieder, so the inclusion is standard. The algebras are factors since $\mathcal B$ is irreducible. The net of GLW Corollary 1.7 is $\mathcal B$ by the uniqueness stated there.
  ⟨2⟩2. (S2) holds, and $P=\mathcal A(0,\infty)$ satisfies (S3), (S4), (S5).
    **Proof.** (S2) by ⟨1⟩2. (S3) by ⟨1⟩5. (S4) and (S5) are hypotheses of UR0′.
  ⟨2⟩3. **QED.**

⟨1⟩8. **QED.** ⟨1⟩6 and ⟨1⟩7. ∎

## Remarks

**(S3) in modular terms.** Hand computation, not part of the proof. GLW (p. 7) state that every $g$ with $g(0,\infty)\subset(0,\infty)$ is a product of an element of $G_0$ and of translations of $(0,\infty)$ and of its complement that map $(0,\infty)$ into itself. With the conventions of [automatic.md](automatic.md) D3, the product $\Lambda_{(1,\infty)}(2\pi t)\Lambda_{(0,\infty)}(-2\pi t)$ is the translation by $1-e^{-2\pi t}$, and $\Lambda_{(0,1)}(2\pi t)\Lambda_{(0,\infty)}(-2\pi t)$ is the map $x\mapsto x/(1+(1-e^{2\pi t})x)$. So (S3) is equivalent to three conditions on modular groups, with $N^c=N'\cap M$:
$$\Delta_M^{it}P\Delta_M^{-it}=P\ (t\in\mathbb R),\qquad \Delta_N^{it}P\Delta_N^{-it}\subset P\ (t\ge0),\qquad \Delta_{N^c}^{it}P\Delta_{N^c}^{-it}\subset P\ (t\le0).$$
The first says, by Takesaki's theorem, that $P$ is the range of a conditional expectation preserving $\langle\Omega,\cdot\,\Omega\rangle$. The other two are half-sided conditions of the same kind as (S1). The signs were computed by hand from GLW's matrix for $\Lambda_{I_1}$ and should be rechecked by the referee.

**From an S-structure to UR0.** Not part of Theorem S. By Lon03 Theorem 24 the subnet $\mathcal A$ is completely rational. By KLM Proposition 24 and Theorem 33, $\operatorname{Dim}\operatorname{Rep}\mathcal A=\mu_{\mathcal A}=[\mathcal B:\mathcal A]^2$, so the Q-system of $\mathcal A\subset\mathcal B$ is Lagrangian in the sense of Bis Definition 2.1, granted that it is a commutative Q-system in $\operatorname{Rep}^I(\mathcal A)$ of dimension $[\mathcal B:\mathcal A]$. Bis Lemma 5.2 then gives a braided equivalence $\operatorname{Rep}^I(\mathcal A)\simeq Z({}_B\mathcal C_B^+)$, and Bis Section 5.1 identifies ${}_B\mathcal C_B^+$ with the category of modules. With (S5) this is UR0 for $\mathcal C$, up to two points that I did not check in a source: that the Q-system of a finite-index subnet is commutative in $\operatorname{Rep}^I(\mathcal A)$ with the stated dimension, and that Bischoff's braided equivalence is unitary in the sense UR0 asks.

**From UR0 to an S-structure.** Not part of Theorem S. Bis Theorem 1.7 gives, for a completely rational $\mathcal A$ with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$, a holomorphic $\mathcal B\supset\mathcal A$ of finite index. That its modules are $\mathcal C$ itself, and not another category with the same centre, depends on choosing the Lagrangian Q-system of Bis Proposition 2.2. I did not verify that Bischoff's proof makes this choice. So the equivalence of UR0 and UR0′ is **not** established in this note. It is the task named in [the conjecture file, §2](../../conjecture.md#2-expected-relations).

## What the theorem shows

- The unknown consists of a vector and two positions: $N$ inside $M$, and $P$ inside $M$. Everything analytic is in (S1), (S2) and (S3). The category enters only in (S5).
- By [automatic.md](automatic.md) A0, condition (S1) for $M$ alone, and the first clause of (S3), cannot distinguish any state. All content is in the relative position of $N$, $N^c$ and $P$.
- The single-interval subfactor $P\subset M$ is fixed by $\mathcal C$ up to isomorphism: by Bis Proposition 5.5 it is the dual of the Longo–Rehren inclusion of $\mathcal C$, in the sense recorded in the source file. So the theorem can be read with $P\subset M$ given by the category and $(\Omega,N)$ unknown. This is the form closest to the card. I did not write this reading as a theorem, because the isomorphism class of $P\subset M$ alone does not determine (S5): the buddy's ledger notes that $\mathcal C_1\boxtimes\mathcal C_2$ and $\mathcal C_1\boxtimes\mathcal C_2^{op}$ give the same Longo–Rehren inclusion, and I agree.

## Open

- UR0′ for an arbitrary $\mathcal C$, that is, the existence of an S-structure.
- A form of (S5) on the data $(M,N,P,\Omega)$ that does not pass through the representation category of $\mathcal A$.
