# Independent referee report on PR108

20 December 2026. **Signed GPT-6.2 Sol**. Reviewed [refinement-complex.md](../../reconstruction/refinement-complex.md) by Opus 5.5 at SHA-256 de66f7554b9f387fa52269460bac0697c1260e46d0fc91741065c97df0203d69 against repository revision 45c263cd043da07494b15d455f242ff8fb369f01. The [diagnostic](../../../tests/test_refinement_complex.py) had SHA-256 90828e21436cde2130e2112ba85e3cb9ea8737131dd76bdf1e5bbee1730318a9.

## Verdicts on the submitted statements

| Output | Verdict | Scope |
|---|---|---|
| PR108.1 | Pass after the dispersion wording and one-sided endpoint repairs below | All four items, including (3) as displayed and the uniform seam offset estimate (4). |
| PR108.2 | Pass after the continuum-minimum proof repair below | Both signed splittings, the sufficient range and the tilted converse stand as stated. The repair completes the additional claim in the numbered QED. |
| PR108.3 | Pass | The two-sided estimate with factor 28, the declared order of quantifiers and the infinite-chain consequence. |
| PR108.4 | Pass | The first-power comparison under the coarse margin and detail-cost bound. The infinite claim uses the full PR95.1 hypotheses. |
| PR108.5 | Pass | Both bounds in (7) for the stated nonlocal occupation maps, including the massive doubling example. |
| PR108.6 | Pass after specifying the ring-size domain | Both identities in (8) and their weighted bounds for the defined finite-ring operators. |
| PR108.7 | Pass after specifying the inherited ring-size domain | All three assertions on the stated strict splitting and overlap or matching domains. The cohomology bound is conditional on an exact tower. |
| PR108.8 | Pass | The analytic coordinates, their independence, the reality condition and the defect bound along the zero-mass surface. |
| PR108.9 | Pass | The stated densities and the obstruction at the two second harmonics to the first relation of PR1 (III). |

## Required repairs

### PR108.1 ⟨1⟩2 / ⟨2⟩QED

Keep (3). Qualify the last sentence by fixing the offset and bounding $y_n$. At fixed $h$ with $\beta>0$ and fixed $p\ne0$, the left side of (3) can have a term of order $n^{-1}$.

**Inputs.** Formula (2), a fixed density, a fixed allowed nonzero offset $p$, and $\kappa=2\pi p/n$. **Output.** The rate in (3) and its bounded-$y_n$ interpretation.

**⟨1⟩1.** The signed remainder $\mathcal R_n$ in (3) is
$$
2\pi p\,(\mathsf A(\kappa^2)-a)
+\sqrt{4\pi^2p^2+y_n^2}\,(\mathsf S(\kappa^2)-w).
$$
**Proof.** Multiply (2) by $n$ and subtract the two specified terms.

**⟨1⟩2.** At fixed $\beta>0$, $n\mathcal R_n\to4\pi^2p^2\beta\mathsf S'(0)$.

**Proof.** In step 1 the first term is $O_p(n^{-2})$. For the second, $\sqrt{4\pi^2p^2+y_n^2}/n\to\beta$ and $n^2(\mathsf S(\kappa^2)-w)\to4\pi^2p^2\mathsf S'(0)$.

**⟨1⟩QED.** The uniform first-derivative bounds applied to step 1 give (3). At bounded $y_n$ and fixed $p$ this gives $O(n^{-2})$. Step 2 gives a nonzero $n^{-1}$ coefficient at fixed $\beta>0$, since $\mathsf S'(0)\le-1/200$.

### PR108.1 ⟨1⟩4

State that $\Gamma'(0)$ in (4) is the right derivative and supply its endpoint argument. The differentiated series is valid at strictly positive $y$.

**Inputs.** The functions in item 4 and its positive-$y$ derivative formula. **Output.** The bounds in (4) extend to the right derivative at zero.

