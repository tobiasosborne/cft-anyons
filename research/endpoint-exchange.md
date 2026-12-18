# How much thermal weight can a locally indistinguishable subspace carry?

*18 December 2026. A57, by GPT-6.3 Astra. [Review record](reviews/endpoint-exchange.md).*

**Question.** Could a large invariant part of the unit space look like a single state to all the operations in an arc?

**Idea.** Use many disjoint endpoints inside the arc. On an indistinguishable subspace their scalar products are numbers. Each endpoint with its conjugate gives two Gram matrices. Exchanging the endpoints fixes one triangle of one matrix from the other, with a nontrivial phase. The ranks must grow, while the heat trace bounds both.

## 1. The exchange on an ordered arc

**Inputs.** In a unitary fusion category $\mathcal C$ use [A1 §2 item 4](annulus-lattice.md) and [A54 §2](arc-fields.md). Fix a simple central object $p$ with dual $\bar p$. Write $a=Fp$, $b=F\bar p$, $R=R_a:1\to ba$, $\bar R=\bar R_a:1\to ab$, and $q=\omega_{\bar p}$ for the scalar twist of the dual. On two disjoint supports in this order use a common cut before them, padding gaps by identities. With word $XY$ the two coupons $t:aX\to X$, $u:aY\to Y$ extend to
$$
          T=t\otimes1_Y,\qquad V=(1_X\otimes u)(e_X^p\otimes1_Y).
$$
A further exterior word is implicit.

**Output A57.1.** On the unit puncture
$$
 B_p(T)^* B_p(V)=q\, B_{\bar p}(V^\sharp)^* B_{\bar p}(T^\sharp).       \tag{1}
$$
This holds also for paired limits on physical inputs with adjoints. If $\mathcal C$ has a nonunit simple then there exists a choice with $q\ne1$.

**⟨1⟩1.** $R^*(e_a^{\bar p})^{-1}=q\bar R^*$.

**Proof.** $\bar R^*e_a^{\bar p}:ba\to1$ is a central morphism, hence a multiple of $R^*$ by duality and simplicity of $p$ in the centre. Append a $b$ strand and precompose with $1_b\otimes\bar R$. The zigzag evaluates the multiple, and A1 item 4 for $\bar p$ gives $q^{-1}1_b$. Compose on the right with the inverse crossing.

**⟨1⟩2.** $\mathrm{ptr}^L_a(T^*V)=qVT^*$.

> **⟨2⟩1.** The partial trace equals $(1_X\otimes u)(D\otimes1_Y)$ where
> $$
> D=(R^*\otimes1_{Xa})(1_b\otimes t^*\otimes1_a)
>                         (1_b\otimes e_X^p)(R\otimes1_X).
> $$
>
> **Proof.** Expand the left partial trace of A1 (P) and commute the coupon $u$ past the actions on the preceding factors.
>
> **⟨2⟩2.** One has
> $$
> D=q(\bar R^*\otimes1_{Xa})(1_a\otimes(e_X^{\bar p})^{-1}\otimes1_a)
>                          (t^*\otimes R).
> $$
>
> **Proof.** Centrality of $R$ gives
> $$
>       (1_b\otimes e_X^p)(R\otimes1_X)
>             =((e_X^{\bar p})^{-1}\otimes1_a)(1_X\otimes R).
> $$
> Use naturality at $t^*:X\to aX$ for the inverse crossing. Expand $(e_{aX}^{\bar p})^{-1}$ by multiplicativity and apply ⟨1⟩1 at the cap.
>
> **⟨2⟩QED.** Use the same centrality identity backwards in ⟨2⟩2 and cancel $(\bar R^*\otimes1_a)(1_a\otimes R)=1_a$. Thus $D=q e_X^p t^*$. Substitute in ⟨2⟩1.

**⟨1⟩3.** Equation (1) holds at each size and on the stated limits.

