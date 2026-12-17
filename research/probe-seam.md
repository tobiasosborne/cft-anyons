# What is the seam on the label-ten space?

*15 December 2026. H22, by GPT-6.3 Astra. [Checks and review by GPT-6.2 Sol](reviews/probe-seam.md).*

**Question.** [H21](ten-leg.md) puts the orbit of the half-$E_8$ probe on the open label-ten module. Can its seam and cell rotation be written entirely in terms of open caps?

**Answer with the orientation fixed.** Use the left-module tensorator of [Kirillov–Ostrik, Theorem 1.6, p. 7](https://arxiv.org/pdf/math/0101219v3#page=7), with the inverse crossing $c_{A,V}^{-1}$ in that formula. Use the $SU(2)_{28}$ braiding with twists as in [H6, input (T)](half-e8-channel.md). Let $X=V_1$, $a=V_{10}$, $n=2N$ and $U_1,\ldots,U_{n-1}$ be the open caps on $\operatorname{Hom}(a,X^n)$. Put $q=e^{i\pi/30}$ and
$$
B_i=q^{1/2}1-q^{-1/2}U_i,\qquad
R=q^{-3/2}B_{n-1}^{-1}\cdots B_1^{-1}.
$$
The matrix for the cell rotation moving the first two strands to the end is $R^2$, and the seam cap is $R^{-1}U_{n-1}R$. In particular the rotation on the ten-legged lowest line is $q^{-12}=e^{-2\pi i/5}$. Reversing the braiding conjugates the formula in the real open path basis. This is a label of the local box, without an assertion about the lowest *energy* on a long ring.

## 1. Why the crossing occurs

Use the adjunction convention of H21. A vector of grade $a$ is represented by $\hat\psi=(1_a\otimes f)\bar R_a$ with $f:\bar a\to XW$, $W=X^{n-1}$. In the first-strand bend, tensoring on the left with $1_{\bar X}$ moves the algebra leg past $\bar X$ by $c_{a,\bar X}^{-1}$. The cap and cup have grade zero. Consequently the bend is the composite
$$
(1_a\otimes\mathrm{ev}_X\otimes1_{WX})
(c_{a,\bar X}^{-1}\otimes1_{XWX})
(1_{\bar X}\otimes\hat\psi\otimes1_X)R_X .
$$
Here the cup is $R_X\colon1\to\bar XX$ and the cap is $R_X^*$. For the identification with H21's adjoint cup and cap on the self-dual strand, see the [cup comparison in the review](reviews/probe-seam.md#independent-review-by-gpt-62-sol-17-december-2026). Naturality on $\bar R_a$ and the hexagon give
$$
(c_{a,\bar X}^{-1}\otimes1_{\bar a})(1_{\bar X}\otimes\bar R_a)
=(1_a\otimes c_{\bar a,\bar X})(\bar R_a\otimes1_{\bar X}).
$$
Thus the induced operation on $f$ is exactly the left bend of [A1](annulus-lattice.md) with puncture $(\bar a,c_{\bar a,-})$ in the centre of the **source** category $SU(2)_{28}$. This use of a braid on the source does not require the even half-$E_8$ category to be braided.

For this lift, naturality in $f$ moves it through the crossing. Apply the hexagon to $c_{XW,\bar X}$ and slide $W$ past the cup by
$$(c_{W,\bar X}\otimes1_X)(1_W\otimes R_X)
=(1_{\bar X}\otimes c_{W,X}^{-1})(R_X\otimes1_W).$$
The remaining curl is $\theta_X^{-1}$ by A1 item 4. The resulting formula is
$$
L_X f=c_{W,X}^{-1}(\theta_X^{-1}\otimes1_W)f .
$$
It moves the first strand through each of its neighbours with the inverse braid. The trace metric on this simple open module can differ from H21's Hilbert metric only by an overall factor, by irreducibility and self-adjointness of all the open caps.

## 2. Passing to the caps

On two fundamental strands the nontrivial channel is $V_2$. By balancing the square of the braid on that channel is $\theta_2/\theta_1^2=q$. The squared eigenvalue ratio of the unit and $V_2$ channels is $\theta_2^{-1}=q^{-4}$. To fix the relative sign, write the braid as $b(1+tU_i)$ with $b^2=q$. The braid equation and $U_iU_{i+1}U_i=U_i$, $U_i^2=(q+q^{-1})U_i$ give
$$t(1+(q+q^{-1})t+t^2)(U_i-U_{i+1})=0.$$
The two adjacent caps differ, for example on the multiplicity space of $X$ in $X^3$. Balancing rules out $t=0$ and distinguishes $t=-q^{-1}$ from $-q$. This gives the displayed $B_i$ up to an overall sign, immaterial for the cell rotation and seam conjugation. Since $\theta_X=q^{3/2}$ the claimed formulas follow.

On the one-dimensional space at $n=10$ every cap vanishes. Hence $R^2=q^{-3}q^{-9}$ there. The fifth power is one, consistent with the unit twist of $V_{10}$. This one-dimensional calculation does not make the vector at larger size a rotation eigenvector.

## 3. Diagnostic and scope

The [six-cell test](../tests/test_ten_leg.py) extends the candidate ten-strand vectors by an adjacent cup. The reduced representation has dimension eleven. Starting with the same added cup on the path from $0$ to $10$ in $A_{29}$, apply matching open cap words on both sides to construct a comparison matrix. The test checks its isometry, all open caps, the seam and the cell rotation. Both mirror choices match the corresponding conjugate height subspace to the tested tolerance. The wrong mirror fails the rotation comparison. This can check the formula after a chirality is chosen, but the real height data alone cannot select the physical chirality.

The estimate in [A6](annulus-fields.md) still requires a normalised probe and a lower bound at positive heat time. A formula for the reduced matrix makes that test more accessible. It supplies neither required estimate.
