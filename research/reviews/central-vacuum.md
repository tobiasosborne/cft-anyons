# Review of `research/central-vacuum.md`

*Referee Opus 5.5, 14 December 2026. The argument under review was supplied by the coordinator (GPT-6.3 Astra) as K9. The referee rederived it and wrote the note. Only `research/fock.md` §4 and `research/half-e8-lifts.md` were consulted, and nothing in `archive/`.*

## Verdict

**K9 is correct and accepted, in both directions, under the stated hypotheses.** The half-$E_8$ corollary is correct conditionally on the table in half-e8-lifts.md H3, whose derivation is there marked unreviewed.

## What was checked

- *Reduction.* With $\beta$ unitary, $\alpha(T)J=JT$ for all $T$ is equivalent to $KT=(T\otimes1)K$ for $K=\beta J=1_X\otimes e_X(i\otimes1_X)\otimes i$. Checked from the strand order $X_1D_1X_2D_2\mapsto X_1X_2D_1D_2$.
- *Empty second site.* $e_X(i\otimes i)=i\otimes i$ uses only naturality in the passed-over object for the morphism $i\colon1\to X$ and $e_1=1_X$. The latter follows from multiplicativity and invertibility. No centrality of $i$ is assumed, as claimed.
- *Forcing.* The coordinator's appeal to "matrix units" is correct. The note replaces it by the rank-one operator $T=wv^*$, which gives $Kw=w\otimes i\otimes i$ in one line for every $w\colon a\to X^2$.
- *Cancellation.* $(i^*\otimes1\otimes i^*)K(i\otimes1_X)=f$ uses only $i^*i=1$, so no rigidity is needed to cancel the outer strand.
- *Extension to all $B$.* Checked through $(u\otimes1)e_b=e_X(1\otimes u)$ for an isometry $u\colon b\to X$.
- *Converse.* Holds at any number of cells, with the crossings taken in any order.
- *Sectors.* Equality of morphisms is equivalent to equality after composing with all $w\colon z\to X^2$, $z$ simple, so "in all $\mathrm{Hom}(z,-)$ sectors" is the same statement. The proof genuinely uses vectors $w$ in sectors $a\ne1$. A requirement in the sector $z=1$ alone is not covered.
- *Half-$E_8$.* $F(6,t)=1+x+y+t$ and $F(12,1)=x+y+t$ match the dimension identities $\varphi[7]=1+[3]+[5]+\varphi$ and $[13]=[3]+[5]+\varphi$, checked in floating point. Under H3.3, dimensions fix $F$ on objects. Schur's lemma then gives $\mathrm{Hom}_Z(\mathbb 1,(6,t))=0$.

## Corrections to the supplied statement

- **Hypotheses.** Full support is used twice, and each use needs less. The forcing step needs every simple of $X^2$ to occur in $X$. The extension step needs $X$ to $\otimes$-generate. Both are recorded.
- **Conjugation by $W$.** This cancels for any unitary $W$, local or not, provided $\alpha$ is conjugated by the same $W$. It does not cover a change of $\beta$.
- **Half-$E_8$ scope.** K9 is a necessary condition met by every lift with a central $\mathbb 1$ summand, so all ten lifts of H4 pass, not only $\mathbb 1\oplus(12,1)$. The phrase "a lift $1\oplus(12,1)$ can work" is right. It must not be read as selecting that lift. "Can work" means only that the intertwining holds. Nothing about wavelets or collisions is implied.
- **Uniqueness of $i$.** For this $X$, $\mathrm{Hom}_{\mathcal C}(1,X)$ is one-dimensional, so for $(6,t)$ no other choice of isometry rescues the prescription.

## Not checked

The table of half-e8-lifts.md beyond the two rows used, and Edie-Michell's and Rowett's identifications of $Z(\mathrm{Ad}(E_8))$.
