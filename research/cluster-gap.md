# A gap for periodic neutral clusters

*15 December 2026. W51. Argument by GPT-6.3 Astra, developed and written by Sol and checked at integration by GPT-6.3 Astra. See the [review record](reviews/cluster-gap.md).*

**Question.** Can a local penalty on a single occupied species select $q$ cyclic cluster patterns with a uniform gap? Is there a four-particle choice for half-$E_8$?

**Answer in brief.** A norm-one invariant $\beta\colon1\to B^q$ suffices if a shifted copy has strictly subunit overlap with two consecutive copies in the sense of (1). For long words, one fixed projector and all its cyclic translates give a uniform gap. The neutral kernel has one vector for each cyclic pattern when the length is divisible by $q$, and is zero otherwise. For $B=x$ in half-$E_8$, the four-particle invariants orthogonal to the two cup pairings form a line satisfying (1).

## 1. Input and result

Work in a strict unitary fusion category with the standard spherical duals of [A1](annulus-lattice.md). Let $B$ be simple and noninvertible, $B^r=B^{\otimes r}$, and $q\ge2$ even. Choose $\beta\colon1\to B^q$ with $\beta^*\beta=1$ and assume
$$\rho:=\max_{0<a<q}\left\|(1_{B^a}\otimes\beta^*\otimes1_{B^{q-a}})(\beta\otimes\beta)\right\|<1. \tag{1}$$
Take all residues in $\{0,\ldots,q-1\}$. For length $\ell\ge 2q$ and left residue $s$ let $t=[\ell-s]_q$ and define the isometry
$$v_s^\ell=1_{B^s}\otimes\beta^{\otimes(\ell-s-t)/q}\otimes1_{B^t}\colon B^s\otimes B^t\longrightarrow B^\ell.$$
Write $\Pi_\ell=\bigvee_s v_s^\ell v_s^{\ell *}$ and $Q_\ell=1-\Pi_\ell$ in $\operatorname{End}(B^\ell)$. This join is the support projection of the sum. Tensoring with identities and representing by postcomposition on $M_p=\operatorname{Hom}(1,B^p)$ preserve these joins, by finite-dimensional functional calculus. Write $C_p=L_B^{-1}$ for the right cyclic bend on $M_p$. By A1 it is unitary and $C_p^p=1$. An operator on a cyclic arc at offset $r$ is the first-arc operator conjugated by $C_p^r$. Off the seam this is ordinary postcomposition.

**W51.** Choose any integer $N\ge1$ with $(q-1)\rho^N\le 1/100$ and set $b=(2N+3)q$, $L=2b+2$ and $p_0=b(b-1)$. For every $p\ge p_0$, the cyclic sum
$$T_p=\sum_{r=0}^{p-1} C_p^r(Q_L\otimes1_{B^{p-L}})C_p^{-r}$$
satisfies $T_p\ge\tfrac34(1-P_p)$, where $P_p$ is its kernel projection. The kernel vanishes unless $q\mid p$. If $p=qh$, an independent spanning family is
$$w_{p,j}=C_p^j\beta^{\otimes h},\qquad j\in\mathbb Z/q\mathbb Z.$$
The bend shifts this family cyclically, and the off-diagonal inner products are bounded in modulus by $\rho^{\lfloor (p/q-3)/2\rfloor}$. The same kernel and lower bound hold for the sum of pair penalties over the cyclic neighbours of any partition into blocks of lengths $b,b+1$. Such a partition exists because, writing $p=mb+r$ with $0\le r<b$, one has $m\ge b-1\ge r$ and can take $r$ of the longer blocks.

## 2. Separating the patterns

