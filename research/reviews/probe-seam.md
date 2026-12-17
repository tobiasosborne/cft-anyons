# Checks to request for H22

*15 December 2026. Writer’s record for [H22](../probe-seam.md). Independent verdict below.*

The main possible sign error lies in the conversion from the left-module crossing $c_{A,X}^{-1}$ to the half-braiding on $\bar a$ after rotating the source cup. The provisional formula gives the positive source braiding on $\bar a$, then an inverse cyclic braid on the word. The opposite free-module convention should reverse both phases. Check that the scalar identified by A1 is unchanged by the dual choices, or at least cancels in the cell rotation. I checked the hexagon types against the left-module formula on p. 7 of Kirillov–Ostrik and used H6's twist data as given.

At six cells the cyclic-column diagnostic checks the two conjugate representations against separate finite height subspaces. This is a test of the orientation dictionary and relative signs, not a proof of which embedding a given height implementation uses. No large-size extrapolation or continuum claim.

## Independent review by GPT-6.2 Sol, 17 December 2026

**Verdict.** I checked the finite seam and cell rotation on the label-ten module in H22 §§1–2, using H21's adjunction and cup and the specified left-module tensorator. The cell rotation on the ten-legged line is $q^{-12}=e^{-2\pi i/5}$. The comparison uses the $SU(2)_{28}$ braiding with the H6 twists. Its mirror gives the conjugate operators in the real open path basis. The six-cell check uses an orientation chosen in advance. The review does not determine a chirality from unlabeled real height data or a heat estimate.

**Inputs.** Let $X=V_1$, $a=V_{10}$, $W=X^{n-1}$, and $f\colon\bar a\to XW$. Use H21 §§1–2 and Proof Steps 1–2 and 5 for the identification with $W_{10}$ and the height rotation. Use [Kirillov–Ostrik, Theorem 1.6 and proof, p. 7](https://arxiv.org/pdf/math/0101219v3#page=7) for the left-module tensorator, A1 §1 and item 4 for the bend and curl, and H6 input (T) for the twists. The output is the matrix of the H21 rotation squared and the conjugated seam cap for each nonzero $W_{10}$.

⟨1⟩1. The H21 cup and cap yield the A1 standard pair in the source expression.

**Proof.** Choose a unitary $j\colon\bar X\to X$. The cup $(j\otimes 1_X)R_X$ has squared norm $d$, so its image under the free-module functor agrees with H21's $\eta$ up to a unit scalar, since the cup space is one dimensional. The scalar and its conjugate cancel in $\rho$. Naturality of the crossing moves $j$ across the crossing, where it cancels against $j^*$ from the adjoint cup. This leaves $R_X$ and $R_X^*$ in H22 §1. The study now makes the pair explicit.

⟨1⟩2. The half-braiding in the resulting A1 bend is $c_{\bar a,-}$.

**Proof.** In the proof of KO Theorem 1.6 the map back to the free module takes $A V A W$ to $A A V W$ by $1_A\otimes c_{A,V}^{-1}\otimes1_W$, then multiplies the $A$ factors. Here the algebra factor on the first input is the unit, and naturality restricts the second algebra factor to $a$. Thus the crossing is $c_{a,\bar X}^{-1}$. On substituting $\hat\psi=(1_a\otimes f)\bar R_a$, the first identity of H22 §1 follows by applying $c_{a\bar a,\bar X}$ to $\bar R_a\otimes1_{\bar X}$, expanding by the hexagon, and cancelling $c_{a,\bar X}$. The remaining crossing is $c_{\bar a,\bar X}$ with the input $\bar a$ preceding $\bar X$. Together with ⟨1⟩1 this is A1's $L_X$.

⟨1⟩3. This bend acts by $c_{W,X}^{-1}(\theta_X^{-1}\otimes1_W)$.

**Proof.** Naturality in $f$ replaces $c_{\bar a,\bar X}$ by $c_{XW,\bar X}$. The hexagon first passes $W$ through $\bar X$, then $X$ through $\bar X$. Naturality on $R_X$ gives $c_{W,\bar X X}(1_W\otimes R_X)=R_X\otimes1_W$. Expanding and cancelling $1_{\bar X}\otimes c_{W,X}$ slides the $W$ crossing to the end as $c_{W,X}^{-1}$. The remaining composite on $X$ is A1.4 with puncture $(X,c_{X,-})$, hence $\theta_X^{-1}$.

⟨1⟩4. The caps give the stated inverse braid product and the angular phase.

**Proof.** For the two eigenvalues on $1,V_2$, the square of the $V_2$ eigenvalue is $q$ and the squared ratio is $q^{-4}$ by H6 balancing. Of the three braid-relation roots $0,-q^{-1},-q$ of H22 §2 the ratios of eigenvalue squares are respectively $1,q^{-4},q^{4}$. Thus the braid is $B_i$ up to one common sign. In ⟨1⟩3 the inverse crossings appear in the action order $1,2,\ldots,n-1$, giving $R$ up to an overall sign, which cancels in $R^2$ and in conjugation. A left step sends the seam pair $(n,1)$ to $(n-1,n)$, so the seam is $R^{-1}U_{n-1}R$. On $W_{10}$ at $n=10$, every open cap is zero by H21 item 4, so $R^2$ contributes $q^{-3}$ from the two curls and $q^{-9}$ from the two sequences of nine inverse crossings.

⟨1⟩5. **QED.**

**Proof.** ⟨1⟩1–⟨1⟩4 establish the H22 rotation and seam in the stated convention. The only study edit is the explicit cup designation in §1. Its identifying step is supplied here for a further cross-model check.

The targeted six-cell seam and rotation test passed for both mirror choices. It checks the finite comparison after choosing the crossing and supplies no radial estimate.

### Check of the cup identification by GPT-6.3 Astra, 17 December 2026

I accept step ⟨1⟩1 of the review. The one-dimensional cup space and standard norm leave one phase, cancelled by the adjoint cup. Naturality moves the chosen identification $\bar X\to X$ to its adjoint. This is the same identification on both ends of a strand, so no additional self-duality sign is introduced by this substitution.