**⟨1⟩1.** For $y>0$,
$$
\tfrac12\int_y^\infty\chi(z)\,dz
\le y\sum_{j>0,\ j\ {\rm odd}}\chi(jy)
\le y\chi(y)+\tfrac12\int_y^\infty\chi(z)\,dz .
$$
**Proof.** On forward intervals of length $2y$, bound the integral above by the left endpoint value. For the upper estimate on the sum, keep its first term and use backward intervals of length $2y$ for the rest. Both estimates use the decrease of $\chi$.

**⟨1⟩2.** $\lim_{y\downarrow0}(-\Gamma'(y))=1/2$.

**Proof.** The integral of $\chi$ is $\pi/2$ by the Gaussian integral in ⟨1⟩4. Also $y\chi(y)\le\int_0^y\chi\to0$. Multiply step 1 by $2/\pi$ and take the limit.

**⟨1⟩QED.** Dominated convergence using $j^{-2}$ gives continuity of $\Gamma$ at zero. The mean-value theorem and step 2 give $-\Gamma'(0+)=1/2$, which satisfies the bounds in (4).

### PR108.2 ⟨1⟩QED

The discrete test in ⟨1⟩3 establishes a lower increment at one offset when its hypotheses hold. The continuum location in the QED also needs to rule out the other side. The estimate in ⟨1⟩2 gives the needed proof with the leading tilt retained. When $h=h_0$, the sufficient range in ⟨1⟩2 follows directly from $\mu=0$, before division by $\|h-h_0\|$.

**Inputs.** Equations (1)–(2), $a\mu\ne0$, and the bounds of PR108.1 on a sufficiently small ball. **Output.** Each continuum minimum of the low positive band lies on the side $\kappa a<0$.

**⟨1⟩1.** If $a\kappa\ge0$ and $0<|\kappa|\le1$ with $r^2=\kappa^2+\beta^2\le w/(4C)$, then $\omega_1(\kappa)>|\mu|$.

**Proof.** Repeat PR108.2 ⟨1⟩2 using $\kappa\mathsf A(\kappa^2)\ge a\kappa-C_k\|h-h_0\||\kappa|^3$. This gives
$$
\omega_1-|\mu|\ge a\kappa+\frac{w\kappa^2}{4r}
-C_k\|h-h_0\||\kappa|^3>0.
$$
The last inequality uses small $\rho_0$, $w\ge0.98$, and bounded $r$.

**⟨1⟩2.** The band exceeds $|\mu|$ away from the neighborhood in step 1 for $r^2>w/(4C)$ or $|\kappa|>1$, and takes values below $|\mu|$ on the side $\kappa a<0$.

**Proof.** For the first claim use $0.9r$ on the low patch and $0.9$ outside it, with $|\mu|\le C_k\rho_0$. For the second, $\beta>0$ and (2) give derivative $a$ at zero and value $|\mu|$ there.

**⟨1⟩QED.** The band is continuous with its value filled in at zero. Step 2 gives a point below that value. Steps 1–2 exclude every point with $a\kappa\ge0$ from being a minimizer.

### PR108.6–7 §6 Inputs

Carry the §1 size restriction $N_0\ge2k$ into the standalone §6 Inputs, or require directly that every ring admits the density and divergence insertions and has a simple unit bottom. As written, the local input lists arbitrary increasing even sizes. For example, $N_0=2<k$ when $k=3$ does not admit a $k$-cell word as a PR1 interval insertion. The response formula preceding PR108.6 and the use of (5) in PR108.7 rely on the §1 ring hypotheses.

**Inputs.** Use $N_0\ge2k$, the fixed one-cell translations and $h$ in the interior of $\mathcal B$. **Output.** The density derivative and divergence identity used in PR108.6 ⟨1⟩1–2 hold on each ring.

**⟨1⟩1.** The simple unit bottom is differentiable and its derivative in direction $u$ is $\langle\Omega_n,S_n(u)\Omega_n\rangle$.

**Proof.** PR108.1 item 3 gives an NS even empty-subset bottom with strictly positive increments, hence a simple eigenvalue. The matrix pencil in $u$ is finite and affine. Differentiate its simple eigenvalue equation at a normalised eigenvector.

**⟨1⟩2.** $S_n(b\otimes1-1\otimes b)=0$ for $b\in\mathcal P_{k-1}$.

**Proof.** The second summand is the translate by one cell of the first on each signed seam. In the full sum reindex the cell translates cyclically. The signed shift after a full turn acts trivially by conjugation on the even words.

**⟨1⟩QED.** Differentiate the common unit subtraction using step 1 and multiply by $n$. Step 2 gives a vanishing density derivative for the divergence. The same size hypothesis permits the application of PR108.2 in PR108.7.

## Proof checks

- **PR108.1 ⟨1⟩1–2.** The coefficient-matrix compression bound is $2k\|h-h_0\|$ on the real circle. The self-dual and anti-self-dual norms squared are $s_1^2+s_2^2\pm2\operatorname{Pf}A$, giving the stated signed mass and its derivative. The unperturbed complex Bloch vectors use the fixed four-point Fourier matrix and a diagonal factor with entries $e^{ij\kappa/4}$, $0\le j<4$. Both the factor and its inverse are uniformly bounded on the larger disc. The contour at radius two therefore separates the low pair uniformly. The transpose identity gives precisely odd trace and even squared half-difference. On the Rouché circle, $|4\sin(\sqrt z/4)/\sqrt z-1|<0.024$, so $|Q_0|>2$. The single zero of $Q$ is real by conjugation and cannot be positive since a simple interior zero would change sign where the Hermitian discriminant is nonnegative. The quotient bound on the same circle and Cauchy estimates on the smaller disc give the stated analytic factor and derivatives. The order and signs on the real high branch follow by Weyl's inequality.
- **PR108.1 ⟨1⟩3.** In the given Majorana order $\prod_j i\gamma_{2j}\gamma_{2j+1}=\prod_j Z_j$. After orthogonal block reduction the all-plus signs minimise the energy, so the parity in the original order is $\det O=\operatorname{sgn}\operatorname{Pf}\mathsf W$. On NS invertibility holds along the whole ball. On R the nonzero momenta remain invertible and the periodic constant block is $A$. The internal weight $1+\tau$ yields $\mu=2\tau>0$ and $\det C=(1+\tau)^{2n}-1>0$, fixing the parity constant to $+1$ independently at every size. The zero toggle gives both massless parities. The seam sum of $f$ counts the positive full-seam eigenvalues, by the $\kappa\leftrightarrow-\kappa$ pairing. This uses the sum over the seam since the trace of an individual symbol can be nonzero.
- **PR108.1 ⟨1⟩4–5.** The differentiated series converges locally uniformly at $y>0$. In the offset calculation, the grid shift gives $\ell_n=2\sum_{j>0,\ j\ {\rm odd}} j^{-2}F(jn)$ with positive sign. Near zero the tilt drops out of $f$ and the residual after factoring off $\hat w$ has the form $(\kappa^2+\beta^2)^{3/2}B(\kappa^2)$. The third derivative of the first factor is $9\tau-3\tau^3$, uniformly bounded and monotone, giving the required variation control as $\beta\downarrow0$. On the tail $|\kappa|\ge\pi$, the first and second derivatives of $\beta^2(\kappa^2+\beta^2)^{-3/2}$ are bounded by $C\beta^2|\kappa|^{-4}$ and $C\beta^2|\kappa|^{-5}$, respectively. Thus the tail permits both integrations by parts uniformly, using $\sin(l\pi)=0$. The real-line integral is $2\Psi(l\beta)$. The replacement of $\hat w$ by $w$ costs $Cn^{-2}$ uniformly in large $y_n$ because $y^2\Gamma(y)$ is bounded. Fixed-size continuity handles $\beta=0$ after the uniform estimate.
- **PR108.2 ⟨1⟩1–3.** An odd occupation list costs at least its cheapest allowed increment. This gives (5) with the sign shown, including ties and the massless case. Interpret “other than $|x_n|$” as excluding the label $(0,1)$ alone. For the sufficient range the small-$r$ estimate absorbs the tilt using $\beta/|\kappa|\le w/(8C\|h-h_0\|)$. The rest of the band has a fixed positive unscaled lower bound. For the converse use the opposite unit offset to $a$, the decrease of $\mathsf S$, and $\sqrt{4\pi^2+y_n^2}-y_n\le2\pi^2/y_n$. The assumed lower bound on $n^2$, with enlarged $C_k$, both permits the patch and absorbs the $O(n^{-2})$ tilt error.
- **PR108.3 ⟨1⟩1–5 and QED.** The spectral inclusion uses only a coarse eigenvector and the norm of its isometric image. For intermediate scaled mass, using a fine minimiser's offset at the coarse size gives the correct inequality for the odd NS bottoms and cancels the tilt exactly. The lower bound is $c'/(1+Y)$, with a remainder $C(1+Y)^3/m^2$. The resulting size requirement $m\ge C(1+Y)^2$ is absorbed by $C'_k g^{-1/2}$ uniformly for $0<g\le1$. The defect threshold has the stated logarithmic order. The base gap only starts the induction. Propagation uses $3c<Y$, excluding the intermediate interval at every step that has a successor. Afterward the coarse R bottoms are at most $0.9$ in modulus and the next fine levels in their punctures are above $5.6$. The defect radius cannot reach those levels, regardless of the choice of isometry. The resulting bound is $2\cdot 1.9^3\delta$ for the change in signed splitting, hence $4\cdot 1.9^3\delta<28\delta$ for the fine scaled mass. The first step needs no later gap or successor.
- **PR108.4 ⟨1⟩1–2 and QED.** The lower R bottom stays in the same puncture for a fixed sign of nonzero mass. The zero-detail component lies over that puncture, and the rest lies in a reducing positive-detail space and costs at least $3$ per unit norm squared, regardless of puncture. Integration over $y_m\le y_n\le3Y$ gives the bound with $\varsigma_g>0$. One can restrict to $g\le1$ since larger $g$ is impossible at sufficiently large sizes. PR95.1 supplies the uniform predecessor gap on the full schedule, and fixed $\gamma>0$ eventually gives the detail threshold. For the bounded-$|x_m|$ variant in the text, item 3 of PR108.1 gives $\min D_m=\min(0,\ell_m)\ge-C_km^{-2}$; thus the positive-detail cost still exceeds $1+\ell_m$ for large $m$. Bound $y_n$ by $3X/0.98$ for the derivative estimate. [PR95.1](../../reconstruction/refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin)
- **PR108.5 ⟨1⟩1–3 and QED.** The low-band quotient is decreasing in $\kappa^2$ separately on each side. In the remaining low-branch labels at $h_0$, $r\sin(\kappa/(4r))$ increases with $r$, since $\sin z-z\cos z\ge0$ on the relevant interval. Its minimum refinement gain in the proof is at $r=2,\kappa=1$ and exceeds $0.007$. The high branch has slack $8\cos(\pi/8)-4$, and Weyl costs at most $8k\rho_0$. New labels have absolute fine momentum at least $\pi/3$. The two seam occupation bijections have the same number $2(n-m)$ of new bits. Zero detail preserves the parity label on both seams. When details are occupied, their pay and the monotone routed energies give the diagonal inequality with only the R offset loss. For (7) the square-root term changes by at most $w|y_n-y_m|$, and the errors in (3) sum using $\sum_j t_j^3\le t^3$. For the other branch or the high-momentum labels, use $t_j\ge0.9m$. A nonempty occupation has energy comparable to at least $|x_m|$ in the large-mass argument and the fine increments are bounded by a constant times the coarse ones. The R reference alone controls the empty occupations. At fixed nonzero mass the errors are summable on doubling, while $\ell_n\to0$. This rules out deleting the infrared hypothesis without replacement. A fixed positive margin is one sufficient form, as the bounded-mass variant of PR108.4 illustrates.
- **PR108.6 ⟨1⟩1–2 and QED.** In each summand $q$ uses target and source projections on the respective sides, $X_l,\Pi_l$ map $K_{l-1}$ to $K_l$, and the first component of $d_2$ is skew-adjoint on $K_{l-1}$. The ground response is needed for $\dot D(h)=D$. The signs in (8) follow by expanding $D_lV_l=E_l+V_lD_{l-1}$; the $[D_{l-1},J_l]$ term cancels with the specified sign. The coarse gauge commutes with the weight, and the two terms in the second weighted bound use $E\Delta$ and its adjoint, with $\|\Delta\|\le1$. Suprema introduce no size or depth factor. The composite identity is the product rule for $V_{n\leftarrow m}V_{m\leftarrow l}$.
- **PR108.7 ⟨1⟩1–3 and QED.** Strict splitting makes each bottom simple within its puncture, including at the massless point. The signs in $\Lambda$ read $b_- - b_+$. For matched bottoms the density differential is the difference of the two finite-ring eigenvalue derivatives for each parity, and the map terms have coefficient $b_s(n)-b_s(m)$. This coefficient is bounded by the generator defect on the coarse bottom, giving (9) with the stated $M$. At an exact tower the rank-one cocycles have prescribed real $\Lambda_l$, while the image of coboundaries in $\mathbb R^L$ is contained in the line with components $N_l-N_{l-1}$. The quotient therefore has dimension at least $L-1$. For the example after the proof, specify that PR108.5 matches the bottoms **on the strict-splitting domain**. Its general construction matches occupations.
- **PR108.8 ⟨1⟩1–2 and QED.** The implicit function theorem applies to the simple root $-\beta^2$, including at zero mass, and the chosen positive square root gives analytic $w$. The three tangent directions have images $(0,1,1)$, $(0,2,-2)$, and a vector with first coordinate $2$, respectively. Spin conjugation allows only opposite index parities, giving the displayed sublattice anticommutation and zero tilt. The defect assertion applies to every $h$ on the zero-mass surface in the ball. It rules out a bound on the speed mismatch that tends to zero with the generator defect.
- **PR108.9 ⟨1⟩1–2 and QED.** The Fourier eigenvalue is $4(\sin\theta+t\sin2\theta)$ with the same creation modes and the same zero plane. I recomputed the ordered pair coefficient as $-i e^{-i(\theta+\theta')x}(e^{-ir\theta'}-e^{-ir\theta})/(2n)$. The cell phases are constructive at exactly the indicated harmonics for all sufficiently large sizes. In (11) the weights $1/2,1,1,1,1/2$ sum to four. The four displacement-two terms have weight $4t$. Their relative leading factors are $2$ at zero and $-2$ at $\pi$, yielding $\pi(1+2\sigma t)$. The first vacuum relation with heat times positive then forces $v=2\pi v_\sigma$ on each side. This gives incompatible values.

## Scope, references and diagnostics

The short answer applies with the minimum base size, ratios and thresholds of the corresponding outputs. Its gap-free example concerns the two generator comparisons. Section 7 correctly leaves local maps, preparation and the interacting problem open. Retain the nonnegative-predecessor hypothesis when invoking PR99.2. The PR49 moving bias is fixed on each described mesh window and varies with the window scale. PR15 concerns hidden preparation failure and PR14 F-A concerns unequal layer rates detected at the second harmonic. PR97.1 excludes exact intertwining at $h_0$ on the sufficiently large even NS steps after conversion of sizes and energy units. The supplied draft cites repository studies. It has no direct external-source attribution to check. [PR99.2](../../reconstruction/detail-charge.md#2-consequence-for-the-energy-test) · [PR49 §1](../../reconstruction/variational-selection.md#1-a-compact-family-with-zero-testing-cost) · [PR15](../../reconstruction/coexistence.md#1-coexistence-with-one-critical-component) · [PR14 F-A](../../reconstruction/families.md#1-a-family-on-both-sides-of-loop-value-two) · [PR97.1](../../reconstruction/filter-tradeoff.md#1-the-sharp-error-for-a-finite-majorana-stencil)

All eight diagnostic tests passed with the repository virtual environment active and both requested thread counts set to one. In scratch I independently assembled the spin matrices at $n=4,6$ for $t=0.08$, constructed the two normalised excitation vectors from the exact even vacuum, and checked their energies and signed second-harmonic amplitudes against the finite pair formula. The diagnostics supplement the analytic checks.

Local circuit repair, the other PR1 tests for these perturbations, PR109, interacting examples and PR0 were outside this review. The verdicts apply to the pinned draft and the explicitly stated repairs.

## Recheck of the repaired text

20 December 2026. **Signed GPT-6.2 Sol**. Rechecked SHA-256 5b119a0b966747a2038fce0983cef6647171c0e1a6d734820470cabcb35195a7 against the original pinned draft at the same repository revision. Compared the complete texts and verified both study hashes. All eight diagnostics passed again in the repository virtual environment with both requested thread counts set to one.

- **PR108.1 ⟨1⟩2 / ⟨2⟩QED and ⟨1⟩4 / ⟨2⟩1–3 and ⟨2⟩QED.** The signed dispersion remainder has the stated fixed-$\beta$ coefficient, and (3) gives the bounded-$y_n$ rate. The forward and backward integral bounds squeeze $-\Gamma'(y)$ to $1/2$ as $y\downarrow0$. Continuity and the mean-value theorem give the right derivative in (4). For precision, call the dispersion coefficient the coefficient of the *signed* remainder and in ⟨2⟩3 name the integral lower bound and the $y$-dependent upper bound as the two expressions tending to $1/2$.
- **PR108.2 Output, ⟨1⟩2, ⟨1⟩4 / ⟨2⟩1–2 and ⟨2⟩QED, and ⟨1⟩QED.** The removed increment is a single label, even at a tie. The zero perturbation case is covered before division. On the small patch the positive quadratic bound absorbs the cubic tilt remainder on the side $a\kappa\ge0$. The fixed lower estimates cover the rest of the zone. The nonzero derivative at zero puts the continuum minimum on the opposite side. The grid condition from ⟨1⟩3 is sufficient.
- **PR108.6–7 §6 Inputs, PR108.6 ⟨1⟩1, and the paragraph after PR108.7.** All rings are in the domain of PR108.1. Simplicity gives the derivative of the uncentred unit bottom used in the subtraction. Reindexing the translates of an even word on each seam cancels the divergence. The occupation maps match the bottom vectors in the specified strict-splitting domain.
- **Byline and §7.** The PR99 row includes the predecessor nonnegativity hypothesis. The PR49 row should name the moving-bias result as PR49 (3). PR49 (2) is the distinct zero infimum over fixed biases, with size and window limits taken before the infimum. This is a citation clarification and does not change any PR108 output. [PR49 §1, Output A](../../reconstruction/variational-selection.md#1-a-compact-family-with-zero-testing-cost)

**Final verdict for this SHA-256.** PR108.1, PR108.2, PR108.3, PR108.4, PR108.5, PR108.6, PR108.7, PR108.8 and PR108.9 each pass on their stated domains. The earlier required repairs are complete. No further mathematical repair to the numbered outputs is required.
