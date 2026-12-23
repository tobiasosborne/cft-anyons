# Independent referee report on PR171

*23 December 2026 · gpt-6.2-sol (xhigh), independent referee · Claude Opus 5.6, author*

I ran SHA-256 before and after reading the three submitted files. Both runs matched the supplied hashes.

| Reviewed file | SHA-256 |
|---|---|
| [twist-inequality.md](../../../reconstruction/twisted-weight/twist-inequality.md) | `6c462c02b212d10676e998a45680981ea06a61c1c85861bd01794b718076def7` |
| [weak-coupling.md](../../../reconstruction/twisted-weight/weak-coupling.md) | `bec4b03a904f1b043398616ea57fae04e22146d8af9eb983447e2b9086ac1fc2` |
| [README.md](../../../reconstruction/twisted-weight/README.md) | `ece51e0086354341d975a9f5c06e7c01bf3370b0d19f309235fd033291bded89` |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| TW1.1 | Accepted with a stated repair | Both norm bounds stand at a pair with reciprocal exact turns, using R1 for the modular relation. The norm uses ordinary multiplicity traces. |
| TW1.2 | Accepted | Using repaired TW1.1 and positive nonzero data (F), at the four allowed sizes and with the relative change measured against the larger trace. The twisted puncture has the stated bound in at least one orientation. |
| TW1.3 | Accepted | With data (F), the joint bound $Q_n(m)\le3/2$ gives the relative change with $\delta=1/4$. |
| TW1.4 | Accepted | Using repaired TW1.1 via TW1.2, with $K\ge4$ dyadic, $n/2$ allowed, the stated finite window of $\varepsilon_s$ and $Q_n(Kn)\le3/2$. Both constants in the disjunction stand. |
| TW2.1 | Accepted | Finite even rectangles with $n,m\ge4$ and $\varrho(m)<1$, for the nonzero self-turned positive checkerboard and the specified decomposition with symmetric block cups. The contour estimate bounds the categorical sum over $\mathfrak S$ only. |
| TW2.2 | Accepted | At one such circumference, with the same rule for all even times and $\varrho_n<1$. The root limit allows a zero occupied compression. |
| TW2.3 | Accepted with a stated repair | For (W) the norm and scaled energy bounds hold at every admissible circumference. The summed bound holds with both stated finite-time conditions, using R2 for ⟨1⟩4. |
| TW2.4(i) | Accepted with a stated repair | Dimension-free spectral coefficient. The multiplicative $\beta$ costs an exact shift in the exponential at $0<x<1$ and the applicability conditions must also hold. At $x=0$ the confined traces vanish. Use R3. |
| TW2.4(ii) | Accepted | For the supported compressions with their inherited symmetric cups and the stated positivity, self-turn, norm and lower-bound hypotheses. All traces in (6) are categorical. |
| TW2.4(iii) | Accepted | Sharpness of the third bound for the specified nested double strand. The standing site requirement is met by choosing $a$ to contain the unit and all simple objects. |
| TW3.1 | Accepted | Using corrected TW1.1 and TW2.3, the relative bound (7) holds on the stated even rectangles in (W). |
| TW3.2 | Accepted | Using TW3.1, both joint tests fail at every fixed admissible dyadic aspect along every doubling orbit of the fixed rule in (W). No heat bound is required for this failure. |
| Guide | Accepted with a stated repair | Restore the table hypotheses and qualify the dimension delay, the comparison with earlier results, and the one-sided perturbation scope in findings 3 and 5–7. |

## Findings

