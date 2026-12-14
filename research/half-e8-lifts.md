# Central lifts of the minimal full-support site over $\mathrm{Ad}(E_8)$

*H3 and H4, including the branching table, were independently checked. See the [review](reviews/half-e8-lifts.md). H5 uses only the half-braiding required for the local refinement.*

## Question

Let $\mathcal C$ be the standard unitary even part of the $E_8$ subfactor and $X=1\oplus x\oplus y\oplus t$ the minimal full-support site. Which half-braidings does $X$ carry with the vacuum inclusion central, and what does this give when $\mathcal C$ has no braiding?

## References

- Edie-Michell, [arXiv:1709.04721v2](https://arxiv.org/pdf/1709.04721v2#page=12), Lemma 3.3 (PDF p. 12) states $Z(\mathrm{Ad}(E_8))\simeq\mathrm{Ad}(D_{16})\boxtimes\mathrm{Ad}(A_4)^{\rm bop}$. The fusion graphs of $f^{(2)}$ on the adjoint subcategories are on [p. 9](https://arxiv.org/pdf/1709.04721v2#page=9). For $\mathrm{Ad}(E_8)$ they read $f^{(0)},f^{(2)},f^{(4)},W$ in a row, and for $\mathrm{Ad}(D_{16})$ the vertices $P,Q$ both meet $f^{(12)}$ and each other.
- Rowett, [Monoidal Ladder Categories](https://tqft.net/web/research/students/MitchellRowett/thesis.pdf#page=94), Proposition 6.11 (PDF p. 94, printed p. 82) gives $Z(\mathrm{Ad}\,E_8^{+})\simeq\mathrm{Ad}\,D_{16}\boxtimes\mathrm{Fib}^{\rm rev}$ and the reverse for $E_8^-$. The same page has the principal graph $1,X,Y,\tau$ and attributes the statement to Edie-Michell's thesis chapter.
- Standard facts used without a page check. A tensor functor of fusion categories preserves Frobenius–Perron dimension. A braiding gives a tensor functor $a\mapsto(a,c_{a,-})$ from $\mathcal C$ to $Z(\mathcal C)$. Edie-Michell's proof rests on his references [3, 7, 11], which were not reread.

## Setting

Write $[n]=\sin(n\pi/30)/\sin(\pi/30)$ and $\varphi=(1+\sqrt5)/2$. The simples of $\mathcal C$ are $1,x,y,t$ with $x=f^{(2)}$, $y=f^{(4)}$, $t=W$. In the Dynkin diagram they are the even vertices met going from the end of the long arm through the trivalent vertex to the end of the medium arm. Only their dimensions are used, so any other convention is relabelled by dimension. Then $d_x=[3]=1+2\cos(\pi/15)\approx2.956$, $d_y=[5]\approx4.783$, $d_t=\varphi$.

## Results

**H3.** Let $F\colon Z(\mathcal C)\to\mathcal C$ be the forgetful functor.

1. $d_y=d_x\varphi$, since $[5]/[3]=\sin(\pi/6)/\sin(\pi/10)=\tfrac12\big/\tfrac{\sqrt5-1}4=\varphi$.
2. $d_x=2\cos(2\pi/30)+1$ generates the real subfield $K$ of $\mathbb Q(\zeta_{30})$, of degree $4$, and $\varphi\in K$ has degree $2$. So $d_x\notin\mathbb Q(\varphi)$, and $1,\varphi,d_x,\varphi d_x$ is a $\mathbb Q$-basis of $K$. That is, the dimensions $1,d_t,d_x,d_y$ are $\mathbb Q$-linearly independent.
3. Hence every non-negative integer combination of simples is read off from its dimension. This fixes the fusion ring $x^2=1+x+y$, $xt=y$, $t^2=1+t$, $xy=x+2y+t$, $yt=x+y$, $y^2=1+2x+3y+t$. It also fixes $F$ on every object of $Z(\mathcal C)$ from $\mathrm{FPdim}$ alone. Nothing is said about $F$ on morphisms.

The simples of $Z(\mathcal C)$ are $(j,1)$ and $(j,t)$ with $j=0,2,\dots,12$ and $14^\pm$. For the unsplit labels their dimensions are $[j+1]$ and $\varphi[j+1]$. For $14^\pm$ the p. 9 graph gives $[3]d_P=d_{12}+d_Q$ and $[3]d_Q=d_{12}+d_P$, so $d_P=d_Q=[13]/([3]-1)=[5]$, using $[13]=[5]([3]-1)$.

*Derivation of the table.* From $[3][n]=[n-2]+[n]+[n+2]$ and the ring above, $[5]=y$, $[7]=xy-x-y=y+t$, $[9]=x(y+t)-[5]-[7]=x+y$, $[11]=1+x+y$, $[13]=x+y+t$, and $[15]=2y$. Then $(j,t)$ is $t$ times $(j,1)$.

| $j$ | $F(j,1)$ | $F(j,t)$ |
|---|---|---|
| $0$ | $1$ | $t$ |
| $2$ | $x$ | $y$ |
| $4$ | $y$ | $x+y$ |
| $6$ | $y+t$ | $1+x+y+t$ |
| $8$ | $x+y$ | $x+2y$ |
| $10$ | $1+x+y$ | $x+2y+t$ |
| $12$ | $x+y+t$ | $1+x+2y+t$ |
| $14^+$ | $y$ | $x+y$ |
| $14^-$ | $y$ | $x+y$ |

**H4 (count).** A central lift with central vacuum is an object $Z\in Z(\mathcal C)$ with $F(Z)\cong X$ and $\mathrm{Hom}(\mathbb 1,Z)\ne0$. Since $1$ occurs once in $X$, this means $Z=(0,1)\oplus Z'$ with $F(Z')\cong x+y+t$. So $Z'$ is a sum of simples from the table whose images split $x+y+t$ exactly. The simples $(10,1),(6,t),(12,t)$ contain $1$ and are excluded. Singletons lift with multiplicities $1,4,1$, namely $(2,1)$ for $x$, then $(2,t),(4,1),(14^\pm,1)$ for $y$, and $(0,t)$ for $t$. The pairs lift as $\{x,y\}$ four times, by $(4,t),(8,1),(14^\pm,t)$, as $\{y,t\}$ once, by $(6,1)$, and $\{x,t\}$ never. The triple lifts once, by $(12,1)$. The partitions give $1\cdot4\cdot1+4\cdot1+1\cdot1+0+1=10$ lifts up to isomorphism in $Z(\mathcal C)$. Exactly one has two central summands, $\mathbb 1\oplus(12,1)$, where $(12,1)$ is simple in $Z(\mathcal C)$ and $F(12,1)=x+y+t$.

These are ten isomorphism classes in the centre. Each has a representative in the unitary centre, by the equivalence recalled in [Galindo, Remark 3.1, revised version](https://arxiv.org/pdf/1209.2022v3#page=3). Equivalence here matters. Arbitrary nonunitary changes of the underlying identification need not preserve unitarity. A unitary identification with $X$ can be chosen to match the unique vacuum line. Further unitary identifications act by phases on the four simple summands.

**H4 (no braiding).** *Hypothesis. $\mathcal C=\mathrm{Ad}(E_8)$ as above, with $Z(\mathcal C)\simeq\mathrm{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev}$ as fusion categories. Claim. $\mathcal C$ admits no braiding.*

*Proof.* A braiding gives a tensor functor $\sigma$ with $F\sigma=\mathrm{id}$. It sends simples to simples, because a splitting of $\sigma(a)$ would split $a$. The table gives a unique simple above $x$ and a unique one above $t$, so $\sigma(x)=(2,1)$ and $\sigma(t)=(0,t)$. Then $\sigma(y)\cong\sigma(x)\sigma(t)=(2,t)$. But $x^2=1+x+y$ gives $(2,1)^{\otimes2}\cong\mathbb 1\oplus(2,1)\oplus\sigma(y)$, whereas $f^{(2)}\otimes f^{(2)}=f^{(0)}+f^{(2)}+f^{(4)}$ in $\mathrm{Ad}(D_{16})$ by the p. 9 graph, so the third summand is $(4,1)\ne(2,t)$. $\square$

**H5 (application to the wavelet).** Choose the two-summand lift $Z=\mathbb 1\oplus(12,1)$. Its unit inclusion is a morphism in the centre. This is precisely
$$e_Y(i_0\otimes1_Y)=1_Y\otimes i_0.$$
Consequently [K7](fock.md) and [W7](lift.md) apply on the original four-charge site. The half-braiding from the quantum double moves a detail strand past a block. The site in the lattice Hilbert space is still $F(Z)=X$. All ten central-vacuum lifts pass this test. By [K9](central-vacuum.md) the simple object $(6,t)$ fails it despite having the same underlying $X$.

**Limit.** The table determines objects. To compute actual crossing matrices in a chosen fusion basis requires the morphisms of the double. Neither the basis nor the dynamics follows from counting the lifts.

## Exact check

[The integer tests](../tests/test_half_e8.py) reproduce the recurrence, the fixed-point split, the dimension identity and the ten decompositions. They take the identification of the double as an input.
