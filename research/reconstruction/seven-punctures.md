# Which of the 26 punctures survive the uniform cup experiment?

*18 December 2026. PR28, by GPT-6.3 Astra. [Review](../reviews/reconstruction/seven-punctures.md).*

At $3^{\mathbb Z_4}$ the low band of [PR24](cup-cylinders.md) consists of twelve states on the sum with one copy per puncture. Only seven different labels occur. We calculate them using the multiplication of $1\oplus\rho$ and the ordinary forgetful multiplicities of the centre.

## 1. The cellular multiplicity from the multiplication

**Inputs.** Use the general setting of [PR24 §2](cup-cylinders.md#2-punctures-and-individual-levels). The following argument for the finite ranks only uses the alternating spherical setup of [G5](../alternating.md), the bends of [A1](../annulus-lattice.md#2-results) and the coupons of [A47.1](../torus-words.md#1-cutting-the-torus). For the generating $Y=u\bar u$ write $\mu=m/\sqrt\delta$, $\eta=\sqrt\delta R$, $\Delta=\mu^*$ and $C=\Delta\eta$. Thus $\mu\Delta=1_Y$, the unit is $\eta$, the counit is $\eta^*$, and $C$ is the nested symmetric standard cup. Write $\Delta_L:Y\to Y^L$ for the iterated comultiplication, with $\Delta_1=1_Y$. Let $z=(a,e)$ be simple central, $a=Fz$. Use $L\ge5$ original cells and $w_z$ the rank of the simultaneous even-pair projections in PR24.2. Put $n_z=\dim\operatorname{Hom}(a,1)$.

**Output PR28.1.** There is an isometric identification via $f\mapsto\Delta_L f$ of the simultaneous range with
$$
     \left\{ f\in\operatorname{Hom}(a,Y):
          \mu(f\otimes1_Y)=\mu(1_Y\otimes f)e_Y \right\}.               \tag{1}
$$
In particular for $z\ne1$, $w_z\le\dim\operatorname{Hom}(a,Y\ominus1)$, removing the copy of the unit given by $\eta$. Moreover
$$
                     \sum_z n_z w_z=\#\{\text{odd vertices}\}          \tag{2}
$$
for the bipartite graph of G5.

**⟨1⟩1.** The range of the internal even projections on $K_z(Y^L)$ consists of $\Delta_L f$ for arbitrary $f:a\to Y$. The range including the seam consists of those same vectors fixed by the one-cell bend $L_Y$.

> **⟨2⟩1.** The product without the seam is postcomposition by $\Delta_L\Delta_L^*$.
>
> **Proof.** Each projection inserts the normalised cup $\bar R/\sqrt\delta$ after contracting the corresponding disjoint $\bar u u$ pair with its adjoint, by G5 §2 item 4. Inserting all $L-1$ cups into the surviving $u\bar u$ gives exactly $\Delta_L$. It is an isometry by $\mu\Delta=1_Y$.
>
> **⟨2⟩2.** A vector satisfying all projections obeys $L_Y(\Delta_L f)=\Delta_L f$.
>
> **Proof.** The full range is invariant under the bend, which cycles the projections by A1–A2. Thus $L_Y(\Delta_L f)=\Delta_L f'$ for some $f'$. Postcompose both sides with $1_{Y^{L-1}}\otimes\eta^*$. On the right this gives $\Delta_{L-1}f'$ by counitality. On the left the rectangular bend identity of A47.1 step 2 moves $\eta^*$ to the first leg before rotation, leaving $\Delta_{L-1} f$. Injectivity gives $f'=f$.
>
> **⟨2⟩QED.** Conversely bend invariance takes the internal projections around the ring, hence includes the missing seam. Use both substeps. The isometry uses the trace inner product of A1.

**⟨1⟩2.** Bend invariance in step 1 is equivalent to (1).

> **⟨2⟩1.** It is equivalent to $L_Y(\Delta f)=\Delta f$.
>
> **Proof.** Write $\Delta_L$ first as $(1_Y\otimes\Delta_{L-1})\Delta$, then as $(\Delta_{L-1}\otimes1_Y)\Delta$. Move the spectator through the bend by A47.1 step 2 and use injectivity.
>
> **⟨2⟩QED.** Undo the last cup on both sides of $L_Y(\Delta f)=\Delta f$ by sending $h:a\to YY$ to $(1_Y\otimes C^*)(h\otimes1_Y)$. This is an isomorphism by the zigzags. For the left side A1 §1 gives $(C^*\otimes1_Y)(1_Y\otimes\Delta f)e_Y$. For the right side it gives $(1_Y\otimes C^*)(\Delta f\otimes1_Y)$. The two cyclic readings of $\Delta$ in A47.1 step 1 identify these with the right and left sides of (1), respectively.

**⟨1⟩3.** For $z\ne1$, projection away from the unit copy in $Y$ is injective on (1).

**Proof.** In its kernel $f=\eta h$ for $h:a\to1$. By unitality equation (1) becomes $h\otimes1_Y=(1_Y\otimes h)e_Y$. This identity extends to powers of $Y$ by multiplicativity of $e$, and to every simple by naturality with its inclusion in a power. Thus $h\in\operatorname{Hom}_{Z(\mathcal C)}(z,1)=0$.

**⟨1⟩4.** The rank on the ordinary closed height space is the number of odd vertices.

**Proof.** In the walk picture of G5 §2 items 2–3 fix the heights at the odd gaps. Each even-pair projection requires the odd heights on both sides to coincide, leaving just one common odd vertex. For that vertex the projection on each disjoint pair has rank one, the normalised sum over reversed edge pairs with the positive Perron coefficients. Their product has rank one. Sum over the common odd vertex.

**⟨1⟩QED.** Use steps 1–3 for the identification and bound. [L3 §2 items 1–4](../tube-paths.md#2-results) decomposes the same closed height space with multiplicities $n_z$ and intertwines the even projections including the seam. Apply step 4.

## 2. A table for the order-four system

**Inputs.** Use [PR19 §2](testbed.md#2-finite-inputs) for $3^{\mathbb Z_4}$ with $Y=1\oplus\rho$ and $d=d_\rho=2+\sqrt5$. For the centre use Grossman–Izumi, [Lemma 3.2 p. 17](https://arxiv.org/pdf/1501.07679#page=17), [Lemma 3.4 pp. 20–21](https://arxiv.org/pdf/1501.07679#page=20), [Theorem 3.8 pp. 24–25](https://arxiv.org/pdf/1501.07679#page=24) and [Example 4.3 p. 30](https://arxiv.org/pdf/1501.07679#page=30). Use $\epsilon_2(j)=(-1)^j$ as in [Izumi §9.3 pp. 57–59](https://arxiv.org/pdf/1609.07604#page=57). We use the reported twist list of Example 4.3 as an input.

Write $k$ for the central lift of $\alpha_2$. Put $R_{\rm all}=\sum_{g=0}^3r_g$, $R_+=r_0+r_2$, $R_-=r_1+r_3$ for formal direct sums. Use $\pi$ and $\varphi_\pm$ from Lemma 3.4 for the trivial index shift and the two signs of the order-two character in the latter pair. Write $\sigma_0$ for the label over $2\cdot1+R_{\rm all}$ with the unique order-four character orbit, and $\sigma_1$ for the one over $\alpha_1+\alpha_3+R_{\rm all}$ with trivial character. Use $\mathcal D=4(1+d^2)=8+16d$ and the rank and twist assertions of PR24.2.

**Output PR28.2.** The following are exactly the twist-one labels. All remaining sixteen have $n_z=w_z=0$.

| $z$ | $Fz$ | $n_z$ | $w_z$ | $m_z=n_z+w_z$ |
|---|---|---:|---:|---:|
| $1$ | $1$ | 1 | 1 | 2 |
| $k$ | $\alpha_2$ | 0 | 0 | 0 |
| $\pi$ | $1+R_{\rm all}$ | 1 | 1 | 2 |
| $k\pi$ | $\alpha_2+R_{\rm all}$ | 0 | 0 | 0 |
| $\varphi_+$ | $1+R_+$ | 1 | 1 | 2 |
| $\varphi_-$ | $1+R_-$ | 1 | 0 | 1 |
| $k\varphi_+$ | $\alpha_2+R_+$ | 0 | 1 | 1 |
| $k\varphi_-$ | $\alpha_2+R_-$ | 0 | 0 | 0 |
| $\sigma_0$ | $2\cdot1+R_{\rm all}$ | 2 | 1 | 3 |
| $\sigma_1$ | $\alpha_1+\alpha_3+R_{\rm all}$ | 0 | 1 | 1 |

At zero field, $m_z$ counts the states in that puncture within exponentially small distance of the common top. All other states are separated by a fixed positive unscaled gap. In particular nineteen labels disappear on the scale of [PR1](principle.md#2-a-criterion-for-any-unitary-input). The same nineteen labels have a fixed unscaled gap in the small window of [PR26.3](weak-channel.md#3-two-windows-of-failure).

**⟨1⟩1.** The listed objects are precisely those of twist one and have the displayed forgetful images.

> **⟨2⟩1.** Among the first fourteen objects of Theorem 3.8, the ten in the table have twist one.
>
> **Proof.** The two-torsion group is $\{0,2\}$. In the first three families $\epsilon_2(2)=1$ and the order-two character is one at $2$, giving all eight twists one. Of the two order-four character orbits paired respectively with $0$ and $2$, the twists are $1,-1$. For the four characters paired with $1$ only the trivial character is one there. This uses the diagonal formulas on p. 25. Lemmas 3.2 and 3.4 give the table images, with multiplication by $\alpha_2$ preserving both even and odd index sets.
>
> **⟨2⟩QED.** The remaining twelve twists in Example 4.3 are $\pm i$, nontrivial fifth roots or their products with $\pm i$. None equals one. This count agrees with [PR21.1](matched-loops.md).

**⟨1⟩2.** The table gives $n_z$, and outside it both coefficients vanish.

**Proof.** Read unit multiplicities from step 1. If $\operatorname{Hom}(Fz,1)\ne0$, the full turn on this empty word is the identity and equals the inverse twist by [A1 item 4](../annulus-lattice.md#2-results) at $X=1$. The same twist condition for $w_z$ is PR24.2.

**⟨1⟩3.** $w_1=w_\pi=w_{\varphi_+}=w_{\sigma_0}=1$, while $w_k=w_{\varphi_-}=w_{k\varphi_-}=0$.

**Proof.** By PR24.2, $w_1=1$. For every other label §1 bounds $w_z$ by $[Fz:r_0]$, which is zero for the three asserted zeros and at most one for the others. The four length-three arms give five odd vertices, the branch point and the four vertices next to the tips. Equation (2) reads $1+w_\pi+w_{\varphi_+}+2w_{\sigma_0}=5$, forcing all three upper bounds.

**⟨1⟩4.** $w_{k\pi}=0$, $w_{k\varphi_+}=w_{\sigma_1}=1$.

**Proof.** Subtract the dimensions in step 3 from $\sum_z d_z w_z=\mathcal D$ of PR24.2. The remaining equation is
$$
 (1+4d)w_{k\pi}+(1+2d)w_{k\varphi_+}+(2+4d)w_{\sigma_1}=3+6d .
$$
Each unknown is zero or one by §1. Comparing the constant and irrational parts forces the stated values.

**⟨1⟩QED.** Steps 1–4 give the two columns. Apply PR24.2 to their sum, of total multiplicity twelve over seven punctures. On closed heights the count is $\sum_z n_z m_z=13$. In the PR26.3 window an empty band still puts the entire puncture in the separated tail. No conclusion that all seven labels survive a perturbation on the scaled energy window is required.
