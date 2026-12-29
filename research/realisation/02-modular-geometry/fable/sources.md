# Sources read, with the theorem and page used

**Question.** Which external statements may carry a proof step in this area?

Only statements listed here as *read* may carry a step. Each entry gives the place read. Page numbers are those of the arXiv PDF named. Anything not listed is recollection and carries no step.

## GLW. Guido, Longo, Wiesbrock, *Extensions of conformal nets and superselection structures*

[arXiv:hep-th/9703129v2](https://arxiv.org/pdf/hep-th/9703129v2). Read 2026-12-29.

- **Definition of a conformal precosheaf**, pp. 3–4. Properties A isotony, B locality, C covariance under a strongly continuous unitary representation $U$ of $PSL(2,\mathbb R)$, D positive conformal Hamiltonian, E a $U$-invariant unit vector $\Omega$ cyclic for $\bigvee_I\mathcal A(I)$. Reeh–Schlieder is stated on p. 4: $\Omega$ is cyclic and separating for every $\mathcal A(I)$. On p. 4: uniqueness of the vacuum is equivalent to irreducibility and to factoriality of the local algebras.
- **Bisognano–Wichmann property**, p. 5, equations (3), (4). $U(\Lambda_I(2\pi t))=\Delta_I^{it}$ and $U(r_I)=J_I$ for $(\mathcal A(I),\Omega)$. Stated to imply Haag duality $\mathcal A(I)'=\mathcal A(I')$.
- **Definitions**, p. 5. $(N\subset M,\Omega)$ is *standard* if $\Omega$ is cyclic for $N'\cap M$ also. It is $\pm$*hsm* if $\sigma^M_{-t}(N)\subset N$ for all $t\ge0$, respectively $t\le0$. A $\pm$*hsm factorization* is $(N_0,N_1,N_2,\Omega)$ with $N_i$ pairwise commuting, $\Omega$ cyclic and separating for each, and $(N_i\subset N_{i+1}',\Omega)$ a $\pm$hsm inclusion for each $i\in\mathbb Z_3$.
- **Theorem 1.2**, p. 6. Let $(N_0,N_1,N_2,\Omega)$ be a $+$hsm factorization and $I_0,I_1,I_2$ intervals forming a partition of $S^1$ in counter-clockwise order. There is a unique local conformal precosheaf $\mathcal A$ on $S^1$ with $\mathcal A(I_i)=N_i$ and vacuum $\Omega$. The positive energy representation $U$ is determined by $U(\Lambda_{I_i}(2\pi t))=\Delta_{I_i}^{it}$. The remark after the theorem, p. 6: every $+$hsm factorization arises from three intervals of a conformal precosheaf.
  - The theorem does not assume and does not give strong additivity. The proof rests on Wiesbrock's theorem on hsm inclusions, whose correct proof the authors attribute to their reference [2] (Araki–Zsidó).
  - From the proof, p. 7: isotony follows because any $g$ with $gI_0\subset I_0$ is a product of an element of the stabiliser $G_{I_0}$ and translations $T_{I_0}$, $T_{I_0'}$ mapping $I_0$ into itself.
- **Lemma 1.3**, p. 7. For a local conformal precosheaf on $S^1$ the following are equivalent: (i) Haag duality on $\mathbb R$, $\mathcal A(I)=\mathcal A(\mathbb R\setminus I)'$; (ii) strong additivity, $\mathcal A(I)=\mathcal A(I_1)\vee\mathcal A(I_2)$ when $I_1,I_2$ are the components of $I$ minus an interior point; (iii) $\mathcal A(I_1)'\cap\mathcal A(I)=\mathcal A(I_2)$ for such intervals.
- **Theorem 1.4**, p. 8. A local net on the intervals of $\mathbb R$ with $\Omega$ cyclic and separating for every interval algebra and a covariant $\Omega$-fixing representation of the translation-dilation group extends to a conformal precosheaf on $S^1$ if and only if $\Delta^{it}_{\mathbb R_+}=U(\Lambda_{\mathbb R_+}(2\pi t))$. In the proof, p. 8: $(N\subset M,\Omega)$ is $+$hsm iff $(M'\subset N',\Omega)$ is $-$hsm.
- **Corollary 1.5**, p. 9. The dual precosheaf of a conformal precosheaf is a strongly additive conformal precosheaf.
- **Theorem 1.6**, p. 9. Every conformal precosheaf on $S^1$ is normal and conormal.
- **Corollary 1.7**, p. 10. Let $(N\subset M,\Omega)$ be a $+$hsm standard inclusion. Then $N\subset M$ is normal and conormal. There is a unique strongly additive local conformal precosheaf $\mathcal A$ on $S^1$ with $M=\mathcal A(0,+\infty)$, $N=\mathcal A(1,+\infty)$ and vacuum $\Omega$. Local conformal precosheaves with these two algebras and vacuum correspond bijectively to von Neumann subalgebras $N_0\subset N'\cap M$ cyclic on $\Omega$ with $(N_0\subset M,\Omega)$ $-$hsm and $(N_0\subset N',\Omega)$ $+$hsm.
- **Corollary 1.8**, p. 11. For a $+$hsm standard inclusion, $N$ and $M$ have the same centre, and the inclusion is a direct integral of $+$hsm standard inclusions of type III$_1$ factors or trivial ones. The text before it, p. 10: irreducibility of $\mathcal A$ in Corollary 1.7 is equivalent to factoriality of $N$ and $M$.

