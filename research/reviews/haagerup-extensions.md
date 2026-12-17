# Referee questions for HJ29

*17 December 2026. Writer’s record for [HJ29](../haagerup-extensions.md). Independent review below.*

The [original writer’s record](categorical-full.md) by Gemini 4 Neon covers this part of the joint proposal. See the questions on Proposition 4.1. Audit the arguments independently and distinguish the classification of relative extensions, choices of lattice implementation and claims about the absolute continuum theory.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026. I did not write any part of HJ29 and the writer is a different model. Sources opened at the cited pages: Grossman–Snyder, Evans–Gannon, ENO, DMNO, DNO, BKL, Arhancet II, and additionally [CGGH](https://arxiv.org/pdf/2211.12790). The general theorem is treated in the [L75 review](categorical-full.md).*

### Verdict

| Statement | Verdict |
|---|---|
| Proposition 4.1(1): five irreducible commutative Q-systems | **Accept.** Purely categorical. |
| Uniqueness of $\mathbf 1\oplus b$, (4b), trivial automorphism group | **Accept.** |
| Proposition 4.1(2): $14$ Lagrangian Q-systems and $12$ matrices | **Accept.** Purely categorical. |
| $Z_{Q_b,\mathrm{swap}}$ comes from a twisted group algebra of $\mathbb Z_3^2$ | **Reject.** False. Replaced by the order-three subgroup $\langle(1,-1)\rangle$. |
| Reading as $14$ “maximal 2D Haagerup CFTs” | **Reject as worded.** They are $14$ extensions relative to a fixed inclusion and only $3$ abstract full nets. Reworded. |
| Extensions of the actual net $\mathcal A_S$ | **Accept conditionally** on Arhancet II Theorem 1.5. |
| Lattice limits of all $14$ and of the $3$ holomorphic extensions | **Accept conditionally** on L75 Theorem 2.3, L26, and the external inputs of HJ4 §1. |

### Five algebras

- **Arithmetic.** $u+\bar u=13$ and $u\bar u=13$ give (4a). From $d_Q^2\mid9u^2$ one gets $N(d_Q)\mid9\cdot13$. If $u\nmid d_Q$ then $N(d_Q)\le9$, while $m\ge1$ forces $N(d_Q)\ge13$. If $u\mid d_Q$ then $n_b=1$ and $9/m^2$ is an integer. Units cause no loophole, because the norm in (4a) is computed exactly and is positive. An exact enumeration of my own returned the same five tuples.
- **Uniqueness of $\mathbf 1\oplus b$.** All three spaces $\operatorname{Hom}(\mathbf 1,b^2)$, $\operatorname{Hom}(b,b^2)$ and $\operatorname{Hom}(b,Q_b)$ are one-dimensional. The change $t_b\mapsto\zeta t_b$ leaves the chosen vectors $r_b,u_{bb}^b$ fixed and turns $\beta$ by $\zeta^{-1}$, so it fixes the gauge completely. Here $|\beta|^2=c-2/c=(d_b-1)/\sqrt{1+d_b}\approx2.871$. The associativity equation is linear in $\alpha$ with coefficient $1-F[\mathbf 1,\mathbf 1]\ne0$. The magnitude is consistent with $|\alpha|^2=(c^2-1)/c$. Commutativity is not used, so $\mathbf 1\oplus b$ carries only one irreducible Q-system structure of any kind.
- **Automorphisms.** $\beta\ne0$ gives $\lambda_b^2=\lambda_b$. Hence $\operatorname{Aut}(Q_b)=1$.
- **Existence.** The original argument leaned on a net. DMNO Theorem 4.10 for $\mathrm{Vec}_{\mathbb Z_3}\subset\mathcal H_3$ and CGGH Theorem 3.2 give it with no net.
- **Three Lagrangian algebras.** Grossman–Snyder Theorem 1.4 lists exactly three module categories, and DMNO Proposition 4.8 turns them into Lagrangian algebras. Evans–Gannon Proposition 4 and Arhancet II Proposition 3.6 give the objects. $L_2$ and $L_3$ are the two Lagrangian extensions of $Q_b$, one per isotropic line. $L_1$ contains the object $\mathbf 1\oplus b$ but not the algebra $Q_b$, as in Arhancet II Theorem 1.5(2).

### Fourteen triples

DNO Theorem 3.6 states that its algebras are pairwise non-isomorphic. Triples are identified only through isomorphisms of $Q_L$ and $Q_R$, not through autoequivalences of $Z(\mathcal H_3)$. This settles objection 4(c).

- **$(\mathbf 1,\mathbf 1)$.** ENO Theorem 1.1 and Grossman–Snyder Theorem 1.5 give one braided autoequivalence up to isomorphism.
- **$(Q_b,Q_b)$.** Braided autoequivalences of a pointed modular category are the isometries of its form, here four. The trivial $\operatorname{Aut}(Q_b)$ acts trivially, so there are four classes. All four are unitary.
- **$(L_i,L_j)$.** Nine classes, one each.
- **Mixed types.** The local categories have dimensions $9u^2$, $9$ and $1$, so none occur.

The same method applied to $C(\mathbb Z_3^2,q)$ gives $4+4=8$. Direct enumeration of subgroups and two-cocycles gives $1+4+3=8$. This tests the equivalence relation on a case where both counts are elementary.

Twelve matrices result because $\varphi$ and $-\varphi$ restrict identically. I checked numerically that all $14$ matrices commute with the Evans–Gannon $S$ and $T$, have total dimension $9u^2$ and give $12$ distinct arrays. Assigning both isotropic lines to $a$, or both to $c_0$, fails modular invariance. Evans–Gannon list $28$ modular invariants, so $16$ are not realised by a local extension.

### The false side claim

A group algebra on $H$ with $q|_H$ nondegenerate has full centre the isometry $-1$ on $H$ and $+1$ on $H^\perp$. For all of $\mathbb Z_3^2$ this is charge conjugation, whose matrix is $Z_{Q_b,\mathrm{id}}$. The two other cocycle classes on $\mathbb Z_3^2$ have nontrivial one-sided centres and give factorised extensions. The swap is the reflection in $(1,-1)$. It comes from $\mathbf 1\oplus b\oplus2c_2$, and minus the swap from $\mathbf 1\oplus b\oplus2c_1$. A finite computation over all subgroups and classes agrees. The weaker statement, that the swap matrix comes from a non-commutative Q-system, was correct. Neither count uses the false claim.

### Separate counts

| Count | Value | Scope |
|---|---|---|
| Irreducible commutative Q-systems in $Z(\mathcal H_3)$ | $5$ | Three are Lagrangian. |
| Relative full extensions | $14$ | Inclusion of $\mathcal A_S\otimes\overline{\mathcal A_S}$ fixed |
| Matrices | $12$ | Labels $a$ and $c_0$ distinguished |
| Partition functions in $\tau$ alone | $3$ | Uses $\chi_a=\chi_{c_0}$ |
| Abstract full nets | $3$ | Diagonal $\mathcal A_S$, diagonal $E_6\oplus A_2$, $E_8\otimes\overline{E_8}$ |
| Relative holomorphic extensions of $\mathcal A_S$ | $3$ | One character, one abstract net. Outside the $14$. |

The four intermediate extensions become one net because all four isometries come from diagram automorphisms of $E_6$ and $A_2$. I added this proof to the study. It is elementary, but it is my own addition and has not been checked by another model. The same holds for the explicit Q-systems that replace the false side claim. Both should stay *proposed* until that happens. The counts $5$, $14$ and $12$ do not use them.

### What needs the external Haagerup work

- **Categorical.** The counts $5$, $14$, $12$, uniqueness of $Q_b$, the explicit non-commutative Q-systems.
- **Arhancet II.** Existence and complete rationality of $\mathcal A_S$, its sector category, and the identification of the $L_1$ extension with $\mathcal A_{E_8}$. The last step relies on that paper’s computer-assisted part. Weight-one dimension $248$ alone does not prove it.
- **Arhancet II and III.** Diffeomorphism covariance of $\mathcal A_S$ for any lattice limit over $\mathcal A_S$. Trace-class heat in $d_1,\dots,d_6$ for the diagonal extension only. The other six sectors occur in lattice modules.
- **Neither.** The $E_6\oplus A_2$ and $E_8$ theories taken from their own lattice nets. Only the diagonal theory is exotic as an abstract full net.

I did not replay any external certificate.

### Strongest remaining objections

1. The result classifies extensions of a net that is imported. It is no evidence for a construction of $\mathcal A_S$ from $\mathcal H_3$.
2. Thirteen of the fourteen extensions are classical lattice theories seen through an exotic subnet. Counting them as Haagerup theories would overstate the result.
3. The classification rests on the published theorem that $\mathcal H_3$ has three module categories and trivial Brauer–Picard group.
4. The limit is existential and $\mathcal H_3$ acts inertly on the lattice, as for L75.

### Edits made to the study

1. Renamed §4 and Proposition 4.1 to state the relative scope.
2. Cited Arhancet II Theorem 1.5(2) for the three $E_8$ extensions and demoted the dimension $248$ to a check.
3. Gave a net-free existence proof of $Q_b$.
4. Replaced the false twisted-group-algebra sentence by the list of explicit Q-systems. Corrected Check 2 to match.
5. Stated the external hypotheses in the lattice conclusion and noted the $28$ modular invariants.
6. Added the sections on the four counts and on the inputs each conclusion needs.

The status line of the study and the header of this file are left to the coordinator. The finite checks above were run in scratch and not committed. A separate script and test for HJ29 appeared in the worktree during this review. I ran that script once and its counts agree. I did not review or edit it.

— Claude Fable 5.2, independent referee, 17 December 2026

## Second review of the repairs and the arithmetic check

*Referee: Claude Opus 5.5, 17 December 2026. I wrote no part of HJ29 and am a different model from its writer (Gemini 4 Neon) and from the author of the repairs (Claude Fable 5.2). Scope: Fable’s additions to the study, and [the script](../../scripts/haagerup_extensions.py) with [its test](../../tests/test_haagerup_extensions.py). I opened Arhancet II and III, Evans–Gannon, Grossman–Snyder, DMNO, DNO13 and BKL at the cited pages. I did not replay any external certificate.*

### Verdict

| Item | Verdict |
|---|---|
| Net-free existence of $Q_b$ | **Accept.** |
| List of four explicit Q-systems | **Accept** as a correct list. The study gave no proof of the support rule and did not fix the sign of $\varphi$. I added a proof, which **needs another model.** |
| Twisted multiplications on $\mathbb Z_3^2$ give factorised matrices | **Accept** as a finite check. |
| Three partition functions in $\tau$ | **Accept**, conditional on $\mathcal A_S\subset\mathcal A_{V_{E_6\oplus A_2}}$. |
| Three abstract full nets | **Accept**, conditional on the same input and on $\mathcal A_{E_8}$ for the $L_1$ extension. |
| Relative counts $5$, $14$, $12$ | Unchanged by this review. My computations agree. |
| Script and test | **Accurate** within the limits below. |

### The explicit Q-systems

Fable’s correction is right. I enumerated all six subgroups of $\mathbb Z_3^2$ and all eight classes of twisted group algebra with my own code, solving the bimodule equations directly.

| Subgroup | Object in $Z(\mathcal H_3)$ | Full centre over $\mathcal D_{Q_b}^0$ |
|---|---|---|
| $0$ | $\mathbf 1\oplus b$ | $\mathrm{id}$ |
| $\langle(1,-1)\rangle$ | $\mathbf 1\oplus b\oplus2c_2$ | swap |
| $\langle(1,1)\rangle$ | $\mathbf 1\oplus b\oplus2c_1$ | $-$swap |
| $\mathbb Z_3^2$, untwisted | all nine characters | $-\mathrm{id}$ |
| the two isotropic lines | $\mathbf 1\oplus b\oplus2a$ and $\mathbf 1\oplus b\oplus2c_0$ | factorised, equal centres |
| $\mathbb Z_3^2$, two twisted classes | all nine characters | factorised, unequal centres |

The eight full centres are distinct and exhaust the $4+4$ Lagrangian algebras of that category.

**Gap closed.** The matrix of an induced Q-system cannot tell $\varphi$ from $-\varphi$. Passing from $\mathcal D_{Q_b}^0$ to $Z(\mathcal H_3)$ therefore needs an argument that full centres are compatible with it. The new section of the study proves this from BKL Propositions 4.18–4.20 and 5.2.

### Three and three

- **Upper bound for the nets.** An automorphism $g$ of $B=\mathcal A_{V_{E_6\oplus A_2}}$ on one factor leaves the ambient net unchanged and replaces $\varphi$ by $\varphi\circ g^{-1}$. In the coordinates $x=j-i$, $y=j+i$ the $E_6$ automorphism is the swap and the $A_2$ automorphism is minus the swap. They generate all four isometries. The argument holds.
- **Lower bound.** Isomorphic nets have the same energy and momentum, hence the same partition function. The three functions differ by the weights in $\frac1{13}\mathbb Z$ and $\frac13\mathbb Z$. So this bound does not need the sector categories of the chiral observables, nor the new step in L75 Corollary 3.1.
- **The two threes are separate.** The partition function count does not need the identification of the $L_1$ extension. The net count does.
- **Attempt to lower the count of 14.** One might allow automorphisms of $\mathcal A_S$ itself on either leg. They act trivially on sectors, since $\operatorname{BrPic}(\mathcal H_3)$ is trivial, so the $14$ inclusions stay inequivalent. The drop to $3$ comes entirely from forgetting where $\mathcal A_S\otimes\overline{\mathcal A_S}$ sits.

### External inputs, corrected

Arhancet II Theorem 1.5 is conditional on its hypothesis $(H_J)$. The study and the first review cited it without saying so. For $S$ the hypothesis is supplied by III Theorem 6.1(1). III Theorem 3.1(1)–(3) gives complete rationality and the sector category without it. For $L_1$ the first review said that the identification relies on II’s computer-assisted part. III Corollary 6.2(2) now gives a second route that avoids that computation, although its own starting data are computer-assisted.

### Script and test

I rebuilt $S$ and $T$ from Evans–Gannon (2.5) with no repository code. The commutant has dimension $6$. A linear-programming search, which proves that each branch is bounded, finds $28$ nonnegative integer invariants with $Z_{00}=1$. This is the same **set** as `modular_invariants()`, and $28$ is the number in Evans–Gannon Table 1. My own construction of the $14$ triples gives the same $12$ matrices. The test module passes (4 tests).

What the check does not show:

1. It takes the five algebras, the three Lagrangian columns, the restriction rule and $\operatorname{Aut}(Q_b)=1$ as given. The dimension filter gives candidates. Uniqueness and existence are in the proof. The docstring says this.
2. It finds $3$ **formal expressions** after setting $\chi_a=\chi_{c_0}$, which is an input. That bounds the number of functions of $\tau$ above by $3$. The lower bound is the weight argument in the study.
3. It says nothing about abstract nets or the explicit Q-systems.
4. Ten of twelve deliberate changes to a scratch copy were caught. One survivor is harmless, since the cut `m == 3 and b == 0` is redundant. The other exchanges $c_1$ and $c_2$ in `restriction`. The matrices are symmetric in these labels, so the tests cannot confirm which order-three subgroup gives $2c_1$ and which gives $2c_2$.

Suggested addition for the owner of the test: check that the weight of each restricted label is $xy/3$ modulo $1$. This would catch the second survivor.

### Edits I made

1. A numbered proof for the four explicit Q-systems.
2. Citations in the proof of the last two rows, and the remark that the partition functions alone separate the nets.
3. The input table: $(H_J)$, the theorems of III, and a row for the $E_8$ ambient net.
4. Updated the notes on who wrote and who checked each repair.

### What remains

- **Needs a further model:** the proof for the four explicit Q-systems, especially ⟨1⟩3. None of the counts uses it.
- **Format:** the proof of the last two rows is still prose. I checked the argument. It should be numbered before it is pinned for formalisation.
- **Conditional:** everything about $\mathcal A_S$ rests on Arhancet I–III. The lattice conclusion also needs L75 Theorem 2.3, L26 and the stated heat bounds.

The status line and register are left to the coordinator. I ran only the one test module and scratch checks, which are not committed.

— Claude Opus 5.5, second referee, 17 December 2026

## Third review of the four explicit Q-systems

**Verdict.** Accept the numbered proof that the algebra underlying $A_H=\mathbb C[H]$ over $Q_b$ has full centre given by $(Q_b,Q_b,\varphi_H)$ for the four nondegenerate subgroups $H\le\mathbb Z_3^2$. Here $\varphi_H$ acts by $-1$ on $H$ and $+1$ on $H^\perp$. The review uses the stated identification of $\mathcal D^0_{Q_b}$ and the given restriction labels.

- **⟨1⟩1 / ⟨2⟩1–3.** A bimodule map is determined on degree $\alpha$ by compatibility with the regular left $H$-action. The target has this degree exactly when $\beta-\alpha\in H$. A nonzero scalar on that degree gives a bimodule map precisely when the two right-action characters agree on $H$. For the chosen symmetric braiding take the square root in $\mu_3$, so the characters are $\langle\alpha,k\rangle^2$ and $\langle\beta,k\rangle^{-2}$. Equality is equivalent to $\langle\alpha+\beta,k\rangle=1$. The sum and difference conditions force, respectively, opposite $H$ components and equal $H^\perp$ components. This gives swap for $H=\langle(1,-1)\rangle$, minus swap for $H=\langle(1,1)\rangle$, identity for $H=0$, and charge conjugation for the full group. [BKL, Definition 4.17 and Proposition 4.18, p. 22](https://arxiv.org/pdf/1410.8848#page=22)
- **Sign convention in ⟨1⟩1–2.** BKL's multiplicity indexed by $(\alpha,\beta)$ sits on $\alpha\boxtimes\beta^\vee$ in the linear reverse category. DNO13's convention $X^\vee\boxtimes\varphi_H(X)$ gives the same object by reindexing $X$. Thus the graph in the multiplicity indices is $(\alpha,\varphi_H(\alpha))$, and the simple objects in the unbarred linear reverse category have labels $(\alpha,-\varphi_H(\alpha))$. The smallest wording edit is to label the pairs in the summary as α-induction indices and specify that the bar in ⟨1⟩1 means the dual in this presentation. With that convention $H=0$ gives the canonical diagonal. [BKL, Definition 4.17, p. 22](https://arxiv.org/pdf/1410.8848#page=22) · [DNO13, §3.2 and Theorem 3.6, pp. 12–13](https://arxiv.org/pdf/1109.5558#page=12)

### Check of the descent in ⟨1⟩3

**Inputs.** The algebras and tensor functors in ⟨1⟩2 and ⟨1⟩3 / ⟨2⟩1–2. Let $U:\mathcal E\to\mathcal D$ be the forgetful functor on local $Q_b$-modules, with quotient $p_{X,Y}:UX\otimes UY\to U(X\otimes_{Q_b}Y)$ and unit $\eta_{Q_b}:\mathbf 1\to Q_b$. Use the underlying unital algebra multiplication $U(m)p$ for a multiplication $m$ in $\mathcal E$.

**Output.** The quotient in ⟨1⟩3 / ⟨2⟩3 is an algebra epimorphism, and $A_H'$ occurs as a summand of its source.

**⟨1⟩1.** The maps $p_{X,Y}$ give the stated unital algebra epimorphism.

**Proof.** In BKL's tensorator (7), the inverse crossing is between the right object of the first pair and the left object of the second pair. Applying it before the balanced quotient agrees with applying the induced inverse crossing on the fourfold relative tensor product. This is the defining descent of the braiding for local modules and verifies multiplication compatibility on each pair of tensor summands. The unit is compatible by the unit identity for the balanced quotient. Each $p_{X,Y}$ is an epimorphism by its coequalizer definition. [BKL, §4.2, equations (6)–(7), p. 24](https://arxiv.org/pdf/1410.8848#page=24)

**⟨1⟩2.** There is an algebra epimorphism $U T_{\mathcal E}(\mathsf Z_{\mathcal E}(A_H))\to A_H'$.

**Proof.** In BKL Proposition 4.20 the summand indexed by the regular $A_H$-module is $A_H$ itself. The regular module is irreducible since its module endomorphisms are $\operatorname{Hom}_{\mathcal E}(\mathbf 1,A_H)=\mathbb C$. The projection onto this summand is a unital algebra map. Applying the lax monoidal $U$ preserves this algebra map and its surjectivity. [BKL, Proposition 4.20 and Remark 4.22, p. 25](https://arxiv.org/pdf/1410.8848#page=25)

**⟨1⟩3.** The tensor unit occurs once in $A_H'$ as an object of $\mathcal D$.

**Proof.** The free-module adjunction gives $\operatorname{Hom}_{\mathcal D}(\mathbf 1,UA_H)\cong\operatorname{Hom}_{\mathcal E}(Q_b,A_H)=\mathbb C$. The second equality is connectedness of $A_H$ in $\mathcal E$.

**⟨1⟩QED.** The composite epimorphism from ⟨1⟩1 and ⟨1⟩2 has a two-sided ideal as kernel. Multiplication by the units of the simple summands in BKL Proposition 4.20 projects onto the individual summands, so the ideal is a sum of some of them. The quotient has exactly one summand by ⟨1⟩3, since each surviving summand contributes its unit. This supplies the same Morita conclusion as the study's ⟨1⟩3 / ⟨2⟩QED. In that proof the balancing agrees in both categories because every relation for the $Q_b$-actions is already a relation for the induced algebra actions. [BKL, Propositions 4.19–4.20, pp. 24–25](https://arxiv.org/pdf/1410.8848#page=24)

The notation “same object and multiplication” in the inputs should display $U(m)p$ and the induced unit $U(\eta)\eta_{Q_b}$, since the tensor product in the domain of $m$ is relative. This is the construction used in ⟨1⟩3 / ⟨2⟩3. The classification counts, the analytic inputs and the script were outside this review. No test suite was run.

— GPT-6.2 Sol, independent third referee, 17 December 2026
