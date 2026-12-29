# Is the bicommutant category of a fusion category a category of solitons?

**Question.** Henriques and Penneys attach to a unitary fusion category $\mathcal C$ the bicommutant category $\mathcal C''\simeq\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$. Can it be the category of solitons of a conformal net?

**Answer.** No, for no net with infinite local algebras and no $\mathcal C$. The only candidate left is the commutant $\mathcal C'$, and then not in the position in which Henriques and Penneys place it. Proposed, unreviewed. Author: Fable prover of pair 6, 29 December 2026.

Sources are listed with pages in [sources.md](sources.md).

## Result N1

**Inputs.**

- $\mathcal C$, a unitary fusion category. $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ is the category of [HP17, §2.2, p. 5]. Its objects are finite formal sums $\bigoplus_i x_i\otimes H_i$ with $x_i\in\mathcal C$ and $H_i$ separable Hilbert spaces, and $\operatorname{Hom}(\bigoplus_i x_i\otimes H_i,\bigoplus_j y_j\otimes K_j)=\bigoplus_{i,j}\mathcal C(x_i,y_j)\otimes_{\mathbb C}\mathrm{Hilb}(H_i,K_j)$.
- $\mathcal A$, an irreducible conformal net in the sense of [Hen17, Def. 3.1, p. 12].
- Hypothesis (H). For one interval $I$ the factor $\mathcal A(I)$ has no minimal projection.
- $T^+_{\mathcal A}=T_{\mathcal A}$ and $T^-_{\mathcal A}$, the categories of solitons with base point $1$ and $-1$ of [Hen17, Def. 1.4, p. 5 and p. 7].

**Output.** There is no equivalence of $\mathbb C$-linear categories between $T^{\pm}_{\mathcal A}$ and $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$.

Call a nonzero idempotent $e$ of a complex algebra $E$ *minimal* if $eEe=\mathbb Ce$. This notion is preserved by algebra isomorphisms.

**Proof.**

⟨1⟩1. A von Neumann algebra $M$ without minimal projection has no minimal idempotent.

- ⟨2⟩1. Let $e\in M$ be a nonzero idempotent and $p\in M$ the projection onto the range of $e$. Then $pe=e$ and $ep=p$.
  **Proof.** $e$ is the identity on its range, which is the range of $p$. The range projection of an element of $M$ lies in $M$.
- ⟨2⟩2. The maps $pMp\to eMe$, $x\mapsto xe$, and $eMe\to pMp$, $y\mapsto yp$, are well defined and mutually inverse.
  **Proof.** For $x\in pMp$, $ex=epx=px=x$ by ⟨2⟩1, so $xe=exe\in eMe$. For $y\in eMe$, $p(yp)=peyp=eyp=yp$ by ⟨2⟩1, so $yp\in pMp$. Then $xep=xp=x$ and $ype=ye=y$ by ⟨2⟩1.
- ⟨2⟩3. **QED.** If $eMe=\mathbb Ce$ then $pMp$ is one-dimensional by ⟨2⟩2, so $p$ is a minimal projection, against the assumption.

⟨1⟩2. All the algebras $\mathcal A(J)$, $J$ an interval, are isomorphic, so none has a minimal projection.
**Proof.** $\mathcal A$ is a functor on intervals and embeddings [Hen17, Def. 3.1], and any two intervals are diffeomorphic. A diffeomorphism, composed with an orientation reversal of the target if needed, induces an isomorphism or an anti-isomorphism of von Neumann algebras. Both preserve minimal projections. Then use (H).

⟨1⟩3. There is an object $\Omega\in T^+_{\mathcal A}$ whose endomorphism algebra is isomorphic to $\mathcal A(\Delta_{\mathrm{free}})$ for an interval $\Delta_{\mathrm{free}}$.
**Proof.** [Hen17, §4.3, p. 26]. $\Omega$ is the vacuum sector of the triangle $\Delta$ made a soliton through $S^1_{\mathrm{cut}}\to\Delta_-\cup\Delta_+$, and "by Haag duality, $\operatorname{End}_{T_{\mathcal A}}(\Omega)=\mathcal A(\Delta_{\mathrm{free}})$". The finite index hypothesis of that section enters only in Proposition 4.16 there, which is not used here.

⟨1⟩4. For every nonzero object $c$ of $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ the algebra $\operatorname{End}(c)$ has a minimal idempotent.

- ⟨2⟩1. Write $c=\bigoplus_i x_i\otimes H_i$. There is an index $i$ with $x_i\neq0$ and $H_i\neq0$.
  **Proof.** Otherwise every Hom space into $c$ vanishes by the formula for morphisms, and $c=0$.
- ⟨2⟩2. There are a simple object $s\in\mathcal C$, a morphism $v:s\to x_i$ with $v^*v=\mathrm{id}_s$, and a unit vector $h\in H_i$.
  **Proof.** $\mathcal C$ is semisimple and unitary, so the nonzero object $x_i$ has a simple summand with an isometric inclusion.
