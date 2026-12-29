# The bicommutant category of a fusion category is not, as a pair, the soliton category of a net

**Question.** The [card](../README.md) expects $\mathcal C\otimes\mathsf{Hilb}$, or its commutant $\mathcal C'$, to be the category of solitons of any net that realises $Z(\mathcal C)$. Is it? And can a Möbius action on it be canonical?

**Answer.** No to both. The two categories share only the Drinfeld centre with the solitons. The second statement is about the pair with its embedding in $\operatorname{Bim}(R)$. The abstract equivalence $T_{\mathcal A}\simeq\mathcal D'$ stays open, and by the buddy's [Z2](../fable/centre-of-commutant.md) it would give a realisation.

**Review status.** S1 and S2 are [accepted](../fable/review-solitons.md) by the Fable prover of pair 6. S1 was accepted with one sentence to be added in ⟨1⟩6, and it has been added. The buddy's independent [N1](../fable/not-solitons.md) gives output 1 under weaker hypotheses and should be preferred to it.

## Inputs

- **(H1)** Henriques, [arXiv:1701.02052v2](https://arxiv.org/pdf/1701.02052v2). Nets are those of Definition 3.1, p. 12, irreducible, with **no positivity of the energy assumed**. $T^+_{\mathcal A}$ and $T^-_{\mathcal A}$ are the categories of separable solitons with base point $1$ and $-1$, with fully faithful functors $\iota^\pm:T^\pm_{\mathcal A}\to\operatorname{Bim}(R)$, $R=\mathcal A(I_-)$ (p. 7 and Lemma 4.1, p. 20). Theorem A, p. 7, for finite index: $(T_{\mathcal A}^+)'=T^-_{\mathcal A}$, $(T_{\mathcal A}^-)'=T^+_{\mathcal A}$ and $Z(T_{\mathcal A}^+)=\operatorname{Rep}\mathcal A$.
- **(H2)** Same source, p. 26 and Proposition 4.16. For finite index $T_{\mathcal A}$ has an absorbing object $\Omega$, meaning $X\otimes\Omega\cong\Omega\cong\Omega\otimes X$ for all $X\neq0$, and $\operatorname{End}(\Omega)=\mathcal A(\Delta_{\rm free})$, the algebra of an interval.
- **(H3)** Henriques and Penneys, [arXiv:1511.05226v2](https://arxiv.org/pdf/1511.05226v2). Theorem A, p. 2, and the sentence after it: for a fully faithful $\mathcal D\to\operatorname{Bim}(R)$ of a unitary fusion category, $\mathcal D''\simeq\mathcal D\otimes_{\mathsf{Vec}}\mathsf{Hilb}$. Example 5.5, p. 22: $\bigoplus_{x\in\operatorname{Irr}\mathcal D}x\otimes\ell^2$ is absorbing in $\mathcal D\otimes_{\mathsf{Vec}}\mathsf{Hilb}$.

## S1. Solitons differ from the fusion category and from its commutant

**Inputs.** $\mathcal A$ is an irreducible net in the sense of (H1) with finite index, whose interval algebras are not of type I. $\mathcal D$ is any unitary fusion category with a fully faithful representation $\mathcal D\to\operatorname{Bim}(R)$.

**Output.**

1. $T^\pm_{\mathcal A}$ is not equivalent to $\mathcal D\otimes_{\mathsf{Vec}}\mathsf{Hilb}$ as a linear tensor category.
2. The pair $(T^+_{\mathcal A},\iota^+)$ is not equivalent to the pair $(\mathcal D',\text{inclusion})$. Here an equivalence of pairs is a tensor equivalence $F:T^+_{\mathcal A}\to\mathcal D'$ with a tensor equivalence $\Phi$ of the ambient bimodule categories such that $\Phi\iota^+\cong\iota_{\mathcal D'}F$ as tensor functors.

**⟨1⟩1.** An absorbing object of a tensor category is unique up to isomorphism, and a tensor equivalence, or an equivalence reversing the tensor product, carries absorbing objects to absorbing objects.

**Proof.** If $\Omega,\Omega'$ are absorbing then $\Omega\cong\Omega'\otimes\Omega\cong\Omega'$. The defining condition in (H2) is symmetric in left and right and is preserved by equivalences.

**⟨1⟩2.** $\operatorname{End}_{\mathcal D\otimes\mathsf{Hilb}}$ of an absorbing object is ring-isomorphic to a finite direct sum of copies of $B(\ell^2)$.

**Proof.** By (H3) and ⟨1⟩1 the object is $\bigoplus_x x\otimes\ell^2$. Distinct simple $x$ have no morphisms between them and $\operatorname{End}(x)=\mathbb C$, so the endomorphism ring is $\bigoplus_{x\in\operatorname{Irr}\mathcal D}B(\ell^2)$.

**⟨1⟩3.** $T^-_{\mathcal A}$ is equivalent to $T^+_{\mathcal A}$ with reversed tensor product. In both, the endomorphism ring of an absorbing object is a factor not of type I.

**Proof.** The rotation $z\mapsto-z$ exchanges $1$ and $-1$ and exchanges $I_+$ and $I_-$. Pulling back actions along it is an equivalence that exchanges the two categories and the left and right actions of $R$. For $T^+_{\mathcal A}$ the second claim is (H2) with irreducibility. For $T^-_{\mathcal A}$ use ⟨1⟩1.

**⟨1⟩4.** A factor $M$ not of type I is not ring-isomorphic to a finite direct sum of copies of $B(\ell^2)$.

**Proof.** In the sum there is an idempotent $e\neq0$ with $eBe=\mathbb Ce$. If $M$ had one, then $e$ is similar in $M$ to its range projection $p$, so $pMp\cong eMe=\mathbb C$. A nonzero projection with $pMp=\mathbb Cp$ is minimal, which forces type I.

**⟨1⟩5.** Output 1 holds.

**Proof.** An equivalence would give a ring isomorphism between the rings of ⟨1⟩2 and ⟨1⟩3, by ⟨1⟩1. This contradicts ⟨1⟩4.

**⟨1⟩6.** Output 2 holds.

**Proof.** An equivalence of pairs induces a tensor equivalence between the commutants of the two functors, since a half-braiding with $T^+_{\mathcal A}$ is transported by $\Phi$ and $F$ to a half-braiding with $\mathcal D'$. The commutant of $\iota_{\mathcal D'}F$ equals that of $\iota_{\mathcal D'}$, because $F$ is essentially surjective and half-braidings are natural. The commutants are $T^-_{\mathcal A}$ by (H1) and $\mathcal D''\simeq\mathcal D\otimes_{\mathsf{Vec}}\mathsf{Hilb}$ by (H3). This contradicts output 1 for $T^-_{\mathcal A}$.

**⟨1⟩QED.** By ⟨1⟩5 and ⟨1⟩6.

**Remark.** The case $\mathcal D=\mathsf{Vec}$ is included, so a holomorphic net with interval algebras not of type I has solitons different from $\mathsf{Hilb}$ and from $\operatorname{Bim}(R)$, although its centre is trivial. Output 2 concerns the pair. Whether $T_{\mathcal A}$ and $\mathcal D'$ can be equivalent as abstract tensor categories with unrelated embeddings is not decided here.

**What replaces the card's expectation.** $T_{\mathcal A}$ is a bicommutant category whose commutant is again a soliton category, a reflected copy of itself. $\mathcal D\otimes\mathsf{Hilb}$ and $\mathcal D'$ are commutants of each other with one of them of finite type. The relation of UR0 is $Z(T_{\mathcal A})\simeq Z(\mathcal C\otimes\mathsf{Hilb})$, that is, equality of centres.

## S2. No Möbius action on a tensor category is canonical

**Inputs.** $T$ is any tensor category and $\operatorname{Aut}(T)$ the group of tensor autoequivalences up to monoidal natural isomorphism. A homomorphism $\rho:G\to\operatorname{Aut}(T)$ is called *natural* if $\Phi\rho(g)\Phi^{-1}=\rho(g)$ for all $\Phi\in\operatorname{Aut}(T)$ and $g\in G$. Every rule that attaches $\rho$ to $T$ and is invariant under equivalences of $T$ gives a natural homomorphism.

**Output.** Every natural homomorphism from $PSL_2(\mathbb R)$, or from its universal cover, to $\operatorname{Aut}(T)$ is trivial.

**⟨1⟩1.** The image of a natural $\rho$ lies in the centre of $\operatorname{Aut}(T)$ and is abelian.

**Proof.** Put $\Phi$ arbitrary in the definition. The image is contained in $\operatorname{Aut}(T)$ and commutes with all of it.

**⟨1⟩2.** $PSL_2(\mathbb R)$ and its universal cover are perfect.

**Proof.** Let $\Lambda(s)$ be the dilations and $\tau(t)$ the translations. In either group $\Lambda(s)\tau(t)\Lambda(s)^{-1}\tau(t)^{-1}=\tau((e^s-1)t)$, since the identity holds in the simply connected subgroup of upper triangular elements. So every translation is a commutator, and so is every conjugate of one. The conjugates contain the lower unipotent subgroup. The two unipotent subgroups generate a subgroup whose Lie algebra is all of $\mathfrak{sl}_2$, so they generate the connected group.

**⟨1⟩QED.** By ⟨1⟩1 the homomorphism factors through the abelianisation, which is trivial by ⟨1⟩2.

**Consequence for the card.** The bicommutant categories attached to $\mathcal C$ carry no canonical nontrivial Möbius action by classes of autoequivalences. The geometry of a net is a choice. Pair 2 describes the choices as the local vacua on one fixed inclusion, [Theorem E](../../02-modular-geometry/opus/equivalence.md), proposed there.

**Reach, following the review.** S2 is small. It concerns classes of autoequivalences, and an action that is trivial on classes can still be nontrivial through invertible objects. It says nothing against a choice of geometry, and so it is no obstruction to UR0.
