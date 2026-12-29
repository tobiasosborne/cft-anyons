# The exact analogue of the lattice existence theorem

*29 December 2026, Fable 5.2, pair 7. Proposed. No signed review yet.*

**Question.** What is the exact analogue, for a unitary modular tensor category and a central charge, of the theorem that every finite quadratic form is the discriminant form of a positive definite even lattice, and which step of its proof fails?

**Answer.** The analogue is Höhn's Problem 3.4 of 2002, which is open. The lattice proof has five steps. Its product formula has an analogue. Its primary decomposition has none. Its rational step becomes a question about the Witt group, trivial for centres. Its gluing step has no analogue, since an inclusion of nets need not factor through prime steps. The detour through an indefinite object and a cusp works only along the directions of a Heisenberg subalgebra and needs a member of the genus to start. Each of these is stated below with its source. Nothing here proves UR0.

Source labels S1, S2 refer to [sources.md](sources.md). Labels X1–X10, Lemma 0, R2 and R5 refer to [pair 4, Opus, relations.md](../../04-closure-and-reduction/opus/relations.md), a proposal without review. I use them with credit and repeat their sources where a step rests on them.

## 1. The lattice theorem as a chain

**Statement L (S1.4, read in Höhn p. 4, quoting Nikulin 1.10).** Let $(A,q)$ be a finite quadratic space and $n_\pm\ge0$. If $|A|^{-1/2}\sum_{x}e^{\pi iq(x)}=e^{2\pi i(n_+-n_-)/8}$ and $n_++n_->\operatorname{rank}A$, then an even lattice of signature $(n_+,n_-)$ with discriminant form $(A,q)$ exists.

The proof, as I recall it from Nikulin §1.8–1.10 and from the Hasse–Minkowski theory, runs through five steps. Only L0, L1 and the statement L were read, in Höhn. **L2, L3 and L4 are recalled and unverified.** They carry no proof step below. They only organise the comparison.

| Step | Content | Read |
|---|---|---|
| L0 | Product formula. The Gauss sum of $q$ is $e^{2\pi i\,\mathrm{sign}/8}$ (Milgram). | S1.3 |
| L1 | Primary decomposition. $(A,q)=\bigoplus_p(A_p,q_p)$ uniquely. | S1.1 |
| L2 | Local existence. For each $p$ there is a $\mathbb Z_p$-lattice with discriminant form $q_p$, of every rank above $\operatorname{rank}A_p$. | recalled |
| L3 | Rational step. There is a rational quadratic space with the local invariants of L2 and the real signature, since the local invariants satisfy the product formula, which is L0. | recalled |
| L4 | Gluing. In that space the lattice with prescribed localisations at the finitely many bad primes is $L=\bigcap_p(E\cap L_p)$. | recalled |
| L5 | Positivity. The real place is one more local condition in L3. Alternatively the indefinite lattice exists, is unique in its genus, and splits off hyperbolic planes after adding copies of $E_8$. | S1.5 for uniqueness |

For a **metabolic** form, which is the pointed case of a centre, L3 is void: the rational space is that of a unimodular lattice $\Lambda$ and $L\subset\Lambda$ has finite index. Then L4 is the statement that a sublattice of $\Lambda$ is given by independent sublattices of $\Lambda\otimes\mathbb Z_p$, one for each prime dividing the index.

## 2. Dictionary

