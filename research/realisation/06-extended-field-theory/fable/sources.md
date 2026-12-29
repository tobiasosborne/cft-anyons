# Sources read for direction 6

**Question.** Which statements about bicommutant categories and solitons are proved in the literature, with which hypotheses?

Every entry below was read in the arXiv version named, on 29 December 2026. Page numbers are those of the arXiv PDF. Nothing here is recalled from memory. Entries marked *not read* carry no proof step.

## References

**[HP17]** A. Henriques, D. Penneys, *Bicommutant categories from fusion categories*, [arXiv:1511.05226v2](https://arxiv.org/abs/1511.05226).

- Theorem A, p. 2. If $\mathcal C$ is a unitary fusion category then $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ is a bicommutant category. The text after it says that for an embedding $\mathcal C\subset\operatorname{Bim}(R)$ the bicommutant $\mathcal C''$ is equivalent to $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$.
- Theorem 3.5, p. 17. For $R$ a hyperfinite factor not of type I, every unitary fusion category has a fully faithful representation $\mathcal C\to\operatorname{Bim}(R)$. The proof cites Popa.
- Conjecture 3.6, p. 17. Uniqueness of that representation for $R$ of type II$_1$ or III$_1$. Stated there as a conjecture. It is proved later as [HP20, Thm. 3.10].
- §2.2, p. 5. Definition of $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ with finite formal sums and $\operatorname{Hom}=\bigoplus_{i,j}\mathcal C(x_i,y_j)\otimes\mathrm{Hilb}(H_i,K_j)$.
- Theorems 5.12 and 5.13, p. 25. For $\Lambda$ absorbing in $\operatorname{Bim}(R)$, $\operatorname{End}_{\mathcal C'}(\Delta(\Lambda))$ is a factor in which $\operatorname{End}_{\operatorname{Bim}(R)}(\Lambda)$ has trivial relative commutant.
- Lemma 6.1, pp. 29–30. The restriction $(\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb})'\to\mathcal C'$ is an equivalence and a bijection on objects. A half-braiding with $\mathcal C$ extends uniquely.
- Proof of Theorem A, p. 30. $\iota_{\mathrm{Hilb}}:\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}\to\mathcal C''$ is fully faithful and essentially surjective.
- §4.1, p. 18. The functor $\Delta:\operatorname{Bim}(R)\to\mathcal C'$, $\Delta(\Lambda)=\bigoplus_{x\in\operatorname{Irr}\mathcal C}x\boxtimes\Lambda\boxtimes\bar x$ with an explicit unitary half-braiding (Proposition 4.1).

