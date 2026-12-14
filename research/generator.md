# The smallest site with a central vacancy

*14 December 2026. [Independent review of K10, K11 and H10](reviews/generator.md).*

**Question.** Must every cell carry every charge? Which site $Y=1\oplus B$ with a central vacancy has the smallest Frobenius–Perron dimension among those whose tensor powers eventually carry every charge? Do the Fock, Haar and dyadic constructions survive on it?

**Answer in brief.** Minimisers are multiplicity-free sums of central simples, and they are found by a finite enumeration on the fusion ring and the branching of $F$ (K10). The kinematics of [fock.md](fock.md) and [lift.md](lift.md) survive. Full support of one cell is replaced by full support of $b$ cells (K11). Two cells already force a central vacancy (K12). For half-$E_8$ the minimiser is $Y=1\oplus x$, with $d_Y=1+[3]\approx3.956$ against $\varphi^2(1+[3])\approx10.358$ for $X$. It has exactly one central lift, $\mathbb 1\oplus(2,1)$, and its half-braiding is unique (H10).

## 1. Setting

$\mathcal C$ is a unitary fusion category of rank $r$, $F\colon Z(\mathcal C)\to\mathcal C$ is the forgetful functor and $I$ is its left adjoint. $\mathrm{Supp}\,A\subset\mathrm{Irr}\,\mathcal C$ is the set of simple summands of $A$. A **generating site** is a pair $(Z,i)$. Here $Z\in Z(\mathcal C)$ and $i\colon\mathbb 1\to Z$ is an isometric morphism of $Z(\mathcal C)$, the *vacancy*. Then $Y=F(Z)=i(1)\oplus B$, and $\mathrm{Supp}\,Y^{\otimes b}=\mathrm{Irr}\,\mathcal C$ for some $b$. Unit summands of $B$ are **occupied neutral species** and not further vacancies. Observables are $\mathrm{End}_{\mathcal C}(Y^{\otimes n})$. The double enters only through the crossing $e$ of $Z$. Nothing here uses $Z(\mathcal C)$ as the input category.

## 2. Results

**K10 (minimal generating sites).**

1. *Supports.* Put $\Sigma_n=\mathrm{Supp}\,Y^{\otimes n}$. Then $\Sigma_n\subset\Sigma_{n+1}$, and $\Sigma_{n+1}$ depends only on $\Sigma_n$ and $\Sigma_1$. The sequence is strictly increasing until it is constant. If $r\ge2$ and $Y$ generates, then $b\le r-1$. If $r=1$, then $b=1$ works and the minimiser is $Y=1$. $Y$ generates if and only if $\mathrm{Supp}\,Y$ lies in no proper fusion subcategory.
2. *Existence.* $Z_{\rm all}=\bigoplus_{\sigma\in\mathrm{Irr}\,Z(\mathcal C)}\sigma$ gives a generating site with $b=1$.
3. *Reduction.* Every minimiser of $\mathrm{FPdim}\,F(Z)$ is $Z_S=\bigoplus_{\sigma\in S}\sigma$ for a set $S\ni\mathbb 1$ of central simples. The set $S$ minimises $\sum_{\sigma\in S}d_\sigma$ subject to $U_S=\bigcup_{\sigma\in S}\mathrm{Supp}\,F(\sigma)$ generating. This is a search over at most $2^{|\mathrm{Irr}\,Z(\mathcal C)|-1}$ sets. Demanding $b=1$ turns it into weighted Set Cover of $\mathrm{Irr}\,\mathcal C\setminus\{1\}$ by the sets $\mathrm{Supp}\,F(\sigma)$.
4. *Invariance.* The data are $\mathrm{Irr}\,Z(\mathcal C)$, the $d_\sigma$, the multiplicities $[F(\sigma):a]$ and the fusion ring of $\mathcal C$. An equivalence $\mathcal C\simeq\mathcal C'$ induces an equivalence of centres compatible with $F$, so the minimum and the minimisers up to equivalence are invariant. Ties are allowed, and no further selection is made.
5. *Centrality and neutral species.* The minimum is at least $1+w$, where $w$ is the least weight $\sum d_a$ of a set of nonunit simples generating $\mathcal C$, the bound with centrality ignored. If $\mathcal C$ is braided, the lifts $(a,c_{a,-})$ attain it, and no minimiser contains an occupied neutral species. In general $Z_S$ has a neutral species exactly when some $\sigma\in S\setminus\{\mathbb 1\}$ satisfies $\sigma\subset I(1)$. Such species are forced only if every optimal $S$ contains one.