| Lattices | Nets or vertex algebras | Source |
|---|---|---|
| discriminant form $(A,q)$ | unitary modular tensor category $\mathcal M$ | S1.6 |
| rank, positive definite | central charge $c$, positive energy | S1.6 |
| genus, equal to signature with discriminant form | genus $(\mathcal M,c)$ | S1.2, S1.6 |
| Milgram's formula | $e^{2\pi ic/8}=\xi(\mathcal M)$ | S1.3, S1.7 |
| even overlattice, isotropic $C\subset A$, new form $C^\perp/C$ | local extension, connected étale $A\in\mathcal M$, new category $\mathcal M_A^0$ | S1.13, X7, X8 |
| unimodular lattice | holomorphic net | — |
| metabolic form with Lagrangian $G$ | $Z(\mathcal C)$ with Lagrangian algebra $I(1)$ | X1 |
| rational equivalence, a common sublattice of finite index | chains of common subnets of finite index | S1.5, S1.12 |
| Witt class of $q$ in $W(\mathbb Q/\mathbb Z)$ | Witt class $[\mathcal M]\in\mathcal W_{un}$ | DMNO Def. 5.1, 5.24 |
| $L\oplus II_{1,1}$ | $V\otimes V_{II_{1,1}}$ | S1.11, S2.1 |
| primitive isotropic vector, cusp | sublattice $II_{1,1}$ of the maximal lattice of a VH pair | S2.4, S2.5 |

## 3. The analogue and the status of each step

**Statement N (open; Höhn, Problem 3.4, p. 10, S1.8, and Möller–Rayhaun, Conjecture 3.11, p. 28, S6.2, here for nets).** For every unitary modular tensor category $\mathcal M$ there is $c_0$ such that for every $c\ge c_0$ with $e^{2\pi ic/8}=\xi(\mathcal M)$ there is a completely rational conformal net of central charge $c$ with $\operatorname{Rep}\mathcal A\simeq\mathcal M$.

Both sources present it as the analogue of Nikulin's theorem. N for one value of $c$ is UR1. N restricted to $\mathcal M=Z(\mathcal C)$ and one $c$ is UR0. If $\mathcal M$ is realised at $c_1$ and a holomorphic net of central charge $8$ exists, then it is realised at $c_1+8k$ for all $k\ge0$ by tensoring, so the content of N beyond UR1 is the least value in each class modulo 8.

| Step | Analogue | Status |
|---|---|---|
| N0 | $c\equiv c(\mathcal M)$ modulo 8 | Theorem for vertex algebras under Höhn's Assumption 3.2 (S1.7). DMNO §6.1, p. 29, call it "well-known to specialists (although we could not find a reference)". For nets I have read no proof. |
| N1 | A decomposition $\mathcal M=\boxtimes_p\mathcal M_p$ with the twists of $\mathcal M_p$ of $p$-power order | **Fails.** See D1 in §6. Only the pointed part decomposes. |
| N2 | A local object at $p$ | **No definition exists.** What survives for arbitrary input is the factorisation over primes of the representation of $SL_2(\mathbb Z/N)$ on the characters, by the congruence property. That is recalled (Dong–Lin–Ng), not read, and it concerns the characters, not the algebra. |
| N3 | Every Witt class of $\mathcal W_{un}$ has a realised member | Open. The companion statement, that realisations of one Witt class at one central charge are connected by chains of common subalgebras, is Möller–Rayhaun II, Conjecture 5.8 (S7.4), with the easy direction proved (S7.3). Equivalent, given UR0, to the passage from UR0 to UR1 (pair 4, R5). DMNO Question 6.4, p. 37, asks whether $\mathcal W_{un}$ is generated by the classes of the affine categories. **For centres N3 is void**, the class being trivial and holomorphic nets existing. |
| N4 | Given a host $\mathcal B$ and $(\mathcal M,A)$ with $\mathcal M^0_A\simeq\operatorname{Rep}\mathcal B$, a subnet $\mathcal A\subset\mathcal B\otimes\mathcal H$ realising $(\mathcal M,A)$, with $\mathcal H$ holomorphic | Open, and **the lattice proof does not transfer** by Proposition A. UR0 is N4 for the trivial host. |
| N5 | An indefinite object and a cusp | **Fails as a construction** by Proposition B and S1.11. |

So for centres the whole content sits in N4, the gluing step, which for lattices is the easy one. The reason it is easy there is that a sublattice of finite index is cut out prime by prime inside the finite group $\Lambda/N\Lambda$. Neither feature has a counterpart.

## 4. Results

### Proposition A. An anti-condensation need not factor through smaller steps