**[HP20]** A. Henriques, D. Penneys, *Representations of fusion categories and their commutants*, [arXiv:2004.08271v1](https://arxiv.org/abs/2004.08271).

- Introduction, p. 3. $\mathcal C'$ is defined as pairs $(X,e_X)$, $X\in\operatorname{Bim}(R)$ with a unitary half-braiding with the image of $\mathcal C$. It says that [HP17, Lem. 6.1 and Thm. A] prove that $\mathcal C'$ is a bicommutant category.
- Theorem 3.10, p. 14. Two fully faithful C*-representations $\alpha:\mathcal C\to\operatorname{Bim}(R)$, $\beta:\mathcal C\to\operatorname{Bim}(S)$ on hyperfinite factors with separable preduals, both of type II or both of type III$_1$, are isomorphic: there are $\Phi$ and a unitary monoidal equivalence $\operatorname{Ad}(\Phi)\circ\alpha\Rightarrow\beta$. The proof rests on a theorem of Tomatsu.
- p. 31. The inclusion $\iota:\mathcal C\to\mathcal C''$ is $c\mapsto(\alpha(c),e_c)$ with $e_{c,X}:=e_{X,c}^{-1}$.
- Lemma 6.3, p. 32. For $(X,e_X)\in\mathcal C'$ the map $u_X:X\to\Delta(X)$ is an isometry and a morphism of $\mathcal C'$.
- Theorem B, p. 3, equal to Theorem 6.8, p. 37. Let $\mathcal C_0,\mathcal C_1$ be Morita equivalent unitary fusion categories with fully faithful representations in $\operatorname{Bim}(R_0)$, $\operatorname{Bim}(R_1)$, both $R_i$ hyperfinite factors of type II or both of type III$_1$. Then $\mathcal C_0'$ and $\mathcal C_1'$ are equivalent as bicommutant categories, meaning as bi-involutive tensor categories with positive structures.
- Corollary 6.4, p. 33. $\Delta:\operatorname{Bim}(R)\to\mathcal C'$ is dominant, and $\Delta(X)\cong X\otimes\Delta(1)$ for $X\in\mathcal C'$.
- Theorem 6.6, p. 34. For a multifusion $\mathcal C$ the projections $\Pi_i:\mathcal C'\to\mathcal C_i'$ are equivalences.
- No statement about conformal nets or solitons occurs in this paper (searched).

**[Hen15]** A. Henriques, *What Chern–Simons theory assigns to a point*, [arXiv:1503.06254](https://arxiv.org/abs/1503.06254).

- §5, pp. 10–12. Definition of $T_{\mathcal A}$, the solitons of a net: Hilbert spaces with compatible actions of $\mathcal A(I)$ for intervals $I\subset S^1$ whose interior misses the base point $1$. Announcement of $Z(T_{\mathcal A})\simeq\operatorname{Rep}(\mathcal A)$ for finite $\mu$-index (Main Theorem) and that $T_{\mathcal A}$ is a bicommutant category (Theorem 9). Proofs are deferred to [Hen17].
- Remark, p. 12. A *conjecture* that $\mathcal A\mapsto T_{\mathcal A}$ extends to a fully faithful, maybe not essentially surjective, 3-functor from conformal nets to bicommutant categories. No proof exists.
- Remark 5, p. 10. No fusion category $T$ has $Z(T)\simeq\operatorname{Rep}^k(LG)$ unless the central charge is divisible by 8, citing DMNO.

**[Hen17]** A. Henriques, *Bicommutant categories from conformal nets*, [arXiv:1701.02052v2](https://arxiv.org/abs/1701.02052).

- Definition 1.4, p. 5. Solitons, base point $1\in S^1$. $T_{\mathcal A}=T_{\mathcal A}^+$. The fusion is $H\boxtimes_{\mathcal A(I_-)}K$ with $I_\pm$ the upper and lower half circles.
- p. 7. With $R:=\mathcal A(I_-)$ there is a fully faithful bi-involutive functor $T_{\mathcal A}\to\operatorname{Bim}(R)$. $T_{\mathcal A}^-$ is defined in the same way with base point $-1$.
- **Theorem A, p. 7.** Let $\mathcal A$ be a conformal net with finite index and $R:=\mathcal A(I_-)$. Then $(T_{\mathcal A}^+)'\to\operatorname{Bim}(R)$ is fully faithful and $(T_{\mathcal A}^+)'=T_{\mathcal A}^-$. Likewise $(T_{\mathcal A}^-)'=T_{\mathcal A}^+$. The Drinfel'd centre of $T_{\mathcal A}^+$ is equivalent to $\operatorname{Rep}(\mathcal A)$ as a braided bi-involutive tensor category.
- Corollary 1.8, p. 7. Then $T_{\mathcal A}$ is a bicommutant category.
- Remark 1.2, p. 4. For finite index $\operatorname{Rep}_f(\mathcal A)$ is modular and $\operatorname{Rep}(\mathcal A)=\mathrm{Hilb}\otimes_{\mathrm{Vec}}\operatorname{Rep}_f(\mathcal A)$, citing [KLM01, Cor. 37] and [BDH17, Thm. 3.9]. Footnote 7 warns that the braiding of BDH has not been compared with that of KLM. Theorem A uses the braiding of KLM.
- Remark 1.10, p. 7. Without finite index the functors $T^-_{\mathcal A}\to(T^+_{\mathcal A})'$ and $\operatorname{Rep}(\mathcal A)\to Z(T_{\mathcal A})$ exist and are not known to be equivalences.
- The nets are those of Bartels–Douglas–Henriques, functors on intervals covariant under diffeomorphisms (Definition 3.1 there). The comparison with completely rational nets in the sense of Kawahigashi–Longo–Müger is a hypothesis to state wherever both are used.

**[DIT]** S. Del Vecchio, S. Iovieno, Y. Tanimoto, *Solitons and nonsmooth diffeomorphisms in conformal nets*, [arXiv:1811.04501v2](https://arxiv.org/abs/1811.04501).

- Proposition 3.5, p. 15. For a homeomorphism $\nu$ of $S^1$ fixing $-1$, smooth away from $-1$ with one-sided derivatives of all orders, $\sigma_\nu=\{\operatorname{Ad}U(\nu_I)\}$ is an irreducible soliton of index one of any diffeomorphism covariant net.
- Theorem 3.6, p. 16. If the ratio $r(\nu)$ of the one-sided first derivatives at $-1$ is not one, $\sigma_\nu$ is a proper soliton. $\sigma_{\nu_1}\cong\sigma_{\nu_2}$ exactly when $r(\nu_1)=r(\nu_2)$. The proof uses the map $\psi_t$ that is the identity on one half circle and a dilation on the other.

**[Hen17], further items.**

- §4.3, p. 26. The object $\Omega$, the vacuum sector of a triangle, with $\operatorname{End}_{T_{\mathcal A}}(\Omega)=\mathcal A(\Delta_{\mathrm{free}})$ by Haag duality. Proposition 4.16: for finite index $\Omega$ is absorbing.
- §2.1, pp. 8–9. Conventions for half-braidings, tensor products in a commutant and the braiding $\beta=e^1_{X^2}$ of a centre.
- Remark 3.3, p. 13. Usual conformal nets that are strongly additive and diffeomorphism covariant correspond to the chiral nets of Definition 3.1.

## Not read, used nowhere in a proof step

Bisognano–Wichmann for nets, the Longo–Rehren construction, α-induction, the canonical half-braiding of modular automorphisms with finite-index bimodules, the type of local algebras, Bartels–Douglas–Henriques on invertible nets. Each appears only in open claims and diagnostics.

## What the sources do not contain

- No source read so far states that $T_{\mathcal A}\simeq\mathcal C'$ when $\operatorname{Rep}_f(\mathcal A)\simeq Z(\mathcal C)$. The card's sentence that the bicommutant category *should be* the soliton category of a realising net is an expectation.
- No source constructs a net from a bicommutant category.