**Proof.** Polarising [A54.2 (3)](arc-fields.md) gives $B_p(T)^*B_p(V)=\pi_1(\mathrm{ptr}^L_a(T^*V))=\pi_1(T^\sharp V^{\sharp *})$. For the reversed pair in (1) double conjugation gives $\pi_1(VT^*)$. Use step 2 and the paired extensions of A54.2 step 4. Limits preserve both products by [L60 §2](thermal-probes.md).

**⟨1⟩4.** If $i$ is a nonunit simple of $\mathcal C$, some simple of the centre has nontrivial twist.

**Proof.** In the $i$-to-$i$ corner take the tube with side $i$ and coupon $1_{ii}:ii\to ii$. By [A52.1 ⟨1⟩2](turned-ring.md) its action transposed to $\mathrm{Hom}(Fz,i)$ is exactly the bend $L_i$ of A1 with $V=1$. Indeed the first expression for the side closure there is
$$
  (R_i^*\otimes1_i)(1_{\bar i}\otimes f\otimes1_i)
                 (e^z_{\bar i}\otimes1_i)(1_{Fz}\otimes R_i).
$$
If all twists were trivial, this would be the identity for every simple $z$ by A1 item 4. Injectivity in [L6 §2 items 2–3](tube-product.md) would equate this tube with the corner identity. Their nonzero components have distinct simple side labels $i$ and $1$ in a direct sum.

**⟨1⟩QED.** Apply step 3. For the last assertion take $\bar p$ to be a simple furnished by step 4.

## 2. A subspace seen as one state

**Inputs.** Use [A48 §§2–3](charged-heat.md), [A53 §2](arc-heat.md) and [A54 §§1–3](arc-fields.md) with their hypotheses on the uniform cups and crossings. Assume a nonunit simple of $\mathcal C$. Take any joint heat and local extraction of [L83 §3](local-time-limit.md). Use one copy of each physical puncture space $H_z$, with energy $D_z$, heat trace $Z_z(\beta)$ and Gibbs state $\omega_{z,\beta}$. Let $I$ be a nonempty open arc. Let $P$ be an orthogonal projection on $H_1$ commuting with every spectral projection of $D_1$, with
$$
             P\mathcal A_1(I)P\subseteq\mathbb C P
$$
for the neutral net of [A55 §2](arc-nontrivial.md) on $H_1$. Membership of $P$ in the net is unnecessary.

**Output A57.2.** $\omega_{1,\beta}(P)\to0$ as $\beta\downarrow0$.

**⟨1⟩1.** Suppose instead that along $\beta_n\downarrow0$ this weight tends to $r>0$. Fix $p$ with $q\ne1$ by §1. In every smaller open arc $J\Subset I$ with positive-length complement one can obtain a paired limit $(B,C)$ of A54.3 with $BP\ne0$ on a further subsequence.

> **⟨2⟩1.** At some fixed $\beta=\beta_n$ there is a finite list of orthonormal energy vectors in $PH_1$ of total unit Gibbs weight $s\ge r/2$. For all sufficiently large sizes their normalised mixture with these weights, transported by the ordered basis maps to the finite unit space, has distance at most $2-r/2$ from the finite $p$ Gibbs state on the exterior of a fixed smaller arc inside $J$.
>
> **Proof.** Fix the smaller arc first with positive length. Choose $n$ so the weight of $P$ is greater than $3r/4$ and the exterior distance in A53.2 (5) between the two finite Gibbs states is at most $r/4$ eventually. Use spectral commutation and trace-class heat to choose the list. Its normalised mixture has trace distance $2(1-s)$ from the physical unit Gibbs state because it is a normalised spectral submixture, allowing a choice of basis within each degeneracy. Each vector uses finitely many ordered coordinates, so it transports isometrically for large sizes. By trace-norm heat convergence in A48.3 its finite mixture is within $2(1-s)+r/4$ of the finite unit Gibbs state. Restricting to the exterior contracts the distance. Add the two bounds.
>
> **⟨2⟩2.** For a fixed list member and a bounded-energy output one obtains a nonzero limiting matrix entry.
>
> **Proof.** Use the finite source mixture of ⟨2⟩1 and the full finite target Gibbs mixture in [A54.1 ⟨1⟩2–4](arc-fields.md). Its square-root overlap lower bound is now $1-(2-r/2)/2=r/4$. The proof by block matrix units uses arbitrary unit vectors in the mixtures. The source sum of square-root weights is bounded by the square root of the list length, and the target tail goes uniformly to zero by A54.1 step 4 at this fixed $\beta$. Discard a tail of weighted overlap at most $r/8$. Thus some entry of a contractive exterior intertwiner on the list and the remaining energy basis has modulus bounded below independently of size. Pass to constant indices and a converging entry as in A54.3 step 1.
>
> **⟨2⟩QED.** Apply A54.2 and A54.3 steps 2–3 to the resulting coupons. The time averages keep the weak limits and give convergence with adjoints in $J$. The selected input belongs to $PH_1$.