*Proof.* (1) Since $1\in\Sigma_1$, $Y^{\otimes n}\subset Y^{\otimes n+1}$, and $\Sigma_{n+1}=\bigcup_{a\in\Sigma_n,c\in\Sigma_1}\mathrm{Supp}(a\otimes c)$. Each strict step adds a simple and $|\Sigma_1|\ge2$, which gives $b\le r-1$. The union $\Sigma=\Sigma_\infty$ is closed under $\otimes$. It is also closed under duals. Fix $s\in\Sigma$. Weighting $d_sd_a=\sum_{b\in\Sigma}N_{sa}^bd_b$ ($a\in\Sigma$) by $d_a$ and $d_sd_b=\sum_{a\in\mathrm{Irr}}N_{sa}^bd_a$ ($b\in\Sigma$) by $d_b$, and using $N_{s^*b}^a=N_{sa}^b$ and $d_{s^*}=d_s$, the two sums give
$$\sum_{b\in\Sigma,\ a\notin\Sigma}N_{sa}^b\,d_ad_b=0 .$$
So $s^*\otimes b$ stays in $\Sigma$, and $s^*\in\Sigma$ by $b=1$. Thus $\Sigma$ spans a fusion subcategory.
(2) By [ENO, Prop. 5.4], $F(I(a))\cong\bigoplus_{s}s\otimes a\otimes s^*$, which contains $a$ through $s=1$. Also $I(a)=\bigoplus_\sigma[F(\sigma):a]\,\sigma$ [ENO, §5.8], so $a\subset F(\sigma)$ for some simple $\sigma$. This proves the claim for the full sum. By contrast, $I(1)$ alone can fail. For $\mathrm{Vec}_G$, $F(I(1))=|G|\cdot1$.
(3) Write $Z=\bigoplus m_\sigma\sigma$. Then $\mathrm{Supp}\,F(Z)$ depends only on $S=\{m_\sigma>0\}$, and by (1) so does every $\Sigma_n$. Since $\mathrm{FPdim}\,F(Z)=\sum m_\sigma d_\sigma$, setting all $m_\sigma=1$ keeps admissibility and strictly lowers the dimension unless they already are $1$.
(5) $U_S\setminus\{1\}$ generates, and $d_\sigma\ge\sum_{a\in\mathrm{Supp}F\sigma}d_a$. In the braided case, replace a $\sigma$ with $1\subset F(\sigma)$ by the lifts of the nonunit simples in $F(\sigma)$. This lowers the weight by at least $1$. Finally, $[F(\sigma):1]\ne0$ if and only if $\sigma\subset I(1)$ by adjunction. $\square$

*What is minimised.* Since $1\subset Y$ and $Y$ generates, the matrix of $Y\otimes-$ is primitive with Perron vector $(d_a)$. Hence $\dim\mathrm{Hom}(z,Y^{\otimes n})\sim d_zd_Y^n/\mathrm{FPdim}\,\mathcal C$. K10 minimises this growth rate within the named class. It does not claim the smallest microscopic Hilbert space. For half-$E_8$ the site $x$ without a vacancy grows like $[3]^n$, and it is excluded only because Fock refinement needs a vacancy.

**K11 (transfer).** Let $(Z,i)$ be a generating site and $e$ a unitary half-braiding representing $Z$. Replace each label word $a_1\cdots a_p$ by the space $\mathrm{Hom}(z,B^{\otimes p})$ and each rotation by one on $B\otimes1\oplus1\otimes B$. Then the following hold.

1. K6 holds verbatim, with limit $\mathcal H_z=\bigoplus_pL^2(\Delta_p)\otimes\mathrm{Hom}(z,B^{\otimes p})$. This is nonzero for every $z$, since $Y^{\otimes b}=\bigoplus_p\binom bpB^{\otimes p}$ contains $z$.
2. The unital embeddings, strict locality, order independence and intertwining of K7, items 1 to 5, carry over.
3. K7′ holds. Step 1 can fail for a single split, but after $R\ge b$ splits in $I$ the composite embedding sends every block to every block.
4. W7 (a) to (c) hold with $\mathrm{Lab}_p(z)=\mathrm{Hom}(z,B^{\otimes p})$. Lemma 0 holds once the test vector is padded by $b$ cells.
5. The exterior-power form of the gates (W3, Lemma 1), the ordered limit of W4 and the $15/16$ bound of W5 hold. For non-braided $\mathcal C$ the observable map is that of W7 (b), as in H9.

*Proof.* (1, 2, 4, 5) These proofs use only the orthogonal splitting $Y=1\oplus B$, the vacancy $i$ and positions. In K6 and W3–W5 one uses the orthogonality of the vacant and occupied summands and the exterior-power formula. In K7, W7 (b) and Lemma C they use $e_1=1$, multiplicativity and naturality of $e$ in the passed-over object. Naturality applies to every morphism of the object passed over, including rotations and fusion intertwiners. They also use $e_D(i\otimes1_D)=1_D\otimes i$ for the intertwining. None uses the labels, so $e$ may mix the summands of $B$. Full support enters in three places, each repaired by generation. For W7 Lemma 0, given $Tf\neq0$ with $f\colon w\to Y^I$, append $b$ cells and an isometry $\bar w\to Y^{\otimes b}$ in place of $\iota_{\bar w}$. In the remark in W7 on crossing data, centrality on $Y$ extends to all objects because $Y$ generates.

