# Review of `research/central-vacuum.md`

*Two records. K12 below is the current one. The K9 record is kept after it as history.*

## K12

*Referee Sonnet 5.5, 14 December 2026. The argument under review was supplied by the coordinator (GPT-6.3 Astra) as a two-line strengthening of K9. The referee rederived every step and wrote the note. Only `research/half-e8-lifts.md` and `research/fock.md` §4 were consulted, and nothing in `archive/`. The referee also drafted the note, so the passages marked *referee* have had no second reader.*

### Verdict

**K12 is correct and accepted, in both directions, under the stated hypotheses.** K9 is its special case. The half-$E_8$ corollary is correct conditionally on the table of half-e8-lifts.md H3, which that review accepted, and the new $Y=\mathbb 1\oplus x$ statement uses only H3.

### What was checked

- *Reduction.* $\beta$ unitary gives $\alpha(T)J=JT\iff KT=(T\otimes1)K$, with $K=1_X\otimes f\otimes i$, $f=e_X(i\otimes1_X)$.
- *Domains.* $v=1_X\otimes i$ and $w=i\otimes1_X$ map $X\to X^2$ and $T_0=wv^*\in\mathrm{End}(X^2)$. So $Kv$, $Kw$ are maps $X\to X^4$ and $T_0\otimes1_{X^2}$ acts on $X^4$. $T_0v=w$ needs only $v^*v=1$.
- *Empty slot.* $e_X(1_X\otimes i)=i\otimes1_X$ is naturality in the passed-over object for $g=i\colon\mathbb 1\to X$ with $e_{\mathbb 1}=1_X$. Then $fi=i\otimes i$, $Kv=v\otimes i\otimes i$, and no centrality of $i$ is used.
- *The key line.* $Kw=KT_0v=(T_0\otimes1)Kv=w\otimes i\otimes i$ gives $i\otimes f\otimes i=i\otimes(1_X\otimes i\otimes i)$ as maps $X\to X^4$. Cancelling the leftmost $i$ by $i^*\otimes1$ and the rightmost by $1\otimes i^*$ gives $f=1_X\otimes i$. Only $i^*i=1$ is used. No rigidity, no full support, no decomposition of $X$ into simples.
- *Converse.* $f=1_X\otimes i$ gives $K=1_{X^2}\otimes i\otimes i$, which intertwines every $T$. So (a), (b), (c) are equivalent, and (b) is the old (1).
- *Extension.* $P(B)\colon e_B(i\otimes1_B)=1_B\otimes i$ holds for $B=\mathbb 1$, is closed under $\otimes$ by multiplicativity, and passes to a retract $b$ of $B$ by naturality with a left inverse. Closure under direct sums was checked with the inclusions and $\sum g_kg_k^*=1$. So $P(X)$ gives $P$ on all of $\langle X\rangle$.
- *Sectors.* The statements are morphism identities in $\mathcal C$, equal to equality in every $\mathrm{Hom}(z,-)$, and the proof never splits $X$. A requirement in the sector $z=\mathbb 1$ alone is not covered, as before.
- *Strictness and units.* In a strict model $1\otimes1=1$ and $i\otimes i$ has no hidden constraint. The only unit input is $e_{\mathbb 1}=1_X$. For a non-strict model the same computation carries the unit constraints, and nothing else changes.
- *Generation.* Checked by hand: $\mathcal C=\mathrm{Vec}_{\mathbb Z_2}$, $X=\mathbb 1$, $e_g=\chi(\deg g)$ satisfies (b) and fails centrality at $B=g$. So the statement is sharp in the generation hypothesis.
- *Diagnostic, not proof.* A numerical test in $\mathrm{Vec}_{\mathbb Z_n}$ ran five graded $X$ ($n=2,3,4$, degrees $\{0,1,2\},\{0,1\},\{0,1,1\},\{0,0\},\{0,0,2,2\}$, $i\in X_0$), each with one random and one central half-braiding. It computed (a) for $T_0$, (b) over all matrix units of $\mathrm{End}(X^2)$, and (c). The three agreed in all ten cases. For degrees $\{0,0\}$ with $n=2$ the random draw had (a)–(c) true while centrality was false, matching the remark. This tests nothing beyond the group-graded model.
- *Half-$E_8$, $X$.* The $(6,t)$ and $\mathbb 1\oplus(12,1)$ statements are unchanged in content. For $(6,t)$ the failing operator can now be taken to be $T_0$.
- *Half-$E_8$, $Y$.* With the ring of H3, $Y^2=2\cdot1+3x+y$ and $Y^3=5\cdot1+9x+6y+t$. Recomputed by hand and by script, and the dimension $5+9d_x+6d_y+d_t=(1+d_x)^3=61.925\ldots$ matches. The only simples of $Z(\mathcal C)$ with image in $\{1,x\}$ are $(0,1)$ and $(2,1)$, so the lift of $Y$ is unique and the test is automatic. *Referee.*

