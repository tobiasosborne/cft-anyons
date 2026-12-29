# Which Möbius-invariant projections come from subnets?

*29 December 2026. Fable prover, pair 1. Unreviewed. Nothing here has a status before a signed review.*

**Question.** The [card](../README.md) asks to characterise the Möbius-invariant projections on the vacuum space of a holomorphic net that come from finite-index subnets, and expects a monotonicity lemma.

**Answer proposed.** For any net, subnets are the same as *closed* invariant projections, and equivalently the invariant projections whose action on the vacuum orbit of one local algebra is induced by a unital 2-positive map. The correspondence preserves order (Theorem P). The finite-index condition and the category are then read off by the results of Bischoff. What remains open is the real content of the card's question, a criterion on the projection alone, in terms of the fields of the host, that decides closedness. For a holomorphic host this is the existence problem itself.

Sources are cited by their tags in [sources.md](sources.md). Two more statements of Longo's paper are used here and were read in this session:

- **[Lo-3.3]** [Longo, §3.3, p. 13](https://arxiv.org/pdf/math/0102196#page=13). A conformal subnet of $\mathcal B$ is an isotonous family $\mathcal A(I)\subset\mathcal B(I)$ of von Neumann algebras with $U(g)\mathcal A(I)U(g)^{-1}=\mathcal A(gI)$. The projection $e_{\mathcal A}$ onto $\overline{\mathcal A(I)\Omega}$ does not depend on $I$, by the Reeh–Schlieder theorem.
- **[Lo-13]** [Longo, Lemma 13, p. 14](https://arxiv.org/pdf/math/0102196#page=14). There is a vacuum-preserving conditional expectation $E_I\colon\mathcal B(I)\to\mathcal A(I)$ with $E_I(b)e_{\mathcal A}=e_{\mathcal A}be_{\mathcal A}$, compatible with inclusions of intervals. The proof is Bisognano–Wichmann and Takesaki's theorem.
- **[B-A.1]** [Bischoff, Theorem A.1, p. 33](https://arxiv.org/pdf/1608.00253#page=33), quoting Choi. If $\phi$ is a unital 2-positive map between C\*-algebras and $\phi(a^*a)=\phi(a)^*\phi(a)$, then $\phi(xa)=\phi(x)\phi(a)$ for all $x$. The Kadison–Schwarz inequality $\phi(a^*a)\ge\phi(a)^*\phi(a)$ is stated there for unital completely positive maps. For unital 2-positive maps it is recalled from memory and is the one unread input of step ⟨1⟩7 below.

## 1. Theorem P

**Inputs.**

- $\mathcal B$, a local irreducible Möbius covariant net on the circle, on $H$, with vacuum $\Omega$ and representation $U$ of the Möbius group. No rationality is assumed.
- $\mathfrak P(\mathcal B)$, the set of orthogonal projections $e$ on $H$ with
  - **(P1)** $e\Omega=\Omega$ and $eU(g)=U(g)e$ for all $g$,
  - **(P2)** for one interval $I_0$, the vector $\Omega$ is cyclic in $eH$ for $\mathcal B(I_0)\cap\{e\}'$, that is $\overline{(\mathcal B(I_0)\cap\{e\}')\Omega}=eH$.

**Output.**

1. $\mathcal A\mapsto e_{\mathcal A}$ is a bijection from the conformal subnets of $\mathcal B$ onto $\mathfrak P(\mathcal B)$. Its inverse is $e\mapsto\mathcal A_e$ with $\mathcal A_e(I)=\mathcal B(I)\cap\{e\}'$.
2. **Monotonicity.** $\mathcal A_1\subset\mathcal A_2$ if and only if $e_{\mathcal A_1}\le e_{\mathcal A_2}$.
3. For a projection $e$ with (P1), condition (P2) is equivalent to
   - **(P2′)** for one interval $I_0$ there is a unital 2-positive map $\phi\colon\mathcal B(I_0)\to\mathcal B(I_0)$ with $\phi(b)\Omega=eb\Omega$ for all $b\in\mathcal B(I_0)$.

   The map $\phi$ is then the conditional expectation onto $\mathcal A_e(I_0)$.

**Proof.**

**⟨1⟩1.** For a conformal subnet $\mathcal A$ the projection $e_{\mathcal A}$ satisfies (P1), and $\mathcal A(I)=\mathcal B(I)\cap\{e_{\mathcal A}\}'$ for every $I$.

> **⟨2⟩1.** (P1) holds.
>
> **Proof.** $\Omega\in\overline{\mathcal A(I)\Omega}$, and this space is independent of $I$ and $U$-invariant by [Lo-3.3].
>
> **⟨2⟩2.** $\mathcal A(I)\subset\{e_{\mathcal A}\}'$.
>
> **Proof.** For $a\in\mathcal A(I)$, $a\,\mathcal A(I)\Omega\subset\mathcal A(I)\Omega$, so $a$ maps $e_{\mathcal A}H$ into itself. The same holds for $a^*$.
>
> **⟨2⟩3.** $\mathcal B(I)\cap\{e_{\mathcal A}\}'\subset\mathcal A(I)$.
>
> **Proof.** Let $b\in\mathcal B(I)$ commute with $e=e_{\mathcal A}$. Then $b\Omega=be\Omega=eb\Omega$. By [Lo-13], $E_I(b)\Omega=E_I(b)e\Omega=ebe\Omega=eb\Omega=b\Omega$. The vacuum is separating for $\mathcal B(I)$, so $b=E_I(b)\in\mathcal A(I)$.
>
> **⟨2⟩4. QED.** ⟨2⟩1 to ⟨2⟩3.

**⟨1⟩2.** For a conformal subnet $\mathcal A$, $e_{\mathcal A}\in\mathfrak P(\mathcal B)$ and $\mathcal A_{e_{\mathcal A}}=\mathcal A$.

**Proof.** By ⟨1⟩1, $\mathcal B(I_0)\cap\{e_{\mathcal A}\}'=\mathcal A(I_0)$, whose vacuum orbit is dense in $e_{\mathcal A}H$ by definition. This is (P2), and the second claim is ⟨1⟩1 again.

**⟨1⟩3.** For $e\in\mathfrak P(\mathcal B)$ the family $\mathcal A_e$ is a conformal subnet and $e_{\mathcal A_e}=e$.

> **⟨2⟩1.** $\mathcal A_e(I)$ is a von Neumann subalgebra of $\mathcal B(I)$, the family is isotonous, and $U(g)\mathcal A_e(I)U(g)^{-1}=\mathcal A_e(gI)$.
>
> **Proof.** The first two are immediate. For the third, $U(g)(\mathcal B(I)\cap\{e\}')U(g)^{-1}=\mathcal B(gI)\cap\{U(g)eU(g)^{-1}\}'$ and $U(g)eU(g)^{-1}=e$ by (P1).
>
> **⟨2⟩2.** $\overline{\mathcal A_e(I)\Omega}=eH$ for every interval $I$.
>
> **Proof.** $\mathcal A_e(I)\Omega=\mathcal A_e(I)e\Omega\subset eH$. The Möbius group is transitive on intervals, so $I=gI_0$ for some $g$. By ⟨2⟩1 and invariance of $\Omega$, $\mathcal A_e(I)\Omega=U(g)\mathcal A_e(I_0)\Omega$, whose closure is $U(g)eH=eH$ by (P2) and (P1).
>
> **⟨2⟩3. QED.** ⟨2⟩1 is the definition of a conformal subnet in [Lo-3.3], and ⟨2⟩2 gives $e_{\mathcal A_e}=e$.

**⟨1⟩4.** Output 1 holds.

**Proof.** ⟨1⟩2 and ⟨1⟩3 say that the two maps are inverse to each other.

**⟨1⟩5.** Output 2 holds.

**Proof.** If $\mathcal A_1\subset\mathcal A_2$ then $\overline{\mathcal A_1(I)\Omega}\subset\overline{\mathcal A_2(I)\Omega}$. Conversely let $e_1\le e_2$ and $a\in\mathcal A_1(I)$. Then $a\Omega\in e_1H\subset e_2H$. By [Lo-13] for $\mathcal A_2$, $E^{(2)}_I(a)\Omega=e_2a\Omega=a\Omega$, so $a=E^{(2)}_I(a)\in\mathcal A_2(I)$ because the vacuum is separating.

**⟨1⟩6.** (P2) implies (P2′), with $\phi=E_{I_0}$.

**Proof.** By ⟨1⟩3, $\mathcal A_e$ is a conformal subnet with projection $e$. [Lo-13] gives the conditional expectation $E_{I_0}$ with $E_{I_0}(b)\Omega=ebe\Omega=eb\Omega$. A conditional expectation is completely positive.

**⟨1⟩7.** (P2′) implies (P2), and $\phi$ is the conditional expectation onto $\mathcal A_e(I_0)$.

> **⟨2⟩1.** $\phi$ is determined by $e$, $\phi\circ\phi=\phi$, and $\langle\Omega,\phi(b)\Omega\rangle=\langle\Omega,b\Omega\rangle$.
>
> **Proof.** The vacuum is separating for $\mathcal B(I_0)$, so $\phi(b)$ is determined by $\phi(b)\Omega=eb\Omega$. Then $\phi(\phi(b))\Omega=e\,eb\Omega=\phi(b)\Omega$. The last identity is $\langle e\Omega,b\Omega\rangle$ with $e\Omega=\Omega$.
>
> **⟨2⟩2.** $R=\phi(\mathcal B(I_0))=\{b\in\mathcal B(I_0):eb\Omega=b\Omega\}$ is a weakly closed selfadjoint subspace containing $1$.
>
> **Proof.** The description of $R$ follows from ⟨2⟩1. It is the kernel of the weakly continuous map $b\mapsto(1-e)b\Omega$ on $\mathcal B(I_0)$. A positive map preserves adjoints, so $R=R^*$.
>
> **⟨2⟩3.** $\phi(r^*r)=r^*r$ for $r\in R$, and $R$ is a von Neumann algebra.
>
> **Proof.** By the Schwarz inequality for the unital 2-positive map $\phi$, $\phi(r^*r)-r^*r=\phi(r^*r)-\phi(r)^*\phi(r)\ge0$. Its vacuum expectation is zero by ⟨2⟩1, and the vacuum state is faithful on $\mathcal B(I_0)$, so it vanishes. Hence $r^*r\in R$ for all $r\in R$. By polarisation $r^*s\in R$ for $r,s\in R$, and $R=R^*$, so $R$ is a $*$-algebra. It is weakly closed by ⟨2⟩2.
>
> **⟨2⟩4.** $\phi(xr)=\phi(x)r$ and $\phi(rx)=r\phi(x)$ for $x\in\mathcal B(I_0)$, $r\in R$, and $R=\mathcal B(I_0)\cap\{e\}'$.
>
> **Proof.** [B-A.1] with ⟨2⟩3 gives both identities, the first with $a=r$ and the second, $\phi(a^*x)=\phi(a^*)\phi(x)$, with $a=r^*\in R$. Then $erb\Omega=\phi(rb)\Omega=r\phi(b)\Omega=reb\Omega$ for all $b\in\mathcal B(I_0)$. The vectors $b\Omega$ are dense in $H$, so $er=re$. Conversely $b\in\mathcal B(I_0)\cap\{e\}'$ has $eb\Omega=be\Omega=b\Omega$, so $b\in R$.
>
> **⟨2⟩5. QED.** $\overline{R\Omega}=\overline{e\,\mathcal B(I_0)\Omega}=eH$, which is (P2) by ⟨2⟩4. $\phi$ is a unital positive idempotent onto the von Neumann algebra $R$ with the bimodule property of ⟨2⟩4, so it is the conditional expectation onto $R=\mathcal A_e(I_0)$.

**⟨1⟩8. QED.** Outputs 1, 2 and 3 are ⟨1⟩4, ⟨1⟩5, and ⟨1⟩6 with ⟨1⟩7.

## 2. Reading off the index and the category

These are consequences of cited results, stated for use and not reproved.

- **Finite index.** If $\mathcal A_e\subset\mathcal B$ has finite index, then $E_I=\sum_k\frac{d_k}{D}\phi_k$ for the canonical hypergroup action, and $E_I-D^{-1}\mathrm{id}$ is completely positive, with $D=[\mathcal B:\mathcal A_e]$ [B-1.3, p. 15 of the paper]. The bound is a statement on the algebra and not on $H$: $\phi_e-\lambda\,\mathrm{id}$ is positive on $\mathcal B(I_0)$ for some $\lambda>0$, with $\phi_e$ the map of (P2′). In terms of vectors it says that $(e-\lambda)$ maps the cone $\mathcal B(I_0)_+\Omega$ into itself. **Open here.** That this bound for some $\lambda>0$ implies finite index for the type III factor $\mathcal B(I_0)$ is the Pimsner–Popa characterisation. It was not read in a source.
- **Intermediate nets.** For $e\in\mathfrak P(\mathcal B)$ of finite index, the interval $\{f\in\mathfrak P(\mathcal B):e\le f\le1\}$ is, by output 2 and [B-4.13], in order-reversing bijection with the subhypergroups of the canonical hypergroup $K$ of $\mathcal A_e\subset\mathcal B$.
- **Holomorphic host.** If $\mathcal B$ is holomorphic, then $K=K_{\mathcal F}$ for a unitary fusion category $\mathcal F$ with $\mathrm{DHR}(\mathcal A_e)\simeq Z(\mathcal F)$ [B-5.16]. A subhypergroup of $K_{\mathcal F}$ is a set of simple objects containing the unit and closed under duals and under taking constituents of products, that is, the set of simple objects of a fusion subcategory. So the projections above $e$ are in order-reversing bijection with the fusion subcategories of $\mathcal F$. Theorem M (b) of [host-calculus.md](host-calculus.md) shows that the centre of each fusion subcategory is realised by an extension of $\mathcal A_e$. **Not shown here.** That this extension is the intermediate net attached to the same subcategory by [B-4.13]. It is expected, since an étale subalgebra of the Q-system is an intermediate Q-system.

## 3. What the theorem does not answer

*Diagnostic and open questions.*

- (P2) and (P2′) test a projection once it is given. They do not produce one. A Möbius-invariant projection is a choice of a subspace of quasi-primary vectors in each weight. Closedness says that the chosen fields close under products up to the chosen fields. For a holomorphic host with a prescribed acting category this is the full existence problem.
- **Is positivity enough in (P2′)?** If $\phi$ is only positive, its range is a Jordan algebra by the argument of ⟨2⟩3 applied to selfadjoint $r$. In the tracial setting a positive idempotent need not be an expectation, the example being $\tfrac12(\mathrm{id}+\text{transpose})$. Here $\phi$ commutes with the modular group of $(\mathcal B(I_0),\Omega)$, which acts ergodically, and an antiautomorphism that preserves the vacuum state reverses the modular flow. I expect that this excludes the Jordan case, so that a positive unital $\phi$ suffices. This is a conjecture. It needs the structure theory of Jordan algebras of operators, which I have not read.
- **A linear form of the card's question.** By [B-1.3] and [B-5.16] a host of a category with fusion hypergroup $K$ is the same as a representation $k\mapsto V_k$ of $K$ on $H$ by Möbius-invariant contractions fixing $\Omega$, each of which maps $b\Omega$ to $\phi_k(b)\Omega$ for an extremal vacuum-preserving stochastic map $\phi_k$ of $\mathcal B(I_0)$, with $e=\sum_k\frac{d_k}{D}V_k$. Bischoff's operators $V_k$ are on [p. 15](https://arxiv.org/pdf/1608.00253#page=15). Since each $\phi_k$ is bimodular over the fixed points, the $V_k$ lie in the commutant of the fixed-point net and therefore commute with its Virasoro net if the latter coincides with that of $\mathcal B$. The uniform construction asked for by the card is a uniform construction of such operators. [Theorem NA of the buddy](../opus/non-additivity.md) shows that they cannot be built interval by interval, and [Theorem F of the buddy](../opus/free-host.md) shows that without locality they always exist.