(3) A minimal projection $q$ of block $w$ goes to a projection with range $w\otimes Y^{\otimes R}$. If $R\ge b$ this contains every $w'$, since $\bar w\otimes w'$ contains some $a\in\Sigma_b\subset\Sigma_R$. Steps 2 to 4 of K7′ then run unchanged. $\square$

*Scope.* These are kinematic statements. Whether the nets from $Y$ and $X$ are equivalent is open. K1–K5, K8, W1, W2, W6 and W8 are not re-examined for $Y$. No dynamics or transport follows.

The converse question has a short [two-cell proof (K12)](central-vacuum.md). Move the contents of the first cell into the empty second cell by a partial isometry. Requiring the given empty-detail insertion to intertwine this one operator forces the vacancy to slide past $Y$. Generation then extends that identity to every object of $\mathcal C$.

**H10 (half-$E_8$).** Notation of [half-e8.md](half-e8.md).

1. Among objects $1\oplus B$ of $\mathcal C$ that generate, with centrality ignored, $Y=1\oplus x$ is the unique minimiser of $\mathrm{FPdim}$, with $d_Y=1+[3]$.
2. Its only lift with a central vacancy is $Z=\mathbb 1\oplus(2,1)$. The unitary half-braiding with central vacancy on $Y$ is unique, equal to $1\oplus e^{(2,1)}$. So $Y$ is the unique K10 minimiser, and it has no neutral species.
3. $Y^{\otimes2}=2\cdot1+3x+y$ and $Y^{\otimes3}=5\cdot1+9x+6y+t$. So $\Sigma_1=\{1,x\}$, $\Sigma_2=\{1,x,y\}$ and $\Sigma_3=\mathrm{Irr}$, and $b=3=r-1$ is sharp. One particle carries charge $x$, two can carry $y$, and $t$ needs three.
4. By K11 the Haar tree (K7, K7′) and the dyadic bank on the line (W7 (b), (c)) hold for $(Y,e)$.

*Proof.* (1) $\{1,t\}$ is closed under fusion, so $B$ contains $x$ or $y$. Since $d_y>d_x$, $d_B\ge d_x$ with equality only for $B=x$. Item 3 shows that $1\oplus x$ generates. (2) A central vacancy makes $p=ii^*$ an idempotent of $Z(\mathcal C)$, because $i^*$ is a morphism when $e$ is unitary. So $(Y,e)\cong\mathbb 1\oplus(x,e')$. Here $(x,e')$ is simple, because $x$ is, and by the table [H3](half-e8-lifts.md) the only central simple over $x$ is $(2,1)$. Any isomorphism between two half-braidings on $x$ is a scalar, so they are equal. A unitary representative exists by [Galindo, Rem. 3.1]. (3) This follows from H1, $x^2=1+x+y$ and $xy=x+2y+t$. $\square$

$X=1\oplus x\oplus y\oplus t$ has full support at $b=1$ and ten central lifts with central vacancy (H4). $Y$ reaches full support only at three cells and has one lift. Blocking three cells of $Y$ gives full support but not $X$. The agreement is one of supports only. Minimality holds only under the conditions named.

## Open

- An example in which a K10 minimiser is forced to contain an occupied neutral species. There is none in the braided case or for half-$E_8$, and the general case is open.
- The crossing matrices of $(2,1)$ in a fusion basis, and the complex-conjugate version of $\mathcal C$.
- W6 and W8 for $Y$. Whether the $Y$-family has any preferred dynamics.

## Diagnostics

- [Exact integer tests](../tests/test_half_e8.py) check the powers of $Y$, the support threshold and the possible central summands over $1+x$. The proof of minimality uses only the closed pair $\{1,t\}$ and $d_x<d_y$.
- *Centrality can cost.* Use the standard description of $Z(\mathrm{Vec}_G)$, not page-checked here, with $F(K,\pi)=\dim\pi\cdot\bigoplus_{g\in K}g$. For $G=S_3$ the cheapest central site is $1\oplus$ the three transpositions, with $d=4$. Ignoring centrality, $1\oplus(12)\oplus(13)$ has $d=3$.

## References

- [ENO] P. Etingof, D. Nikshych, V. Ostrik, *On fusion categories*, [arXiv:math/0203060v11](https://arxiv.org/pdf/math/0203060v11#page=21). In §5.8 and Proposition 5.4, p. 21, the left adjoint satisfies $\mathrm{Hom}_{Z(\mathcal C)}(I(V),X)=\mathrm{Hom}_{\mathcal C}(V,X)$, then $I(V)=\bigoplus_X[X|_{\mathcal C}:V]X$ and $I(V)|_{\mathcal C}=\bigoplus_YY\otimes V\otimes Y^*$.
- [Galindo] C. Galindo, [arXiv:1209.2022v3](https://arxiv.org/pdf/1209.2022v3#page=3), Remark 3.1, as used in [half-e8-lifts.md](half-e8-lifts.md).
- As in the proof above, $\mathrm{FPdim}\circ F$ is a positive dimension character and therefore equals $\mathrm{FPdim}$ by [uniqueness](kinematics.md). The group-theoretic diagnostic uses the standard description of the centre without a page check.