For $\ell\ge(2n+3)q$ and $s\ne s'$, test the $n$ clusters of the $s$-pattern starting at offsets $s+(2i-1)q$, $1\le i\le n$, with $\beta\beta^*$. Each test acts inside two consecutive full clusters of the $s'$-pattern. The first of the two starts $a=[s-s']_q\in\{1,\ldots,q-1\}$ legs before the test. Its start is at least $s'$ and the last pair ends by $\ell-(q-1)$ since its end offset is $s+(2n-1)q-a+2q$. The pairs are disjoint because their starts are $2q$ apart. The product projection $D$ fixes $v_s^\ell$, and $Dv_{s'}^\ell$ factors over those pairs, each factor consisting of the contraction in (1) followed by the isometry reinserting the tested $\beta$. The tensor norm bound therefore gives
$$\|v_s^{\ell *}v_{s'}^\ell\|\le\|Dv_{s'}^\ell\|\le\rho^n. \tag{2}$$

On a block of length $\ell\in\{b,b+1\}$ collect the $v_s^\ell$ as columns of $V$ from the direct sum of their domains. The Gram matrix satisfies $\|V^*V-1\|\le(q-1)\rho^N=:\eta$ by (2) and the matrix row-sum bound. The columns $\widehat v_s^\ell$ of $\widehat V=V(V^*V)^{-1/2}$ are isometries with orthogonal ranges. The invertible block operator
$$S_\ell=1+\widehat V\big((V^*V)^{1/2}-1\big)\widehat V^*$$
takes $\widehat v_s^\ell$ to $v_s^\ell$ and satisfies $\|S_\ell-1\|\le\eta$ by functional calculus.

## 3. Joining the blocks

Index blocks cyclically. For a pair of blocks of lengths $\ell_i,\ell_{i+1}$, a phase $s_i$ fixes $t_i=[\ell_i-s_i]_q$ and the next phase $s_{i+1}=[-t_i]_q=[s_i-\ell_i]_q$. Let $J_i=\beta\colon1\to B^{t_i}\otimes B^{s_{i+1}}$ if $t_i>0$, and $J_i=1_1$ otherwise. In the cut beginning at block $i$, the pattern on the pair is exactly
$$v_{s_i}^{\ell_i+\ell_{i+1}}=(v_{s_i}^{\ell_i}\otimes v_{s_{i+1}}^{\ell_{i+1}})(1_{B^{s_i}}\otimes J_i\otimes1_{B^{t_{i+1}}}). \tag{3}$$
The residue counts leave precisely the joint cluster, if present, between the two block interiors. Replacing the two $v$'s in (3) by $\widehat v$'s yields isometries with orthogonal ranges as $s_i$ varies. Let $G_i$ be the sum of their range projections on the pair, transported to the cyclic arc, and let $\Pi^{(i)}$ denote the transported pair projection $\Pi_{\ell_i+\ell_{i+1}}$. Both are projections on $M_p$.

On a common block, the two neighbouring $G_i$ preserve the mutually orthogonal ranges of each $\widehat v_s^\ell$, and vanish on their joint complement. For a fixed pattern on that block, one projection acts on its left free legs and the other on its right free legs. In the coordinates supplied by $\widehat v_s^\ell$, these are disjoint tensor factors and commute by interchange. This proves commutation for neighbours. Disjoint pairs commute by tensor locality. These arguments apply after moving the cut by whole blocks so the pairs under consideration avoid the seam. A1.2–3 intertwines the block factors under that rotation. In particular the single invertible $S=\bigotimes_i S_{\ell_i}$ acting by postcomposition on $M_p$ obeys
$$\operatorname{ran}\Pi^{(i)}=S\operatorname{ran}G_i\qquad\text{for every }i.$$
In each cut this follows from (3), since the factors of $S$ outside the pair act on its complement, and A1 cyclically permutes the factors of $S$ on changing the cut. The kernel of the sum of pair penalties $H=\sum_i(1-\Pi^{(i)})$ is thus $S(\bigcap_i\operatorname{ran}G_i)$.

The fixed space of the commuting $G_i$ decomposes by the orthogonal block patterns. Every block belongs to a constrained pair, so the component orthogonal to all its patterns vanishes. In each assignment the congruence in (3) fixes every index from $s_1$, and consistency at the last join requires $[s_1-p]_q=s_1$. For a consistent assignment, let $U=\bigotimes_i\widehat v_{s_i}^{\ell_i}$. In the cut before block 1, each interior joint projects onto the line of $J_i$ on its free legs. These tensor factors are disjoint. The interior constraints therefore leave exactly
$$U(1_{B^{s_1}}\otimes J_1\otimes\cdots\otimes J_{m-1}\otimes1_{B^{t_m}})f,
\qquad f\in\operatorname{Hom}(1,B^{s_1}\otimes B^{t_m}). \tag{4}$$
For the wrap constraint rotate block $m$ to the front by $C_p^{\ell_m}$. Naturality for the morphisms $\widehat v_{s_i}^{\ell_i}$ induces on the free word the right bend of $B^{s_m}\otimes B^{t_m}$. The wrap cap now follows the leading $s_m$ free legs. Bending those leading legs back to the end by A1.3 leaves the right bend of $B^{t_m}$ alone and puts the wrap cap first. By naturality for $J_1\otimes\cdots\otimes J_{m-1}$ the free-word vector from (4) becomes
$$\big(L_{B^{t_m}}^{-1}f\big)\otimes J_1\otimes\cdots\otimes J_{m-1},\qquad
L_{B^{t_m}}^{-1}f\in\operatorname{Hom}(1,B^{t_m}\otimes B^{s_1}).$$
For $t_m>0$ one has $t_m+s_1=q$, so the last constraint on the remaining Frobenius reciprocity space $\operatorname{Hom}(1,B^{t_m}\otimes B^{s_1})$ is postcomposition with the rank-one projector $\beta\beta^*$. The line of allowed $f$ is spanned by $C_q^{s_1}\beta$ since $C_q^q=1$. For $t_m=0$ also $s_1=0$, so $f\in\operatorname{Hom}(1,1)=\mathbb C$ and the last constraint is the identity.

Under $S$ the vector (4) for a nonzero phase $s_1=s$ becomes $(1_{B^s}\otimes\beta^{\otimes(h-1)}\otimes1_{B^{q-s}})C_q^s\beta$. This equals $C_p^s\beta^{\otimes h}$ by naturality of the right bend on the last $s$ legs of the last cluster. Phase zero gives $\beta^{\otimes h}$. Moving the last whole cluster to the front gives $C_p^q\beta^{\otimes h}=\beta^{\otimes h}$ by naturality for $\beta\colon1\to B^q$. Distinct phases came from orthogonal summands before the invertible $S$. Their overlap estimate follows from (2) because $w_{p,s}$ factors through $v_s^p$ with a norm-one free-end vector.

## 4. Gap and one fixed window

Write $Q_i=1-\Pi^{(i)}$. For neighbours, choose a cut exposing their three consecutive blocks. The corresponding product of three block operators takes the two $G_i$ ranges and their join to the two $\Pi^{(i)}$ ranges and their join. Its distance to the identity is at most $d_0=(1+\eta)^3-1<1/25$. The orthogonal projections onto a range and onto its image under such an invertible differ in norm by at most $\delta=d_0/(1-d_0)$ ([W28](dimer-gap.md) §3 Step 1(b)). Thus each pair of corresponding projections, and the two corresponding join projections, differs by at most $\delta$. Taking complements and using the commutation of the two model projections gives
$$\|Q_iQ_{i+1}-Q_i\wedge Q_{i+1}\|\le3\delta<1/8.$$
The estimate holds across the seam by unitary conjugation. With $R=Q_i\wedge Q_{i+1}$, the adverse part of the mixed quadratic form comes from $(Q_i-R)(Q_{i+1}-R)$. Cauchy–Schwarz bounds the anticommutator below by $-3\delta(Q_i+Q_{i+1})$, as in [W28](dimer-gap.md) §3 Step 8. Non-neighbours are disjoint and their product is positive. Each pair meets two neighbours, so $H^2\ge(1-6\delta)H\ge\tfrac34H$.

A length-$L$ window starting at a block contains that block and its successor. Each pattern on the window factors on the prefix pair by leaving free right legs where the pair ends inside a cluster. This restriction uses the pattern itself and also holds when the omitted suffix is shorter than one cluster. Therefore the window penalty dominates the pair penalty in the cut beginning at that block. The starts are distinct modulo $p$ and $L<p$, so $T_p\ge H$. When $q\mid p$, the first window accepts each $w_{p,s}$ by the same restriction of its pattern. Cyclic invariance of their span gives the same for every window. Hence $T_p$ and $H$ have the same kernel and $T_p\ge\tfrac34(1-P_p)$. This supplies (G) of [W30](hopping-gap.md#1-setting) for the single projector $Q_L$, with $P_p=0$ below $p_0$ in its full-ring convention.

## 5. The four-particle line of half-$E_8$

For $B=x$, the fusion rule $x^2=1+x+y$ and self-duality give $\dim\operatorname{Hom}(1,x^4)=\dim\operatorname{End}(x^2)=3$ ([H1](half-e8.md#2-fusion-ring)). Let $\omega\colon1\to x^2$ be a normalised cup. The two planar pairings are $\omega\otimes\omega$ and $(1_x\otimes\omega\otimes1_x)\omega$. The snake relation gives overlap of modulus $d_x^{-1}<1$, so their orthogonal complement is a canonical line. Each of the three adjacent caps into $\operatorname{Hom}(1,x^2)=\mathbb C\omega$ has adjoint sending $\omega$ to one of the two pairings. Thus the complement is exactly the line killed by the three caps. Choose any norm-one $\beta$ on this line. Its phase leaves every $Q_\ell$ unchanged.

To bound (1), put $A=B^a$ and $D=B^{q-a}$. The standard bends give $\beta=(1_A\otimes F)\bar R_A$ in the order $A\otimes D=B^q$ and $\beta=(G\otimes1_A)R_A$ in the order $D\otimes A=B^q$, with $F,G\colon\bar A\to D$. The categorical partial traces of $\beta\beta^*$ over $A$ in the respective orders are $FF^*$ and $GG^*$ on $D$. The trace of each is 1, by the spherical partial-trace identity (P) of A1. On a simple block $c$ the categorical trace is $d_c$ times the ordinary matrix trace, so $\|F\|,\|G\|\le d_*^{-1/2}$ if the dimensions in their supports are at least $d_*$. Interchange and the defining bend for $G^*$ give
$$ (1_A\otimes\beta^*\otimes1_D)(\beta\otimes\beta)=(1_A\otimes F G^*)\beta. $$
For $a=1$ or $a=3$ the simple side of the cut is $x$, so both bends only have charge $x$ in support. For $a=2$ the only invertible summand of $x^2$ is $1$. The unit component at this cut in either order is along $\omega\otimes\omega$ and vanishes by construction. Thus $\rho\le 1/\min(d_x,d_y)<1$. In H1, $d_y>d_x>8/3$, so $3(3/8)^6<1/100$ gives one certified width $L=122$. For the ordinary cup of a self-dual simple $B$ the same test at $q=2$ gives $\rho=d_B^{-1}$ by the snake relation. In Fibonacci, $B^2=1+B$ gives a two-dimensional four-particle invariant space already exhausted by the two cup pairings. The cup remains an available choice in half-$E_8$ as well.

## References

- [A1](annulus-lattice.md#2-results), items 1–4 and the standard dual and trace identities in §1. [W11](hopping.md#3-proofs), Step 1 for naturality of the bend with arbitrary morphisms.
- [W28](dimer-gap.md#3-proofs), Steps 1(b), 7 and 8 for projection comparison and the gap argument. [W30](hopping-gap.md#1-setting), hypothesis (G).
- [H1](half-e8.md#2-fusion-ring), the fusion table and dimensions.

## Open

For half-$E_8$ the [short-window proof](cluster-range.md) reduces the width to seven. Whether a different rule on partial clusters can do better is open. The invariant line distinguishes a possible local Hamiltonian. This study concerns its occupied neutral words and leaves the finite-density continuum dynamics and the continuum sectors to further arguments.

## Diagnostics

No numerical estimates or finite-size extrapolations were used. The four-particle test uses only dimensions, the two cup pairings and categorical partial traces.