- ⟨2⟩3. $e:=vv^*\otimes|h\rangle\langle h|\in\mathcal C(x_i,x_i)\otimes\mathrm{Hilb}(H_i,H_i)\subset\operatorname{End}(c)$ is an idempotent with $e\operatorname{End}(c)e=\mathbb Ce$.
  **Proof.** Composition is componentwise, so $e\operatorname{End}(c)e=vv^*\,\mathcal C(x_i,x_i)\,vv^*\otimes|h\rangle\langle h|\,B(H_i)\,|h\rangle\langle h|$. The first factor is $v\operatorname{End}(s)v^*=\mathbb Cvv^*$ since $s$ is simple. The second is $\mathbb C|h\rangle\langle h|$.
- ⟨2⟩4. **QED.** By ⟨2⟩3.

⟨1⟩5. There is no equivalence of linear categories $F:T^+_{\mathcal A}\to\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$.
**Proof.** Assume $F$ is one. It gives an algebra isomorphism $\operatorname{End}(\Omega)\to\operatorname{End}(F\Omega)$, and $F\Omega\neq0$ because $\operatorname{End}(\Omega)\neq0$. By ⟨1⟩4 the algebra $\operatorname{End}(F\Omega)$ has a minimal idempotent. Then so does $\operatorname{End}(\Omega)\cong\mathcal A(\Delta_{\mathrm{free}})$, by ⟨1⟩3. This contradicts ⟨1⟩1 and ⟨1⟩2.

⟨1⟩6. $T^-_{\mathcal A}$ and $T^+_{\mathcal A}$ are isomorphic as linear categories.
**Proof.** Let $r(z)=-z$ on $S^1$. For $H\in T^-_{\mathcal A}$ with actions $\rho_J$, $-1\notin\mathring J$, put $\rho'_I:=\rho_{rI}\circ\mathcal A(r|_I)$ for $1\notin\mathring I$. Then $-1\notin\mathring{(rI)}$, and the $\rho'_I$ are compatible because $\mathcal A$ is a functor. A bounded map intertwines the $\rho_J$ exactly when it intertwines the $\rho'_I$. This functor is the identity on Hilbert spaces and maps, with inverse built from $r^{-1}=r$.

⟨1⟩7. **QED.** By ⟨1⟩5 for $T^+_{\mathcal A}$, and by ⟨1⟩5 with ⟨1⟩6 for $T^-_{\mathcal A}$.

## Consequences

Each is a short deduction and is part of what a referee should check.

**N2. The two arrows into bicommutant categories have disjoint images.** In the diagram of [Hen17, p. 2] arrow 1 sends $\mathcal C$ to $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ and arrow 2 sends a finite-index net to $T_{\mathcal A}$. By N1 no category is in both images when (H) holds. The card's phrase that the bicommutant category attached to $\mathcal C$ *is* the soliton category cannot refer to $\mathcal C''$.

**N3. The position of Henriques and Penneys is not the position of solitons.** Let $\mathcal A$ have finite index, $R:=\mathcal A(I_-)$ and $\alpha:\mathcal C\to\operatorname{Bim}(R)$ be fully faithful. In $\operatorname{Bim}(R)$ the commutant of $\mathcal C'$ is $\mathcal C''\simeq\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ [HP17, Thm. A, p. 30], while the commutant of $T^+_{\mathcal A}$ is $T^-_{\mathcal A}$ [Hen17, Thm. A, p. 7]. By N1 these commutants are not equivalent. So no tensor autoequivalence of $\operatorname{Bim}(R)$ carries the commutant pair $(\mathcal C',\mathcal C'')$ to the pair $(T^+_{\mathcal A},T^-_{\mathcal A})$ or to $(T^-_{\mathcal A},T^+_{\mathcal A})$.

So if $T_{\mathcal A}\simeq\mathcal C'$ as abstract tensor categories, the category $\mathcal C'$ has two inequivalent positions in $\operatorname{Bim}(R)$ as a bicommutant category. In one its commutant is small, in the other its commutant is a copy of itself. The second is what a categorified *standard form* would be. See [soliton-form.md](soliton-form.md).

## References

[HP17], [Hen17] as in [sources.md](sources.md).

## Open

- Hypothesis (H). From memory, every chiral net with $\mathcal A(I)\neq\mathbb C$ has local algebras of type III$_1$. I have not read a source for nets in the sense of [Hen17, Def. 3.1], so (H) is kept as a hypothesis. For the trivial net $T_{\mathcal A}=\mathrm{Hilb}=\mathrm{Vec}\otimes\mathrm{Hilb}$ and the statement fails, as it should.
- Whether $T_{\mathcal A}\simeq\mathcal C'$ when $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)$. No source proves it.