### Corrections to the supplied statement

- *Operators.* The supplied statement said all $T$ and the single $T_0$ are equivalent to central vacancy. Precisely: (a) $\Leftrightarrow$ (b) $\Leftrightarrow$ (c) $\Leftrightarrow$ (d), and centrality on all of $\mathcal C$ needs generation.
- *Generation.* "Equivalent to central vacancy" holds without qualification only if $X$ tensor-generates. Otherwise only $\langle X\rangle$ is tested, with the explicit counterexample above.
- *$Y$.* "Sufficient and necessary" is true. The note adds the stronger fact that $\mathbb 1\oplus(2,1)$ is the only lift, so the vacuum test is vacuous for $Y$. It does not follow that $Y$ is an admissible site, and this is not claimed.
- *H5.* Used here only through H3 and H4. The half-e8-lifts review kept the wavelet application H5 conditional, and nothing here depends on it.

### Not checked

The table of half-e8-lifts.md beyond the rows used, Edie-Michell's and Rowett's identifications of $Z(\mathrm{Ad}(E_8))$, unitary strictification as a citation (assumed standard), and any dynamical role of $Y$.

---

## K9 (history)

*Referee Opus 5.5, 14 December 2026. The argument under review was supplied by the coordinator (GPT-6.3 Astra) as K9. The referee rederived it and wrote the note. Only `research/fock.md` §4 and `research/half-e8-lifts.md` were consulted, and nothing in `archive/`.*

### Verdict

**K9 is correct and accepted, in both directions, under the stated hypotheses.** The half-$E_8$ corollary is correct conditionally on the table in half-e8-lifts.md H3, whose derivation was then marked unreviewed.

### What was checked

- *Reduction.* With $\beta$ unitary, $\alpha(T)J=JT$ for all $T$ is equivalent to $KT=(T\otimes1)K$ for $K=\beta J=1_X\otimes e_X(i\otimes1_X)\otimes i$. Checked from the strand order $X_1D_1X_2D_2\mapsto X_1X_2D_1D_2$.
- *Empty second site.* $e_X(i\otimes i)=i\otimes i$ uses only naturality in the passed-over object for the morphism $i\colon1\to X$ and $e_1=1_X$. The latter follows from multiplicativity and invertibility. No centrality of $i$ is assumed, as claimed.
- *Forcing.* The coordinator's appeal to "matrix units" is correct. The note replaced it by the rank-one operator $T=wv^*$, which gives $Kw=w\otimes i\otimes i$ in one line for every $w\colon a\to X^2$.
- *Cancellation.* $(i^*\otimes1\otimes i^*)K(i\otimes1_X)=f$ uses only $i^*i=1$, so no rigidity is needed to cancel the outer strand.
- *Extension to all $B$.* Checked through $(u\otimes1)e_b=e_X(1\otimes u)$ for an isometry $u\colon b\to X$.
- *Converse.* Holds at any number of cells, with the crossings taken in any order.
- *Sectors.* Equality of morphisms is equivalent to equality after composing with all $w\colon z\to X^2$, $z$ simple, so "in all $\mathrm{Hom}(z,-)$ sectors" is the same statement. The proof genuinely uses vectors $w$ in sectors $a\ne1$. A requirement in the sector $z=1$ alone is not covered.
- *Half-$E_8$.* $F(6,t)=1+x+y+t$ and $F(12,1)=x+y+t$ match the dimension identities $\varphi[7]=1+[3]+[5]+\varphi$ and $[13]=[3]+[5]+\varphi$, checked in floating point. Under H3.3, dimensions fix $F$ on objects. Schur's lemma then gives $\mathrm{Hom}_Z(\mathbb 1,(6,t))=0$.

### Corrections to the supplied statement

- **Hypotheses.** Full support was used twice, and each use needed less. The forcing step needed every simple of $X^2$ to occur in $X$. The extension step needed $X$ to $\otimes$-generate. Both were recorded. K12 removes the first requirement altogether.
- **Conjugation by $W$.** This cancels for any unitary $W$, local or not, provided $\alpha$ is conjugated by the same $W$. It does not cover a change of $\beta$.
- **Half-$E_8$ scope.** K9 is a necessary condition met by every lift with a central $\mathbb 1$ summand, so all ten lifts of H4 pass, not only $\mathbb 1\oplus(12,1)$. "A lift $1\oplus(12,1)$ can work" means only that the intertwining holds. Nothing about wavelets or collisions is implied.
- **Uniqueness of $i$.** For this $X$, $\mathrm{Hom}_{\mathcal C}(1,X)$ is one-dimensional, so for $(6,t)$ no other choice of isometry rescues the prescription.

### Not checked

The table of half-e8-lifts.md beyond the two rows used, and Edie-Michell's and Rowett's identifications of $Z(\mathrm{Ad}(E_8))$.
