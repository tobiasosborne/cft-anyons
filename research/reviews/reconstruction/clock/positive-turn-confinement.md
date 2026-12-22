# When does a positive quarter turn confine every charge?

22 December 2026. **Author Claude Opus 5.6. Proposed supplement to PR122 §§5, 6 and 10, awaiting cross-model review.** It extends [PR122 R7](../../../reconstruction/clock/astra-followup.md#6-a-proposed-large-dimension-obstruction-to-both-branching-rules) from two specified rules to all nearest-neighbour bonds with positive turns, and records two short facts about the charged test. Repository `86b17fbd3c4426ac30833d5b305e6b9648098e28`. PR122 is read at SHA-256 `8608f67aaccaa29d382b0e50a7035fa5aef388252eaef2509b63a731fd3c68a0`, PR10 at `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba`, A24 at `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f`, PR59 at `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7`.

R7 assumes numerical budgets for hops, splittings and vacancy amplitudes. A positive turn supplies most of them. The hop and the splitting are off-diagonal blocks of a positive matrix, so they are controlled by the pair creation amplitude and by the block with four occupied legs. The variational principle bounds the pair amplitude by the bulk constant. Two numbers then decide confinement.

## 1. Statement

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category in [A1–A2](../../../annulus-lattice.md) conventions. Let $Y=0\oplus U$, where $0$ is one named copy of the unit, $U$ is symmetrically self-dual with standard cup $R$, and $Y$ generates $\mathcal C$. Write $r=i+R$ for the cup of $Y$, $d=d_U$, $D=1+d$. Put $\|X\|_2^2=\operatorname{Tr}X^*X$ with the categorical trace and write $\|X\|$ for the operator norm. Let $T_0,T_1\in\operatorname{End}(Y^2)$ satisfy
$$
 T_i=T_i^*=T_i^\vee,\qquad Q_i=S(T_i)\ge0\qquad(i=0,1),
$$
with $S$ the turn of [A24.1](../../../turned-strip.md), $S(1)=rr^*$. The uniform chain $T_0=T_1$ is included. A leg is *occupied* if it carries $U$. Assume that $T_0,T_1$ have no block with exactly one occupied leg. This is automatic when $\operatorname{Hom}(1,U)=0$, in particular for every multiplicity-free site containing the unit.

For $n\in4\mathbb N$ put $T_0$ on the links $(2j-1,2j)$ and $T_1$ on the links $(2j,2j+1)$ of the ring of $n$ sites. Write $L_{z,n}$ for the sum in the puncture $z$ and $\Lambda_{z,n}$ for its largest eigenvalue. Define

* $k_i\in\operatorname{End}(U)$ by the $0U\to0U$ block of $Q_i$. It is positive, and the pair creation block $00\to UU$ of $T_i$ is $(k_i\otimes1)R\,i^*$ up to the choice of leg carrying $k_i$. Put $\alpha=\max_i\|k_i\|$ and $\kappa=\max_i\|k_i\|_2$.
* $c=\max_i\|C_i\|_2$, with $C_i$ the $UU\to UU$ block of $T_i$.
* $g$ the largest operator norm of the four diagonal blocks $0U\to0U$, $U0\to U0$ of $T_0,T_1$, and $h$ the largest operator norm of their hops $0U\leftrightarrow U0$.
* $b$ the maximum over $i$ of the sum of the $\|\cdot\|_2$ norms of the four blocks of $T_i$ with three occupied legs.

**Output C1.** (a) There are $f\ge0$ and $K$ with $|\Lambda_{1,n}-nf|\le K/n$ for all sufficiently large $n\in4\mathbb N$.

(b) The following bounds hold without further assumption.
$$
 h\le\alpha,\qquad g\le\sqrt{2fc},\qquad b\le4\sqrt{c\,\kappa},\qquad
 \kappa\le2f+\tfrac34c+\tfrac12g .                                   \tag{1}
$$

(c) Let $0<\gamma<f$, $F\ge1$ and $s=2(\alpha+h+g)/\gamma<1$. Put
$$
 B=\frac{\kappa}{2\gamma}+\frac{2\kappa}{\gamma}\Big(\frac1{(1-s)^2}-1\Big).
$$
If
$$
 1+sF+\frac{2b}\gamma(F^2+B)+\frac{2c}\gamma(F^3+3BF)\le F,            \tag{2}
$$
then every simple $z$ of $Z(\mathcal C)$ with $\operatorname{Hom}(Fz,1)=0$ satisfies
$$
 \Lambda_{z,n}\le nf-(f-\gamma)\qquad(n\in4\mathbb N,\ n\ge8).        \tag{3}
$$

(d) If $f>0$, $\alpha\le f/200$ and $c\le10^{-4}f$, then $\Lambda_{z,n}\le nf-f/50$ for all these $z,n$.

**Output C2.** Suppose the chain passes the joint gap, the joint heat bound and (I) of PR1 on an unbounded subset of $4\mathbb N$, with the subtraction $\Lambda_{1,n}$. Then $f>0$ and
$$
 \max_i\|k_i\|>\tfrac{f}{200}\qquad\text{or}\qquad
 \max_i\|C_i\|_2>10^{-4}f .                                          \tag{4}
$$
If the second alternative fails, then $U$ contains a simple object of dimension less than $1.62\cdot10^5$ whose pair creation coefficient, meaning the norm of its block of $k_i$, exceeds $f/200$. If every simple summand of $U$ has dimension at least $1.62\cdot10^5$, then the second alternative holds.

## 2. The bounds supplied by positivity

**⟨1⟩1.** *Block rule.* If $Q_i$ has the block $x:(e_1,e_2)\to(f_1,f_2)$ with letters in $\{0,U\}$, the corresponding block of $T_i=S^{-1}(Q_i)$ maps $(f_1,e_1)$ to $(f_2,e_2)$. The turn preserves $\|\cdot\|_2$. Blocks with two occupied legs correspond to one element of $\operatorname{End}(U)$, whose two norms do not depend on the bends used.

**Proof.** $S^{-1}(x)=(r^*\otimes1)(1\otimes x\otimes1)(1\otimes r)$ pairs the first input with the first output of $x$ and the last output with the second input of $x$. Both letters are self-dual. This is PR119 C(e) ⟨1⟩2. The isometry is sphericality, since a bend through a standard cup preserves the categorical trace norm. Transposition preserves both norms on $\operatorname{End}(U)$.

**⟨1⟩2.** $Q_i=Q_i^*=Q_i^\vee$. The blocks of $Q_i$ and $T_i$ correspond as follows.

| Block of $Q_i$ | Block of $T_i$ |
|---|---|
| $00\to00$, a number $t_i\ge0$ | $00\to00$ |
| $0U\to0U$ and $U0\to U0$, equal to $k_i\ge0$ and a transpose of it | $00\to UU$ and $UU\to00$ |
| $0U\leftrightarrow U0$ | hops |
| $00\leftrightarrow UU$ | diagonal blocks $U0\to U0$, $0U\to0U$ |
| $0U,U0\leftrightarrow UU$ | blocks with three occupied legs |
| $UU\to UU$ | $UU\to UU$ |

**Proof.** The table is ⟨1⟩1. For the symmetry, $S(T^*)=S^{-1}(T)^*$ and $S^2(T)=T^\vee$ give $Q^*=S(T)^*=S^{-1}(T^*)=S^{-1}(T)=S(S^{-2}T)=S(T^\vee)=Q$, and $S$ commutes with $\vee=S^2$. The blocks $00\to UU$ and $UU\to00$ of $T_i$ are adjoint to each other, so the two diagonal blocks in the second row have the same norms.

**⟨1⟩3.** (a) holds.

> **⟨2⟩1.** With $P=rr^*/D$ write $Q_0=\mathsf K+\mathsf Z$, $\mathsf K=(1-P)Q_0(1-P)$. Then $S^{-1}(\mathsf Z)=e\otimes1+1\otimes e^\vee$ with $e=e^*\in\operatorname{End}(Y)$.
>
> **Proof.** $\mathsf Z=|r\rangle\langle w|+|w\rangle\langle r|$ with $w=D^{-1}Q_0r-\tfrac12D^{-2}(r^*Q_0r)r=(a\otimes1)r$ for some $a\in\operatorname{End}(Y)$. The inverse turn of $rr^*$ is $1$. An endomorphism on one leg of a cup or cap becomes a one-site endomorphism, by one zigzag. So $S^{-1}(\mathsf Z)=x\otimes1+1\otimes y$. Since $r$ is symmetric, $P^\vee=P$ and $\mathsf Z=\mathsf Z^*=\mathsf Z^\vee$, so $E=S^{-1}(\mathsf Z)$ satisfies $E=E^*=E^\vee$ as in ⟨1⟩2. Averaging $E$ with $E^\vee$ gives $E=e\otimes1+1\otimes e^\vee$ with $e=\frac12(x+y^\vee)$. Averaging with $E^*$ makes $e$ Hermitian.
>
> **⟨2⟩2.** Put $\mathsf A=T_0-e\otimes1-1\otimes e^\vee$ and $\mathsf B=T_1+e^\vee\otimes1+1\otimes e$. The alternating sum of $\mathsf A,\mathsf B$ equals $L_{z,n}$ in every puncture, and $S(\mathsf A)\ge0$, $S(\mathsf A)r=0$, $S(\mathsf B)=S(\mathsf B)^*$.
>
> **Proof.** An odd site is the first site of a $T_0$ link and the second of a $T_1$ link. An even site is the second of a $T_0$ link and the first of a $T_1$ link. So the one-site terms cancel, and one-site endomorphisms act on the ring without reference to a link. $S(\mathsf A)=\mathsf K$. Also $\mathsf B=\mathsf B^*=\mathsf B^\vee$.
>
> **⟨2⟩QED.** These are the hypotheses (R) of PR10 with strand $Y$ and cells $Y^2$, which contain the unit and generate $\mathcal C$. An even number $n/2$ of cells is $n\in4\mathbb N$. PR10 T-B (3) gives $f$ after dividing the density by two. For $f\ge0$ use the vacant word, which lies in $\operatorname{Hom}(1,Y^n)$ and has expectation $\frac n2(t_0+t_1)\ge0$.

**⟨1⟩4.** (b) holds.

> **⟨2⟩1.** $h\le\alpha$.
>
> **Proof.** The hop is the off-diagonal block of the positive matrix $Q_i$ between $0U$ and $U0$. Its norm is at most $\|k_i\|^{1/2}\|k_i'\|^{1/2}$ with $k_i'$ the block on $U0$, and $\|k_i'\|=\|k_i\|$.
>
> **⟨2⟩2.** $t_i\le2f$ and $g\le\sqrt{2fc}$.
>
> **Proof.** The vacant word gives $\frac12(t_0+t_1)\le f$, and both numbers are nonnegative. The block $00\to UU$ of $Q_i$ is a vector $(x\otimes1)R$ with $\|x\|\le\|x\|_2=\|(x\otimes1)R\|$, because simple dimensions are at least one. Positivity on $00\oplus UU$ gives $\|x\|_2^2\le t_i\|q_i\|$, where $q_i$ is the $UU$ block of $Q_i$. By ⟨1⟩1, $\|q_i\|\le\|q_i\|_2=\|C_i\|_2\le c$. The other diagonal block of $T_i$ is a transpose of the first, since $T_i=T_i^\vee$.
>
> **⟨2⟩3.** $b\le4\sqrt{c\kappa}$.
>
> **Proof.** Each of the four blocks of $T_i$ with three occupied legs is the turn of a block of $Q_i$ between $0U$ or $U0$ and $UU$, or of its adjoint. Such a block is $q_i^{1/2}Vk^{1/2}$ with $\|V\|\le1$ and $k\in\{k_i,k_i'\}$. Hölder's inequality for the categorical trace gives the norm bound $\|q_i^{1/2}\|_4\|k^{1/2}\|_4=(\|q_i\|_2\|k\|_2)^{1/2}\le\sqrt{c\kappa}$.
>
> **⟨2⟩4.** $\kappa\le2f+\frac34c+\frac12g$.
>
> **Proof.** Fix $i$ with $k_i\ne0$. Let $v=(k_i\otimes1)R/\|k_i\|_2$, a unit vector in $\operatorname{Hom}(1,UU)$, with $k_i$ on the leg for which $\|k_i\|_2v$ is the creation amplitude. Take the product of $(i+v)/\sqrt2$ over the $n/2$ links of parity $i$. It lies in the unit puncture. On its own link each factor has $T_i$ expectation $\frac12t_i+\|k_i\|_2+\frac12\langle v,C_iv\rangle\ge\|k_i\|_2-\frac c2$. On a link of the other parity the reduced state is a product of two one-site states. Each is diagonal in occupation, because the partner site has the same occupation and distinct occupations are orthogonal, and each has probability $\frac12$ of being occupied. So the expectation of $T_{1-i}$ is at least $\frac14t_{1-i}-\frac g2-\frac c4$. Hence $\frac n2(\|k_i\|_2-\frac34c-\frac12g)\le\Lambda_{1,n}\le nf+K/n$. Divide by $n/2$ and let $n\to\infty$.
>
> **⟨2⟩QED.** Combine the four substeps.

## 3. The expansion

This section repeats PR122 §§6.2–6.4 with two changes. A sixth type of event, the diagonal block on $0U$ or $U0$, is allowed. The dimension factor of a returning path is absorbed into one of its turns. The imported steps are R7a, R7b and R7c ⟨1⟩1–3. Their proofs use $T_i^\vee=T_i$, $Q_i\ge0$ and (a), and not the numerical constants of PR122 §6.1.

**⟨1⟩5.** For every $T>0$, $z$ with $\operatorname{Hom}(Fz,1)=0$ and unit vectors in $K_{z,n}$, the matrix element of $e^{TL_{z,n}}$ is at most $C(n,z)e^{nfT}$ times the sum over nonempty collections of marked spanning components of
$$
 e^{-f\mathscr L}\ \prod_{\rm turns}\alpha\ \prod_{\rm hops}h\ \prod_{\rm diagonal}g\ \prod_{\rm trivalent}b\ \prod_{\rm four\text{-}leg}c\ \prod_{\rm returning\ paths}\varrho ,      \tag{5}
$$
integrated over the event times. A returning path is a path of bivalent events (turns, hops and diagonal events) that starts and ends at the same interior vertex of degree three or four. Its factor $\varrho$ means that $\alpha$ is replaced by $\kappa$ at the first turn along the path in a fixed direction. The constant $C(n,z)$ does not depend on $T$.

> **⟨2⟩1.** R7c ⟨1⟩1–3 hold with the diagonal events included.
>
> **Proof.** A diagonal event on a marked strand is a coupon with one occupied input and one occupied output on the same site, and it needs the neighbouring site vacant. So it belongs to the component of that strand, and every bond touching a marked site still produces only events of that component. The rule of R7c ⟨1⟩2 ⟨2⟩1 therefore stays the same. At the event the adjoining open interval receives the projection onto $0$ at its end site, which has norm one. The separating curve of R7c ⟨1⟩1 ⟨2⟩1 avoids occupied strands and is not affected.
>
> **⟨2⟩2.** Along a chain of bivalent events the operators in $\operatorname{End}(U)$ multiply, after the zigzags, to one $x\in\operatorname{End}(U)$. Joining two consecutive legs of one tensor $V$ through this chain gives a tensor of norm at most $\|x\|_2\|V\|_2$. If the chain contains a turn with amplitude $k$, then $\|x\|_2\le\|k\|_2\prod\|\cdot\|$ over the other events.
>
> **Proof.** The first assertion is the zigzag argument of R7c ⟨1⟩4. The closing map is $R^*(x\otimes1)$ or its adjoint up to a transpose, and $\|R^*(x\otimes1)\|^2=\operatorname{Tr}xx^*$. For the last use $\|x_1kx_2\|_2\le\|x_1\|\|k\|_2\|x_2\|$ and the invariance of both norms under transposition.
>
> **⟨2⟩3.** A returning path contains a turn.
>
> **Proof.** Both its ends are at the same event time. Its vertical segments have positive length almost everywhere, and hops and diagonal events preserve the direction of time along the path.
>
> **⟨2⟩QED.** Contract the residual graph as in R7b. That argument contracts empty monogons one at a time and creates no new ones, so each returning path is closed exactly once. Use ⟨2⟩2 there in place of the cap of norm $\sqrt{d}$. Chains between distinct vertices, or ending at a time boundary, cost the product of the operator norms. Chains with both ends on one boundary tensor cost at most a further $\sqrt d$ each, at most $2n$ times, which is absorbed in $C(n,z)$.

**⟨1⟩6.** Under (2) the sum in ⟨1⟩5, without the prefactor $C(n,z)e^{nfT}$, is at most $(1+F)^ne^{-(f-\gamma)T}$.

> **⟨2⟩1.** Every collection has $\mathscr L\ge T$. So one may extract $e^{-(f-\gamma)T}$ and keep $e^{-\gamma\mathscr L}$.
>
> **Proof.** It contains a path joining the two time boundaries.
>
> **⟨2⟩2.** The total weight of returning paths between two specified legs of one vertex is at most $B$.
>
> **Proof.** A single event must be a turn, by ⟨1⟩5 ⟨2⟩3. The two legs are then on neighbouring sites and point in the same time direction, the link of the turn is determined, and both vertical segments have the same length. This gives $\kappa\int_0^\infty e^{-2\gamma u}du=\kappa/2\gamma$. For $l\ge2$ events follow the path from one leg. At each event there are two choices of link. On each link the event is a turn, a hop or a diagonal event, and the direction of travel fixes which entry of the bond is used. The preceding vertical length costs at most $1/\gamma$. The last segment costs at most one. If the first turn is the event number $p$, the weight is at most $s^{p-1}(2\kappa/\gamma)s^{l-p}$. The sum over $1\le p\le l$ and $l\ge2$ is $\frac{2\kappa}\gamma\sum_{l\ge2}l\,s^{l-1}=\frac{2\kappa}\gamma\big((1-s)^{-2}-1\big)$.
>
> **⟨2⟩3.** The deterministic exploration of R7d ⟨1⟩3, started from $q$ marked sites on the lower boundary, has total weight at most $F^q$.
>
> **Proof.** The exploration and its induction are unchanged. A pending tip either stops, at cost at most one, or meets a new event after a vertical length costing at most $1/\gamma$, on one of two links. A bivalent event then costs $\alpha+h+g$ and leaves one tip. An event of degree three costs $b$ and leaves two tips or one returning path. An event of degree four costs $c$ and leaves three tips, or one tip and one returning path in one of three positions. The induction closes by (2).
>
> **⟨2⟩QED.** Sum $F^q$ over the subsets of the $n$ lower sites.

**⟨1⟩7.** (c) holds.

**Proof.** By ⟨1⟩5–6 the norm of $e^{TL_{z,n}}$ is at most $C(n,z)(1+F)^ne^{T(nf-f+\gamma)}$. On a nonzero puncture it equals $e^{T\Lambda_{z,n}}$. Take logarithms, divide by $T$ and let $T\to\infty$ at fixed $n,z$.

**⟨1⟩8.** (d) holds.

**Proof.** Divide $T_0,T_1$ by $f$, so $f=1$. By (1), $g\le\sqrt{2\cdot10^{-4}}<0.01415$, then $\kappa<2.0072$, $h\le\alpha\le0.005$ and $b\le4\sqrt{2.0072\cdot10^{-4}}<0.05668$. Take $\gamma=0.98$ and $F=2$. Then $s<0.0493$ and $(1-s)^{-2}-1<0.1065$, so $B<1.0241+0.4363<1.461$. The left side of (2) is less than
$$
 1+0.0986+\frac{0.11336}{0.98}\,(4+1.461)+\frac{2\cdot10^{-4}}{0.98}\,(8+6\cdot1.461)<1.74<2 .
$$
The left side of (2) increases with each of $\alpha,h,g,b,c,\kappa$, so the bounds suffice. Apply (c).

**⟨1⟩9.** C2 holds.

> **⟨2⟩1.** Some simple $z$ has $\operatorname{Hom}(Fz,1)=0$, and it occurs in the ring for large $n$.
>
> **Proof.** This is the input used in R7e. A nonzero map $Fz\to1$ forces twist one by A1 item 4. If all twists were one the double braiding of $Z(\mathcal C)$ would be trivial and the matrix $C$ of [L90.1](../../../coherent-loops.md) would have rank one, but it is unitary of size at least two. This is step ⟨1⟩5 of the proof of [PR118 Theorem 3](../../../reconstruction/clock/neon.md), accepted in PR122 §1. The puncture occurs because $Y$ generates and contains the unit.
>
> **⟨2⟩2.** $f>0$.
>
> **Proof.** Suppose $f=0$. Then $t_i=0$ and $g=0$ by ⟨1⟩4 ⟨2⟩2. Repeat ⟨1⟩4 ⟨2⟩4 with the factors $\sqrt{1-\epsilon}\,i+\sqrt\epsilon\,v$. The expectation per dimer is $2\sqrt{\epsilon(1-\epsilon)}\,\|k_i\|_2-O(\epsilon)$ and is at most $2K/n^2$, so $k_i=0$. Positivity then kills every block of $Q_i$ except $UU\to UU$, and $T_i=C_i$ acts only on two adjacent occupied sites. The ring words with exactly two occupied sites, not adjacent, contain the vector $R/\sqrt d$ on these sites. They give at least $n(n-3)/2$ orthonormal vectors in the unit puncture annihilated by $L_{1,n}$. Since $\Lambda_{1,n}\le K/n$, their scaled energies are at most $K$. The heat trace at a fixed time is then unbounded, a contradiction.
>
> **⟨2⟩3.** (4) holds.
>
> **Proof.** Otherwise (d) gives $\Lambda_{1,n}-\Lambda_{z,n}\ge f/50-K/n$ for the $z$ of ⟨2⟩1. The scaled bottom of that puncture diverges on every unbounded set of sizes. PR59.3 bounds it under the joint gap, heat growth and (I). This is a contradiction.
>
> **⟨2⟩QED.** Suppose $c\le10^{-4}f$. Then $\|k_i\|>f/200$ for some $i$, and $\kappa<2.0072f$ by (1). Let $a$ be a simple type in $U$ on whose multiplicity space the block of $k_i$ has norm $\|k_i\|$. Then $\|k_i\|_2^2\ge d_a\|k_i\|^2$, so $d_a<(200\cdot2.0072)^2<1.62\cdot10^5$. The last sentence of C2 is the contrapositive.

**⟨1⟩QED.** ⟨1⟩3, ⟨1⟩4, ⟨1⟩7 and ⟨1⟩8 prove C1. ⟨1⟩9 proves C2.

## 4. What this does and does not say

* **It is a statement about bonds.** It does not exclude any category. It covers one named vacancy, nearest neighbours in the site $Y$, and both turns positive. Other multiplicities of the vacancy need the resolved budgets of R7.
* **The normalisation is part of the hypothesis.** A scalar or a one-site term can be moved before checking positivity. The conclusion then holds for each representative with both turns positive, with its own $f,k_i,C_i$.
* **What evades it.** One route is a light species, of dimension below $1.62\cdot10^5$, with a pair creation coefficient comparable to the bulk energy. The other is a term between two occupied sites that is not small in $\|\cdot\|_2$. That norm is not normalised, so a pair projector on $UU$ has norm one and the identity on $UU$ has norm $d$. The second route is easy to take. PR119 C(e) contains the cup $r_Vr_V^*$ on two occupied sites, which has norm $d_V$.
* **An input where only the second route is open.** For $\mathcal C=\operatorname{Rep}(\mathrm{PSL}_2(p))$ with $p\ge5$ prime every nontrivial irreducible has degree at least $(p-1)/2$. For $p>3.3\cdot10^5$ every site $1\oplus U$ of C1 with $\operatorname{Hom}(1,U)=0$ has only heavy species. A nearest-neighbour chain with positive turns on such a site must then have $\|C_i\|_2>10^{-4}f$ if it passes PR1.
* **Constants.** The values $200$, $10^{-4}$ and $1.62\cdot10^5$ come from one choice of $\gamma,F$. They have not been optimised, and (2) can be checked directly with the actual budgets.

## 5. Two facts about the charged test of PR122 §§5 and 10

**Inputs.** For C3 use the inputs of R5, a time $t$ for which (R5.2) holds, and a fixed finite split $E_{m,z,n}=\sum_{p=1}^qB^{(p)}_{m,z,n}$, $m=\pm1$, with $B^{(p)*}_m=B^{(p)}_{-m}$. For C4 use a fixed finite-range interaction with heat sum $L_N$ and a translation-invariant sum $V_N$ of fixed Hermitian words on the joint space, $D_N=N(\Lambda_N-L_N)$, $D_N^{(\lambda)}=N(\Lambda_N^{(\lambda)}-L_N-\lambda V_N)$ with $\Lambda_N,\Lambda^{(\lambda)}_N$ the joint tops.

**Output C3.** For every $z\ne1$ and all large $n$ some $p$ satisfies
$$
 C_{z,n}(t;E,B^{(p)})-C_{1,n}(t;E,B^{(p)})\ \ge\ \frac{vg}{2q\sinh(tv)} .
$$

**⟨1⟩1.** The sum over $p$ of the left sides is $C_{z,n}(t;E,E)-C_{1,n}(t;E,E)$.

**Proof.** $C_{z,n}(t;E,\cdot)$ is real linear.

**⟨1⟩QED.** By (R5.2) the sum is at least $vg/(2\sinh(tv))$ for all large $n$. One of the $q$ terms is at least the average.

So a missing signal in the branch part forces a signal in the rest, and conversely. The test (R5.3) compares parts of one density and depends on how the density is split.

**Output C4.** Suppose $\pm N(V_N-v_N)\le C(D_N+1)$ for real numbers $v_N$, a constant $C$ and all large $N$. If the eigenvalue number $k$ of $D_N$, counted with multiplicity on the joint space, is at most $M_k$, then for $|\lambda|\le1/C$ the eigenvalue number $k$ of $D_N^{(\lambda)}$ is at most $(1+|\lambda|C)M_k+2|\lambda|C$. Hence if $D_N$ has bounded eigenvalues of every fixed number, and for some $\lambda_j\to0$ all but a bounded number of eigenvalues of $D^{(\lambda_j)}_N$ diverge as $N\to\infty$, no such $C$ exists.

**⟨1⟩1.** Let $H=D_N-\lambda N(V_N-v_N)$ and let $e$ be its lowest eigenvalue. Then $D_N^{(\lambda)}=H-e$ and $e\ge-|\lambda|C$.

**Proof.** Both sides differ from $-N(L_N+\lambda V_N)$ by scalars, and both have lowest eigenvalue zero. Also $H\ge(1-|\lambda|C)D_N-|\lambda|C\ge-|\lambda|C$.

**⟨1⟩QED.** $H-e\le(1+|\lambda|C)D_N+2|\lambda|C$. Apply the minimax principle. The last assertion follows for each $j$ with $|\lambda_j|\le1/C$.

**Application.** Take the two-cup line of [PR123 §6](../../../reconstruction/clock/astra-opus-check.md#6-proposed-extension-all-simple-algebras-and-an-off-balance-mass-theorem). By P4 it has a uniform microscopic gap above a bounded number of levels at every $x\ne1$. If the balanced chain has bounded scaled eigenvalues of every fixed number, for example if it passes PR1, then the centred zero harmonic of the term multiplied by $x$ is not form bounded by $C(D_N+1)$ for any $C$. A selected part of a passing density can therefore have an unbounded centred harmonic at $m=0$. C4 says nothing about $m=\pm1$. It is a reason to treat the constant $L$ in item 3 of the PR122 §10 conjecture as an extra demand and not as a consequence of PR1. PR122 line 1018 already warns of this.

*Signed Claude Opus 5.6 as author. Not reviewed by another model at this SHA.*