## KLM. Kawahigashi, Longo, Müger, *Multi-interval subfactors and modularity of representations in conformal field theory*

[arXiv:math/9903104](https://arxiv.org/pdf/math/9903104). Read 2026-12-29. Page numbers are the printed page numbers of the arXiv PDF.

- **Definition 8**, p. 9. A local irreducible net on the intervals of $\mathbb R$ is *completely rational* if (a) Haag duality on $\mathbb R$, (b) strong additivity, (c) the split property, (d) $[\hat{\mathcal A}(E):\mathcal A(E)]<\infty$ for $E$ a union of two intervals with disjoint closures. For the restriction of a local conformal net on $S^1$, (a) is equivalent to (b). $\mu_{\mathcal A}$ denotes this index.
- **Proposition 24**, p. 19. For a finite-index inclusion $\mathcal A\subset\mathcal B$ of completely rational nets, $\mu_{\mathcal A}=[\mathcal B:\mathcal A]^2\mu_{\mathcal B}$. Both nets are assumed completely rational.
- **Lemma 27**, p. 22. If $\mathcal A_1,\mathcal A_2$ are irreducible Haag dual nets on separable Hilbert spaces and each sector of $\mathcal A_1$ is of type I, every irreducible localized endomorphism of $\mathcal A_1\otimes\mathcal A_2$ is equivalent to $\rho_1\otimes\rho_2$ with $\rho_i$ irreducible localized endomorphisms of $\mathcal A_i$.
- **Corollary 32**, p. 23. For $\mathcal A$ completely rational with modular PCT: no nontrivial finite-dimensional sector iff no nontrivial sector iff $\mu_{\mathcal A}=1$, namely $\mathcal A(E)'=\mathcal A(E')$ for all two-interval $E$. The sentence after the proof: "The condition $\mu_{\mathcal A}=1$ is however compatible with the existence of soliton sectors."
- **Theorem 33**, p. 24. For $\mathcal A$ completely rational with modular PCT, $\mu_{\mathcal A}=\sum_i d(\rho_i)^2$ and $\mathcal A(E)\subset\hat{\mathcal A}(E)$ is isomorphic to the Longo–Rehren inclusion associated with $\mathcal A(I_1)\otimes\mathcal A(I_2)$ and all finite-dimensional irreducible sectors of $\mathcal A$.
- **Corollary 35 and its proof**, pp. 24–25. For $\mathcal A$ completely rational and conformal, the isomorphism class of $\mathcal A(E)\subset\hat{\mathcal A}(E)$ depends only on the tensor category of the sectors. In the proof: $\mathcal A(I)$ is the unique injective factor of type III$_1$, and, quoted from the authors with their attribution to Popa, "if $N$ is a III$_1$ injective factor and $\mathcal T\subset\operatorname{End}(N)$ a rational tensor category isomorphic to the tensor category of sectors of $\mathcal A$ (as abstract tensor categories), then there exists an isomorphism of $N$ with $\mathcal A(I)$ implementing the equivalence between the two tensor categories." Popa's article itself was **not** read here. This is a statement of KLM about Popa's theorem.
- **Corollary 37**, p. 25. For $\mathcal A$ completely rational with modular PCT the braiding of the category of all sectors is non-degenerate.
- **Corollary 39**, p. 26. Every sector is a direct sum of finite-dimensional sectors.
- **Corollary 40**, p. 26. For $\mathcal A$ conformal and completely rational, every representation on a separable Hilbert space is Möbius covariant with positive energy.