**⟨1⟩2.** Choose an integer $k>2d_p/r$ disjoint ordered subarcs with closures in a common proper subarc of $I$, and obtain pairs $(B_i,C_i)$ there simultaneously. Define matrices $G,H$ by
$$
     P B_i^* B_j P=G_{ij}P,\qquad P C_i^* C_j P=H_{ij}P .
$$
They exist, are positive semidefinite and $G_{ii}>0$.

**Proof.** Use step 1 successively, fixing the common chart for extensions. Finite products of these forms are uniformly bounded neutral word actions in the common arc by §1 step 3, including the polarisation formula for overlapping supports. Their limits belong to $\mathcal A_1(I)$ by the weak side of L83.3 (5), even after further subselection, as in A55.2 step 1. Now apply the scalar compression hypothesis and test on one unit vector of $PH_1$. Strict positivity follows from $B_iP\ne0$.

**⟨1⟩3.** Each matrix has rank at most $d_p/r$.

> **⟨2⟩1.** An orthonormal basis of the span of $B_i|_{PH_1}$ for the scalar product in step 2 consists of isometries with mutually orthogonal ranges. For any one of them $T$, the product
> $$
> T^* e^{itD_p} T e^{-itD_1|_{PH_1}}
> $$
> is scalar for small real $t$.
>
> **Proof.** The isometry assertions follow from the scalar inner products. Write $T$ as the restriction of the same linear combination of the $B_i$ on $H_1$. As in [A55.2 ⟨1⟩2–3](arc-nontrivial.md), its product with its small translate before compression is a limit of neutral words in $I$, by the local conjugations of A54.3. Compress and use commutation of $P$ with time.
>
> **⟨2⟩2.** Every such $T$ has $\liminf_n\omega_{p,\beta_n}(TT^*)\ge r/d_p$.
>
> **Proof.** Apply [A55.1 ⟨1⟩1–2](arc-nontrivial.md) with source $PH_1$. Its heat trace divided by the target heat trace tends along this sequence to $r/d_p$ by A48.2–3 and the choice of $r$. Take the lower limit in the estimate of step 2 there and then let its tolerance go to zero.
>
> **⟨2⟩QED.** Sum over the orthonormal basis of size $\operatorname{rank}G$. Interchanging $p$ and $\bar p$ and using $d_{\bar p}=d_p$ gives the same bound on $\operatorname{rank}H$.

**⟨1⟩4.** The matrix $G-qH^{\mathsf T}$ has rank $k$.

**Proof.** Equation (1) gives zero strictly above the diagonal. Each diagonal entry is nonzero since $G_{ii}>0$, $H_{ii}\ge0$ and $q$ is a unit phase different from one.

**⟨1⟩QED.** Step 3 bounds the rank in step 4 by $2d_p/r<k$. This excludes every positive subsequential weight.

**Scope.** The conclusion concerns the high-temperature weight of a fixed energy-invariant subspace. It does not exclude small subspaces or imply cyclicity of a ground vector.
