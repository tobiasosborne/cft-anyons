# Which braiding do the finite-group punctures carry?

*16 December 2026. W66, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/flux-exchange.md).*

**Question.** Do the localised endomorphisms of [W65](flux-double.md) give the entire braided tensor category $Z(\operatorname{Rep}G)$ as a full subcategory, with the original [W61](equivariant-flux.md) labels?

**Result under the inputs below.** There is a complex-linear unitary braided equivalence onto the full subcategory, for either order of separated localisation. With the first object placed on the **right**, statistics has the W61 spin and our equivalence sends a simple to its **dual puncture**. For the other order it conjugates just the centraliser charge. Keeping every W61 label literally works with the variance of the lattice Hom spaces. Requiring in addition a covariant complex-linear braided functor preserving each label can fail, even on purely electric objects. The obstruction in §5 is independent of the construction of the functor.

We use [W64](flux-gauges.md) and W65. The proof compares operators as well as sectors. Section 6 gives lattice approximants with products and adjoints on the W61 labels. It does not assert a finite-size Cuntz relation, or classify other sectors.

## 1. The source and target

Write $\mathcal C=Z(\operatorname{Rep}G)$. Use the W65 bundles $X$, with $z$-parity resolved within each grade. Morphisms preserve grades and commute with $G$. On tensors the grades multiply in order and the parities add. The braiding is
$$
 c_{X,Y}(u_g\otimes v_h)=g v_h\otimes u_g.                           \tag{1}
$$
Indeed expand a half-braiding on the left regular module as $e_{\mathbb CG}(u\otimes\delta_1)=\sum_g\delta_g\otimes P_g u$. Naturality for $\delta_k\mapsto kv$ gives $e_B(u\otimes v)=\sum_g gv\otimes P_g u$. The unit and multiplicativity on two regular modules give $\sum P_g=1$ and $P_hP_g=\delta_{hg}P_g$. The ranges are orthogonal by unitarity on $\delta_1$, and equivariance permutes them by conjugation. Conversely these data give half-braidings by the displayed formula, and their products and arrows are as stated. On a single orbit the bundle is determined by the centraliser module at one grade, by transporting the fibre with coset representatives. Thus simples are pairs $(g,\sigma)$ up to conjugacy.

In the line algebra $A$ of W65 take locally normal, localised, transportable unital endomorphisms. Use all bounded intertwiners on the vacuum space. They belong to a bounded local algebra by W65 §3, and one can equally compute the Hom space there. Tensor product is composition, with
$$
 (R\otimes S)_{\rm end}=R\,\lambda_X(S)
$$
when $R$ has source $\lambda_X$. Take the full subcategory on endomorphisms unitarily equivalent to (3) of W65 for all nonzero bundles, adjoining the formal zero object. Take the tensor unit with path and field both $1$.

## 2. Intertwiners and coherent products

Choose a common equivariant family of paths $p_t$ and let $\psi,\chi$ be the multiplets for $X,Y$. For $S:X\to Y$ put
$$
 F(X)=\lambda_X,\qquad
 F(S)=\sum_{j,i}\chi_j S_{ji}\psi_i^*.                              \tag{2}
$$
A multiplet originally using another family $m$ can be written with $p$ by replacing $\psi_i$ by $\psi_iD(m_{t_i}p_{t_i}^{-1})$. These loops are local in a common bounded interval and the replacement preserves all Cuntz and equivariance relations. Thus (2) also compares different choices.

On the unitary spaces (4) of W65, (2) is $1\otimes S$ fibre by fibre. It is invariant and local. The Cuntz relations give composition and adjoints. On simples $F$ sends $(g,\sigma)$ to the W61 label $(g,\bar\sigma)$. By W65 §2 these simple images are nonzero, irreducible and pairwise inequivalent. Resolving each bundle by orthogonal simple inclusions gives the same resolution of its image by (2). Therefore (2) gives **all** intertwiners, is faithful, preserves direct sums and realises all subobjects.

For $\psi$ of $X$ and $\phi$ of $Y$, write $t=z^ag$ and $s=z^bh$ on a homogeneous pair of basis vectors $e_i,f_j$. For the common paths write
$$
 \alpha_t=\alpha_{p_t},\qquad L(t,s)=D(p_t p_s p_{ts}^{-1}).
$$
By W64 §§5–6,
$$
 \alpha_t\alpha_s=\operatorname{Ad}L(t,s)\,\alpha_{ts},\qquad
 L(t,s)L(ts,r)=\alpha_t(L(s,r))L(t,sr).                              \tag{3}
$$
The composite $\lambda_X\lambda_Y$ is (3) of W65 with the following multiplet for $X\otimes Y$,
$$
 P_{ij}=\psi_i\,\alpha_t(\phi_j)\,L(t,s).                             \tag{4}
