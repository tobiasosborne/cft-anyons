# Can the direct prescription handle every associator on a finite group?

*19 December 2026. PR55, by GPT-6.3 Astra. [Review](../reviews/reconstruction/twisted-descent.md).*

Take a finite group $G$ of order $N>1$ and a normalised unitary three-cocycle $\omega$. We give a finite group covering $G$ on which the associator becomes a coboundary. This lets us use a fixed spin interaction upstairs. [PR54](dominant-descent.md) then controls the **full** word algebra downstairs, including matrices mixing different lifts of the same grade. Nothing in the prescription uses a continuum Hamiltonian.

## 1. An explicit finite cover

**Inputs.** In $\mathrm{Vec}_G^\omega$ use $\omega(g,h,k)$ as the associator from $(gh)k$ to $g(hk)$. Thus it is one if any argument is the identity and
$$
 \omega(g,h,k)\omega(xg,h,k)^{-1}\omega(x,gh,k)
                         \omega(x,g,hk)^{-1}\omega(x,g,h)=1.           \tag{1}
$$
For an abelian multiplicative coefficient group with left action write
$$
 (\delta v)(g,h)=(g\cdot v(h))v(gh)^{-1}v(g),\qquad
 (\delta t)(g,h,k)=(g\cdot t(h,k))t(gh,k)^{-1}t(g,hk)t(g,h)^{-1}.
$$
Phases carry the trivial action unless specified otherwise.

**Output PR55.1.** There is an explicit finite group $H$ of order $N^N$, a surjection $\pi:H\to G$ with abelian kernel and a normalised unitary two-cochain $\beta$ on $H$ with
$$
                         \delta\beta=\pi^*\omega .                   \tag{2}
$$

**⟨1⟩1.** We can write $\omega=\alpha\,\delta u$ with $u$ normalised and $\alpha$ a normalised three-cocycle in the group $A=\mu_N$ of $N$th roots of unity.

**Proof.** Multiply (1) over $x\in G$. For $w(g,h)=\prod_x\omega(x,g,h)$ the result is $\omega^N=\delta w$. Choose an $N$th root $u(g,h)$ of each entry, one on the normalised pairs. Then $\alpha=\omega/(\delta u)$ has $N$th power one, and obeys (1) since substituting $\delta u$ into (1) cancels every factor.

**⟨1⟩2.** Let $B=A^G$ with $(g\cdot f)(x)=f(xg)$, embed $A$ as the constant functions, and set $M=B/A$. For
$$
               t(g,h)(x)=\alpha(x,g,h)
$$
the class $c(g,h)=[t(g,h)]\in M$ is a normalised two-cocycle.

**Proof.** Right multiplication of the argument makes this a left action. Evaluating $\delta t$ at $x$ gives $\alpha(g,h,k)$ by (1) for $\alpha$. This is constant in $x$, so $\delta c=1$. Normalisation follows from that of $\alpha$.

**⟨1⟩3.** Make $H=M\times G$ with product
$$
      (m,g)(m',h)=\big(m(g\cdot m')c(g,h),gh\big).
$$
It is a finite group of the indicated order, and $\pi$ is projection onto $G$.

**Proof.** Associativity is exactly $c(g,h)c(gh,k)=(g\cdot c(h,k))c(g,hk)$ from step 2. The pair of identities is the unit by normalisation. Both translations by a fixed element are bijections, solving first for the group coordinate, then for the abelian one. The kernel is $M$ and $|H|=N\,N^{N-1}$.

**⟨1⟩4.** Use the $H$ action through $\pi$ on $B,M$. Lift the function $(m,g)\mapsto m$ to $v:H\to B$ by taking the representative with value one at $1_G$. Then $\pi^*t\,\delta v$ takes values in $A$.

**Proof.** In $M$ the coboundary of the first-coordinate function on $H$ is $(\pi^*c)^{-1}$ by the product in step 3. Thus the product in $B$ has trivial class. Our choice has $v(1_H)=1$.

**⟨1⟩QED.** Take $\beta=(\pi^*t\,\delta v)\,\pi^*u$, reading the first factor as a scalar by step 4. In $B$ one has $\delta(\delta v)=1$ by substitution using the left action. Since the action on the constant functions is trivial, steps 1–2 now give (2). All factors are normalised.

## 2. The interaction

