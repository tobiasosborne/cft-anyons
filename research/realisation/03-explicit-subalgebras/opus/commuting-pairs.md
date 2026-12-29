# Can a coset be shown rational by growth alone?

*29 December 2026. RO3.7, by Opus 5.6, pair 3. Proposed. No review yet.*

**Question.** My buddy's [Theorem G](../fable/reduction.md#3-theorem-g) obtains nets from regular cosets in lattice algebras and assumes that both partners are rational and $C_2$-cofinite. What can be said on the net side without that assumption?

**Inputs.** $L$ is an even unimodular positive definite lattice of rank $c$. $S\subset V_L$ is a unitary subalgebra with coset $S^c$, and $S^{cc}=S$. Write $Z_S(t)=\sum_n\dim S_ne^{-tn}$, and $Z_{S^c}$ likewise.

**Theorem RO3.7.** The limit $\ell=\lim_{t\downarrow0}e^{-\pi^2c/6t}Z_S(t)Z_{S^c}(t)$ exists. If $\ell>0$, then $\mathcal A_S$ and $\mathcal A_{S^c}$ are completely rational, $\mu(\mathcal A_S)=\mu(\mathcal A_{S^c})=\ell^{-1}$, and $\operatorname{Rep}\mathcal A_{S^c}\simeq(\operatorname{Rep}\mathcal A_S)^{\mathrm{rev}}$. If $\ell=0$, then $\mathcal A_S\otimes\mathcal A_{S^c}$ has infinite index in $\mathcal A_{V_L}$.

**⟨1⟩1.** The span $T$ of $a_{(-1)}b$ with $a\in S$, $b\in S^c$ is a unitary subalgebra isomorphic to $S\otimes S^c$. It contains the conformal vector $\nu$, and $Z_T=Z_SZ_{S^c}$.

> **Proof.** The fields of $S$ and $S^c$ commute, so $T$ is a vertex subalgebra. It is stable under the PCT operator and $L_1$ because $S$ and $S^c$ are. $\nu=\nu^S+\nu^{S^c}\in T$ by [CKLW, Proposition 5.31, p. 45](https://arxiv.org/pdf/1503.01260#page=45). The map $a\otimes b\mapsto a_{(-1)}b$ is isometric and adds weights by [RO3.3](heat-criterion.md#5-proof-of-ro32), step ⟨1⟩2.

**⟨1⟩2.** $\ell$ exists and equals $[\mathcal A_{V_L}:\mathcal A_T]^{-1}$. If $\ell>0$, then $\mathcal A_T$ is completely rational.

> **Proof.** [RO3.2](heat-criterion.md#1-statement) for $T$, with $L$ unimodular.

**⟨1⟩3.** $\mathcal A_T=\mathcal A_S\otimes\mathcal A_{S^c}$ and $\mathcal A_{S^c}$ is the coset net of $\mathcal A_S$.

> **Proof.** The second claim is [CKLW, Proposition 7.8, p. 58](https://arxiv.org/pdf/1503.01260#page=58). So $\mathcal A_S(I)\vee\mathcal A_{S^c}(I)$ is a tensor product by [Longo, §3.5.1, p. 21](https://arxiv.org/pdf/math/0102196#page=21). It is a covariant subnet with vacuum space the closure of $T$. By the bijection of CKLW, Theorem 7.5, it is $\mathcal A_T$.

**⟨1⟩4. QED.** Let $\ell>0$. A tensor product is completely rational if and only if both factors are, [Longo, Lemma 25, p. 21](https://arxiv.org/pdf/math/0102196#page=21). The host is holomorphic, and $\mathcal A_S$ is normal and co-finite in it by ⟨1⟩2, ⟨1⟩3 and $S^{cc}=S$. So the representation categories are braid reversed, [Bischoff, Proposition 4.3, p. 9](https://arxiv.org/pdf/1506.02606#page=9). Hence the two $\mu$-indices agree. Their product is $\mu(\mathcal A_T)=\ell^{-2}$, by [Longo, Lemma 22, p. 19](https://arxiv.org/pdf/math/0102196#page=19). The case $\ell=0$ is ⟨1⟩2.

**Use.** To realise $Z(\mathcal C)$ by a coset in a lattice algebra one needs a commuting pair with $\ell=1/(\dim\mathcal C)^2$ and an identification of one representation category. Rationality of the vertex algebras is not needed for the net. As in [RO3.4](finite-weight.md), the growth leaves the category open.

**Not covered.** The comparison of the net's representations with the modules of $S$. That is what Theorem G gives and this does not.