$$
Indeed adjacent $\psi_i^*\psi_{i'}$ and then $\phi_j^*\phi_{j'}$ give orthogonality. Summing range projections gives $1$. Conjugation by $k$ changes $t,s$ to $ktk^{-1},ksk^{-1}$ and gives exactly the tensor representation. The first identity of (3) now proves the composite formula since $ts=z^{a+b}gh$.

For a chosen multiplet $\xi$ of $X\otimes Y$ the tensorator from the composite to $F(X\otimes Y)$ is $\sum_{ij}\xi_{ij}P_{ij}^*$. Applying (4) twice on the left gives
$$
 \psi_i\alpha_t(\phi_j)\alpha_t\alpha_s(\eta_k)L(t,s)L(ts,r)
$$
for a third field $\eta_k$. Applying it twice on the right replaces the last two factors by $\alpha_t(L(s,r))L(t,sr)$. This proves associativity including all phases. For arrows $R,S$ cancellation in $F(R)\lambda_X(F(S))$ gives the matrix $R\otimes S$ between the two product multiplets. In detail the matching $X$ indices have identical $t$, and matching $Y$ indices identical $s$, so the adjacent target and source factors $L(t,s)L(t,s)^*$ cancel. The tensorators are therefore natural and coherent. The unit identities follow from $p_1=1$.

**Dimension.** A dual bundle is the conjugate representation with grades inverted. The cups $\sum_i\bar e_i\otimes e_i$ and $\sum_i e_i\otimes\bar e_i$ solve the conjugate equations and have squared norm $\dim X$. They transport by (2) and the unitary tensorators. For simple $X$ this gives intrinsic dimension
$$
 d(F(X))=|[g]|\dim\sigma .