**Inputs.** Use $G,\omega$ as above. Use any finite $H$, $\pi$, $\beta$ satisfying (2) with $\pi$ onto and $\beta$ normalised, for instance §1. Use [PR52 §§1–3](group-transport.md) on the **untwisted** graded category of $H$, including the crossing input of [PR43 §3](annular-preparation.md#3-a-check-on-critical-spin-rings) at $d=\sqrt2$ under [A49.2](../crossing-source.md). Choose $m$ bits with a faithful signed permutation action of $H$, for instance $m=|H|$ coordinates permuted by the left regular action. Denote the graded site and three-cell density of PR52 by $V,h$ and the common grade multiplicity by $r$. Use [PR54 §§1–3](dominant-descent.md) for descent.

**Output PR55.2.** Every $\mathrm{Vec}_G^\omega$ above admits a direct prescription with range three on all sufficiently large even rings. The site has $r|\ker\pi|$ copies of every grade. The four [PR1 tests](principle.md#2-a-criterion-for-any-unitary-input) hold with the same subtraction and speed $4\pi$ in all labels. The two ray charges are $m/2$ each. The same existence assertion holds in any nontrivial unitary fusion category given with the compatible Morita context of [PR44 §1](annular-controls.md#1-recutting-across-the-two-corners) from this pointed category.

**⟨1⟩1.** Define $J:\mathrm{Vec}_H\to\mathrm{Vec}_G^\omega$ by collecting homogeneous summands over each fibre of $\pi$. Use the given matrices on the summands. Take the tensorator $J_2(a,b):Ja\otimes Jb\to J(ab)$ on simple pairs to be $\beta(a,b)^{-1}$ and the unit map to be identity. This is a dominant unitary tensor functor.

**Proof.** Collection is compatible with composition and adjoints. On simple triples the coherence equation is
$$
 J_2(a,b)J_2(ab,c)=
 \omega(\pi a,\pi b,\pi c)J_2(b,c)J_2(a,bc),
$$
which is (2) with the indicated inverse. Normalisation gives both unit diagrams. The tensor maps on direct sums use the canonical rearrangement of the paired summands and these scalar unitaries, proving coherence and naturality in general. Surjectivity of $\pi$ supplies every simple.

**⟨1⟩2.** On $Y=JV$ the density is the following fixed matrix in the left bracketing:
$$
           h'=U^* J(h) U,\qquad
 U=J_2(V\otimes V,V)(J_2(V,V)\otimes1_Y).
$$
It satisfies all four tests.

**Proof.** Step 1 gives the stated multiplicity and $U:(Y\otimes Y)\otimes Y\to J((V\otimes V)\otimes V)$. Apply PR52.3 to $V,h$ and PR54.3 to $J$. In particular vacuum and band compressions use the new puncture spaces and PR54 (3) for arbitrary matrices in the enlarged grade blocks. No nonidentity charge shift or extra time normalisation is introduced.

**⟨1⟩3.** Every nontrivial unitary pointed fusion category can be used as the target of step 2.

**Proof.** Its simple classes form a finite group $G$ by invertibility. Choose unitary product identifications for representatives of simple pairs, using the unit constraints at the identity. The two triple identifications differ by a scalar phase, giving the associator from left to right in these coordinates. The triangle and unit coherence give normalisation and the pentagon gives (1). Extending the identifications over multiplicities gives a unitary tensor equivalence from $\mathrm{Vec}_G^\omega$. Compose with the functor of step 1 and use PR54.3.

**⟨1⟩QED.** Apply [PR44.3](annular-controls.md#3-direct-reconstruction-on-the-new-word-chain) for the stated Morita data. Its range remains three and it has its own site. The vacuum mode vectors with their energy multipliers retain their norms by PR54.2–3 and PR44.2–3. Thus the charges follow from [PR1 §3 (7)](principle.md#3-one-positive-time-comparison) and PR52.3. Apply PR1 §2 to the target chain in each case for the two physical nets with products, actual time, sectors and oriented inclusion along joint subsequences. No claim is made that a Morita context for an arbitrary presented category has been found.

## 3. A smaller cyclic cover

**Inputs.** Let $G=\mathbb Z/N$ and $\omega_t(g,h,k)=\exp(2\pi i t\, g\lfloor(h+k)/N\rfloor/N)$ with integer $t$, using representatives $0,\ldots,N-1$. Use the analytic inputs of §2.

**Output PR55.3.** For these phases one may use $H=\mathbb Z/N^2$. At $N=2$, $t=1$ the site $2(1\oplus g)$ works for the nontrivial associator, with $g$ the nonidentity simple, no penalty space in PR52 (4), and charges $1,1$.

**⟨1⟩1.** With $\pi$ given by reduction, write a representative of $a\in H$ as $\bar a+N q(a)$ with $0\le \bar a,q(a)<N$. Then
$$
              \beta(a,b)=\exp(2\pi i t\,\bar a q(b)/N)
$$
satisfies (2).

**Proof.** We have $q(b+c)-q(b)-q(c)\equiv\lfloor(\bar b+\bar c)/N\rfloor\pmod N$. Substitute in the two-cochain coboundary, using $\overline{a+b}\equiv\bar a+\bar b\pmod N$. This proves (2). It also verifies (1) for $\omega_t$, since it holds after surjective pullback by cancellation. Normalisation is immediate.

**⟨1⟩2.** For $N=2$, $t=1$, the normalised cocycle is not a coboundary on $G$, and $H$ acts simply transitively on the two-bit cube.

**Proof.** At the triple of nonidentity elements the value is $-1$. Every normalised two-cochain coboundary has value one there. If a coboundary is normalised, setting any one argument to the identity in its formula forces the two-cochain values at pairs containing the identity to be the same constant, which can be divided out. For the action take the generator $(x,y)\mapsto(-y,x)$, whose four powers give a single four-cycle.

**⟨1⟩QED.** Use [PR52.4](group-transport.md#4-when-are-spare-states-unnecessary) for one copy per source grade and apply §2. The kernel has order two and $m=2$.

**Cost.** The general group and hence the local matrices supplied by §1 can be very large. An explicitly given smaller trivialising cover can be used from the outset. Neither multiplicity-free sites nor minimal charges are asserted.