1. **Error — TW1.1 ⟨1⟩1 ⟨2⟩1–2 and the import table.** Fix the braiding and pivotal twist as in A1 §1. The algebraic display (1.6) of Ng–Schauenburg is the *positive* monodromy trace, whereas the picture labels its right loop $U_j^\vee$ and its left loop $U_i$. These are features of the printed source and give no free choice of which column to dualise while keeping the twist fixed. A78.1 gives $C=\overline H=H^{-1}$ for the rightward turn, where $H$ is the positively braided normalised trace with labels $i,j$ as in the algebraic display. With that literal $H$ and the balancing twist of (1.1), $(H\Theta)^3=1$ by R1. Thus (1.12) cannot be read with those assignments wherever the dual-label permutation is nontrivial. The modular relation with right-hand side $C^2$ uses $\varsigma=+1$ for A78.1's rightward $C$ and $\varsigma=-1$ for the inverse rightward matrix. The opposite sign with the rightward $C$ would give the identity. When charge conjugation is trivial the two signs both work. R1 replaces the convention-dependent import of (1.12) and preserves both bounds (1). The Gauss sum and the normalisation $\mathcal D$ are as on p. 8. [A1 §1](../../../annulus-lattice.md#1-setting) · [A78.1](../../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) · [Ng–Schauenburg (1.1), p. 5](https://arxiv.org/pdf/0806.2493#page=5) · [Ng–Schauenburg (1.6), p. 7](https://arxiv.org/pdf/0806.2493#page=7) · [Ng–Schauenburg (1.10)–(1.13), p. 8](https://arxiv.org/pdf/0806.2493#page=8)

