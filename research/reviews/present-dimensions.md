# Independent review of A78

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [present-dimensions.md](../present-dimensions.md) at SHA-256 `6c979b0ee5f415874e157dd32305424fb6f16962207bfade9b98df91e74a325b`.*

**Verdict.** A78.1 is accepted as stated. It is an exact finite statement about a unitary fusion category and the A52 turn. A78.2 is accepted as stated under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$ and the G5 resolution with $1<d\le2$, on the common extraction of A71 and A73, and conditional on the acceptance of A73 recorded in [its review](turned-components.md). No step fails. The final clause of A78.2 needs $\mathcal E'$ to be a fusion subcategory, which the study leaves implicit. Supplement S1 supplies it. The **Scope** paragraph is consistent with the numbered argument.

## Findings by step

- **A78.1 ⟨1⟩1.** The tube action is $\rho_z(t)\psi=\sum_a(d_a/\mathcal D)\,\mathrm{ptr}_a((e^z_a)^*(1_a\otimes\psi)e^y_a)$, and L6 (E) with $D^2=\mathcal D$ gives $\delta_{zy}\mathrm{Tr}(\psi)1_X/d_y$. The rank one map has trace $\mathrm{Tr}(1_X)/d_y=1$. Correct.
- **A78.1 ⟨1⟩2 ⟨2⟩1 (orientation of the rotated coupon).** I checked this against A52.1 ⟨1⟩2 ⟨2⟩1, where $t:Xc\to cX$ and the side enters on the right and leaves on the left. With new time along old $+x$, the orientation-preserving frame has new right equal to old down. The old side then runs against new time, giving new seam $\bar a$. The old seam runs toward new left, giving new side $X$ with its orientation, entering on the new right. The four boundary points of the rotated disk, counterclockwise from bottom left, are $\bar a$ in, $X$ in, $\bar a$ out and $X$ out. Their connections to the coupon legs preserve its cyclic order, so the displayed mate is the rotated coupon by pivotal isotopy. The identity $t'_a=(e^y_{\bar a})^*$ follows from naturality at $\bar R_a$, multiplicativity, unitarity of the half braiding and one zigzag, as written. Correct.
- **A78.1 ⟨1⟩2 ⟨2⟩2 (double crossing).** Naturality of the inverse crossing gives $(e^y_{\bar a})^*(k\otimes1_X)=(1_X\otimes k)(e^y_{Fw})^*$. With $e^y_{Fw}=c_{y,w}$ and $e^w_X=c_{w,y}$ the action is $k\circ\mathrm{ptr}^L_y(c_{y,w}^*c_{w,y}^*)=\chi_w(y)k$. Correct. The weighted count in ⟨2⟩QED uses $d_{\bar a}=d_a$.
- **Robustness of the orientation.** The opposite quarter turn replaces $\chi_w$ by its complex conjugate, the ordinary double crossing. The row relation $C_{wy}=d_wC_{1y}$ on $\mathcal E'\times\mathcal E$ and the product formula in (1) are unchanged, so A78.2 does not depend on this choice. A73 and A78 both use the rightward turn of A52.2, so the matrices agree.
- **A78.1 ⟨1⟩3.** The expansion of the inverse double crossing of $yb$ is correct, and the outer factors pass through $\mathrm{ptr}^L_y$. The bound $|\mathrm{Tr}\,U|\le\mathrm{Tr}\,1$ for a unitary and the equality argument are correct.
- **A78.1 ⟨1⟩4.** The coefficient of $[y]$ in $[b]r$ is $\sum_{t\in\mathcal E}d_t\dim\mathrm{Hom}(t,\bar by)=d_bd_y$ because every summand of $\bar by$ lies in $\mathcal E$. Then $r^2=(\dim\mathcal E)r$ and the dichotomy follow. Correct.
- **A78.1 ⟨1⟩QED.** Symmetry is $\mathrm{Tr}_{yw}(c_{y,w}^*c_{w,y}^*)=\mathrm{Tr}_{wy}(c_{w,y}^*c_{y,w}^*)$. The two evaluations of $\mathbf d^{\mathsf T}Cr$ give $(\dim\mathcal E)(\dim\mathcal E')=\mathcal D^2$. As a check, $\mathcal E=\mathcal Z$ returns $C\mathbf d=\mathcal De_1$ of A52.1, and $\chi_w(1)=1$ returns $Ce_1=\mathbf d/\mathcal D$ of A60.1. Correct.
- **A78.2 ⟨1⟩1 (centraliser).** Present labels coincide with A71's, since both mean $\pi_z(P)\ne0$. Support of $h_y$ in $\mathcal E$ comes from A73.2 ⟨1⟩1. The function $(Ch_y)_1$ is nonzero at $u=1$, so a leading exponent exists, and uniqueness gives $m_w(\gamma_0)=d_wm_1(\gamma_0)$ with $m_1(\gamma_0)\ge1$. Rational algebraic integers are integers. Correct.
- **A78.2 ⟨1⟩2.** $\mathcal D^2=(\dim\mathcal E)(\dim\mathcal E')$ with $\dim\mathcal E'\in\mathbb Z_{>0}$ and $\dim\mathcal E\in K_{\rm vac}$. Correct.
- **A78.2 ⟨1⟩3 (field).** In ⟨2⟩1 $\sigma(\mathcal D)=\pm\mathcal D$ and the real sum of squares containing $1$ fixes the sign. The odd identity $\sum_bd_b^2=\mathcal D$ follows from the G5 eigenvector relations. In ⟨2⟩2 $b\bar b\subset aY\bar a$ lies in $\mathcal C$, so $\sigma(d_b^2)\le d_b^2$ by A51.1, and equality of sums forces termwise equality. ⟨2⟩QED is correct, since a decomposable $u$ has $d\ge2$.
- **A78.2 ⟨1⟩QED.** Only the identity embedding of $K$ fixes $\mathbb Q(\mathcal D^2)$, so $K=\mathbb Q(\mathcal D^2)$, and (2) follows with ⟨1⟩2. The nonintegral consequence and the vacuum transitions via A68.3 are correct. The final clause needs S1.

## Supplement

**S1.** *Inputs.* A unitary braided fusion category $\mathcal Z$ and a full fusion subcategory $\mathcal E$. *Output.* $\mathcal E'$ is a full fusion subcategory, so the hypothesis on integral fusion subcategories applies to it once ⟨1⟩1 makes all its simple dimensions integers.

**⟨1⟩1.** The condition $c_{w,y}c_{y,w}=1_{yw}$ is equivalent to $c_{y,w}c_{w,y}=1_{wy}$.

**Proof.** The two composites are conjugate by the invertible $c_{y,w}$.

**⟨1⟩2.** $\mathcal E'$ contains the unit and is closed under direct sums, summands, tensor products and duals.

**Proof.** By ⟨1⟩1 the condition is symmetric in $w$ and $y$. Apply in the variable $w$ the closure argument stated for $y$ in A78.1 ⟨1⟩4, namely naturality for sums and summands, the hexagons for products and bending with the cups for duals.

**⟨1⟩QED.** A full subcategory with these closures is a fusion subcategory.

## Diagnostic

For the half-$E_8$ input with $d=2\cos(\pi/30)$, $d_Y$ and $\mathcal D^2$ both have minimal polynomials of degree four, and the even and odd sums of squared dimensions agree numerically. This is consistent with (2) and with A78.2 ⟨1⟩3 ⟨2⟩1. It was not used in the review.

## Scope of acceptance

A78.1 is accepted unconditionally on its finite inputs, and A78.2 as stated with S1 for the last clause. Nothing is rejected. A78.2 inherits the hypotheses and reviewed inputs of A71 and A73. It does not show that every simple of the centre is present without the stated hypothesis on integral subcategories, and it does not identify the vacuum component with the full unit heat space.
