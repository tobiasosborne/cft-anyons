# Independent review of PR166

*23 December 2026 · gpt-6.2-sol · Author of the submission is Claude Opus 5.6*

I verified the five SHA-256 pins before reading the submission.

| File | Verified SHA-256 |
|---|---|
| [propagation.md](../../../reconstruction/diagonal-propagation/propagation.md) | `8df232008fc81ba1074657963e9cfe3dc750676fc0c670a3d2af93d28dcceaf7` |
| [lattice.md](../../../reconstruction/diagonal-propagation/lattice.md) | `d214a5a6a0977b969da06bd20ce7f4c3a06dbf28d6c320e9e708a3fef4aa4598` |
| [extensions.md](../../../reconstruction/diagonal-propagation/extensions.md) | `fd6f4599ab301cd9eeb437222c274bc8a231762463e272e7740e5f522296d55a` |
| [stretch.md](../../../reconstruction/diagonal-propagation/stretch.md) | `c032238ba4aeff302b0fd12dc4753ee5316be39b78bf573d38c426a990402f12` |
| [README.md](../../../reconstruction/diagonal-propagation/README.md) | `cff4ab891920073e8492331d63182ab25aa910f2101e16b732fde5ee3bc661a0` |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| DP1(i) | Accepted | Bounded separate holomorphic extensions over the two real intervals give (1) with the same bound. |
| DP1(ii) | Accepted | For the stated opposite interval widths there is a branch point at the stated boundary point. This is sharpness for the two-strip function problem. |
| DP2(i) | Accepted | For each mark of length less than one half, the spatial orbit smoothed by heat is real analytic in Hilbert–Schmidt norm. |
| DP2(ii) | Accepted | Equality of the two time-saturated von Neumann algebras for each short arc. |
| DP2(iii) | Accepted with stated repair | Under (N), (DR) and the two memberships in $N^{(w)}$, the window is exactly (2). Use interior rectangles as in finding 7. |
| DP2(iv) | Accepted | For the two memberships in $N^{(0)}$, (3) and all three bounds hold. |
| DP2.1 | Accepted | One space with the simple bottom and preparation by arbitrarily short marks. The applications paragraph needs finding 8. |
| DP2.2 | Accepted with stated repair | The short-mark algebras in arbitrary disjoint arcs have one positive window. Put the square root inside the inverse hyperbolic sine. |
| DP3(i) | Accepted | The heat bound gives finite $f$, the stated bound on all $\kappa_n$ and the stated square bound on $2\mathcal N$. |
| DP3(ii) | Accepted | (Sq) gives the two stated bounds including the first size. |
| DP3(iii) | Accepted | Uniform bounded shapes for even $\ell\ge\nu$ and real $s\ge\nu$, including zero transfers. |
| Lemma R(a) | Accepted with stated repair | Oriented basis changes for ordinary puncture traces of general labelled torus diagrams. Specify the seam comparison and the orientation. |
| Lemma R(b) | Accepted | Reflection and adjoint of a band, with the coupon read in the transported frame. The diagonal row is Hermitian and commutes with its strand rotation. |
| Lemma R(c) | Accepted | Even diagonal sizes at least $2\nu$ with the stated aspect bound. |
| Lemma S | Accepted with stated repair | Both diagonal readings, including kernels, with (1) unchanged. The parity choice, box centring and reflected column reading need findings 2 and 5. |
| DP4 | Accepted with stated repair | Finite-size separate bounds in both diagonals, conditional on (L) and (Sq). Uses the repaired Lemma S. |
| DP5 | Accepted with stated repair | The marked trace limit and both restricted readings hold with findings 1–3 and 5. The translation limit is on coupon conjugations, with a choice of phase origin in each momentum class. Two punctures survive. |
| DP6(i) | Accepted | Conditional on (CG) on the space in question. For the proposed application this is $\mathcal H_1$ with its restricted marks. |
| DP6(ii) | Accepted | With (A0) and the stated duality for the short-mark algebras, (CG) has the constant $6$. |
| DP6(iii) | Accepted | Under the separate scaled-circle data, with the bound $4\pi^2/3$ as stated. |
| DP7 | Accepted | The abstract Fock data have precisely the two propagation properties and the preparation-algebra conclusion stated. |
| DP8 | Accepted with stated repair | One pair of strips for both signs for the specified neutral marked square traces. Specify the orientation, slack and padding in findings 3–4. |
| DP9(i) | Accepted | For the strictly positive, turn-odd path and even sizes, including the Hessian inequality. |
| DP9(ii) | Accepted | For the discrete modes and nonzero temporal frequency modulo $2\pi$, including spatial frequency zero. |
| DP9(iii) | Accepted | The constant $12$ for all the stated $n,j,\kappa$. |
| DP10 | Accepted with stated repair | The reflected strip norm bounds the permitted disjoint insertions. Uses the repaired Lemma S and DP4. |
| README | Accepted with stated repair | Conditional neutral readout with the scope corrections in findings 1 and 6–8. |

## Imported inputs checked

