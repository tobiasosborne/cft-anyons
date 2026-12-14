# Review of the coordinator's claims H3, H4 and H5 for `research/half-e8-lifts.md`

*Referee Sonnet 5.5, 14 December 2026. The claims are an Astra coordinator argument. Every step was rederived independently from the sources below and by exact arithmetic. Nothing in `archive/` was used. The write-up was also drafted by the referee, so passages marked unreviewed there have had no review by a second model.*

## Verdict

**H3 and H4 are correct as supplied and are accepted**, with the precision fixes listed below. **H5 is sound only in the weak, conditional form stated in the note** and stays proposed.

## Sources read

- Edie-Michell, [arXiv:1709.04721v2](https://arxiv.org/pdf/1709.04721v2#page=12), Lemma 3.3 on PDF p. 12, and the fusion graphs of the adjoint subcategories on [p. 9](https://arxiv.org/pdf/1709.04721v2#page=9). Read in full. The proof of the lemma was read and relies on his references [3, 7, 11], which were not.
- Rowett, [thesis](https://tqft.net/web/research/students/MitchellRowett/thesis.pdf#page=94), Proposition 6.11 on PDF p. 94. It reproduces the same equivalence and the principal graph $1,X,Y,\tau$, and states that $E_8^-$ gives the reversed orientation.

## What was checked

- *Dimensions.* $d_y=[5]=[3]\varphi$ by $\sin(\pi/6)/\sin(\pi/10)=\varphi$. The rank of $1,\varphi,d_x,\varphi d_x$ is $4$ in $\mathbb Z[q]/\Phi_{60}$, and the degree of $d_x$ is $4$, matching the real subfield of $\mathbb Q(\zeta_{30})$.
- *Fusion ring.* Because the four dimensions are linearly independent, every structure constant is forced. The products $x^2=1+x+y$, $xt=y$, $t^2=1+t$, $xy=x+2y+t$, $yt=x+y$, $y^2=1+2x+3y+t$ agree with the p. 9 graph and with Rowett's $\tau^2=1+\tau$.
- *Table.* All $18$ entries were recomputed twice, by solving in the basis and by the recursion $[3][n]=[n-2]+[n]+[n+2]$. They agree with the coordinator's table.
- *Dimensions of $14^\pm$.* The coordinator's text did not say. From the p. 9 graph the two vertices are symmetric, so $d_P=d_Q$, and $[13]/([3]-1)=[5]$ holds exactly, as does $[15]=2[5]$.
- *Consistency.* $F$ respects $196$ products of non-split labels. $\mathrm{FPdim}\,Z(\mathcal C)=(\mathrm{FPdim}\,\mathcal C)^2$ exactly. The summands of $I(\mathbb 1)$ are $(0,1),(10,1),(6,t),(12,t)$, with dimensions summing to $\mathrm{FPdim}\,\mathcal C$.
- *Count.* An exhaustive enumeration of subsets of the $17$ non-unit simples with images summing to $x+y+t$ returns exactly the $10$ lifts, with $\{x,t\}$ empty and one two-summand lift.
- *Section argument.* The supplied argument is valid. The shorter replacement in the note, $\sigma(y)\cong\sigma(x)\sigma(t)=(2,t)$ against $(4,1)$ from $x^2$, is the referee's and is unreviewed.

## Changes and precision fixes

- *Labels.* The phrase "along the long arm" is loose. The vertices $1,x,y$ lie on the long arm and its junction, and $t$ is the end of the medium arm. Labels are fixed by dimension and nothing depends on the drawing.
- *Scope of "entire".* H3 determines $F$ on objects and on the Grothendieck ring, not on morphisms. The note says so.
- *Vacuum condition.* Central vacuum inclusion means $\mathrm{Hom}(\mathbb 1,Z)\ne0$, which makes $(0,1)$ a summand. It then excludes the three simples with $1$ in their image, since $1$ occurs once in $X$. Added to the note.
- *Gauge.* Isomorphism in $Z(\mathcal C)$ is the quotient by $\mathrm{Aut}_{\mathcal C}(X)$. With a fixed identification each class is a torus orbit, and the physical meaning of a class is not asserted.
- *No-braiding proof.* The supplied version needs the step $\sigma(y)=(4,1)$ first and should say that simple summands of $\sigma(a)$ have simple image. Hypotheses are now stated exactly.

## Doubts

- Lemma 3.3 is a short argument resting on cited results. Rowett repeats it and does not give an independent proof.
- Orientation is carried by Fibonacci conjugation. The table does not depend on it, and the boson check of $I(\mathbb 1)$ is consistent with $\mathrm{Fib}^{\rm rev}$. That used the standard spin formula, which was not looked up.
- Galois conjugates were not treated.
- H5 is limited to the vacuum and the braid relation. Whether the rest of the braided-wave construction survives was not examined.

## Strongest supported statement

For the standard unitary $\mathrm{Ad}(E_8)$ with $Z(\mathcal C)\simeq\mathrm{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev}$, the site object $1\oplus x\oplus y\oplus t$ has exactly $10$ half-braidings with central vacuum up to isomorphism, one of them with two summands, and $\mathcal C$ itself admits no braiding.

## Integration check

The coordinator independently derived the same restriction table by the quantum-integer recurrence and checked the shorter argument against a braiding. In any tensor section the product of the unique lifts of $x$ and $t$ would lift $y$ to $(2,t)$, whereas the square of the lift of $x$ forces $(4,1)$. These labels are distinct. The unitary representatives in H5 exist by equivalence of the unitary centre with the centre, as explained in [Galindo, Remark 3.1](https://arxiv.org/pdf/1209.2022v3#page=3). Centrality of the unit inclusion gives exactly the hypothesis used in K7 and W7(b). H5 is accepted in that scope. No braiding is assigned to the undoubled category.