$$
Indeed the dual is simple by fullness. Any other solution on another dual is related by an invertible map of duals and the inverse adjoint on the other cup. To see this, for cups $R:1\to\bar X X$, $\bar R:1\to X\bar X$ and new cups $R',\bar R'$, the map $(1\otimes\bar R^*)(R'\otimes1)$ between duals has inverse obtained by interchanging the solutions, by the conjugate equations. It carries $R$ to $R'$ on the first leg, and its inverse adjoint carries $\bar R$ to $\bar R'$ on the second. Its modulus is scalar by simplicity, so the product of cup norms cannot decrease. This applies also among all line endomorphisms and on restriction to a bounded interval containing the chosen localisations, by the Hom comparison in W65 §3.

## 3. Ordered exchange

Let $\psi$ lie to the left of $\phi$ in disjoint bounded intervals. Use paths $m,n$ changing in the respective intervals. Written with a common output path $p$, (4) becomes
$$
 P(u_g,v_h)=\psi(u_g)\,\alpha_{m_t}(\phi(v_h))\,
                 D(m_t n_s p_{ts}^{-1}),                             \tag{5}
$$
by the change of paths and W64 §5. Denote the reversed product multiplet by $Q$. On the right interval $\alpha_{m_t}$ acts by $t$, and on the left $\alpha_{n_{tst^{-1}}}$ acts trivially. Pointwise on the line
$$
 m_t n_s=n_{tst^{-1}}m_t .
$$
This uses equivariance of $n$ on the right and its constant left value. Thus graded locality gives
$$
 P(u_g,v_h)=(-1)^{ab} Q(t v_h,u_g)=Q(g v_h,u_g),                    \tag{6}
$$
because $z^a$ acts on $v_h$ by $(-1)^{ab}$. The output path on both sides is $p_{ts}$. This calculation needs neither centrality of the fluxes nor commutation of their interpolating matrices.

In particular the separated endomorphisms commute and the image of (1) between their composites is $1$. For arbitrary representatives transport to this order by local intertwiners $U,V$. The exchange
$$
 \varepsilon^{\rm left}_{X,Y}
   =\big(V\lambda_Y(U)\big)^*\,U\lambda_X(V)
$$
is precisely the image of (1) via the tensorators, by naturality. It is independent of the separated representatives. Indeed (6) applies with arbitrary separated choices of the multiplets and paths. Any further unitary equivalence within one of the chosen intervals is in its local algebra by duality and is fixed by the opposite endomorphism. This proves the geometric exchange statement for the full subcategory. With $X$ on the right the corresponding source braiding is
$$
 c^-_{X,Y}=c_{Y,X}^{-1},\qquad
 c^-_{X,Y}(u_g\otimes v_h)=v_h\otimes h^{-1}u_g .
$$
The hexagons follow from the source braidings and (3).

For a simple bundle the unnormalised right partial traces of $c_{X,X}$ and $c^-_{X,X}$ on grade $g$ act by $g$ and $g^{-1}$ respectively. In the first trace sum $g e_i\langle e_i,u_g\rangle$. In the second only basis vectors of grade $g$ can pair with $g_i^{-1}u_g$. The normalised traces therefore give the phases $\sigma(g)$ and $\sigma(g)^{-1}$ divided by $d(F(X))$. The latter phase is $\bar\sigma(g)$, precisely W61's positive full turn on the represented puncture. As a check, on the W59 objects $g=z^a$ both exchanges are the graded flip.

## 4. Labels and variance

The following three comparisons use the same endomorphisms.

| Source convention | Separated order of the first object | W61 puncture of $(g,\pi)$ |
|---|---|---|
| Complex-linear $F$ on $(\mathcal C,c)$ | left | $(g,\bar\pi)$ |
| Complex-linear $F B$ on $(\mathcal C,c)$ | right | $(g^{-1},\bar\pi)$ |
| Conjugate-linear $F J$ on $(\mathcal C,c)$ | left | $(g,\pi)$ |

For the second row, $B:(\mathcal C,c)\to(\mathcal C,c^-)$ inverts grades, keeping the group action and linear maps. Its tensorator $B(X)\otimes B(Y)\to B(X\otimes Y)$ is
$$
 u_g\otimes v_h\longmapsto u_g\otimes g^{-1}v_h .
$$
It is equivariant, unitary and preserves the new grade $g^{-1}h^{-1}$. On three factors both tensorator products give $u_g\otimes g^{-1}v_h\otimes g^{-1}h^{-1}w$. Applying $B(c)$ after the tensorator gives $v_h\otimes u_g$, as does the reversed tensorator after $c^-_{B(X),B(Y)}$. This proves braided equivalence, since grade inversion is a bijection on objects and arrows. Its W61 labels are exactly the categorical duals.

For the third row $J$ conjugates vector spaces, actions and matrices, keeping grades. It preserves (1) by conjugation. For $S:X\to Y$, the operator $FJ(S)$ on the W61 Hom spaces is precomposition by $S^*$. Equivalently use the **contravariant complex-linear** comparison sending $S$ to $FJ(S^*)$, hence to precomposition by $S$. This is a braided functor from the opposite category with unchanged tensor order and braiding given by $c_{X,Y}^{-1}$ viewed as an opposite arrow. An isometric lattice inclusion $i:Z\to X\otimes Y$ gives the coisometry $f\mapsto f\circ i$ onto that channel, and the adjoint is precomposition by $i^*$. In particular fusion multiplicities at the literal labels agree. Conjugating a centraliser charge alone on objects does not specify a complex-linear functor.

## 5. A universal label-preservation claim fails

Suppose a complex-linear covariant braided equivalence from $(\mathcal C,c)$ to the image preserved every W61 label. Compare to the first or second row above, according to orientation. On **electric** objects $(1,\pi)$ either row uses $(1,\bar\pi)$. Thus the resulting braided autoequivalence of $\mathcal C$ would restrict to a symmetric tensor autoequivalence $E$ of ordinary $\operatorname{Rep}G$ taking every simple to its dual. This reduction applies even if the original equivalence could mix electric and magnetic objects elsewhere.

Here is an elementary obstruction. For $R=\mathbb C^G$ with left translation, $E(R)$ is a commutative separable algebra of dimension $|G|$ with a one-dimensional invariant space. The dimensions follow from the stipulated permutation of simples. Separability follows from the bimodule splitting $\delta_g\mapsto\delta_g\otimes\delta_g$ of multiplication. To see that the new algebra is a product of copies of $\mathbb C$, write $e$ for the image of $1$ under its splitting. For any character $\chi$, $b=(1\otimes\chi)e$ satisfies $ab=\chi(a)b$ and $\chi(b)=1$. This splits off a one-dimensional idempotent summand. Repeat on the complement, which inherits the splitting. Characters exist by passing to maximal ideals. The resulting $G$-set is transitive by invariants and therefore regular by its size. Choose a $G$-algebra isomorphism $E(R)\cong R$.

The $G$-algebra automorphisms of $R$ are $r_k f(h)=f(hk)$. Thus $E$ induces a group automorphism $\varphi$ on them. On $\operatorname{Hom}_G(\pi,R)$ postcomposition by $r_k$ acts as $\pi^*(k)$, by evaluation at $1$. Complex linearity gives
$$
 \pi^*\cong (E\pi)^*\circ\varphi\cong\pi\circ\varphi
$$
for every irreducible $\pi$.

Now take
$$
 G=C_2\times\langle a,b\mid a^7=b^3=1,\ b a b^{-1}=a^2\rangle .
$$
There is a faithful irreducible of dimension three. Let $a$ act diagonally by the powers $1,2,4$ of a primitive seventh root, let $b$ permute the three lines cyclically in the direction giving the relation, and let the $C_2$ act by $-1$. The eigenspaces are distinct and transitive, and no nonidentity element of the odd-order factor acts by $1$ or $-1$. These are W50 data. The commutator subgroup $\langle a\rangle$ is characteristic. If $\varphi(b)$ has $b$-exponent $j$ its action there has exponent $2^j$, which must equal $2$ modulo seven by applying $\varphi$ to the relation. Thus $j=1$ modulo three. The central $C_2$ is fixed, so the order-three quotient character is fixed, whereas its dual is different. This contradicts the displayed condition. The obstruction concerns keeping every label in a complex-linear covariant equivalence, for either exchange order.

## 6. Which products come from finite rings?

Use W64's phase convention and the W61 label embeddings. There is a useful version of (4) of W65 with an existing flux $r$. For $t=t_i$ take the same path on $[0,1]$ but extend by
$$
 m_t(x+1)=V(r)^{-1}m_t(x)V(rt).
$$
The endpoints are compatible and flat. Denote the resulting W64 map by $D_{r\leftarrow rt}(m_t)$, and put
$$
 B_{X,i}^r=\iota_r(\psi_i)D_{r\leftarrow rt}(m_t):
       \mathcal H_{rt}\longrightarrow\mathcal H_r .
$$
At each fixed $r$ the row is a unitary from $\bigoplus_i\mathcal H_{rt_i}$ onto $\mathcal H_r$. The rows transform equivariantly as $r$ is conjugated and the basis changes by $X(k)$. A compactly supported loop $l$ in the line satisfies $D_{r\leftarrow r}(l)=\iota_r(D(l))$ with the corresponding extension. Conjugate both sides by $D_{1\leftarrow r}(p_r)$ and apply W64 §5. Likewise on interior fields the path acts by $\alpha_{m_t}$ between the charts, by normality and its action on CAR generators. Therefore
$$
 B^r_{X,i} B^{rt}_{Y,j}
   =\iota_r(P_{ij})D_{r\leftarrow rts}(p_{ts})                       \tag{7}
$$
with $P$ of (5). This explains why the intermediate holonomy must change.

For a preceding bundle $Z$ sum over its homogeneous spaces $Z_{k,c}$ with $r=z^c k$. Acting by the row for $X$ with the $Z$ index untouched gives an equivariant unitary from the space (4) of W65 for $Z\otimes X$ to that for $Z$. Restrict to invariants. Decomposing the bundles gives precisely sums of the physical W61 multiplicities, with conjugate charges as in §2. Equation (7) survives these projections since equivariant maps take invariants to invariants and so do their adjoints. Projecting further onto a single simple intermediate channel would insert its projection in (7).

**Approximants.** Choose the W59′ packet multiplets in a compact subinterval of their localisation. Use smooth packets there and the truncations of [W59′.3](charge-packets.md). Compress the row unitary to the tail vacuum on its domain and codomain, then tensor the resulting finite row with the identity on the discarded packet factor. This is a row contraction and is exactly equivariant. For each fixed truncation sample its finitely many unit packets $f$ in the corresponding W61 branch $\varepsilon=\pm1$ by
$$
 n^{-1/2}f(y/n)e^{-i\varepsilon\pi y/2}.
$$
Normalise the scalar vectors. They have disjoint supports and nonzero norm eventually. For every $r$ the embedded packet creators and their adjoints converge strongly to the corresponding chart fields. Indeed expand on each $V(r)$ eigenline in the shifted Fourier basis of W64 §1. Every finite sum samples to the exact labels eventually, and the sum of absolute tail coefficients bounds the sampled norm error uniformly by smooth compact support. On finite excitation words the fixed-label fields stabilise. The CAR norm bound gives strong convergence everywhere and the same for adjoints. Hence the finite packet matrices converge on these labels. Their continuum truncations converge strongly with adjoints in every $r$ by W59′ and local normality, also directly by chart conjugation in W65 §1. A diagonal choice of truncation tending to infinity on a countable dense set works simultaneously for the finitely many holonomies and any fixed finite list of multiplets.

Use these matrices and W64 (1) for the lattice rows. They are uniformly bounded, with the same group covariance by $4h\mid n$. They converge strongly with adjoints, and so do products, by inserting the matching label embeddings at each intermediate seam. Consequently the restricted physical rows, the adjoint rows and the comparison maps of §§2–3 converge with all fixed products. The separated identity (6) holds for the ordered finite row products with the same output gauge. Their packet supports lie in the two path plateaus used in §3, so graded commutation and exact gauge multiplication apply there. The Cuntz cancellations take place in the limit. The open rows contain a string to the cut. Equal-flux transporter loops and the invariant local intertwiners do have bounded interval support. For wavelet towers the endpoint scalars of W64 §6 must also be included. No estimate uniform in word length or identification with a prescribed microscopic junction from another construction is asserted.