2. **Error in the justification — TW2.3 ⟨1⟩4.** The turned side-return circle is essential in the torus. Its value in the unit puncture with empty time-cut word is $d_X$ by the explicit A52.1 ⟨1⟩2 ⟨2⟩1 slice formula. Use R2 in place of contractibility. The dimension identity and the finite-time factor $\beta$ stand. [A52.1](../../../turned-ring.md#1-changing-the-direction-of-the-trace)

3. **Error and scope gap — TW2.4 ⟨1⟩1 and guide “Where dimensions enter.”** For $0<x<1$, the printed inequality $\beta x^m\le x^{m-m'}$ requires $m'\ge\log\beta/\log(1/x)$, as the proof writes. The output describes an upper bound on the delay for the finite-time estimate itself. What the calculation gives is equality at that shift for the exponential factor. The separate condition $m\ge4\log\beta$ can require more time, and (5) also needs $5n\beta x^m\le1$. Specify the $x=0$ endpoint. R3 states the corrected conclusion.

4. **Wording and citation — TW2.1 ⟨1⟩2 ⟨2⟩1–2.** Cite Farb–Margalit Prop. 1.11, p. 34, along with Prop. 1.10 for the ambient extension. Choose the orientation of $\gamma$ to agree with the space cycle before making the isotopy. The disc dichotomy is the embedded-subsurface argument in A47.2 ⟨1⟩4 ⟨2⟩2. The maximal containing discs in Case 2 have pairwise disjoint closures, since their boundary curves are disjoint. The complement assertion can be seen by deleting arcs of a regular representative of the space cycle inside the discs, using boundary collars. In ⟨2⟩QED the backward cut edges use the dual projection, which is exactly $P_0$ under the chosen cup. This leaves an all-$\mathcal V$ word even when $w$ contains units. [Farb–Margalit Prop. 1.5, p. 27](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=44) · [Farb–Margalit Props. 1.10–1.11, p. 34](https://euclid.nmu.edu/~joshthom/teaching/ma589/farbmarg.pdf#page=51) · [A47 §2](../../../torus-words.md#2-the-remaining-graph) · [A52.1 ⟨1⟩1](../../../turned-ring.md#1-changing-the-direction-of-the-trace)

5. **Wording — guide summary and output table.** “A definite change forces … an explicit energy bound” needs the earlier-time trace inputs of TW1.2. The TW1.1 row is valid at one pair of real trace vectors, since R1 ⟨1⟩5 supplies the reciprocal identity used in the proof. TW1.2 needs $m_0,n_0\in\mathcal N$ strictly smaller than $m,n$ respectively. TW1.3 has no earlier-time hypothesis. TW1.4 uses $n/2\in\mathcal N$ and $K\ge4$ dyadic. Its second constant is $2K\log(24\mathcal D^3)+2K(1+4K/3)\log(1+E)$, which displays the term still present at $E=0$. The TW2.1 row needs $\varrho(m)<1$ and the standing checkerboard and duality assumptions. TW2.2 needs an unbounded even-time sequence at fixed circumference. In TW2.2–TW2.3 the bounded punctures are those in $\mathfrak S$. TW2.3's summed estimate needs both bounds on the time in (5). TW3.1 needs both sizes even and at least $4$ as well as $4\log\beta$. TW3.2 uses a fixed dyadic $K\ge2$ in the definition of the test. The sharpness sentence in the guide concerns $\eta G_{11}$, and the decomposition may admit blocks with one or three $w$ legs whenever the relevant morphism spaces allow them.

6. **Wording — guide comparison with PR141, PR142 and PR89.** PR141 C1(d) has Hermitian transpose-symmetric bonds with positive turns, one vacancy, no one-occupied-leg blocks, $f>0$ and the simultaneous smallness bounds $\alpha\le f/200$ and $c\le10^{-4}f$. Keep the distinction between that sufficient confinement test and C2's disjunction for a passing chain. PR142 S3 allows arbitrary $OO\to OO$ and any positive vacancy multiplicity, but needs Hermitian transpose-symmetric bonds with positive turns, the listed nonzero blocks, resolved budgets and (S3.1)–(S3.2). Cite its dependency repair for the periodic lower bound and open-word upper bound. The guide correctly locates the Hilbert–Schmidt costs in the trivalent and occupied four-leg blocks and in one use of the pair block. PR89 §2 uses a turned Hölder estimate and connected-set counting for pinned occupation histories under its strong-diagonal hypotheses. That is a method comparison. The operator-norm budget for a literally self-turned discrete face, its finite-time estimate and TW3 are distinct in scope from the cited confinement estimates. [PR141 C1–C2](../clock/positive-turn-confinement.md#1-statement) · [PR142 S3](../clock/r7-confinement-opus.md#s3-the-parameter-free-criterion) · [S3 dependency repair](../clock/r7-supplements-sol.md#dependency-repair-for-s3) · [PR89 §2](../../../reconstruction/vacancy-order.md#2-a-typical-row-of-the-tilted-ring)

7. **Wording — guide comparison with PR151 and “What the two parts say together.”** VR3.1(iii) gives openness for continuous data on fixed spaces via an explicit $\varepsilon_n$ threshold, with no operator-norm radius in that result. VR3.1(ii) already gives a finite bound on the unit anisotropy for contracting orbits. TW3.2 provides a quantitative exclusion along the perturbations allowed by (W): $\eta G$ is positive, self-turned, and small in the stated sense. “Around every” can suggest a norm neighbourhood of arbitrary self-turned perturbations. VR5 and bounded heat do give the implication in the guide, since (c) and VR5 ⟨1⟩2 give $Q_n(Kn)\le3/2$ eventually by choosing $K\ge4$ dyadic large enough, and TW1.4 uses only the finite heat window at that aspect. State the open formulation as a necessary condition for a passing orbit with bounded heat and retain both earlier-time bounds of TW1.2, or invoke the heat-window form TW1.4 explicitly. No strictly stronger comparison, noncontracting rule in (W), or light-twist witness is needed for either result. [PR151 VR3.1](../../../reconstruction/vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness) · [PR151 VR5](../../../reconstruction/vacuum-return/limits.md#2-the-joint-test)

## Referee-added repairs

### R1. Modular relation with the A78.1 turn

**Inputs.** Let $\mathcal C$ be any unitary fusion category in A1 §1. Use the rightward $C$ of A78.1, including its fusion characters in ⟨1⟩3, and L90.1 ⟨1⟩1. Write $N_{ij}^k=\dim\operatorname{Hom}(k,i\otimes j)$ for centre fusion multiplicities, $P e_i=e_{\bar i}$ for conjugation on the coordinate space, and $\Theta_{ii}=\theta_i$. Use the ribbon balancing and dual-twist identities on p. 5, and the positive Gauss sum on p. 8 of Ng–Schauenburg. [A78.1](../../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) · [L90.1](../../../coherent-loops.md#1-one-traversal) · [Ng–Schauenburg p. 5](https://arxiv.org/pdf/0806.2493#page=5) · [Ng–Schauenburg p. 8](https://arxiv.org/pdf/0806.2493#page=8)

**Output.** $(\Theta C)^3=C^2=P$ and $(\Theta^{-1}C^{-1})^3=(C^{-1})^2=P$ with these conventions. For real vectors $Z,Z'$ either exact turn relation supplies the reciprocal one.

**⟨1⟩1.** With $H_{ij}=\mathcal D^{-1}\operatorname{Tr}(c_{j,i}c_{i,j})$ using the categorical trace on $ij$, one has $C=\bar H=H^{-1}=PH=HP$ and $C^2=P$.

**Proof.** By A78.1 the trace of the adjoint monodromy is the conjugate of the displayed trace. L90.1 gives $C=C^{\mathsf T}$ and unitarity, so $H=C^{-1}$. For fixed $j$, the map $\chi(i)=H_{ij}/H_{1j}$ is the conjugate of the fusion character from A78.1, using symmetry. It obeys $\chi(\bar i)=\overline{\chi(i)}$, since its vector is an eigenvector of the normal fusion matrices $N_i=(N_{ik}^l)_{k,l}$ with $N_{\bar i}=N_i^*$ by rigidity, as in L90.1. Thus $PH=\bar H$, and symmetry gives $HP=PH$. From $H^{-1}=PH$ and $P^2=1$ obtain $H^2=C^2=P$.

**⟨1⟩2.** For every $j$, $\sum_k\theta_k d_kH_{kj}=d_j/\theta_j$.

**Proof.** Balancing gives $\mathcal D\theta_k\theta_j H_{kj}=\sum_l N_{kj}^l\theta_l d_l$, including every fusion multiplicity. Multiply by $d_k$ and sum, then use $\sum_k d_k N_{kj}^l=d_jd_l$ by rigidity and multiplicativity of dimensions. Divide by $\mathcal D\theta_j$ and use $\sum_l\theta_l d_l^2=\mathcal D$.

**⟨1⟩3.** $H\Theta H=\Theta^{-1}C\Theta^{-1}$ and $(H\Theta)^3=1$.

**Proof.** Apply balancing to the first $H$ in $(H\Theta H)_{ij}$, and then use the character identity from ⟨1⟩1 and $N_{ik}^l=N_{\bar i l}^k$:
$$
(H\Theta H)_{ij}
=\frac1{\mathcal D\theta_i}\sum_{l,k}\theta_l d_l N_{\bar i l}^k H_{kj}
=\frac{H_{\bar i j}}{\mathcal D\theta_i H_{1j}}\sum_l\theta_l d_l H_{lj}
=\frac{C_{ij}}{\theta_i\theta_j}.
$$
Here $H_{1j}=d_j/\mathcal D$ and the last equality uses ⟨1⟩1–2. Multiplying the matrix identity by $\Theta H\Theta$ on the right gives $(H\Theta)^3=\Theta^{-1}CH\Theta=1$.

**⟨1⟩4.** $(C\Theta)^3=C^2$ and $(C^{-1}\Theta^{-1})^3=(C^{-1})^2$.

**Proof.** The ribbon dual identity gives $\theta_{\bar i}=\theta_i$, so $P$ commutes with $\Theta$. Now $C\Theta=P H\Theta$ by ⟨1⟩1. Cube using ⟨1⟩3 and $P^3=P=C^2$. Complex conjugation gives the inverse-turn formula since $\bar C=C^{-1}$ and $\bar\Theta=\Theta^{-1}$. The inverse turn on diagrams acts by $C^{-1}$ because the two changes of cycles undo one another and the original traces span, as in A52.1 ⟨1⟩3–4.

**⟨1⟩5.** If $Z,Z'$ are real and $Z=CZ'$, then $Z'=CZ$. The same implication holds with $C^{-1}$.

**Proof.** Conjugate the hypothesis and use $\bar C=C^{-1}$ from ⟨1⟩1, then multiply by $C$. The inverse case follows by interchanging $C$ and $\bar C$.

**⟨1⟩QED.** Moving the twist to the left conjugates each cube of ⟨1⟩4 by its respective turn matrix. Each right-hand side is a power of that turn matrix and is unchanged. This supplies TW1.1 ⟨1⟩1 with the two specified signs. The reciprocal identity is ⟨1⟩5.

### R2. The weighted dimension identity

**Inputs.** A52.1 ⟨1⟩2 ⟨2⟩1 on arbitrary labels, and its unit row from A78.1. Let $X$ be any object in $\mathcal C$.

**Output.** $\sum_p d_p\dim\operatorname{Hom}(Fp,X)=\mathcal Dd_X$.

**⟨1⟩1.** A vertical labelled circle with identity coupon has forward traces $\dim\operatorname{Hom}(Fp,X)$ and turned unit trace $d_X$.

**Proof.** In the forward reading the operator is the identity on the stated Hom space. In the turned reading the time-cut word is empty and the vertical circle becomes a side return. The disk is the identity on $X$ or $\bar X$, according to the direction of that return. The unit half-braiding in A52.1 ⟨1⟩2 ⟨2⟩1 is trivial, so the resulting operator on $\operatorname{Hom}(1,1)$ is multiplication by the partial trace of that identity, namely $d_X=d_{\bar X}$.

**⟨1⟩QED.** Apply the factor $\mathcal D$ from the unit row of $g=Cf$ to the turned trace of ⟨1⟩1.

### R3. The finite-time dimension factor

**Inputs.** TW2.3 with R2, (W), even $n,m\ge4$, $x\in[0,0.268]$, and $\beta=\max(1,d_w/v)$.

**Output.** For $0<x<1$ the prefactor $\beta$ in $\beta x^m$ shifts the exponent by $\log\beta/\log(1/x)$. A sufficient time for $W/J\le \delta$, where $0<\delta\le1$, is any even $m$ with
$$
m\ge\max\left\{4,\ 4\log\beta,\ \frac{\log(10n/\delta)+\log\beta}{\log(1/x)}\right\}.
$$
For $x=0$ one has $W=0$ at every admissible rectangle.

**⟨1⟩1.** If $x>0$, set $a=\log(1/x)>0$. Then $\beta x^m=x^{m-\log\beta/a}$. At the displayed times $10n\beta x^m\le\delta$.

**Proof.** The first equality follows from $x=e^{-a}$. The last lower bound on $m$ is equivalent to $a m\ge\log(10n/\delta)+\log\beta$, which gives the second claim by exponentiation.

**⟨1⟩2.** If $x=0$, every transfer on $\mathfrak S$ vanishes.

**Proof.** The spectral inequality (4) gives $\|T_{p,n}\|\le x\lambda_n=0$ for all such $p$.

**⟨1⟩QED.** In ⟨1⟩1, $5n\beta x^m\le\delta/2\le1$ and the separate condition $m\ge4\log\beta$ holds, so apply (5). For $x=0$ take traces of the zero operators from ⟨1⟩2.

## Step checks

| Step | Check performed |
|---|---|
| TW1.1 ⟨1⟩1 ⟨2⟩1–QED | Compared the p. 7 equation and diagram and the p. 8 normalisation, inverse and cube formulas with the signed double crossing in A78.1 and L90.1. Recomputed the cube in R1. |
| TW1.1 ⟨1⟩2 | Used the two ordered turn identities to expand $M^3Z$ and checked $C^2Z=Z$. |
| TW1.1 ⟨1⟩3 and QED | Checked both unitary triangle bounds, their average and $\lvert\theta^{-1}-1\rvert=\lvert\theta-1\rvert\le2$ entrywise. |
| TW1.2 ⟨1⟩1 | The max in (3) bounds each positive unit trace below by its own $\lambda$ power, so whichever twisted norm is large gives the matching lower bound. |
| TW1.2 ⟨1⟩2 and QED | Compared the eigenvalue powers in one sector, used VR0(i) at each allowed earlier pair, and checked $\sum_pd_p\le\mathcal D^2$. The positive lower bound supplies a twisted puncture with nonzero norm before taking the logarithm. |
| TW1.3 ⟨1⟩1 and QED | The unit row gives $\mathcal DZ_1(m,n)=J(n,m)$. Since $d_1=1$, the categorical factor is exactly $\mathcal D$. VR0(ii) uses unbounded allowed times to locate the top. Checked $3/(2\mathcal D)\le3/4$. |
| TW1.4 ⟨1⟩1 | Checked VR3(i) at $2s=2^in$ for $0\le i\le J$, each with its predecessor $s$ allowed. Both factors in the product are at least one. |
| TW1.4 ⟨1⟩2 ⟨2⟩1 | Used the unit row and monotonicity of the normalised positive unit trace at $t=n/2$. |
| TW1.4 ⟨1⟩2 ⟨2⟩2 and QED | Expanded the telescope with denominator $2s_i^2$, summed the ratio $1/4$ and multiplied by $tN$. This gives $4K/3$, to which the separate heat factor adds one. |
| TW1.4 ⟨1⟩QED | Checked $m_0=2n<Kn$ and $n_0=n/2<n$ and the two time denominators. |
| TW2.1 ⟨1⟩1 ⟨2⟩1 | Multiplied the alternating half-layer factors in cyclic order. Each factor's $2m$-norm to the $2m$th power is the repeated-strip trace through a positive sandwich. No interchange of $A$ and $B$ or of either with $X_j$ occurs. |
| TW2.1 ⟨1⟩1 ⟨2⟩2 | Allocated the positive weight $d_p$ among the $2m$ scalar Hölder factors. All inner traces stay ordinary, regardless of multiplicities. |
| TW2.1 ⟨1⟩1 ⟨2⟩3 and QED | In PR10 T-A ⟨1⟩2 coordinates, between rows $j,j+1$ and columns $i,i+1$ there is exactly one edge, its diagonal determined by the parity of $i+j$. Thus time-strip repetition turns into one constant colour per turned time strip. The rotation $(i,j)\mapsto(j,-i)$ preserves the vertex parity and transposes the edge insertions. The block cups give $P_b^\vee=P_b$ for $b=0,1$. Since $S(F)=F$, either starting row has the same alternating pair of positive layers after a cyclic shift of all factors and colours. The turned trace is $g_1=J[y]/\mathcal D$ by A52.1. The $2n$ powers restore $\mathcal D$ exactly and the two exponents multiply to $1/(4nm)$. |
| TW2.1 ⟨1⟩2 ⟨2⟩1 | Used the graph retraction and the essential-boundary or disc dichotomy of A47.2. An essential boundary is primitive, so its horizontal class has slope $\pm(1,0)$. A collar push avoids the other compact neighbourhoods. Checked both the nested-disc case and the empty cluster set. |
| TW2.1 ⟨1⟩2 ⟨2⟩2 and QED | Checked the ambient isotopy with fixed cycle classes against A52.1 ⟨1⟩1, including duals on downward legs. Split each crossed zero projection by idempotence. The new range is the full Hom space into $\mathcal V^{\otimes k}$, including the empty word, and is zero for $\mathfrak S$. |
| TW2.1 ⟨1⟩3 ⟨2⟩1 | Expanded the product of cluster event indicators before evaluating the signed amplitudes. Conflicting clusters contribute zero. A zero edge adjoining two distinct clusters is constrained once, consistently by both. Free edges resume the identity by multilinearity. |
| TW2.1 ⟨1⟩3 ⟨2⟩2 and QED | At most six neighbouring edges per selected edge give $k_0\le6k_1$ without requiring distinct neighbours. For $r_0\le1$ drop the factor and for $r_0>1$ bound it by the stated power. Empty products omit zero-exponent factors. Took absolute values before using nonnegative majorants or extending the family sum. Checked $\prod_K(1+\rho(K))\le\exp(\sum_K\rho(K))$. |
| TW2.1 ⟨1⟩4 ⟨2⟩1 | Lifted the closed walk to the periodic row coordinate. A nonzero net shift crosses every strip, with a different edge in each strip even for a walk with backtracking. |
| TW2.1 ⟨1⟩4 ⟨2⟩2 and both QED steps | Checked that a rooted ordered subtree encodes a rooted spanning tree by neighbour slots. Its preorder slot list has $k-1$ occupied slots among $6k$, already giving an upper bound $\binom{6k}{k}$ and then $(6e)^k$. Summed over the $2n$ roots of the first strip and the geometric tail starting at $2m$. |
| TW2.2 ⟨1⟩1 and QED | Took $m$ to infinity through even times at fixed $n$, using the finite weighted eigenvalue sums. The bound $e^\Sigma-1\le2\Sigma$ applies eventually, and the prefactors have $m$th root tending to one. If the occupied norm is zero its trace vanishes at every time. |
| TW2.3 ⟨1⟩1 | Compared disjoint pairs one at a time using commuting positive factors and the A1–A2 cut placement. Used the common nonzero eigenvalues of the two opposite sandwiches before applying eigenvalue monotonicity separately in each layer. |
| TW2.3 ⟨1⟩2–3 | Checked the $2n$ and $2nm$ coupon counts, the neutral lower comparison including a nonzero unit word, and the $F_{11}$ and $F_{00}$ compressions. Substitution gives $\varrho_n\le\sqrt x$. |
| TW2.3 ⟨1⟩4–5 | Checked the weighted ranks by R2 and that $(d_w/v)^{2n}$ becomes at most $\beta^{1/(2m)}$ per edge. Raising the resulting $\varrho(m)$ to $2m$ gives $\beta x^m$. |
| TW2.3 ⟨1⟩QED | Recomputed $36e^2(1.001)^6=267.60605\ldots<268$, $\sqrt{0.268}<0.518$, $-\log(0.268)>1.3$, and $0.518e^{1/8}<0.587<0.6$. The hypothesis $m\ge4\log\beta$ gives the $e^{1/8}$ bound. Thus $2n/(1-\varrho(m))\le5n$, and the extra factor two comes from the scalar exponential bound at $\Sigma\le1$. |
| TW2.4 ⟨1⟩1 | Recomputed the exponent shift and both time requirements in R3. |
| TW2.4 ⟨1⟩2–3 | Traced the two outside legs in the A24.1 turn using the spherical closure. The bent strands straighten to $R_w^*XR_w$ without a normalising dimension. In particular $S(1)=R_wR_w^*$ gives $\operatorname{Tr}S(1)=d_w$. Compression commutes with turning because the projections transpose to themselves and the cup is block diagonal. Used $0\le G_{11}\le1$ and $\operatorname{Tr}_{\mathcal V^{\otimes2}}1=v^2$ for the two bounds. |
| TW2.4 ⟨1⟩4 and QED | Checked the two interior legs form the normalised cup projection. On four double legs the nested cup rotation carries each of the four adjacent peripheral connections to its successor, preserving the ordered $a,\bar a$ labels after bending. The two outside traces cost $d_a$ each and the inner projection has categorical trace one, giving $\operatorname{Tr}G^2=d_a^2$. |
| TW3.1 ⟨1⟩1–2 and QED | For $\omega<1$, each term forces the corresponding $5n\beta x^m$ smallness condition. Checked that every twisted label is in $\mathfrak S$ by PR141 C2 ⟨1⟩9 ⟨2⟩1, and that $d_p\ge1$ bounds the ordinary norm by $W$. The factors are $3$ from TW1.1, $10$ from TW2.3, and $\mathcal D$ from the unit row. |
| TW3.2 ⟨1⟩1 | Used (7) in both cases for which unit trace is larger, then divided by $\lambda_n^{Kn}$ and kept the actual unit top. |
| TW3.2 ⟨1⟩2 and QED | Matched PR151's displayed ratio and VR5(b). The ground factors cancel exactly. Used $Q_n(2Kn)\le Q_n(Kn)$ at the same $n$, then $\omega(n,Kn)\to0$ for fixed rule and fixed $K$ on the full even sequence. Every doubling orbit inherits that bound. The heat premise for PR151's equivalence to a statement about spectral limits is separate. |

I checked A1 §2 items 1–4 and A2's disjoint local placements, A24.1, A47.2, A52.1, A78.1, L90.1, PR10 T-A ⟨1⟩1–2, PR151 VR0 and VR3(i), and the cited PR141 C2 step against their stated uses. L6 §§1–2 supplies the tube multiplicity conventions. R2 gives the needed weighted dimension directly from A52.1. The twist-one implication in C2 uses A1 item 4 at $X=1$, where $L_1$ is the identity. Existence of a twisted label for every nontrivial input follows from the strict inequality $\mathcal D<\mathcal D^2$ between the Gauss sum and the total squared dimensions. I checked the comparison statements against the named earlier outputs and S3's repair. I used those earlier results within their reviewed scopes. Their complete proofs, claims of novelty outside the cited results, and any continuum or marked consequences are outside this review. I used no examples or category subclasses, and ran no repository tests.

**Signature — gpt-6.2-sol (xhigh), 23 December 2026** · twist-inequality.md `6c462c02b212d10676e998a45680981ea06a61c1c85861bd01794b718076def7` · weak-coupling.md `bec4b03a904f1b043398616ea57fae04e22146d8af9eb983447e2b9086ac1fc2` · README.md `ece51e0086354341d975a9f5c06e7c01bf3370b0d19f309235fd033291bded89`.