**Inputs.**
- $\mathcal C$, a unitary fusion category.
- $\mathcal A\subset\mathcal B$, a finite-index inclusion of local Möbius covariant nets with $\mathcal B$ holomorphic, with Q-system $\Theta=(\theta,w,x)$ of $N=\mathcal A(I)\subset M=\mathcal B(I)$ in $\operatorname{Rep}^I\mathcal A$, and an equivalence of fusion categories $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$ under which $\Theta$ corresponds to $I(1)$, as in pair 4, R2(b). The product of the algebra $\Theta$ is $x^*$ and its unit is $w$.
- S3.1. DMNO Theorem 4.10 and its proof, [pp. 18–19](https://arxiv.org/pdf/1009.2117#page=18), read.
- S4.1. Bischoff–Kawahigashi–Longo–Rehren, Lemma 4.1, Corollary 4.2 (p. 40–41), §4.4, Proposition 4.11 with its proof and Remark 4.13, [pp. 49–51](https://arxiv.org/pdf/1407.4793#page=49), read. For an intermediate von Neumann algebra $N\subset L\subset M$ there is a projection $P\in\operatorname{Hom}(\theta,\theta)$ with (4.1.1) $(P\times P)x=(P\times1)xP=(1\times P)xP$ and (4.4.1) $Pw=w$, $x^*(P\times P)x=d_Ad_2^{-2}P$. With an isometry $S$, $SS^*=P$, the Q-system of $N\subset L$ is, up to the scalar rescaling of Corollary 4.2, $(\theta_P,S^*w,(S^*\times S^*)xS)$.
- X8. Bischoff–Kawahigashi–Longo, Proposition 6.4, [p. 33](https://arxiv.org/pdf/1410.8848#page=33), as read by pair 4.

**Output.** (a) Let $\mathcal A\subset\mathcal A'\subset\mathcal B$ be an intermediate local Möbius covariant net. Then the Q-system $\Theta'$ of $\mathcal A\subset\mathcal A'$ is a connected étale subalgebra of $\Theta$, there is a unique fusion subcategory $\mathcal D\subset\mathcal C$ with $\Theta'=\alpha(\mathcal D)$, and $\operatorname{Rep}\mathcal A'\simeq Z(\mathcal D)$, $[\mathcal B:\mathcal A']=\dim\mathcal D$. (b) If $\mathcal C$ has no fusion subcategory other than $\mathrm{Vec}$ and $\mathcal C$, the only intermediate nets are $\mathcal A$ and $\mathcal B$.

**⟨1⟩1.** $\Theta'$ is isomorphic, as an algebra, to a subalgebra of $\Theta$ with the same unit.

> **⟨2⟩1.** $L=\mathcal A'(I)$ is an intermediate von Neumann algebra of $N\subset M$, so S4.1 gives $P$ and $S$.
> **Proof.** Isotony of the three nets.
>
> **⟨2⟩2.** $x^*(S\times S)=S\,\bigl(S^*x^*(S\times S)\bigr)$.
> **Proof.** The adjoint of (4.1.1) reads $x^*(P\times P)=Px^*(P\times1)$. Multiplying on the right by $1\times P$ gives $x^*(P\times P)=Px^*(P\times P)$. Compose on the right with $S\times S$ and use $PS=S$, $P=SS^*$.
>
> **⟨2⟩3.** $S\,(S^*w)=w$.
> **Proof.** $SS^*w=Pw=w$ by (4.4.1).
>
> **⟨2⟩4. QED.** By ⟨2⟩2 and ⟨2⟩3 the isometry $S\colon\theta_P\to\theta$ intertwines the products $S^*x^*(S\times S)$ and $x^*$ and the units. By S4.1 the Q-system of $N\subset L$ is this algebra up to a positive scalar in the product and the unit, which is an isomorphism of algebras.

**⟨1⟩2.** $\Theta'$ is connected and étale.
**Proof.** Connected, since $\operatorname{Hom}(\mathrm{id},\theta_P)$ embeds in $\operatorname{Hom}(\mathrm{id},\theta)=\mathbb Cw$ by $S$ and contains $S^*w\neq0$. Commutative, since $\Theta$ is commutative by X7 for the local extension $\mathcal B$, and by ⟨1⟩1 and naturality of the braiding $S^*x^*(S\times S)\varepsilon_{\theta_P,\theta_P}=S^*x^*\varepsilon_{\theta,\theta}(S\times S)=S^*x^*(S\times S)$. Separable, since a Q-system satisfies $x_P^*x_P=1$ up to a scalar, so the product splits as a bimodule map.

**⟨1⟩3.** Étale subalgebras of $\Theta$ correspond one to one, reversing the order, to fusion subcategories of $\mathcal C$. For $\Theta'=\alpha(\mathcal D)$, $(\operatorname{Rep}\mathcal A)^0_{\Theta'}\simeq Z(\mathcal D)$ and $d(\Theta')=\dim\mathcal C/\dim\mathcal D$.
**Proof.** S3.1, transported by the equivalence in the inputs. Dimensions and Frobenius–Perron dimensions agree in a unitary fusion category.

**⟨1⟩4.** $\operatorname{Rep}\mathcal A'\simeq Z(\mathcal D)$ and $[\mathcal B:\mathcal A']=\dim\mathcal D$.
**Proof.** $\mathcal A\subset\mathcal A'$ has finite index at most $[\mathcal B:\mathcal A]$, so X8 gives $\operatorname{Rep}\mathcal A'\simeq(\operatorname{Rep}\mathcal A)^0_{\Theta'}$, and ⟨1⟩3 applies by ⟨1⟩1 and ⟨1⟩2. The index is $[\mathcal B:\mathcal A]/[\mathcal A':\mathcal A]=\dim\mathcal C/d(\Theta')=\dim\mathcal D$ by multiplicativity of the index and ⟨1⟩3.

**⟨1⟩5. QED.**
**Proof.** (a) is ⟨1⟩1–⟨1⟩4. For (b), by ⟨1⟩3 the only étale subalgebras of $\Theta$ are $\alpha(\mathcal C)=1$ and $\alpha(\mathrm{Vec})=\Theta$. By (a) an intermediate net has $[\mathcal A':\mathcal A]=1$ or $[\mathcal B:\mathcal A']=1$. An inclusion of index one is an equality.

**Meaning.** For lattices every sublattice of finite index is reached by a chain of steps of prime index, and L4 treats the primes one at a time. By (b) a category without fusion subcategories gives a step of index $\dim\mathcal C$ that cannot be divided, whatever the prime factors of the norm of $\dim\mathcal C$. Such categories exist with twists of composite order in the centre, see D1. So no proof of UR0 can proceed prime by prime through a chain of intermediate nets. Conversely (a) says what every realisation must contain: above a realisation of $Z(\mathcal C)$ and below its holomorphic extension sit realisations of $Z(\mathcal D)$ for all fusion subcategories $\mathcal D$, in the order of the subcategories. In particular UR0 for $\mathcal C$ implies UR0 for each $\mathcal D\subset\mathcal C$, with the same host.

### Proposition B. Cusps see only the lattice of a Heisenberg subalgebra

**Inputs.** Moriwaki, [arXiv:2004.01441](https://arxiv.org/pdf/2004.01441), read. A good VH pair $(V,H_V)$ with maximal lattice $L_V$, and $\tilde V=V\otimes V_{II_{1,1}}$.
- S2.4, Lemma 4.10, p. 22. Sublattices of $L_{\tilde V}$ isomorphic to $II_{1,1}$ correspond one to one to decompositions $\tilde V\cong V_{II_{1,1}}\otimes V'$ as VH pairs.
- S2.5, p. 22. The maximal lattice of $\tilde V$ is $L_V\oplus II_{1,1}$, and if $V$, $W$ are in the same genus then $L_V$, $L_W$ are in the same genus of lattices. Proposition 4.11: the classes in $\operatorname{genus}(V)$ correspond one to one to the orbits of $G_{\tilde V}\subset\operatorname{Aut}(L_V\oplus II_{1,1})$ on the set $S_{II_{1,1}}(L_V\oplus II_{1,1})$ of sublattices isomorphic to $II_{1,1}$.

**Output.** (a) Every member of the genus of $(V,H_V)$ is the coset in $\tilde V$ of a lattice subalgebra $V_S$, $S\cong II_{1,1}$, $S\subset L_V\oplus II_{1,1}$. (b) The number of classes in the genus of $(V,H_V)$ equals $|G_{\tilde V}\backslash S_{II_{1,1}}(L_V\oplus II_{1,1})|$, and sending a member to its maximal lattice maps the genus of $(V,H_V)$ into the lattice genus of $L_V$. (c) If $L_V=0$ the genus of $(V,H_V)$ is $\{V\}$.

**⟨1⟩1.** (a) holds.
**Proof.** Proposition 4.11 and its proof: the correspondence sends $S$ to $C_S=C_{\tilde V}(V_S)$ and is surjective by Lemma 4.10.

**⟨1⟩2.** (b) holds.
**Proof.** The bijection of Proposition 4.11 gives the count. The map is defined by S2.5, first sentence.

**⟨1⟩3.** If $L_V=0$ then $S_{II_{1,1}}(II_{1,1})=\{II_{1,1}\}$.
**Proof.** A sublattice of $II_{1,1}$ isomorphic to $II_{1,1}$ has rank two and determinant $-1$, equal to the determinant of $II_{1,1}$, so its index is one.

**⟨1⟩4. QED.**
**Proof.** (c) follows from ⟨1⟩3 and the bijection of Proposition 4.11.

**Meaning, with the two facts read in the sources.**
1. The cusp argument starts from a member $V$ and returns members whose difference from $V$ is a change of the lattice $L_V$ inside its lattice genus, up to the finite ambiguity measured by $G_{\tilde V}$. It never produces a member from the category alone. Moriwaki's mass formula (S2.6) is the ratio of the mass of the VH pairs to the mass of $L_V$ and so presupposes $V$ in the same way.
2. The part of a member that is not a lattice is frozen along the cusps. Möller–Rayhaun, Theorem 4.7, pp. 35–36 (S6.5): two strongly rational vertex operator algebras are in the same hyperbolic genus if and only if their Heisenberg commutants are isomorphic, their associated lattices are in one genus and the gluing maps are compatible. For an unpointed pseudo-unitary category the condition is equal central charge and isomorphic Heisenberg commutants (Corollary 4.10, S6.7). So all members at the cusps of $V\otimes V_{II_{1,1}}$ share the Heisenberg commutant of $V$.
3. The indefinite object is not a function of the genus $(\mathcal M,c)$. Möller–Rayhaun, p. 37 (S6.6), give the same example with the reason: the Heisenberg commutant of $V_\Lambda$ is trivial and that of $V^\natural$ is $V^\natural$. Höhn, p. 11 (S1.11): $V^\natural\otimes V_{II_{1,1}}\not\cong V_\Lambda\otimes V_{II_{1,1}}$, although both lie in the genus $(\mathrm{Vec},24)$. Moriwaki, p. 2 (S2.2): the holomorphic vertex algebras of central charge 24 are in one genus in Höhn's sense and not in his. So the analogue of "the indefinite lattice of a genus is unique" is false with one hyperbolic plane.
4. In the lattice proof the indefinite lattice is not obtained more cheaply than the definite one. Its existence is L1–L4 again. Uniqueness, not existence, is what indefiniteness buys.

This answers the decisive first question of the card in the form in which it was posed. An indefinite object attached to $(\mathcal M,c)$ by tensoring with $V_{II_{1,1}}$ is neither canonical nor constructible from the category, and its cusps reach only what a Heisenberg subalgebra of an existing member already controls. A different indefinite object is not excluded. My buddy proposes one, a net without positive energy, and that proposal is not touched by Proposition B.

### Proposition C. UR0 reduces to doubles of prime modular categories

**Inputs.** X1, X2, X10, Lemma 0 and R5(a) of pair 4 with their sources. Müger, *On the structure of modular categories*, [arXiv:math/0201017](https://arxiv.org/pdf/math/0201017#page=12), Theorem 4.5, p. 12, prime factorisation.

**Output.** The following are equivalent.
(i) UR0: $Z(\mathcal C)$ is realised for every unitary fusion category $\mathcal C$.
(ii) $\mathcal M\boxtimes\mathcal M^{rev}$ is realised for every unitary modular tensor category $\mathcal M$.
(iii) $\mathcal M\boxtimes\mathcal M^{rev}$ is realised for every unitary modular tensor category $\mathcal M$ that is prime, that is, has no modular subcategory other than $\mathrm{Vec}$ and itself.

**⟨1⟩1.** (i) implies (ii) and (ii) implies (iii).
**Proof.** $\mathcal M\boxtimes\mathcal M^{rev}\simeq Z(\mathcal M)$ by X2 and $\mathcal M$ is a unitary fusion category. The second implication is a restriction.

**⟨1⟩2.** (iii) implies (ii).
**Proof.** By Müger's factorisation $\mathcal M\simeq\mathcal M_1\boxtimes\dots\boxtimes\mathcal M_k$ with $\mathcal M_i$ prime modular, and each $\mathcal M_i$ is unitary as a full subcategory of $\mathcal M$. Then $\mathcal M\boxtimes\mathcal M^{rev}\simeq\boxtimes_i(\mathcal M_i\boxtimes\mathcal M_i^{rev})$, realised by the tensor product of the nets by R5(a), whose source is X9.

**⟨1⟩3.** (ii) implies (i).

> **⟨2⟩1.** Let $\mathcal C$ be a unitary fusion category and $\mathcal M=Z(\mathcal C)$, unitary modular by X10. Let $\mathcal A$ realise $\mathcal M\boxtimes\mathcal M^{rev}$.
> **Proof.** (ii).
>
> **⟨2⟩2.** $\mathcal M^{rev}$ contains a Lagrangian algebra $L'$.
> **Proof.** The algebra $L=I(1)\in\mathcal M$ of X1 is connected étale with $\operatorname{FPdim}(L)^2=\operatorname{FPdim}\mathcal M$. The same object with the same product is an algebra in $\mathcal M^{rev}$. It is commutative there, since $m\circ c^{-1}_{L,L}=m$ follows from $m\circ c_{L,L}=m$. Separability and connectedness do not involve the braiding.
>
> **⟨2⟩3.** $1\boxtimes L'$ is connected étale in $\mathcal M\boxtimes\mathcal M^{rev}$ with category of local modules braided equivalent to $\mathcal M$.
> **Proof.** The functor $\mathcal M\to(\mathcal M\boxtimes\mathcal M^{rev})^0_{1\boxtimes L'}$, $X\mapsto(X\boxtimes1)\otimes(1\boxtimes L')$, is an injective braided tensor functor between fusion categories of equal Frobenius–Perron dimension, namely $\operatorname{FPdim}(\mathcal M)^2/\operatorname{FPdim}(L')^2=\operatorname{FPdim}\mathcal M$, hence an equivalence. This is the argument in the proof of DMNO Proposition 5.8, [p. 23](https://arxiv.org/pdf/1009.2117#page=23), display (32), read, applied to the quantum Manin pair $(\mathcal M^{rev},L')$ of ⟨2⟩2.
>
> **⟨2⟩4. QED.** Lemma 0 of pair 4 applied to $\mathcal A$ and $1\boxtimes L'$ gives a completely rational net with representation category $\mathcal M=Z(\mathcal C)$.

**⟨1⟩4. QED.** ⟨1⟩1, ⟨1⟩2 and ⟨1⟩3.

**Source for ⟨1⟩2, read.** Müger, Theorem 4.2, p. 11: for a modular subcategory $\mathcal K$ of a modular category $\mathcal C$ with centraliser $\mathcal L$, $\mathcal C\simeq\mathcal K\boxtimes\mathcal L$ as ribbon categories, and $\mathcal L$ is modular. Definition 4.4 and Theorem 4.5, p. 12: every modular category is equivalent to a finite direct product of prime ones. The factors are full subcategories of $\mathcal M$, hence unitary when $\mathcal M$ is, and the equivalence may be taken unitary by X3.

**Meaning.** In lattice terms (ii) asks for a lattice with form $q\oplus(-q)$ for every $q$, without asking that it split. For nets it is the diagonal problem. One net is wanted whose sectors are $\mathcal M\boxtimes\mathcal M^{rev}$, and no chiral half is asked to exist separately. UR1 asks for the half. By pair 4, R5, the difference between the two is exactly N3.

## 5. Open claims

- **N (Höhn's Problem 3.4).** Open in every form.
- **The gluing step N4 with a fixed host.** For every completely rational $\mathcal B$ and every $(\mathcal M,A)$ with $\mathcal M_A^0\simeq\operatorname{Rep}\mathcal B$ there are a holomorphic $\mathcal H$ and a subnet $\mathcal A\subset\mathcal B\otimes\mathcal H$ with $\operatorname{Rep}\mathcal A\simeq\mathcal M$ and Q-system $A$. For lattices this holds and is L4. It implies UR0. I do not know whether UR0 implies it. UR0 gives, by the argument of R5, a net with representation category $\mathcal M$ and an extension in the genus of $\mathcal B\otimes\mathcal H$, and I see no reason for that extension to be $\mathcal B\otimes\mathcal H$ itself.
- **A finite quotient.** For lattices the sublattices of index dividing $N$ are counted in $\Lambda/N\Lambda$, and this count is the independent computation of the mass. I know no finite object attached to a holomorphic net in which the actions of a fusion category could be counted.

## 6. Diagnostics

**D1. A prime category with twists of composite order.** Recalled, not verified in a source, and used for no proof step. Let $\mathcal E_k$ be the subcategory of integer spins of the $SU(2)$ category at odd level $k\ge3$, with simple objects $X_0,\dots,X_{(k-1)/2}$, fusion $X_1\otimes X_j=X_{j-1}\oplus X_j\oplus X_{j+1}$ within the range and twists $\theta_j=e^{2\pi ij(j+1)/(k+2)}$. For $1\le j\le(k-1)/2$ the product $X_j\otimes X_j$ contains $X_1$, and $X_1$ generates. So $\mathcal E_k$ has no fusion subcategory other than $\mathrm{Vec}$ and itself. It is modular, and $\theta_1$ has order $k+2$. For $k=13$ the order is $15$. Then $\mathcal E_{13}$ is not a product of a category at $3$ and one at $5$, which refutes N1, and Proposition A(b) applies to $\mathcal C=\mathcal E_{13}$. This is an example used to refute a universal rule and opens no work on it.

**D4. The congruence alone does not suffice, so a stable range is needed.** Möller–Rayhaun, Remark 3.12, p. 28 (S6.3): for the integer-spin category at level 5 the genus at $c=8/7$ is empty and the genera at $c=8/7+8n$, $n>0$, are not. This is the counterpart of the condition $n_++n_->\operatorname{rank}A$ in L. It is quoted, not checked here.

**D2. The rank bound.** Höhn, p. 10 (S1.9): $V_{\sqrt2E_8}^\tau$ has central charge 8 and discriminant group $\mathbb F_2^{10}$. So "rank at least the number of generators" has no analogue, and no threshold $c_0(\mathcal M)$ in N is even conjectured.

**D3. Rational equivalence is not given by one common subalgebra.** Höhn, pp. 11–12 (S1.12). The intersection of two subnets of finite index can have infinite index. For lattices the intersection of two sublattices of finite index has finite index, and this is what makes $L\otimes\mathbb Q$ a single object.