## LKW. Longo, *An analogue of the Kac–Wakimoto formula and black hole conditional entropy*

[arXiv:gr-qc/9605073v2](https://arxiv.org/pdf/gr-qc/9605073v2). Read 2026-12-29, Section 1, pp. 6–10.

- **Setting**, p. 7. $M$ an infinite factor, $\operatorname{End}(M)$ its finite-index endomorphisms, $\omega$ a fixed normal faithful state, $\Phi_\rho$ the minimal left inverse, $\psi_\rho=d(\rho)\,\omega\cdot\Phi_\rho$, and $u(\rho,t)=(D\psi_\rho:D\omega)_t$, equation (1.6).
- **Proposition 1.1**, p. 8. With $\rho_t=\sigma^\omega_t\rho\,\sigma^\omega_{-t}$, one has $\operatorname{Ad}u(\rho,t)\cdot\rho_t=\rho$. The proof uses that $\rho\Phi_\rho$ leaves $\psi_\rho$ invariant, hence $\sigma^{\psi_\rho}_t\rho(x)=\rho\,\sigma^\omega_t(x)$.
- **Proposition 1.3**, p. 9. If $T\in(\rho,\sigma)$ then $T\,u(\rho,t)=u(\sigma,t)\,\sigma^\omega_t(T)$.
- **Proposition 1.4**, p. 9. $u(\rho\sigma,t)=\rho(u(\sigma,t))\,u(\rho,t)$.
- The sentence on p. 10: Propositions 1.3 and 1.4 state that $u(\rho,t)$ is a two-variable cocycle for the action $t\mapsto\sigma^\omega_t\rho\,\sigma^\omega_{-t}$ of $\mathbb R$ on $\operatorname{End}(M)$.

## KLM, Appendix B

- **Normal representations of properly infinite algebras**, the paragraph "Nets on $S^1$" of Appendix B. For a net with properly infinite local algebras on a separable Hilbert space, a representation $\pi_I$ of $\mathcal A(I)$ on a separable Hilbert space is normal iff it is unitarily equivalent to $\mathrm{id}|_{\mathcal A(I)}$ ("As the $\mathcal A(I)$'s are properly infinite the two notions coincide if $\pi$ acts on a separable Hilbert space"). Proper infiniteness holds if the net is conformal and nontrivial.

## Bis. Bischoff, *Generalized orbifold construction for conformal nets*

[arXiv:1608.00253v1](https://arxiv.org/pdf/1608.00253v1). Read 2026-12-29 in the parts listed. Pages are those of the arXiv PDF and were located from the page footers of the text extraction, so a page number may be off by one.

- **Conformal net, complete rationality, representations, subnet**, pp. 12–13. Properties A to E, then F split, G strongly additive, H finite $\mu$-index. $\operatorname{Rep}^I(\mathcal A)$ is the category of representations localized in $I$ with finite statistical dimension, a full and replete subcategory of $\operatorname{End}_0(\mathcal A(I))$, with the braiding fixed by $\varepsilon(\rho,\sigma)=1$ when $\rho$ is localized left of $\sigma$. For $\mathcal A$ completely rational, $\operatorname{Rep}^I(\mathcal A)$ is a unitary modular tensor category and $\mu_{\mathcal A}=\operatorname{Dim}\operatorname{Rep}^I(\mathcal A)$, attributed to KLM. A *subnet* of $\mathcal B$ is an assignment $I\mapsto\mathcal A(I)\subset\mathcal B(I)$ satisfying isotony and $U(g)\mathcal A(I)U(g)^*=\mathcal A(gI)$ for all $g$ in the Möbius group. With $e$ the projection onto $\overline{\mathcal A(I)\Omega}$, independent of $I$ by Reeh–Schlieder, $e\mathcal A(I)$ is a conformal net on $e\mathcal H$.
- **Introduction**, p. 2. A holomorphic net is a completely rational net with trivial representation category, equivalently $\mu=1$. If $\mathcal A\subset\mathcal B$ has finite index and $\mathcal B$ is holomorphic, then $\operatorname{Rep}(\mathcal A)$ is braided equivalent to $Z(\mathcal F)$ for a unitary fusion category $\mathcal F$, with attribution to Müger and to Bischoff's earlier article.
- **Theorem 1.3**, p. 3, with Theorems 3.8 and 4.22. A proper hypergroup action on a conformal net has a finite-index fixed-point subnet, and every finite-index subnet arises so, uniquely.
- **Question 1.6**, p. 4. "Let $\mathcal F$ be a unitary fusion category. Is there a completely rational net $\mathcal A$, such that $\operatorname{Rep}(\mathcal A)$ is braided equivalent to the (unitary) Drinfel'd center $Z(\mathcal F)$?" This is UR0, stated as open in 2016.
- **Theorem 1.7 and Theorem 5.16**, pp. 4 and 31. If $\mathcal B$ is holomorphic with a proper action of a hypergroup $K$, there is a unitary fusion category $\mathcal F$ with $K=K_{\mathcal F}$ and $\operatorname{Rep}(\mathcal B^K)$ braided equivalent to $Z(\mathcal F)$. Conversely, if $\mathcal A$ is completely rational with $\operatorname{Rep}(\mathcal A)$ braided equivalent to $Z(\mathcal F)$, there is a holomorphic net $\mathcal B$ and an action of $K_{\mathcal F}$ with $\mathcal B^{K_{\mathcal F}}=\mathcal A$.
- **Section 2.4, Definition 2.1, Proposition 2.2**, p. 9. The Longo–Rehren Q-system $\gamma=\bigoplus_i\operatorname{Ad}v_i\cdot(\rho_i\otimes\rho_i^{op})$ on $B=N\otimes N^{op}$ and its subfactor $A\subset B$. ${}_A\mathcal G_A=\langle\bar\iota(\rho\otimes\sigma^{op})\iota\rangle$ is equivalent to $Z(\mathcal F)$, with attribution to Izumi and Müger. The dual Q-system $\Theta$ is commutative with $(d\theta)^2=\operatorname{Dim}$, called *Lagrangian* (Definition 2.1). Proposition 2.2: the category generated by $\alpha^+$-induction coincides with $\langle\beta\otimes\mathrm{id}:\beta\in\mathcal F\rangle\cong\mathcal F$.
- **Lemma 3.9**, p. 16. A compatible family of normal vacuum-preserving conditional expectations $E_I:\mathcal B(I)\to\mathcal A(I)$ gives a conformal subnet.
- **Section 5.1, Proposition 5.1, Lemma 5.2, Lemma 5.3**, pp. 27–28. For a Lagrangian Q-system $\Theta$ in a unitary modular tensor category ${}_A\mathcal C_A\subset\operatorname{End}(A)$ with subfactor $A\subset B$, the category ${}_B\mathcal C_B^+$ generated by $\alpha^+$-induction is equivalent to the category of modules $\mathcal C_\Theta\cong{}_A\mathcal C_B$, and $\rho\mapsto(\alpha^+_\rho,E_\rho)$ is a braided equivalence ${}_A\mathcal C_A\to Z({}_B\mathcal C_B^+)$. A unitary modular tensor category admits a Lagrangian Q-system iff it is braided equivalent to $Z(\mathcal F)$ for some unitary fusion category $\mathcal F$.
- **Proposition 5.5**, p. 28. For a Lagrangian Q-system, $A\subset B$ is conjugate to the Longo–Rehren inclusion associated with ${}_B\mathcal C_B^+$, in the sense that its canonical endomorphism on $B$ is the Longo–Rehren Q-system.
- **Remark on p. 4.** "The existence of subnets is not a purely categorical problem in the sense that it not only depends on $\operatorname{Rep}(\mathcal B)$, but depends on the explicit net $\mathcal B$", with the example of a finite group that does not embed into the automorphism group of a holomorphic net.

## Lon03. Longo, *Conformal subnets and intermediate subfactors*

[arXiv:math/0102196](https://arxiv.org/pdf/math/0102196). Read 2026-12-29, statements only.

- **Lemma 14.** If $[\mathcal A:\mathcal B]<\infty$ then $\mathcal B(I)'\cap\mathcal A(I)=\mathbb C$.
- **Theorem 24.** Let $\mathcal A$ be an irreducible local conformal net on $S^1$ and $\mathcal B\subset\mathcal A$ a conformal subnet with $[\mathcal A:\mathcal B]<\infty$. Then $\mathcal A$ is completely rational iff $\mathcal B$ is completely rational.
