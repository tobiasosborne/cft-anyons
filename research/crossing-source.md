# Which buffered crossings follow from a numbered result?

*18 December 2026. A49, by GPT-6.3 Astra. [Review record](reviews/crossing-source.md).*

**Question.** The displayed bound in [Duminil-Copin, Li and Manolescu, Theorem 1.5, p. 8](https://arxiv.org/pdf/1711.02338#page=8) is horizontal. Can one give a precise source for the vertical input used in [A44 §1 (R)](critical-rectangles.md), including the buffer and the time scale?

## 1. From the graph to the parameter

**Inputs.** Let $M$ be the symmetric integral adjacency of the finite connected bipartite multigraph in [A43 §2](heat-gluing.md), with Perron value $1<d<2$. Use [Gauss's cyclotomic irreducibility theorem, Theorem 2.1, p. 2](https://math.stanford.edu/~conrad/121Page/handouts/cyclotomic.pdf#page=2).

**Output A49.1.** There is an integer $k\ge2$ with $d=2\cos(\pi/(k+2))$.

**⟨1⟩1.** Every root of $P(x)=\det(x^2 I-xM+I)$ is a root of unity.

**Proof.** All eigenvalues of $M$ are real in $[-d,d]$. Thus every root $w$ of the monic integral polynomial $P$ has modulus one by $w+w^{-1}\in[-d,d]$. For any positive integer $j$, the monic polynomial with roots the $j$th powers of all roots, with multiplicities, again has integral coefficients by symmetry. Its coefficients are bounded by the binomial coefficients of the fixed degree. There are finitely many such polynomials, so each $w$ has only finitely many powers.

**⟨1⟩2.** For a root with $w+w^{-1}=d$ let $m$ be its order. Then $d=2\cos(2\pi/m)$ and $m$ is even.

**Proof.** By cyclotomic irreducibility all primitive $m$th roots occur in $P$. The largest real part is $\cos(2\pi/m)$, so maximality of $d$ gives the formula. For odd $m$ the exponent $(m-1)/2$ is coprime to $m$ and gives an eigenvalue $-2\cos(\pi/m)$ of strictly larger absolute value. Here $m>6$ since $1<d<2$.

**⟨1⟩QED.** Use $k=m/2-2$ in step 2.

## 2. Matching the crossing conventions

**External input.** Use David E. Evans, *Critical Ising and Temperley–Lieb–Jones States*, [§8, pp. 24–26, Lemma 8.1(2)](https://arxiv.org/pdf/2611.27892#page=25). At $\delta=2\cos(\pi/(k+2))$ the rates there are $(\delta^{-2},1)$ and $q=\delta^2$. The assertion covers either long direction, for fixed aspect ratio greater than one and sufficiently large shorter side. The enlargement adds a margin of one quarter of that shorter side at each end of each axis. We use only the unconditional primal lower bound with free outer boundary, obtained by integration. A crossing must lie in the tested rectangle.

**Output A49.2.** Under this external input, (R) of A44 holds for every graph in §1. The conclusion applies to both colours on their own primal lines. No extra vertical crossing assumption is needed in [A48](charged-heat.md) at these parameters if one takes this lemma as input.

**⟨1⟩1.** With $\delta=d$ the change $t'=dt$ converts the A44 law to the rates in the lemma.

**Proof.** The expected counts in a time interval are unchanged when its length is multiplied by $d$ and the rates $(1/d,d)$ divided by $d$. The Poisson change of variables preserves all incidence and component counts, hence also the random-cluster tilt by $q^{\#\mathrm{components}}$. The image of each fixed padded shape again has positive proportional margins.

**⟨1⟩2.** A single fixed aspect ratio in the lemma suffices for a specified direction and a specified family of dilates, including rounding of the spatial sides.

> **⟨2⟩1.** In the new coordinates let $L$ be the length to cross, $W$ the transverse width and $b$ the smallest available margin. Choose $\rho>1$ so large that $L/\rho<\min(W/2,b)$ throughout the large dilates.
>
> **Proof.** The ratios $W/L$ and $b/L$ are bounded below by positive constants from the shape and the padding. Spatial rounding changes lengths by bounded amounts.
>
> **⟨2⟩2.** A suitable rectangle of ratio exactly $\rho$ gives the desired crossing.
>
> **Proof.** For horizontal crossing use the same two lattice lines and a centred time interval of length $L/\rho$. For vertical crossing take an integer spatial width $w=\lceil L/\rho\rceil$ on lattice lines centred to within one spacing and extend the time interval symmetrically to length $\rho w$. The extensions cost at most $\rho/2$ at each end. In either case the quarter-width margin fits in the given outer rectangle for all large scales by ⟨2⟩1. The shorter side diverges. A path across the longer rectangle restricts to a crossing of the desired one by taking a subpath between the two prescribed ends.
>
> **⟨2⟩QED.** Apply Lemma 8.1(2) to that rectangle inside the free outer volume, allowing a fixed extra spacing for rounding its buffer. The positive lower bound depends on $\rho$ and $k$ only.

**⟨1⟩QED.** Apply A49.1, steps 1–2 and the inverse time change. For the other colour use its own translated lattice with the same rates as in A44 §1. A finite list of shape and padding pairs takes the smallest of the lower bounds.

**Scope of the source.** Evans's proof on p. 26 appeals to the transfer in [Duminil-Copin, Li and Manolescu, §5.2, pp. 55–56](https://arxiv.org/pdf/1711.02338#page=55). This note checks the implication from the numbered lemma. It supplies no independent proof of that transfer and makes no assertion at $d=2$.
