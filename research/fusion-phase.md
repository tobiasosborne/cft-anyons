# Can fusion multiplicities introduce continuous freedom in the charged fields?

*18 December 2026. A91, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Suppose all the labelled representations and all the local operators from the vacuum are identified. Can there still be a continuous ambiguity in how one such operator acts on the other representations?

**Idea.** Compare two systems by their unitary matrices on fusion spaces. Composing three operations gives the tensor cocycle equation. Two close systems differ only by phases on the simple Hilbert spaces. A partial trace proves this even when some fusion spaces have dimension greater than one.

## 1. Unitary tensor cocycles

**Inputs.** Let $\mathcal E$ be a unitary fusion category with standard spherical trace as in [A1 §1](annulus-lattice.md). Suppress coherent associativity maps. Use $d_z$ for the dimension of a simple representative and $D=\sum_z d_z^2$. A cocycle is a natural unitary $D_{X,Y}\in\operatorname{End}(XY)$ of the tensor bifunctor with $D_{1,X}=D_{X,1}=1$ and
$$
      (D_{X,Y}\otimes1_Z)D_{XY,Z}
              =(1_X\otimes D_{Y,Z})D_{X,YZ}.                          \tag{1}
$$
Measure distance by the maximum operator norm difference on simple pairs. Call $(u_X\otimes u_Y)u_{XY}^*$ a coboundary for a natural unitary $u$ of the identity functor with $u_1=1$. It is specified by one phase on each simple.

**Output A91.1.** There are finitely many cocycles modulo multiplication by coboundaries. Every cocycle at distance less than $1/2$ from the identity is a coboundary.

**⟨1⟩1.** The cocycles form a compact group and coboundaries a central subgroup.

**Proof.** The values on simple pairs extend uniquely and isometrically by direct sums with multiplicities. Naturality makes any value on the first two factors commute with any cocycle value on their product and the third, and gives the corresponding relation on the last two factors. Thus (1) is preserved by products and inverses. Its conditions are closed in a finite product of compact unitary groups. Naturality of $u$ makes $u_{XY}$ central in $\operatorname{End}(XY)$ and $u_X\otimes u_Y$ commutes with every cocycle by its naturality. Substitution and cancellation verify (1) for the stated coboundaries.

**⟨1⟩2.** For any natural endomorphism $a_{X,Y}$ of the tensor bifunctor and right partial trace $\operatorname{ptr}$,
$$
  \sum_z d_z\operatorname{ptr}_z(a_{X,Yz})
        =\left(\sum_w d_w\operatorname{ptr}_w(a_{X,w})\right)\otimes1_Y.
                                                                         \tag{2}
$$

> **⟨2⟩1.** For simple $Y,w$ and $C\in\operatorname{End}(XY)$,
> $$
>  \sum_{z,v}d_z(1_X\otimes v^*)(C\otimes1_z)(1_X\otimes v)
>             = d_w\operatorname{ptr}_Y(C)\otimes1_w,
> $$
> with orthonormal vertices $v:w\to Yz$ as in [A70.1](charged-spectators.md).
>
> **Proof.** The arrows $h_v=\sqrt{d_z/d_w}(1_{\bar Y}\otimes v^*)(R_Y\otimes1_z):z\to\bar Yw$ resolve $\bar Yw$ by A70.1 step 2, which uses only the spherical duality of A1. By the zigzag $v^*=\sqrt{d_w/d_z}(\bar R_Y^*\otimes1_w)(1_Y\otimes h_v)$. Insert this and its adjoint. The weights become $d_w$ and the middle sum is $\sum h_vh_v^*=1_{\bar Yw}$ since $C$ acts on $XY$. The two remaining caps give the stated partial trace by A1 (P).
>
> **⟨2⟩QED.** For simple $Y$ pair the left side of (2) against $C$ by the trace. Decompose $Yz$ with the vertices, use naturality on each $v$, and move the two vertices across the trace by cyclicity. The result is the sum over $w$ of the trace of $a_{X,w}$ against the left side of ⟨2⟩1. Its right side gives the pairing with the right side of (2) by A1 (P). Faithfulness proves equality. Extend by direct sums in $Y$ by naturality.

**⟨1⟩3.** For a cocycle as in the distance assertion, the principal logarithms $a_{X,Y}=-i\log D_{X,Y}$ satisfy
$$
           a_{X,Y}\otimes1_Z+a_{XY,Z}
                      =1_X\otimes a_{Y,Z}+a_{X,YZ}.                   \tag{3}
$$

**Proof.** These are natural self-adjoint operators of norm less than $\pi/3$ by the distance and direct sums. The two factors on each side of (1) commute by naturality, and the sum of their arguments stays strictly between $-\pi$ and $\pi$. Take the principal logarithm.

**⟨1⟩QED.** Put $b_X=D^{-1}\sum_z d_z\operatorname{ptr}_z(a_{X,z})$. This is self-adjoint and natural in $X$, with $b_1=0$. Trace (3) over $Z=z$ and sum with weights $d_z/D$. Step 2 gives $a_{X,Y}+b_{XY}=1_X\otimes b_Y+b_X\otimes1_Y$. Since $b_{XY}$ is central, exponentiation gives the coboundary for $u_X=e^{ib_X}$. Step 1 and a finite cover by sets of diameter less than $1/2$ now give finiteness.