- **PR149 PL1, Lemma T and ⟨1⟩4 / ⟨2⟩2.** Lemma T takes continuous real data with two bounded strip extensions and gives the diamond tube with the same bound. The Gaussian Fourier regularisation gives decay in the maximum of the two Fourier coordinates, and the three-lines argument restores the bound. The characteristic-function step needs a positive finite measure and a complex neighbourhood of zero. DP2 uses the smoothed Hilbert–Schmidt vector's positive spectral measure, so it needs neither the reflection hypotheses of PL1 nor its spectral cone. [Plane study](../../../reconstruction/transfer-readout/plane.md#2-two-perpendicular-reflections-give-the-cone-between-them)
- **PR149 circle.** (TC) requires the same pair of strips for two signs *and* the turned momentum–energy inequality. CR1 uses time order with later marks to the right, a time-zero exchange pair and a separating trace test from irreducibility. The direct cone and (Gen) in CR2, the product assumptions in CR3 and the density and commutant inputs in CR4 are additional. DP2 supplies a different neutral trace test, and DP8 concerns only the form of (2) for the stated square traces. [Circle study](../../../reconstruction/transfer-readout/circle.md#1-the-circle-data)
- **PR151 VR0(iv), (Heat), and PR156.** VR0(iv) identifies the checkerboard's trace with the positive sandwich and the turn with A52.1. Only the data (F) conclusion needs nonvanishing throughout the chosen size set. Its diagram identity applies at even sizes with zero transfers too. Both studies define (Heat) by the same upper bound on $\varepsilon_n$ on $2\mathcal N$. DP3 rederives the needed implication and rectangular bounds from the turn. No CF theorem enters its proof. For the guide's comparison the strict joint test implies a positive limiting lower bound by VR5(e), and CF3 excludes decay in that situation. [VR0](../../../reconstruction/vacuum-return/closed.md#1-families-of-transfers) · [VR4 and VR5](../../../reconstruction/vacuum-return/limits.md) · [PR156](../../../reconstruction/casimir-floor/proof.md)
- **PR154.6 ⟨1⟩2.** The bounded spectral-band averages converge weakly by entrywise convergence in a pure point basis. DP2 substitutes invariance of the commutant for the exterior commutation premise of PR154.6 and proves the additional ultraweak span statement. A simple ground is unnecessary for this import. [Analyticity study](../../../reconstruction/rectangular-traces/analyticity.md#g-pr1546-analytic-time-dependence-excludes-locality)
- **A1 and A47.1.** A1 gives the unitary rectangular bend, compatibility under composing bends, and the scalar $\theta_p^{-1}$ for first-to-last full passage. The inverse convention gives $\theta_p$. A47.1 uses special whole-cell diagrams for its output. Its cut argument with rectangular morphisms and zero spaces is extended to arbitrary oriented labels, downward duals and coupons by A52.1 ⟨1⟩1. A1's one-strand bend works without the one-strand vacancy assumption. [A1](../../../annulus-lattice.md#2-results) · [A47.1](../../../torus-words.md#1-cutting-the-torus)
- **A52.1, A60.1, A78.1.** A52.1 gives the fixed invertible quarter-turn matrix on ordinary traces for arbitrary morphism coupons. Its trace-basis proof includes rectangular closures and empty cut spaces. A60.1 (1) gives the dimension weights in each direction and A78.1 gives the absolute bound via a unitary double crossing. A52.1 also gives the band adjoint. A52.2 ⟨1⟩3 explicitly gives the transpose of the adjoint, using nested duality, when a reflected word is read transversely. That word reflection is useful for Lemma S and DP8 beyond the special positive column of A52.2. [A52](../../../turned-ring.md) · [A60.1](../../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) · [A78.1](../../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings)
- **PR10 §1 and A24 §1.** PR10 supplies a symmetric self-dual strand and a generating cell for general input, using a word containing all simples and the unit. Its T-A ⟨1⟩2 verifies the row and column parity in the checkerboard. A24 gives the spherical turn. The turn is a linear bend on a face and has no general square-root rule. A rigid transport of a composite together with its reading frame is a different operation. [PR10](../../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer) · [A24](../../../turned-strip.md#1-the-cut)
- **DP7 analytic input.** I checked the Fourier–Bessel coefficient and expansion for order zero, the large positive zeros and the large-argument derivative estimate. Integrations by parts with $-\rho^{-1}\partial_\rho\rho\partial_\rho$ give arbitrary inverse powers of $\mu_j^2$, and the derivative estimate at the zeros gives $g_j=O(\mu_j)$. The massive kernel is also verified below. [DLMF 10.23.19–20](https://dlmf.nist.gov/10.23.E19) · [DLMF 10.21(vi)](https://dlmf.nist.gov/10.21.vi) · [DLMF 10.17(ii)](https://dlmf.nist.gov/10.17.ii)

## Step checks

Nested numbers are local to the parent step.

| Output | Step | Check |
|---|---|---|
| DP1 | ⟨1⟩1 | The strip for the tangent argument is one-to-one onto the right half-plane. Its positive real axis maps to the real logarithm. Taking the argument of the tangent gives (1). |
| DP1 | ⟨1⟩2 | The real variables are onto $\mathbb R^2$ in logarithmic coordinates, so the input of Lemma T applies. |
| DP1 | ⟨1⟩3 | The slit root has a branch on $\operatorname{Im}z<\pi/2$. The denominator stays at least $\pi/2$ from zero on the two-strip cross and dominates at infinity. At $iu_0$ the two angles are $\pi/4$. The square has a simple zero on a transverse slice because $a'_1\ne0$, precluding a holomorphic root there. |
| DP1 | ⟨1⟩QED | Both conclusions concern the real germ and its extension. |
| DP2 | ⟨1⟩1 / ⟨2⟩1 | Both shadows have separation $1/2-|I|$. The spatial displacement is $(y,-y)$. Interior rectangles suffice. |
| DP2 | ⟨1⟩1 / ⟨2⟩2 | Cyclicity makes the trace the Hilbert–Schmidt matrix coefficient at $B$. The spectral parameter contributes $2\pi q$. The positive even moments give an exponential moment for a smaller radius. |
| DP2 | ⟨1⟩1 / ⟨2⟩QED | The square of the norm of the complex orbit uses $4\pi|\operatorname{Im}y|$, giving $\rho/2$. |
| DP2 | ⟨1⟩2 | The eigenvalue difference is output minus input. The eigenspace averages lie in the invariant commutant. A trace-class functional is approximated uniformly on the orbit by finite-matrix functionals. Uniqueness of the coefficients for a uniform limit of trigonometric polynomials gives the asserted ultraweak span. |
| DP2 | ⟨1⟩3 | The two heat factors on the commutator give the stated opposite exponential signs. The interval of translations inside $K$ is nonempty since $|I|<|K|$. Real analytic uniqueness and dense heat range remove the smoothing. Time invariance and the commutant span give equality. |
| DP2 | ⟨1⟩4 / ⟨2⟩1 | The $\xi$ interval of $X$ is bounded by $1-\ell-w-3\varepsilon,1-\ell-\varepsilon$. The $-\eta$ interval is bounded by $\varepsilon,w+3\varepsilon$. At time zero use $I\equiv(1-\ell,1)$, $J=(r_1,1-\ell-r_2)$. This gives the four distances in their stated order. The window for $X$ is inside $(0,1)$ and the choice of $\varepsilon$ depends on gaps and $u$, independent of $m$. |
| DP2 | ⟨1⟩4 / ⟨2⟩2 | The displacement in time is $(\sigma,\sigma)$, so $\sigma=iu$ has no factor of two. At both vertical signs the strip-angle test is the product test. On the positive side the two heat factors give $ac_u$. On the negative side move the final $e^{-iuD}$ to the front of the trace to get $c_ua$. Use finding 7 at strip endpoints. |
| DP2 | ⟨1⟩4 / ⟨2⟩3 | The open real ordered simplex is a uniqueness set locally and the complex time domain is connected. At $t_i=1/2-iv_i$ the imaginary heat factors telescope into the indicated time conjugations. Each end still has positive real heat, so the boundary evaluation is valid. |
| DP2 | ⟨1⟩4 / ⟨2⟩QED | $C^*$ is in $N(K)$ by the two memberships and invariance. The normal trace pairing with $C^*$ is the square of the smoothed Hilbert–Schmidt norm. |
| DP2 | ⟨1⟩5 | Strictness allows $w\downarrow0$. The endpoint chord of the concave function gives the lower bound. Squaring on $0\le y\le1$ gives $\sqrt{(1-y)/(1+y)}\ge1-y$, and integration gives the cubic error. |
| DP2 | ⟨1⟩QED | Every generator of any $N^{(w')}$ lies in each $N^{(w)}$ under (A0), because these algebras are time invariant. Conversely each mark belongs to some $N^{(w')}$. |
| DP2.1 | ⟨1⟩1 | The nonpositive spectral differences kill the simple bottom after subtracting the scalar at zero. Pass through heat and marks to kill the dense prepared span. Adjoints give the positive case. |
| DP2.1 | ⟨1⟩QED | The invariant commutant span of DP2 shows that the commutant is scalar. |
| DP2.2 | ⟨1⟩1 | The two subarc gaps increase and the compact comparison set obeys $x,y<G$. The square root belongs inside the inverse hyperbolic sine. |
| DP2.2 | ⟨1⟩2 | Both generators lie in $N^{(w)}$. DP2(iii) applies with their own gaps and the same $w$. |
| DP2.2 | ⟨1⟩QED | Each set of generators is star closed. Commutation passes to the two von Neumann algebras by taking commutants. |
| DP3 | ⟨1⟩1 | The first row gives $J$. The absolute entry bound and positivity give sector comparison and $c_1$, for example the maximum absolute column sum enlarged to one. The even-time root limit gives the unit top and doubling inequality. |
| DP3 | ⟨1⟩2 | $0\le2n\Lambda_n-n\Lambda_{2n}\le\log(1+E)$. The sum of the scaled dyadic decrements is bounded by $(2/3)\log(1+E)$. At $n\in2\mathcal N$, comparison at time $n/2$ gives the extra factor $1+E$. |
| DP3 | ⟨1⟩3 | The square trace sees a top eigenvalue. In the doubled denominator $\|T_{2m}\|^m=e^{2fm^2+\kappa_{2m}/2}$. The numerator is at most the square of the unit square trace. |
| DP3 | ⟨1⟩4 / ⟨2⟩1 | Normalise each eigenvalue by $e^{fm}$. For $s\ge m$ use its $m$th power and the power sum. For $s<m$ turn at the two dyadic time neighbours and use convexity. Bracketing costs at most a factor two in the aspect. |
| DP3 | ⟨1⟩4 / ⟨2⟩QED | Turn at the dyadic time neighbours with the first dimension an arbitrary even $\ell$. Those rectangles have aspect bounded in terms of $h/2$. Convexity also covers real $s$. |
| DP3 | ⟨1⟩QED | The first square is finite and can enlarge $Q$ when deriving (Sq) from (Heat). The displayed $E$-only bound is for $2\mathcal N$. |
| Lemma R | ⟨1⟩1 | A quarter turn is A52.1. A shear of the temporal seam is a full bend on the original slice, up to convention. Finding 5 spells out why the matrix is independent of the labels and decomposition into generators. |
| Lemma R | ⟨1⟩2 | The reflection of $\xi$ is $(-x,-t)$, obtained by first reflecting time then rotating the entire frame. Thus $g^*$ is read along $+x$. Reflection of $\eta$ gives $(x,t)$ and the $-x$ reading. The uniform row is its own adjoint. Translating its two cuts by one strand gives the same bend at each end. |
| Lemma R | ⟨1⟩3 | On the diagonal square of side $l$, a $t$ slice closes after $l$ cells and winds for $l/2$ times with a unitary shift of $l/2$ cells. The even positive powers of $R_l$ give the large-$k$ comparison by a power sum. Quarter-turning the diagonal rectangle and using the absolute matrix bound gives the small-$k$ comparison. |
| Lemma R | ⟨1⟩QED | Reverse directions use inverse bends and inverse basis matrices. No parity symmetry of the category is used. |
| Lemma S | ⟨1⟩1 | The ordinary Hilbert–Schmidt square is the adjoint gluing, with periods $(2l,0),(0,2n)$. |
| Lemma S | ⟨1⟩2 | Both copies have one $\eta$ interval of width at most $s+\omega$. Cut an $l$-row strip around it. The complementary $2n-l$ rows give HS square $d(4n-2l,2l)$. Since $2\delta n\le l\le n$, its aspect stays bounded. |
| Lemma S | ⟨1⟩3 | All four coordinate formulas and reductions modulo $(l,\pm l)$ hold with parity-matched origins. The claimed simultaneous half-cell centring is unsupported. Finding 2 gives the correct windows and retains the distance $\mu-1$. |
| Lemma S | ⟨1⟩4 / ⟨2⟩1 | Split each gap near its midpoint at an integer time. The closing translation of the $t$ cycle is unitary. A fixed trace matrix and HS Cauchy–Schwarz bound the two complementary strips. |
| Lemma S | ⟨1⟩4 / ⟨2⟩2 | The half-turn takes horizontal coupons to isometric duals. Copies 1 and 4 occupy disjoint cells in one time window. With total heat exponent $\tau_H$, use exponents $2\tau_H/k$ for each positive $k$ and $\infty$ for the coupons. |
| Lemma S | ⟨1⟩4 / ⟨2⟩3 | Copies 2 and 3 lie on the half-integer columns. Their composites are read in the transported frames. Reflection of their $t$ strip gives $(g^*)^\vee$ when read in $x$, which preserves the split. B-cut columns give the positive sandwich read on $2\tau_W$ cells. The trace uses total heat exponent $2l$ and norm degree $4$ per original mark. See repair 2. |
| Lemma S | ⟨1⟩4 / ⟨2⟩QED | Both $\tau_H,\tau_W\ge\mu-4$ for large $n$. The aspect constants depend only on $\delta$, and DP3 applies to the two even circumferences. |
| Lemma S | ⟨1⟩QED | Take the square root of the bound on $\|\Gamma\|_2^2$ before applying ⟨1⟩2. This gives degree two in each norm in (1). |
| DP4 | ⟨1⟩1 | $(0,-2n),(n,n)$ is positive in the ordered space–time basis, with determinant $2n^2$ in $(\xi,\eta)$. The $n$ rows close with an $n$-strand translation up to convention. Choose cuts of one parity and use the free margins. Fix the positive $\eta$ strand translation for the sign of $U$. |
| DP4 | ⟨1⟩2 | Apply Lemma S to each cluster with margins proportional to $\delta n$. Use $\|XY\|_2\le\|X\|_2\|Y\|_2$ and the total free row bound, which follows from $\|R\|^{2n}\le d(2n,2n)$. |
| DP4 | ⟨1⟩QED | $R^2$ has a positive spectral calculus on its support. The real parts of both exponents stay positive. Their sum is $(m_1+m_2)/2$, so the imaginary parts cost no norm. Exchange the diagonals for the second strip. |
| DP5 | ⟨1⟩1 | After $F\mapsto e^{-f/2}F$, each period scales by $e^{-f\ell}$ and the bottom is $-\kappa_n$. Applying the aspect bound at $nb/2$ and squaring the rank estimate gives the $i^{-2}$ tail. |
| DP5 | ⟨1⟩2 | Finite matrix corners give contraction and the adjoint. Pad missing eigenvalue ranks by $+\infty$ and missing matrix entries by zero. Every consecutive pair of trace insertions has positive heat, so cutting each heat factor controls the trace error and the finite corner converges. |
| DP5 | ⟨1⟩3 / ⟨2⟩1 | The coefficients are squares times positive heat. On a smaller rectangle Cauchy's bounds are $O(n^{-1})$ in each lattice index. For $|\delta_{ij}|\le n/4$, $|\sin(2\pi\delta_{ij}/n)|\ge4|\delta_{ij}|/n$. With $2K/n\to\rho$, the averaged phases for $|\delta_{ij}|\ge1/\rho$ have modulus at most $2/3$ eventually. Taking the real part of $\phi_n(0)$ minus the average gives the tail bound with no cancellation. Fix $\rho$ before using the ultrafilter, then send $\rho$ to zero. |
| DP5 | ⟨1⟩3 / ⟨2⟩2 | Inside one puncture the twist cancels from momentum differences. Bounded representatives modulo $n/2$ add on an ultrafilter-large set before taking the limit. The resulting integer differences implement the even-translation action. Finding 1 limits the absolute-translation assertion. |
| DP5 | ⟨1⟩3 / ⟨2⟩QED | Strong continuity follows on finite spans and then on all of $\mathcal H$ by unitarity. |
| DP5 | ⟨1⟩4 | Isotony, identity, adjoints and covariance use the compact support collar and the sequence implementing the reverse translation for equality. |
| DP5 | ⟨1⟩5 | Uniform clearance on an enlarged rectangle gives one Lipschitz bound and independent grid choices. For each fixed other variable the bounded analytic family has an ultrafilter limit locally uniformly by normality and uniqueness. Grid points with $i-j$ even are dense asymptotically. Finding 3 identifies $h=f$ in the stated time convention. |
| DP5 | ⟨1⟩6 | A single puncture trace is allowed in DP4. The global heat tail dominates every restricted trace and the chosen labelled ranks respect the puncture. No additional uniform bound is required. |
| DP5 | ⟨1⟩7 | The square limit obeys $z=Cz$ and all $z_p$ are nonnegative. The first row gives $z_1>0$. If only that coordinate survived the first row would give $z_1=z_1/\mathcal D$. |
| DP5 | ⟨1⟩QED | Use DP2 on the whole space and on each nonzero puncture, with the (A0) qualification in (iv). |
| DP6 | ⟨1⟩1 | For each fixed $|u|<\rho$, choose $k$ large so the $k$ steps of size $u/k$ fit. Each intermediate arc is proper. If $\rho$ is below both gaps, $|J|+2\rho<1$ and the enlarged arc and $I$ have disjoint closures. |
| DP6 | ⟨1⟩2 | The generating arcs are shorter than $1/8$, so $G\ge3/4$. At fixed $G$, $\tau$ increases with the smaller gap. The constant $16\pi^2/27<6$ leaves strict room at the (CG) endpoint. Pass to the algebras and apply the assumed duality on that space. |
| DP6 | ⟨1⟩3 | The cubic error rescales to $\pi^2r^3/[3(r_1+r_2)^2]$, at most $4\pi^2r^3/(3L^2)$. |
| DP6 | ⟨1⟩QED | All three statements are conditional as written. Duality on the full sum is unnecessary, and the argument makes no assertion that a particular intertwiner between different punctures exists. |
| DP7 | ⟨1⟩1 | The order-zero orthogonality has squared norms $J_1(\mu_j)^2/2$. The compact support allows arbitrarily many integrations by parts. With $|J_0|\le1$, rapid decay gives uniform convergence including the endpoints. |
| DP7 | ⟨1⟩2 | $E_{jq}\ge(\mu_j+2\pi|q|)/\sqrt2$ and $\mu_1>0$ give the convergent Fock product and the simple vacuum. $\varrho_{jq}$ is strictly positive and summable in $j$ uniformly in $q$. Smooth smearing controls $q$. Second quantisation gives the stated covariance and commutation with heat. |
| DP7 | ⟨1⟩3 | For the inner product linear in the second variable, $e^{-iuE}$ gives the negative sign of the central commutator. Evenness in $q$ yields the sine kernel. The shifted factor is $(-1)^q$ and the support of $\chi$ ensures delayed onset. See verification 7. |
| DP7 | ⟨1⟩4 | The ordinary kernel is causal. At distance $1/2$ for $u<1/2$ both nearest unshifted images vanish and only the central shifted image contributes $\chi(u)/2$. Small opposite supports and amplitude scaling give a nontrivial Weyl phase. |
| DP7 | ⟨1⟩5 | Absolute summability of the scalar frequency series follows from Cauchy–Schwarz. Positive frequencies and their negatives are disjoint. At a fixed energy the contributing $q$ are distinct because $\mu_j$ strictly increases. Fourier polynomials restricted to any open interval separate the coefficients. Real density and strong Weyl continuity give all Weyl operators and their irreducible Fock representation. |
| DP7 | ⟨1⟩QED | This example tests the listed abstract hypotheses. No diagonal analyticity is used. |
| DP8 | ⟨1⟩1 | Reserve $r_n$ on both sides, choose the remaining widths as in repair 4, and fix the orientation as in repair 3. Reflection of a turned strip fitted to a fixed arc gives horizontal adjoint-dual copies on disjoint cells. Hölder in $t$ and DP3 give the HS bounds. |
| DP8 | ⟨1⟩2 | The ultralimit of bounded HS matrices is HS. To get the class condition, centre and pad the narrow $J$ strip to $n/2$ columns. The two reflected copies then lie half a circumference apart up to rounding. Apply DP4 and the positive phase average. |
| DP8 | ⟨1⟩QED | Pad in the common rank basis and truncate both heat factors. The middle product then converges in HS norm and the HS pairing with the uniformly bounded weakly convergent $\alpha_n$ passes to the limit. |
| DP9 | ⟨1⟩1 | In the direct reading each $P_j$ is a positive sandwich. Ordinary Schatten Hölder and the scalar weighted Hölder give the row repetition bound. A60.1 converts the weighted sum to the turned unit trace. In the column repeat use $F_{-g}>0$ and the homogeneous turned-unit value is the original weighted homogeneous value. No reflection parity is imposed. |
| DP9 | ⟨1⟩2 | Take the real logarithm near the positive undeformed value. Domination with equality at zero orders the real second derivatives. The sum of cosine and sine quadratic forms is the difference-coordinate cosine transform, which equals the stated real symbol by Hessian symmetry. |
| DP9 | ⟨1⟩3 | Different rows give two insertions of $F^{-1/2}\dot F_0F^{-1/2}$ and a disconnected subtraction. Averaging the first spatial position gives $1/n$ and adjoint Fourier modes. The eigenbasis expansion gives nonnegative square weights and convexity. Use the displayed time-word orientation for $\hat c_p(m-j)$. Reversing time-word convention interchanges $j$ and $m-j$ and leaves (1) below unchanged. |
| DP9 | ⟨1⟩4 | The $j=0$ term cancels, including all contact terms. For $j\ne0$ the coefficient is real. |
| DP9 | ⟨1⟩5 | A supporting slope of the convex function selects one side of $j$. For the right side, the change $i\mapsto m-i$ gives $\Sigma_{m-j}$ since $\omega m\in2\pi\mathbb Z$. The denominator is positive and the final numerator uses (i). |
| DP9 | ⟨1⟩6 | The finite cosine sum gives the stated $i+1/2$ formula. For $|\kappa|\ge2$ the chord of sine gives $4/n$. For $|\kappa|=1$, check $n=4$ and use $n\sin(\pi/n)\ge3$ for $n\ge6$. Thus both sums are at least $n/12$. The factor $n^3Z[0]$ yields (iii). |
| DP9 | ⟨1⟩QED | The bound is finite-size only and has no heat or continuum hypothesis. |
| DP10 | ⟨1⟩1 | Use the same oriented basis and bound the other one or two cluster strips by Lemma S, with parity adjustments inside the margins. The remaining free rows have total exponent at most $n$. The strip of $Y_n$ needs only its HS norm. |
| DP10 | ⟨1⟩QED | HS Cauchy–Schwarz absorbs the insertion linearly. A linear combination is reflected with conjugated coefficients in its doubled norm. |

## Findings

1. **Major scope error, DP5 output and guide on momentum.** The conclusion proved in ⟨1⟩3 is convergence of even-translation **conjugations on marks**, with a classwise phase choice. The phases of $U_n^{2k_n}$ themselves contain the absolute phase of each reference eigenvector. The argument gives no convergence of those phases to a strongly continuous action. State the limiting action with the chosen origins or explicitly rephase the lattice unitaries as in repair 1. In the guide, the excluded transfers are those whose distances modulo $n/2$ diverge along the ultrafilter. Unfolded differences of order $n$ near $n/2$ can belong to one class. Odd translations and the original puncture spin have no reconstruction here. The gauge choices should be listed alongside the ultrafilter and eigenbasis choices. [DP5](../../../reconstruction/diagonal-propagation/lattice.md#3-dp5-the-limit-on-the-circle) · [Guide](../../../reconstruction/diagonal-propagation/README.md#exact-scope)
2. **Proof error, Lemma S ⟨1⟩3 and dependent estimates.** With strips fixed, integral translations that change the box offset also change the mirror axes. Centring in each diagonal to within one does not give simultaneous half-cell offsets in $t,x$. The claimed copies and separation can be retained using parity-matched row origins and $|\Delta t|+|\Delta x|\le1$. Replace the individual half-width errors by the actual offsets. Also state the split-coupon rule in the transported frame in ⟨2⟩3. Applying $S$ separately to the two roots would require a square-root identity that the hypotheses do not give. Repair 2 checks the full geometry and the two estimates. [Lemma S](../../../reconstruction/diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size)
3. **Proof gap in conventions, DP5 ⟨1⟩5 and DP8 ⟨1⟩1.** With forward, positive-$t$ postcomposition, later marks occur on the left in the operator product. (DR) explicitly uses later marks on the right. Reversing the finite time coordinate in the comparison fixes $h=f$ without a parity assumption or transposing the marks. In the turned reading the space coordinate may be taken to be minus lattice time, so the same comparison gives $V(\sigma)$ with the indicated sign. Make these choices explicit as in repair 3. [DP5](../../../reconstruction/diagonal-propagation/lattice.md#3-dp5-the-limit-on-the-circle) · [DP8](../../../reconstruction/diagonal-propagation/extensions.md#4-dp8-what-of-tc-follows)
4. **Proof gap, DP8 ⟨1⟩1–2.** $|J|<1/2$ bounds the arc length, while the constructed strip can also contain free columns. Its width and midpoint must be fixed so that subsequent padding to half the square is possible and the two shadows are separated. Pad approximately symmetrically about the centre of $J$. Merely prescribing the resulting width leaves the mirror distance unspecified. Allocate the remaining slack to the other strip after reserving the two factors tending to $e^{-rD}$. Repair 4 gives such a choice and the HS estimate. [DP8](../../../reconstruction/diagonal-propagation/extensions.md#4-dp8-what-of-tc-follows)
5. **Proof completion, Lemma R(a)–(b) and $[U,R_l]=0$.** The cut used for an integral shear is a moving seam. One must telescope the rectangular changes along the band and keep its last full passage. Also specify the input and output recuts for the strand translation. A52.1 gives the adjoint rule and the quarter turn, and A1 gives the full passage including zero spaces. These suffice without braiding the input strands, taking a fibre functor, or restricting multiplicities or the associator. Repair 5 supplies the details. [Lemma R](../../../reconstruction/diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size)
6. **Scope and wording, guide.** The headline's bound is for general marks when only their given short supports are used. A mark of a longer arc can belong to a smaller time-saturated algebra. The failure of the length comparison leaves the general equal-time claim open here. The phrase “marks of all arcs” in the DP2(iv) row must respect (N)'s length $<1/2$. DP2.2 and DP6 use generated algebras for arbitrary arcs. The DP6 row should specify that its slope-one result concerns those generated algebras. (Sq) is supplied and the first square only enlarges the constant when deriving it from (Heat). The clause “verified for none” needs “no face with a nontrivial dynamical limit is supplied here.” VR2(ii) supplies a contracting (Sq) face. The four analytic conditions of PR1 are not asserted. The joint test and the floor are distinct, with the implication from the strict joint test under (Heat) given by VR5(e) and CF3. The ratio $\tau/r$ tends to one when $r/(r_1+r_2)\to0$, allowing varying sums. “Nothing larger follows” in the DP1 row should refer to a universal extension of the two-strip germ at the specified boundary point. The separate claim that longer trace periods or twisted closings cannot help has no proof. For general closing periods the two light-coordinate projections on the full torus need not even descend modulo one. [Guide](../../../reconstruction/diagonal-propagation/README.md) · [Extensions §1](../../../reconstruction/diagonal-propagation/extensions.md#1-the-window-of-one-pair-is-exhausted-by-the-method) · [VR2(ii)](../../../reconstruction/vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do)
7. **Minor proof and presentation fixes, DP2(iii) and DP2.2.** Use a genuinely interior rectangle in DP2, since the four lower estimates can equal the actual available distances in (DR). Strictness of (2) lets all four strip sides shrink slightly and keeps the imaginary segment in the interior. In DP2.2 write $\operatorname{arsinh}\sqrt{\sin(\pi x/G)\sin(\pi y/G)}$ with explicit argument parentheses. The claim that finite-size long coupons are generated by short ones is extraneous and has no argument in the submission. Delete it or give its own categorical generation hypotheses and proof. [DP2 and DP2.2](../../../reconstruction/diagonal-propagation/propagation.md)
8. **Scope and presentation, preparation, products and (W).** DP2.1 applies wherever its one-space premise holds. The proposed physical vacuum application is the unit puncture, and the premise fails on the entire DP5 space. Formulate both $R$ and $R_w$ in the (W) bullet with their generating arcs. The unconditional inclusion proved is into $R_w(J^c)'$ for short generators. With (A0) there is the stated commutant inclusion for generated algebras, and (W) follows if their complementary duality is supplied. Qualify “not proved in any version” by the absence of that extra hypothesis. “Low-energy preserving” needs a cut-off leakage condition such as repair 6. The iterated product formula for $\pi(a)\pi(b)$ is an entry limit, with positive heat first. Use “need not be multiplicative” for the compression map's general property. The claims about charge preservation, finite heat counts, a lack of a finite-size speed estimate, the conditional scope of (CG) and duality, and the absence of a density or stress conclusion are consistent with these changes. [DP2.1](../../../reconstruction/diagonal-propagation/propagation.md#3-dp21-a-sufficient-condition-for-a0-on-one-space) · [Guide](../../../reconstruction/diagonal-propagation/README.md#exact-scope)

## Referee proofs for author cross-review

### Repair 1. Translation phases in DP5

**Inputs.** DP5 ⟨1⟩2 and ⟨1⟩3 / ⟨2⟩1–2, with the finite even-translation momenta, the class representatives $i_0$ and $2k_n/n\to y$.

**Output.** The translation conjugations on the marks converge to $\operatorname{Ad}V(y)$. The diagonal unitaries themselves give $V(y)$ after classwise rephasing in the chosen bases.

**⟨1⟩1.** If the limiting indices $i,j$ are in the same class, the multiplier of a finite matrix entry tends to $e^{2\pi iy(q_i-q_j)}$.

**Proof.** By A1 item 4 the spin cancels in $s_i-s_j$. The even exponent discards multiples of $n/2$. For a fixed finite collection of ranks in one class the representatives are bounded on an ultrafilter-large set, where their additions have no wrap for large $n$. Therefore $s_i-s_j$ modulo $n/2$ tends to $q_i-q_j$. Between classes in a puncture the entries of a translated mark have the same modulus as before and tend to zero by DP5 ⟨1⟩3 / ⟨2⟩1. Between punctures the entries are zero.

**⟨1⟩2.** On rank $i$ in a retained class divide the eigenvalue of $U_n^{2k_n}$ by that of its reference rank $i_0$.

**Proof.** Define the phases whenever both ranks exist in the required puncture, and use unit phases in the rephaser otherwise. For any one retained rank the first case holds on an ultrafilter-large set. Its rephased eigenvalue tends to $e^{2\pi iyq_i}$ by ⟨1⟩1 with $j=i_0$. Convergence on finite linear combinations of retained ranks and boundedness give the strong limit on the retained Hilbert space in these coordinates.

**⟨1⟩3. QED.** The entry comparison proves the asserted covariance. The strong limit in ⟨1⟩2 accounts for the arbitrary scalar origin per class.

### Repair 2. Lemma S centring, local split and estimate

**Inputs.** (L), (Sq), the strip, box and margins of Lemma S, A1 §1 (T), A52.1 ⟨1⟩1 and Lemma R(a)–(b).

**Output.** Lemma S ⟨1⟩3–4 with the same bound (1).

**⟨1⟩1.** Choose origins for the two sets of rows that have the same parity.

**Proof.** Write the fixed $\xi$ rows as $p+1,\ldots,p+l$. For the $\eta$ strip take $q+1,\ldots,q+l$ with $q\equiv p\pmod2$ and with the $\eta$ centre at distance at most one from $q+(l+1)/2$. The available centres are spaced by two. The shadow fits with margin at least $\mu-1$ on both sides by $l\ge s+\omega+2\mu$. Subtracting $(p,q)$ is a translation by integers in $t,x$ and leaves the $A,B$ parities unchanged.

**⟨1⟩2.** The four reduced positions are those in the displayed coordinate map of the submission, with time half-widths $s/2+|a|$ and $\omega/2+|b|$.

**Proof.** Let the diagonal centre offsets from $(l+1)/2$ be $e_\xi,e_\eta$. By the fixed strip hypothesis and ⟨1⟩1 both have modulus at most one. Set $a=(e_\xi+e_\eta)/2$, $b=(e_\xi-e_\eta)/2$, so the centre is $(t_*,x_*)=((l+1)/2+a,b)$ and $|a|+|b|=\max(|e_\xi|,|e_\eta|)\le1$. Reflecting $\xi$ gives $(l+1/2-x,l+1/2-t)$ and subtracting $(l,l)$ gives $(1/2-x,1/2-t)$. Reflecting $\eta$ gives $(l+1/2+x,t-l-1/2)$ and subtracting $(l,-l)$ gives $(1/2+x,t-1/2)$. Their product gives $(2l+1-t,-x)$, which reduces to $(l+1-t,l-x)$ modulo the periods. Thus the horizontal time centres are $(l+1)/2\pm a$ and the vertical time centres are $1/2\pm b$. The gaps on both sides are at least $l/2-(s+\omega)/2-|a|-|b|\ge\mu-1$. The horizontal spatial centres are $b,l-b$ with half-width $\omega/2$, and the vertical spatial centres are $-l/2-a,l/2+a$ with half-width $s/2$. These pairs fit in disjoint bands for large $\mu$.

**⟨1⟩3.** In the $x$ reading, each vertical insertion and its time reflection is a coupon of the original norm between the two matching $B$-layer roots.

**Proof.** On the original occupied cells write $K=\bigotimes F^{1/2}$, so the composite is $KbK$. For the $\xi$ reflection first reverse $t$ with adjoint coupons, obtaining $Kb^*K$ in the $t$ frame, and then rotate diagram and frame together. This gives exactly that composite read along $+x$. The opposite diagonal gives the $-x$ frame. To read all columns in the same $x$ direction, bend both whole-word boundaries of a reversed frame. A half-turn on a word is its linear dual map $g\mapsto g^\vee$ with reversed tensor order, by A1 (T) and nested cups. It is an isometric star anti-isomorphism and maps $K$ to the corresponding $K$ on the reversed word, because $S^2(F)=F$ and positive roots are unique. The two diagonal images of integer $t,x$ are half-integral in both coordinates, so the cells of each composite occupy consecutive $B$ faces at fixed $x$. To reflect the $t$ strip across an integer time line, factor that reflection with adjoints as the reflection reversing $x$ with adjoints, followed by a half-turn. In the $x$ frame this is $g\mapsto(g^*)^\vee$, an antilinear multiplicative isometric star map. It preserves positivity, the uniform face and its positive roots. It leaves the columns fixed and takes half-integer $t$ to half-integer $t$. The original and reflected coupons in a common column occupy disjoint cell pairs because the time window lies in the strip interior. These arguments use the whole transported composite and do not require $S(F^{1/2})=F^{1/2}$.

**⟨1⟩4.** The norms in Lemma S ⟨1⟩4 are bounded with the powers stated there.

**Proof.** By ⟨1⟩2 choose integer $t$ cuts near the midpoints of the two gaps, giving end margins at least $\mu/2-2$, and let $\tau_H,\tau_W$ be the two durations. The result of HS Cauchy–Schwarz with the closing translation is $C\|H\|_2\|W\|_2$. Horizontal insertions are ordinary coupons or their isometric duals between $A$ roots. In $H$ a positive unmarked duration $k$ is taken in Schatten exponent $2\tau_H/k$, and a coupon in operator norm. The sum of the reciprocal exponents is $1/2$. This gives $\|H\|_2\le a(2l,2\tau_H)^{1/2}\prod_i\|b_i\|^2$. The HS square of $W$ has the integer-time reflected gluing, on an aligned torus of periods $2\tau_W$ in $t$ and $2l$ in $x$. Read it with $x$ as time by Lemma R(a). In that frame unmarked columns at integer and half-integer $x$ are products of positive $F$ on the two disjoint pairings of $2\tau_W$ cells. The cut in the half-integer columns gives the positive period $P=B'^{1/2}A'B'^{1/2}$. Its power traces equal those of $A'^{1/2}B'A'^{1/2}$ by cyclicity, including for kernels, and hence those of $T_{2\tau_W}$. By ⟨1⟩3 the vertical insertions are on exactly those cuts, without changing the positive period in the gaps. For each positive duration $k$ in the turned trace use Schatten exponent $2l/k$, with coupons in operator norm. The reciprocal exponents sum to one. The four copies give $\|W\|_2^2\le C a(2\tau_W,2l)\prod_i\|b_i\|^4$.

**⟨1⟩5. QED.** DP3(iii) applies to both aspect ratios since $\tau_H,\tau_W\ge\mu-4$ and $l\le n$. Multiply the two HS norm bounds and then take the square root to bound $\|\Gamma\|_2$ in Lemma S ⟨1⟩2. This gives (1). The argument with diagonals exchanged gives the second reading.

### Repair 3. Time-order convention in DP5 and DP8

**Inputs.** (DR) with later marks to the right, the forward postcomposition lattice reading, DP4, and DP5 ⟨1⟩2–3.

**Output.** The limit of the two lattice interpolations agrees with the specified ordered trace wherever the displaced times are distinct. The turned translation in DP8 may be taken to be the indicated $V(\sigma)$.

**⟨1⟩1.** Realise a continuum location $(t,x)$ at lattice location approximating $(-nt,nx)$.

**Proof.** In the finite positive-time reading, postcomposition places the latest lattice coupon at the left of the word. With reversed time coordinates the continuum-latest coupon is then at the right. Cyclicity identifies any cyclic starting point and the real heat gaps in this word are the desired continuum gaps multiplied by $n$ up to rounding.

**⟨1⟩2.** The two strip bounds and the equality at distinct times persist under that comparison.

**Proof.** The map sends $(\xi,\eta)$ to $(-\eta,-\xi)$ in scaled lattice coordinates. It exchanges and reverses the two intervals in each rectangle without changing clearance. Each DP4 strip is still holomorphic and bounded after this change of variable. Uniform bounds on enlarged rectangles give uniform Lipschitz bounds on the mesh inside them by the one-variable Cauchy estimate in each direction. Locally uniform ultrafilter limits of the bounded holomorphic functions exist by normality, and their real values identify the limits uniquely. Choose a dense sequence of mesh points with even spatial shift $i-j$. At a point with distinct times, the comparison word from ⟨1⟩1 has positive heat durations. DP5 ⟨1⟩3 identifies the translated entry limits and DP5 ⟨1⟩2 passes the heat trace to the limit. The result is the specified $f$.

**⟨1⟩3.** Use $(x',t')=(-t_{\rm lat},x_{\rm lat})$ for DP8's turned space and time.

**Proof.** This is an orientation-preserving quarter turn in the ordered space–time coordinates. Integer $x_{\rm lat}$ columns are $A$ cuts and the turned face is $F$ because $S(F)=F$. An increase in continuum $t$ is an increase in the turned spatial coordinate $x'$. Its even lattice translates are therefore represented by the same $U_n^{2k}$ convention.

**⟨1⟩4. QED.** The comparison in ⟨1⟩2 proves the ordered (DR) identification, and ⟨1⟩3 fixes the surviving sign for the turned formula. Neither changes the period-to-cell aspect or the spectral scaling.

### Repair 4. DP8 strip widths and the phase test

**Inputs.** DP8, A52.1, DP3(iii), DP4, DP5 ⟨1⟩1–3 and repair 3.

**Output.** The decomposition and class vanishing of DP8 ⟨1⟩1–2.

**⟨1⟩1.** The two gaps fit buffers of $r_n$ unmarked columns and a strip of width strictly less than $n/2$ about the centre of $J$.

**Proof.** Choose $\eta>0$ with $|J|+4\eta<1/2$ and both gaps greater than $r+4\eta$. Give the $J$ strip the width of $J$ plus a collar of $\eta$ on each side before rounding to integer cuts. Reserve $r_n=\lfloor rn\rfloor$ adjacent columns on both sides. The remaining consecutive strip contains $I$ in its interior, with positive margins. Its width and that of the $J$ strip are bounded above and below by positive multiples of $n$. All these columns are fixed during a displacement in the turned space coordinate, which moves the mark only inside the $J$ strip.

**⟨1⟩2.** Both strip operators have uniformly bounded HS norm.

**Proof.** Their squared norms are turned traces of the two adjoint gluings by A52.1 ⟨1⟩1. Read each doubled strip in direct $t$ by A52.1. The doubled spatial width is comparable with $n$, while the trace time is $n$. An $x$ reflection reverses the original words by the adjoint-dual rule of A52.2 ⟨1⟩3 and preserves the times of the coupons. The originals and reflected coupons lie on disjoint cells at every such time. Use their operator norms and Schatten exponents $n/k$ for positive duration $k$, whose reciprocals sum to one, and then DP3(iii). This gives a constant times the squared product of the original coupon norms for each strip's HS square.

**⟨1⟩3.** Pad the $J$ strip approximately symmetrically to $n/2$ columns for the phase test.

**Proof.** Its width is less than $n/2$ by a fixed fraction. Add free columns differing in count by at most one on the two ends. Then $J$ lies within $O(1)$ lattice units of the midpoint of the padded strip. The HS autocorrelation of this strip and its conjugate by $U_n^{2k}$ gives the marked square in the direct reading. The reflected copy of $J$ is opposite to the first, up to $O(1)$ units, and its time moves by $2k$ up to the orientation sign. The shadow separation for small shifts is bounded below by a positive fraction of $n$ because $|J|<1/2$. DP4 applies. For the padded strips the autocorrelation has positive phase weights $|(\tilde\gamma_n)_{ij}|^2$. DP5's phase average bounds their escaping class weights. Padding multiplies each retained $(i,j)$ entry by two factors $\exp(-a_n E_i^{(n)}/n)$ and $\exp(-b_n E_j^{(n)}/n)$ with bounded nonnegative $a_n/n,b_n/n$. For finite limiting energies these factors are bounded away from zero on an ultrafilter-large set. Thus the unpadded limit vanishes between different classes too.

**⟨1⟩4. QED.** Cutting at the integer columns of ⟨1⟩1 and applying the fixed quarter-turn trace matrix gives DP8 ⟨1⟩1. Steps ⟨1⟩2–3 give ⟨1⟩2. The trace-norm heat tails justify the HS pairing in the submitted QED.

### Repair 5. Integral seam changes and one-strand row covariance

**Inputs.** An oriented labelled torus with the ordinary puncture readings of A52.1, A1 items 1–4 and (T), and the fixed-cycle rectangular recut argument A47.1 ⟨1⟩2 / ⟨2⟩2–3 extended by A52.1 ⟨1⟩1. For the row claim use the uniform $R_l$ of Lemma R.

**Output.** A basis change gives a fixed invertible matrix for all diagrams, and $UR_l=R_lU$.

**⟨1⟩1.** Adding the oriented space cycle to the time cycle acts by a diagonal twist matrix up to the choice of direction of recutting.

**Proof.** Cut at a regular space slice and use the same slicing of the band from one copy of this slice to the other. Compare the original seam with the seam that walks once around each space circle over the full time period. On the band a change of seam at an intermediate slice is the bend $L_X$ for the word between the two cuts along the signed route. Rectangular naturality gives the new row as the old row preceded by the inverse input recut and followed by the output recut. Downward strands are dualised as in A52.1 ⟨1⟩1. The intermediate recuts cancel in the full band product. At the two end slices the routes differ by a full spatial cycle. By A1 items 3–4 the remaining bend acts by $\theta_p^{-1}$ for first-to-last, and by $\theta_p$ for the inverse convention. Use that convention also for the inverse shear. Zero end spaces contribute zero throughout.

**⟨1⟩2.** Every positively oriented basis gives an invertible matrix independent of the diagram.

**Proof.** The quarter turn of A52.1 and the shear of ⟨1⟩1 generate $SL_2(\mathbb Z)$. Compose their matrices in order, applying the cut comparison in the current coordinates. Any two words for one basis give the same reading by fixed-cycle cut invariance in A52.1 ⟨1⟩1. The original trace vectors span the full coordinate space by A52.1 ⟨1⟩3–4, so the products of matrices agree on every vector.

**⟨1⟩3.** Translating both ends of a uniform diagonal row by one strand gives the same row conjugated by the same bend.

**Proof.** Move the seam past one strand of the end word $u^l$ at both ends. The same rectangular comparison gives $UR_lU^{-1}$ for a consistent convention for $U$. The cyclic list of row coupons and the labelled connections are invariant under this one-strand shift. Reading the row with the shifted cuts gives the same coordinate formula as before.

**⟨1⟩4. QED.** Steps ⟨1⟩1–2 give Lemma R(a), and ⟨1⟩3 gives the row covariance needed in (2). The arguments use the central half-braiding only on the seam.

### Repair 6. Products and the guide's window

**Inputs.** DP5's compression map, uniformly bounded coupon families $a,b$, and energy projections $P_n(L)=\mathbf1_{[-\log Q,L]}(D_n)$ at finite cutoffs. For the nonmultiplicativity check use the contracting face of PR151 VR2(ii), with a generating $u$ containing at least two copies of $1$. For the window use $0<w<\min(r_1,r_2)$ and DP2(iii)–(iv).

**Output.** The heat-regularised product formula in entries, a sufficient condition for multiplicativity, a check that multiplicativity can fail, and the guide's strict short-window bound.

**⟨1⟩1.** For fixed $\varepsilon>0$, $\pi(a_nT_n^{\lfloor\varepsilon n\rfloor}b_n)=\pi(a)e^{-\varepsilon D}\pi(b)$, where the left denotes the entry limit of that uniformly bounded sequence.

**Proof.** At positive time the middle heat factor has a uniform trace-norm tail by DP5 ⟨1⟩1. Finite truncations give the finite matrix sums in the limit. Send the truncation to infinity before sending $\varepsilon$ to zero. At that last step the heat tends strongly to the identity.

**⟨1⟩2.** If for every regular finite cutoff $E$ the quantity $\lim_{L\to\infty}\lim_{\mathcal U}\|(1-P_n(L))b_nP_n(E)\|$ is zero, then $\pi(ab)=\pi(a)\pi(b)$.

**Proof.** For fixed retained entries take a cutoff $E$ larger than their energies. At each regular $L$ outside the limiting spectrum the middle cutoff retains exactly the limiting finite set of ranks on an ultrafilter-large set, by the heat counts and ordered energy convergence. The discarded part of the unregularised product has the stated leakage estimate times $\sup_n\|a_n\|$. Send $L$ to infinity. For a star-closed product class impose this condition on each family and its adjoint. For two disjoint coupons interchange gives finite-size commutation, and if both factors obey the leakage condition their limiting products commute at equal time.

**⟨1⟩3.** The compression map can fail to be multiplicative for arbitrary categorical input.

**Proof.** Adjoin a second unit to the symmetric self-dual choice of PR10 §1 and take two orthogonal unit isometries $i,j:1\to u^2$. The VR2(ii) face projecting onto the chosen unit tensor component $ii^*$ gives the range $\operatorname{Hom}(Fp,1)$ at every size and puncture. Take the one-cell coupon $b_n=ji^*$ at the cell near a fixed interior point of a short arc. It takes the retained local unit $i$ to the orthogonal copy $j$, so its retained corner vanishes. The corner of $b_n^*b_n=ii^*$ is identity. The unit puncture is nonzero. Thus $\pi(b^*b)\ne\pi(b)^*\pi(b)$.

**⟨1⟩4.** The radius given by (2) is strictly less than $r=\min(r_1,r_2)$ and $\tau/r\to1$ exactly when $r/(r_1+r_2)\to0$.

**Proof.** The sine for the larger gap equals the sine for $r-w$ since their sum is $G_w$. Bound the two sines by $\pi r/G_w$ and $\pi(r-w)/G_w$, and use $\operatorname{arsinh} z\le z$. The radius is at most $\sqrt{r(r-w)}<r$. In (3) the ratio is $\psi(s)/s$ for $s=\pi r/(r_1+r_2)\in(0,\pi/2]$. Here $\psi'(0)=1$ and $\psi'(s)<1$ for $s>0$. Continuity gives the limit criterion.

**⟨1⟩5. QED.** The two limits in ⟨1⟩1 justify the guide's regularised product. Step ⟨1⟩2 is sufficient and ⟨1⟩3 demonstrates why a separate hypothesis is needed. Step ⟨1⟩4 gives the window qualifications.

### Verification 7. The massive kernel and the strip-endpoint tests

**Inputs.** The Bessel equation of order zero, DP7 ⟨1⟩1–2, and the DP2(iii) and DP2.2 hypotheses.

**Outputs.** The kernel normalisation in DP7 ⟨1⟩3, and the precise interior strip and gap choices used in DP2 and DP2.2.

**⟨1⟩1.** For $u>0$ the line kernel $K_\mu(u,y)=\tfrac12\mathbf1_{|y|<u}J_0(\mu\sqrt{u^2-y^2})$ solves the massive wave equation with initial displacement zero and initial velocity $\delta_0$.

**Proof.** In coordinates $a=u+y,b=u-y$, put $f(s)=J_0(\mu\sqrt{s})$. Then $4(sf''+f')+\mu^2 f=0$, so $4\partial_a\partial_b+\mu^2$ kills the interior expression. At either light ray differentiation tangentially along the ray kills the boundary value $f(0)=1$, so there is no ray source for $u>0$. Pairing with a test function and putting $y=uv$ gives zero at $u=0$ and derivative equal to the test function at zero because the integral is $\tfrac u2\int_{-1}^1 f(u^2(1-v^2))\varphi(uv)\,dv$.

**⟨1⟩2.** Periodise $K_\mu$ and extend oddly in $u$.

**Proof.** The circle Fourier coefficients solve the ordinary oscillator equation with frequency $(\mu^2+4\pi^2q^2)^{1/2}$, initial value zero and derivative one. Their solution is the sine divided by that frequency. Multiplication by $(-1)^q$ translates the circle kernel by $1/2$. For $|u|\le1$ the sums over translates are locally finite and the proper times lie in $[0,1]$. The uniform Bessel expansion of DP7 ⟨1⟩1 replaces the weighted shifted Bessel sum by $\chi$. This gives exactly the factors $1/2$ and the sign in the submitted formula.

**⟨1⟩3.** The strict window of DP2(iii) is still inside a tube obtained from a closed interior rectangle of (DR).

**Proof.** Choose $\varepsilon$ in DP2 ⟨1⟩4 small enough that the angle sum at $\alpha=\beta=iv$, $|v|\le|u|$, obeys (1) with strict slack, using (2). The four proposed strip sides are positive. Shrink the four sides a further sufficiently small amount. The resulting closed rectangle is interior to the actual allowed rectangle by the four distance estimates, and the inequality persists on the full compact imaginary segment by continuity. The shrinkage depends on the gaps and $u$, independent of the number of test marks. Apply DP1 to (DR) on this rectangle.

**⟨1⟩4.** The DP2.2 gap function with $\operatorname{arsinh}$ evaluated at the positive square root is continuous and strictly positive on the compact comparison set.

**Proof.** $G=x+y-w$ satisfies $G>x,y>0$ there, so the sine factors are positive. Solving (2) for $|u|$ gives exactly $G\operatorname{arsinh}(\sqrt{\sin(\pi x/G)\sin(\pi y/G)})/\pi$. Its minimum is the same positive radius for every permitted pair of subarcs.

**⟨1⟩5. QED.** Steps ⟨1⟩1–2 verify the kernel. Steps ⟨1⟩3–4 give the required rectangle and the positive uniform radius.

## Review limits

I checked every numbered step in the five pinned files and the imports listed above. I did not consult the earlier same-model review or the excluded scratch directory. The referee repairs are for author cross-review. The review does not certify an ultraviolet construction, charge-changing marks, bounds on the absolute momentum, short-time inclusion from heat alone, density or stress, or any of the four PR1 conditions. No eventual full-sequence convergence or nontrivial dynamical limit is inferred.

*Signed 23 December 2026 · gpt-6.2-sol. Reverified before signature. Exact pins in the table order are* `8df232008fc81ba1074657963e9cfe3dc750676fc0c670a3d2af93d28dcceaf7`, `d214a5a6a0977b969da06bd20ce7f4c3a06dbf28d6c320e9e708a3fef4aa4598`, `fd6f4599ab301cd9eeb437222c274bc8a231762463e272e7740e5f522296d55a`, `c032238ba4aeff302b0fd12dc4753ee5316be39b78bf573d38c426a990402f12`, *and* `cff4ab891920073e8492331d63182ab25aa910f2101e16b732fde5ee3bc661a0`.
