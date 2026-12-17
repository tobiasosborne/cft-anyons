# Can we close a defect using only small operations on the ring?

*16 December 2026. L55, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/defect-loop.md).*

**Question.** A prescription for the full diagonal vacuum might simply put the numbers $S_{zi}/S_{0i}$ on its different chiral pairs. Can the two ends of an actual charged lattice strand and a chain of local transports produce these numbers by themselves?

**Result under the inputs below.** Under [L51](diagonal-solitons.md)–[L54](defect-fields.md), a product on the **neutral** ring, passing once through the ring with source $z$, has physical limit
$$
      D[z]\big|_{H_i\otimes\overline{H_i}}
            =\frac{S_{zi}}{S_{0i}}1.                                   \tag{1}
$$
Here $D[z]$ denotes a loop, not an energy. Our $S$ uses the categorical trace of positive double braiding and positive first row. Reversing the orientation conjugates (1). The factors can each be supported in an arbitrarily short arc. There is no heat insertion or postselection on the low-energy states in their product. The proof uses the continuum localisers to **choose** the operators. A general charge-changing operation need not work.

## 1. Two sides of the seam

Use the original coordinates of [L51 (3)](diagonal-solitons.md), in which the vacuum and each soliton act on the same Hilbert space $\mathcal H$. Put $\iota(t)=\Pi(t\otimes1)$. Fix a simple chiral endomorphism $\rho$ of label $z$. Denote the two extensions by $\alpha^L_\rho,\alpha^R_\rho$. Write $U_\rho$ for the unitary intertwining the first with the second and equal to the identity on the neutral product column $J K$. Its existence and uniqueness are [L51 (5)](diagonal-solitons.md). If $v$ is a unitary line transporter $\rho\to\rho'$ then
$$
                 U_{\rho'}=\iota(v)U_\rho\iota(v)^* ,
$$
since the right side is again an intertwiner fixing that column.

Choose a short prefix $(0,a)$ and suffix $(b,1)$, $a<b$. Transport $\rho$ to $\rho_\ell,\rho_r$ supported strictly inside them by $v_\ell,v_r$. Put $t=v_r v_\ell^*$. The two operators **from vacuum to source $z$** are
$$
                 V_\ell=\iota(v_\ell)^*,\qquad
                 V_r=U_\rho^*\iota(v_r)^* .
$$
They intertwine the bulk on $(a,1)$ and $(0,b)$ respectively by the two versions of L51 (4). In particular $V_r$ is local to the seam in the sense relevant to changing a source. The transport $t$ can be factored exactly into small local steps in the **long** interval $(0,1)$. Insert intermediate localisations and transporters $v_k$ from $\rho$ and telescope $v_{k+1}v_k^*$. Each step belongs to any arc containing both adjacent localisations by chiral duality.

The resulting neutral product satisfies
$$
                        \iota(t^*)V_r^*V_\ell=U_{\rho_\ell}.             \tag{2}
$$
It is important that the transport on the left of (2) goes back through the line. The bare overlap of the two ends also contains a transporter.

## 2. Closing the remaining chiral leg

Localise all the chiral simples in a common small arc containing $\rho_\ell$. Use the coordinates $S_i$ of [L31 (4)](net-diagonal.md) for the $i$ summand, unrelated to the modular matrix $S$. To evaluate $U_{\rho_\ell}$ apply L51 (5) with $T=J$. For each $\sigma=\rho_\ell$ the two column maps are
$$
        \alpha_\sigma^{L,R}(C_i)J
             = S_i(\rho_i(u_{L,R})^* u_{L,R}\otimes 1)
$$
where $u_{L,R}$ transport $\sigma$ just to the respective sides of the common arc. The formula follows directly from $C_iJ=S_i$. Use the exchange convention for which moving the first object to the right gives positive braiding, as in [BKLR (5.1.1), p. 76](https://arxiv.org/pdf/1407.4793#page=76). Thus $\rho_i(u_R)^*u_R=c_{\sigma,i}$ and $\rho_i(u_L)^*u_L=c_{i,\sigma}^*$. Since $U_\sigma$ takes the left column to the right column, its $i$ block in these coordinates is
$$
                     M_{i,\sigma}\otimes1,\qquad
                     M_{i,\sigma}=c_{\sigma,i}c_{i,\sigma}.              \tag{3}
$$
If the braiding giving the chosen $S$ uses left transport, take the adjoint of the product (2) throughout the remaining calculation.

Choose a standard conjugate isometry up to normalisation, $R:\mathbf1\to\sigma\bar\sigma$, $R^*R=d_z$, with both charges localised in this same short arc. Chiral duality puts $R$ in the arc algebra. Sandwich (2) between $\iota(R^*)$ and $\iota(R)$. By (3) the result on the $i$ summand is
$$
       \rho_i(R^*)M_{i,\sigma}\rho_i(R)\otimes1 .
$$
This is the categorical right partial trace over $\sigma$, hence scalar on the simple $i$. Closing $i$ multiplies that scalar by $d_i$ and gives $\mathcal D S_{iz}$, where $\mathcal D^2=\sum_i d_i^2$. This proves (1) since $S_{0i}=d_i/\mathcal D$. In particular the value on the vacuum is $d_z$, or one for the version with $R/\sqrt{d_z}$.

These operators commute with both chiral observable nets and with time and spatial rotations. Their algebra resolves all the chiral pairs of the full diagonal vacuum. In fact modular unitarity gives their orthogonal projections
$$
             p_i=S_{0i}\sum_z\overline{S_{zi}}D[z].                     \tag{4}
$$
Moreover $D[z]^*=D[\bar z]$ and $D[z]D[w]=\sum_x N_{zw}^xD[x]$ by Verlinde. In general they do **not** commute with $B$. For example $C_i$ sends the vacuum isometrically into the $i$ summand. Acting on that vector detects any difference between (1) and $d_z$.

## 3. Realising the suffix and the product

The prefix in (2) is covered by L54. The suffix needs care because the marked lattice site lies just **after** zero. Write $I=(b,a)$ for the wrapped arc through zero. The full space of operators intertwining its exterior is
$$
     \pi(B((a,b)))'=\mathcal E(a)\vee\pi(B((b,1))) ,                    \tag{5}
$$
where $\pi$ is the direct sum in L52. Indeed, conjugate by $V^a$ of L52 (1). The left hand side becomes the label matrix algebra over $B(I)$ by vacuum duality. On the right one has the label matrix algebra over $B((0,a))$ and the common algebra of $(b,1)$. Now use strong additivity at zero. In particular $V_r$ lies in the required rectangular corner of (5). The suffix may include an arbitrarily short initial segment containing the mark.

Here is a norm-controlled lifting argument for (5).

1. Take the algebra generated by the prefix and suffix matrix windows of L52, with the respective outer endpoints strictly inside $I$. Suffix windows may end strictly before 1. Its weak closure under $\Phi$ gives (5) by L52 and inner continuity. A finite collection of these windows can be carried to a common stage with supports still in the indicated portions. Moreover $\Phi$ is isometric on each full matrix system since it is unital. Kaplansky density and norm approximation at finite stages therefore give matrices of norm at most one tending strong-star to any prescribed contraction in (5). Cut them on both sides by the exact label projections for a rectangular corner.
2. On these windows let $A$ be the resulting rectangular matrix on the $W$ registers. Use the local morphism of [L54 (4)](defect-fields.md) on the prefix, allowing $A$ to act also on the multiplicities of the suffix word. Explicitly apply the adjoints of the prefix and suffix word inclusions, perform $A$ on their joint multiplicities and $Fu^*$ on the incoming legs at the prefix, and reinsert the two words. Leave all cells in the middle alone. Multiplicities are ordinary copies of the unit and the suffix insertion has trivial categorical source. Thus this prefix-and-suffix operation has morphism norm at most $\|A\|$. Expand $A$ as a finite sum of tensors to see the support. Each summand is a prefix operation composed with ordinary suffix postcomposition. Equation L54 (2) respects this composition, and W18 keeps the ordinary map in the descendants of the suffix. For the norm use the joint matrix before refining and contractivity of (2) after refining.
3. For an operation from $0$ to $z$ take the strand $z$ and the identity channel. The factor $\sqrt{d_z}$ in the norm estimate before resolution cancels against $1/\sqrt{d_z}$ after resolution. The resolved operator and its adjoint are contractions. The two identities in L54 (5) hold by linearity, or by cancelling the extra suffix inclusions directly. Thus the comparison with the physical vectors and their full output norms holds in both directions. The same proof gives a constant depending only on the chosen charges for general corners of (5).

For neutral operators in a small ordinary arc, L52–L53 give contractive matrix representatives for contractions, with the same convergence. Use these for the factors of $t^*$ and $R/\sqrt{d_z}$, taking all the transport steps and the conjugate solution within proper line intervals. The two charged operations need only the small wrapped seam arc. The product at each sufficiently fine level goes from the **actual** neutral space to the charged space and back, and is a neutral observable since its bounded component on that simple input can be extended by zero to the other simple inputs. The product has norm at most $d_z$ with the normalisation of (1). This bound is independent of the number of short transports.

More explicitly, on the comparison images $\Lambda_{0,k}$ of [L53](defect-ring.md) there are products $D_k[z]$ such that
$$
   \|D_k[z]\Lambda_{0,k}\xi-\Lambda_{0,k}D[z]\xi\|\longrightarrow0,
   \qquad
   \|D_k[z]^*\Lambda_{0,k}\xi-\Lambda_{0,k}D[z]^*\xi\|\longrightarrow0   \tag{6}
$$
for every vacuum-sector vector $\xi$. For a fixed finite product, approximate each continuum factor and adjoint on the finitely many intermediate vectors for both orders of testing. Then carry to all sufficiently late stages and use L52 (6) and L54 §3. Telescoping costs the sum of errors for normalised contractions. Take mesh targets $1/m$ and the first $m$ vectors of a dense list, with total error $<1/m$, increasing the initial allowed stage each time. The mesh constraint on the lattice holds by taking strictly smaller continuum windows and leaving a margin. This proves (6) even with the **maximum angular diameter of a factor tending to zero**. The number of factors may increase along this sequence. It does not assert norm convergence of such sequences in the inductive-limit algebra.

For each fixed window the reducing GNS representatives used above can also be taken by bounded weak cluster points as in L54. Their products restrict exactly to (1). In (6) the physical subspaces only enter in testing the result. In particular multiplying loop sequences gives the fusion laws on physical vectors, since (6) controls the full output. No such law on the whole finite kinematic space follows.

**Scope.** This is a construction with one fixed mark and coherent choices of transporters and endpoint normalisations. It does not move the term pinning the mark. The two charged operations and the neutral return through the bulk together realise the chiral winding. No fixed number of microscopic gates, rate of convergence or determination of the CFT by the underlying fusion category is claimed.

**Finite checks.** [The loop tests](../tests/test_defect_loop.py) contract the physical cup on every fibre of the untwisted double of the permutation group on three letters. A complex cyclic example distinguishes the two senses of transport. These tests do not model the local nets.