## 2. Comparing families

**Inputs.** Use two joint limits of [R63.2](uniform-conformal.md) already identified by a unitary as in [A89.2](intermediate-rigidity.md). Denote the common spaces by $\mathcal H_p$, the common line representations by $\pi_p$ and the neutral joint algebras by $\mathcal A(I)$. Work in the same cut line throughout. For a simple $p$ use all bounded operators $B:\mathcal H_1\to\mathcal H_p$ intertwining the exterior of some bounded open interval of the line, meaning the joint action of the open complementary circle arc. Assume these same endpoints have simultaneous families $T^p_q(B)$ and $T'^p_q(B)$ in the sense of [A70 §§2–3](charged-spectators.md) on the two extractions with arbitrarily small extra clearance. Use [A71](charged-fusion.md), [A82.2](line-arrows.md) and [A85.2](vacuum-exhaustion.md). Use $K$ for the contravariant precomposition on punctures, including nonsimple ones as in A70.1. Here $\mathcal E=Z(\mathcal C)$.

**Output A91.2.** There is a unique cocycle of §1 such that
$$
                       T'^p_q(B)=K(D_{p,q})T^p_q(B)                   \tag{4}
$$
for all simple $p,q$ and every such $B$. The values for one unitary $U_p$ of each charge in a single fixed small chart suffice to determine the comparison. Up to changing phases in the individual simple Hilbert spaces while fixing the vacuum, there are at most finitely many systems of families for a fixed represented neutral net.

**⟨1⟩1.** For simples $p,q$ there is a unique unitary $D_{p,q}\in\operatorname{End}(pq)$ giving (4) on $U_p$.

**Proof.** Choose the $U_p$ by [A69.3](charge-unitaries.md), with $U_1=1$. They intertwine the exterior and may be used on both extractions. By A71.1–2, $T^p_q(U_p)U_q$ and $T'^p_q(U_p)U_q$ are unitaries onto $\mathcal H_{pq}$ inducing the same representation $A\mapsto\rho_q\rho_p(A)$ where $\rho_p(A)=U_p^*\pi_p(A)U_p$. Their quotient on the output commutes with $\pi_{pq}$. By A82.2 and decomposition into simple channels its commutant consists precisely of the matrices $K(D_{p,q})$ on the multiplicity spaces. These matrices determine their arrows since all simple spaces are nonzero. The unit conditions follow from $T^p_1(U_p)=U_p$ and the identity family for $U_1=1$ by uniqueness.

**⟨1⟩2.** Formula (4) holds for all the endpoints and extends to nonsimple objects by naturality.

**Proof.** Any bounded set of the line containing the two support intervals fits in a larger bounded chart with clearance. There A70.2 by polarisation and A71.1 give $T^p_q(B)=T^p_q(U_p)\pi_q(U_p^*B)$, with the same right factor for the primed system. Apply step 1. Extend $D$ by direct sums in both variables. For incoming objects use naturality of the families in A70.1. For a composite outgoing charge $p$ define the family by its simple projections $K(v)B$ for isometric vertices $v:w\to p$, using $K(v\otimes1_q)$ on the output. This is basis independent by linearity and agrees with products by A70.3 step 2. Thus for an arrow $f:p'\to p$ the family of $K(f)B$ is $K(f\otimes1_q)T^p_q(B)$, and (4) holds component by component.

**⟨1⟩3.** The arrows of step 2 satisfy (1).

**Proof.** Take simple $p,q,r$. Compose the two operations $U_q$ then $U_p$ on input $r$. By (4) and naturality in the input, the primed product is the unprimed product followed by
$K((1_p\otimes D_{q,r})D_{p,qr})$.
On the unit input the primed composite is $K(D_{p,q})W$ with $W=T^p_q(U_p)U_q$. Apply step 2 to this composite of charge $pq$ on input $r$. The primed product is then the unprimed one followed by $K((D_{p,q}\otimes1_r)D_{pq,r})$. The unprimed product is unitary by A71.1 and direct sums. Cancel it and use faithfulness of $K$ and direct sums to get (1).

**⟨1⟩QED.** Steps 1–3 give existence, uniqueness and the one-chart assertion. For a coboundary in §1 multiply each simple Hilbert space by $F_p=\bar u_p1$ using the scalar $u_p$ on $p$. On the decomposed output $F_{pq}=K(u_{pq}^*)$. For simple $p,q$, (4) gives
$$
                 F_{pq}T^p_q(B)F_q^*=T'^p_q(F_p B).
$$
Indeed the right side carries the scalar $\bar u_p u_pu_q=u_q$ times $K(u_{pq}^*)$. Thus the systems are equivalent by the indicated phases. Comparisons compose by multiplication of cocycles in reverse order by contravariance of $K$. Fix one reference system and apply §1 to their comparisons with it.

**Scope.** The finiteness uses no classification of tensor autoequivalences. A possibly nontrivial discrete ambiguity remains in §2. For composite charges the naturality refers to the resolved direct sums, with no preferred basis in a multiplicity space.
