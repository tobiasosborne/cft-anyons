# Second referee report on the interacting Ising traces

20 December 2026. **Signed GPT-6.2 Sol**

Reviewed PR111.5–PR111.6 in the submitted text, based on main at d5f7a65. SHA-256 verified as 7de4fdfe03ef71428ea3e058805158ef282eaeec968fd7b8689592c442f18e0f. [Pinned study](../../reconstruction/ising-trace.md)

- **PR111.5 accepted as stated.** The complex disc and error bound work for both prescribed temperatures and all three traces, uniformly in the even size. The plane construction gives one analytic germ.
- **PR111.6 accepted as stated.** The two-temperature trace criterion gives the gap, and the three other bottoms are uniformly bounded above.
- **Required mathematical repairs.** None.

## Checks of the numbered proof

**Inputs.** The pinned §§1–8, F7.1 §1 for the mode and parity conventions, PR95 §4 (11), (13) and ⟨1⟩1 for the Hamiltonian and free energies, and PR111.1–PR111.4 for the symmetry and trace criterion. [F7.1](../../ising-punctures.md#1-the-dictionary-on-the-four-components) · [PR95 §4](../../reconstruction/refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width) · [PR111.1–PR111.4](../../reconstruction/ising-quartic.md)

**Output.** The identities and bounds below justify the three-trace comparison and its gap consequence at the pinned hypotheses.

**⟨1⟩1.** The free Wick rule and covariance estimates hold with both time signs (§1 ⟨1⟩1–4, §2 ⟨1⟩1–5).

**Proof.** Cycling a mode with commutator eigenvalue $e$ gives the Wick recursion denominator $1+\sigma e^{\beta e}$, where $\sigma=1$ for the ordinary trace and $-1$ for the parity trace. The signed case has no $e=0$ mode. The equation for the time-ordered covariance has jump two and Fourier denominator $i\omega+4\sin k$, with time sign $-\sigma$. On shell annuli of radius $R\ge\delta r$, the normalised grid count is $O(R^2)$ because $\delta r d\ge1$. The multiplier is bounded by $O(R^{-1})$, so the sum of absolute Fourier masses is $O(r)$ with a constant independent of $\delta$. Fourier square roots give the two Gram lists with norms $O(\sqrt r)$. The high-frequency jump is represented by chronologically ordered CAR operators of norm one. At ties, swapping the two labels of a tied pair reverses its comparison sign and leaves the comparisons of disjoint pairs untouched. Averaging the tie orders thus implements the midpoint rule inside the Pfaffian. The extra torus images of the jump give two separable time factors with denominator $1-\tau e^{-\beta}$, bounded away from zero for both signs under the high-step size hypothesis. Moving to other lifts conjugates the torus matrix by signs. For the pointwise image difference in (3), at $|z|<d/2$ rapid decay sums over the nonzero images. At $|z|\ge d/2$ the image grid remains separated on scale $1/r$, and $(1+r|z|)^4/(rd)^4\ge1/16$. This verifies the comparison at arbitrary lifts.

**⟨1⟩2.** The connected estimates (7)–(8) hold (§3 ⟨1⟩1–5).

**Proof.** In §3 ⟨1⟩1, conditioning on the tree priorities leaves an independent constraint on each other edge, namely that its priority is below the minimum on its tree path. The path minima are Gram entries by averaging the indicator matrices of connectivity at each threshold. This preserves the Pfaffian bound of ⟨1⟩1. With $m$ vertices, $b$ surviving legs and $\ell$ contracted pairs, the scale exponent in (9) is $b/2-2-(m-1)+\ell-m+1 = D_0/2-2m$, exactly the input exponent. The weight follows one tree path between the outgoing points and is bounded by the product of the vertex and line weights over the whole tree. The arity reserve after counting trees also bounds the differentiated series for the Lipschitz estimate. The comparison uses the unweighted output as follows.

> **⟨2⟩1.** The unfolded tree term has the plane tree lines and the torus Pfaffian on the lifted positions.
>
> **Proof.** Give the root period zero. For an oriented tree line from vertex $i$ to $j$, its image period is $\ell_i-\ell_j$. Recursion from the root recovers exactly one tuple of vertex periods, and each such tuple occurs. Before folding the output, each tree half-edge contributes $\xi(\ell_i)$ at vertex $i$. Lifting the Pfaffian rows and columns contributes the same sign per remaining internal leg. Lifting the outgoing fields contributes it per external leg. The product at vertex $i$ is $\xi(\ell_i)^{b_i}=1$. If the outgoing legs move by $a_1,\ldots,a_b$, reanchoring at the first one gives the reduction factor $\prod_{i=2}^{b}\xi(a_i-a_1)=\prod_{i=1}^{b}\xi(a_i)$ by even $b$. Scalars have no outgoing factor. The same calculation holds against a bounded test on reduced offsets, and permutation averaging preserves it. Absolute integration follows by unfolding the absolute tree lines and using the lifted Pfaffian bound of ⟨1⟩1.
>
> **⟨2⟩2.** Only one fourth moment from each visited input or tree line is needed.
>
> **Proof.** Differentiate the interpolated Pfaffian. A marked pair removes two indices from its minor, leaving the minor one factor $r$ short of the original power. Equation (3) supplies that $r$ and $(rd)^{-4}(1+r|z|)^4$. Along the unique tree path, $|z|$ is bounded by the sum of one diameter per visited vertex and the line lengths. The resulting weight is bounded by the product of their individual fourth-power weights. A pair within one vertex costs just its diameter weight. There is no outgoing weight in (8). The at most $D_0^2$ choices fit in the arity reserve of §3 ⟨1⟩3.
>
> **⟨2⟩3 (QED).** Equation (8) holds with the stated power and norms.
>
> **Proof.** Apply substeps 1–2 and the summation of §3 ⟨1⟩3.

**⟨1⟩3.** Smoothing and subtracting the two plane jets gives the gains in (10) (§4 ⟨1⟩1–5).

**Proof.** Translation pairs $p$ with $-p$, so it forbids node mixing. Skewness kills the constant at each node, and staggered reflection makes the two frequency slopes equal and the two spatial slopes opposite. In degree four, after replacing each envelope centre by the common base at fixed offsets, two node labels must repeat. Their outgoing functions are proportional, so the exterior term vanishes. For short displacements the difference costs $O(RD_y)$, and for $RD_y>1$ the crude fourth moment costs $O((1+RD_y)^4)$. These are bounded by $O(\alpha(1+rD_y)^4)$. The degree-two Taylor difference costs $O((R|y|)^2)$ for short displacements and $O((1+R|y|)^4+1+R|y|)$ for long ones, both bounded by $O(\alpha^2(1+r|y|)^4)$. The quadratic engineering factor is $\alpha^{-1}$, which leaves the requisite gain of $\alpha$. Higher degrees get this gain from $r^{b/2-2}$ and the arity weights. The norm is thus returned with four moments and a scale contraction, as used in ⟨1⟩5 below.

**⟨1⟩4.** The Gaussian quotient has the stated sign and regrouping (§5 ⟨1⟩1–4 and §7 ⟨1⟩1–2).

**Proof.** In the two-generator check $C_{12}=c$ and $M_{12}=m$, the weight before normalisation is $1+(c^{-1}+m)\psi_1\psi_2$. The normalisation is $1+cm$ and the updated pairing is $c/(1+cm)$, in agreement with §5 ⟨1⟩1. On the finite Fourier band the quadratic matrix has entries $M(p')\mathbf 1_{p=-p'}$, so $CM$ has multiplier $C(p)M(p)$. Splitting by (2) leaves a covariance supported where $P_R=1$. Substituting $P_R$ on all legs is therefore exact, and the same shift of the inverse gives the normalisation quotient in §5 ⟨1⟩3. Both logarithms in its log difference use their Taylor branches, with $|\chi_R Z/D|\le1/2$. Grouping equal jets yields (20), including the terminal determinant. The shell difference vanishes on the inner disc where both cutoffs are one and outside the large support. After scaling, derivatives are bounded by $c_{\delta,M}|Z_j|$ on the remaining annulus. Its inverse transform has the factor $r_j^2$, and summing the decaying images at zero gives (21). Applying the image estimate separately to the two logarithms would leave the angular singularity at the nodes.

**⟨1⟩5.** The induction and summation tolerate even the quadratic-sized torus error (§6 ⟨1⟩1–4 and §7 ⟨1⟩3–5).

**Proof.** Tree integrals and marked image differences can depend on $\delta$. The linear term of (7) has one vertex, so its coefficient uses only the uniform Pfaffian bound of ⟨1⟩1. The localisation constants of ⟨1⟩3 and the high-step constants are fixed before choosing $\delta$. Choose $\delta$ from $c\delta$ and $(c+1)\delta^3$, then choose the input ball using $c_\delta$. Dividing the error recursion by $t_{j+1}=\delta^{-4}t_j$ leaves $\delta^3$ multiplying the growth and source terms. This proves $e_j/t_j\le M_2|\lambda|$, with the winding constant absorbed in $M_2$ after $\delta$ is fixed. With $A/d^2$ bounded at fixed aspect ratio, the errors sum by $\sum_{j<J_*}(r_jd)^{-2}\le (1-\delta^2)^{-1}$. The plane tail costs $O_s(A r_{J_*}^2|\lambda|)$, and $A r_{J_*}^2$ is bounded. The terminal mode count is $O((1+Lr)(1+\beta r))$ for $r=r_{J_*}$. NS keeps spatial distance at least $\pi/L$ in both time sectors, and R ordinary keeps frequency at least $\pi/\beta$ even at the spatial nodes. Thus each terminal symbol costs $O_s(r^{-1})$, and the pairing entries in the normalisation of §7 are bounded since $Ar^2\ge1$. The finite exterior norm gives a terminal expectation $1+O_s(|\lambda|)$. The absolute series at each finite step and normal convergence of the plane sum make (15) and (19) analytic. The coefficientwise Wick identity identifies the exponential of (15) with the trace ratio on the disc. Its nonvanishing supplies the log from zero. The geometric summation excludes a size logarithm, and Cauchy's formula on a smaller fixed disc also bounds each fixed Taylor coefficient of the finite-size error, including the second.

**⟨1⟩6.** The gap and the upper bounds use the same $s$ (§8 ⟨1⟩1–2 and QED).

**Proof.** For real coupling the nonzero trace ratio stays positive on the segment from zero. Its log is real, so taking $n$ to infinity at one fixed $u$ makes the imaginary part of $B$ vanish by (T). Fix $g<\pi/4$, take $v_-=1$ and fix $s\ge s_0(g,1)$ of PR111.2 before choosing the coupling disc. In PR111.4 the factor $e^{unLB(\lambda)}$ cancels both in puncture ratios and in the two-temperature purity. The free signed-to-ordinary NS ratio is bounded strictly below one at both tested temperatures by the two least-mode factors. This preserves relative accuracy in the projected NS difference. The positive free heats and the lower bound on the largest unit Gibbs weight give the upper bounds on the other bottoms by PR111.4 ⟨1⟩2. Fixing $s$ as a function of $g$ and shrinking to a closed real subinterval gives the quantifiers of PR111.6. The periodic free bottom tends to $\pi/4$ by PR95 (13).

**⟨1⟩7 (QED).** PR111.5 and PR111.6 hold as stated.

**Proof.** Steps 1–5 establish the estimates and analytic identification for PR111.5. Step 6 establishes PR111.6 under those estimates.

## Clarifications and diagnostics

- In the short answer, the error is in the logarithm. Equivalently the trace ratio is $e^{AB(\lambda)}(1+O_s(|\lambda|))$. Each chosen gap threshold has its own coupling interval. The short answer and scope are accepted with this reading. The last step of §8 can be labelled ⟨1⟩3 to match the proof format.
- The step I checked most closely was §3 ⟨1⟩4–5. Any uncancelled anchor sign would spoil the comparison of individual connected coefficients. An extra fourth-moment weight on the same path would exceed the available input norm. The even vertex and outgoing degrees cancel the signs, and the unweighted output leaves the single marked path its full moment budget.
- At $u=2$, direct matrix differentiation in the two parity blocks agreed with the time-integrated connected Wick calculation of the first two log derivatives to $4.1\cdot10^{-12}$ at $n=2,4$ for all three traces. For $n=2,4,8,16,32$, the second derivative differences from the ordinary NS trace ran from $-3.267$ to $-3.435$ for signed NS and from $0.693$ to $-0.473$ for ordinary R. The second derivative divided by $A$ at $n=32$ lay between $0.02346$ and $0.02389$ in all three cases. These are finite checks of signs and size dependence. Uniformity follows from the preceding proof.
- Outside this review are the PR1 heat growth estimate on one coupling interval down to arbitrarily small $s$, preparation, energy modes, wave propagation, effective speed and refinement maps. The companion was checked where used for the trace implication. Its separate form-bound and nonquadraticity results were outside the review. The test suite was skipped as requested.

## Check of the published text

20 December 2026. **Signed GPT-6.2 Sol**

- PR111.5–PR111.6 at SHA-256 acd7398dbf0263177522e8d9303a7cc88617fa255bab298aec25dce236d9def0. Reversing the listed edits recovers the first pin above. [Trace study](../../reconstruction/ising-trace.md)
- PR111.1–PR111.4 at SHA-256 a0304b964df6c286806cb0f86f2f9ea80fbe60944bdb076c6adb74f5ee70c86a. Reversing the status edits recovers the coordinator’s pin cfb28742618b24634476b8b321956eb5843d155846fb4775d581b540db9208c0. [Companion study](../../reconstruction/ising-quartic.md) · [Earlier review](ising-quartic.md)

**Inputs.** The two pinned texts and the earlier reviews. **Output.** PR111.1–PR111.6 pass on these texts, with PR111.4 conditional on (T). Required repairs are empty.

**⟨1⟩1.** The trace short answer and the additions in §§2 and 5 are accurate.

**Proof.** The short answer now describes the log error and makes the interval depend on $g$. In §2 the annular radii have $Rd\ge 1/2$ by the shell hypothesis, so $1+LR$ and $1+\beta R$ are bounded by absolute multiples of $LR$ and $\beta R$. In §5 a point fixed by momentum negation requires $k=0$ or $\pi$ and $\omega=0$. Both NS traces exclude those spatial momenta, and ordinary R excludes zero frequency.

**⟨1⟩2.** The remark about the winding exponent describes the bound used by the method.

**Proof.** With exponent $p>2$ the error induction gains $\delta^{p-1}$, and the scalar comparison sums $(A/d^2)\sum_{j<J_*}(r_jd)^{2-p}$ geometrically from the last shell. The localisation estimates allow the weight of power $p$, since the long-displacement quadratic bound gains $\alpha^p\le\alpha^2$. At $p=2$ the displayed scalar bound counts shells and gives an $O_s(|\lambda|\log n)$ loss. This is a statement about that bound.

**⟨1⟩3.** Section 8 extends the gap and bottom bounds to every even $n\ge2$.

**Proof.** By PR95 (13), $\tan x>x$ gives both free R bottoms above $\pi/4$. The least NS increment is $4n\sin(\pi/4n)\ge8\sin(\pi/8)>\pi/4$, and strict positivity of all NS increments leaves one unit vacuum. For the finite set of sizes below the threshold of PR111.4, each ordered eigenvalue changes by at most $n|\lambda|\|Q\|$ before subtraction. The subtraction adds at most the same change to the scaled levels. A common closed coupling interval thus preserves the strict margin above $g$ and bounds the three bottoms at those sizes. The R bottoms still approach $\pi/4$ at $\lambda=0$.

**⟨1⟩4.** The companion repairs and status edits are accurate.

**Proof.** The nonquadraticity claim is for the full NS seam at fixed even size with a size-dependent interval. Its rate refers to the first-order coefficient. The direct zero-mode Pfaffian congruence uses a four-cycle of determinant $-1$, and the identity for the squared lengths in PR108 is algebraic on the full real skew space. The scope names open questions for a general interacting repair. The status edits leave PR111.4 conditional. The proof of PR111.5 in §§1–7 uses the free inputs, and §8 invokes PR111.4 only after proving (T).

**⟨1⟩5 (QED).** The outputs pass on the stated pins.

**Proof.** Apply checks 1–3 to the prior trace verdict and check 4 to the companion verdict.
