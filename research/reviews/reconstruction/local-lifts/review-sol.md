# Independent review of PR175

*23 December 2026 · gpt-6.2-sol, xhigh reasoning effort · Claude Opus 5.6, author*

I verified the original five pins on receipt and the revised five pins on receipt of the superseding edition. The verdicts below apply to the revised edition, which adds Lemma P. I verified the four PR166 files used here against the pins in its [signed final review](../diagonal-propagation/final-sol.md).

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/local-lifts/README.md) | bfd43ce0b26cd4e9f58cddffc35708d2be1a90362571147976a2698529c34d5d |
| [commutation.md](../../../reconstruction/local-lifts/commutation.md) | 8dfc97c76fadd346294554cf41e59cb8a157dbe25a3b738fc3710c2cbdb414c1 |
| [lifts.md](../../../reconstruction/local-lifts/lifts.md) | a57e3f6554ad50d57697797ecb02be6b4f2bc4074f1482ab81fb6053ad66e3af |
| [rate.md](../../../reconstruction/local-lifts/rate.md) | 7e73b82e6f5484aa0e3af19e64bf0b3e75a80529f1c71908945db81dda87ddef |
| [intersection.md](../../../reconstruction/local-lifts/intersection.md) | 4881022b7240948f296bf5cda1c3f92a3be1c07e579363ee1d43507d9ba3459c |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| LM0 | Accepted after repair | The stated two clusters, with one moving mark of width below one half. Use the continuum-to-lattice map in referee repair A. The trace may be the total trace or any one puncture trace. |
| Fact T | Accepted | For positive margins, homogeneity, concavity, separate monotonicity and the stated bound with $v_*<1.783$. |
| LM1 | Accepted | Using LM0 with repair A, the stated strict window for all disjoint closed arcs and all neutral puncture restrictions. |
| Lemma H | Accepted | The finite commutant identity on the unit puncture as stated. Finding 2 concerns the postscript. |
| Lemma W | Accepted | All four statements on the unit puncture for the chosen ultrafilter, including contractive lifts. |
| LM2 | Accepted | Lossless unit-space lifts on the strict window, with the adjoint, comparison (2) for lossless input representatives, and fixed finite products. |
| LM3 | Accepted | The existential cutoff in (3), uniformly for the specified input band, time window, coupon ball and sufficiently large sizes on the given orbit. |
| LM4(i) | Accepted | Lifts, isotony, locality, and generation from arcs compactly contained in the given arc. |
| LM4(ii) | Accepted | Evolution inclusions for the stated strict windows in the unit-space net $\mathcal A$. |
| LM4(iii) | Accepted | Spatial covariance on all proper open arcs for the chosen $V$. |
| LM4(iv) | Accepted | Complementary duality with the outer-continuous algebra and equality with the original algebra off a countable set of lengths. |
| LM4(v) | Accepted | Abelian global centre, atomic part commuting with $D$, and mutually inequivalent irreducible components for the combined algebra. |
| Lemma P | Accepted | Any fixed $r\ge2$ of the stated clear clusters, all sufficiently large even square sizes, with the uniform multiplicative norm bound. |
| LM5 | Accepted after repair | Inequality (1) with the orientation and Cauchy margins made explicit in referee repair B. This is independent of LM0–LM4 and holds on the summed puncture space. |
| Lemma F | Accepted | Exact finite intersection on the unit space, with the three stated cell counts and one connected overlap. |
| LM6 | Accepted | Conditional on (Int)$_{|I|,\lambda/3}$ and the hypotheses of LM4. |
| LM7 implication | Accepted | Assuming LM7 for sufficiently small $\eta$, its heat estimate implies the stated (Int) and hence permits the use of LM6. LM7 itself remains a conjecture. |
| README | Accepted after repair | Apply findings 2–5 and 7 to the scope, hypotheses and descriptions in the guide. |

## Imported inputs

| Input | Application checked |
|---|---|
| PR166 DP1(i), DP2(i), DP2 ⟨1⟩2 and (2)–(3) | DP1 uses the interior of a closed subrectangle with separate holomorphic bounds. The spatial analyticity input is used only for the short mark. The frequency decomposition applies to the commutant of any time-invariant von Neumann algebra on the trace-class heat space. The numerical estimates from (3) are inequalities for the scalar function $\tau$. |
| PR166 DP3(iii), Lemmas R and S, DP4 | The rectangle bound requires even circumference and both sides above the minimum at bounded aspect. The diagonal trace bound requires both diagonal lengths even and sufficiently large. The strip estimates require positive collars in both projected coordinates. None of these inputs requires the reflected or re-cut size itself to be on the orbit. |
| PR166 DP5 ⟨1⟩1–6, DP8 ⟨1⟩1 | The heat tails allow bounded coupon sequences on arbitrary arcs, with heat between adjacent coupons. The even-translation limit is used for short supports only. A single puncture trace is an allowed linear combination. The DP8 import in LM5 is the reflected strip estimate, checked with its aspect conditions at the new rectangle. |
| A1 items 1–2 and A2(1), [annulus-lattice.md](../../../annulus-lattice.md) | Unitary recut past a word and equivariance for the two complementary word algebras. Disjoint coupons commute at a common cut in every puncture. The identity follows from interchange independently of A2's Hamiltonian. |
| A52.1 ⟨1⟩1, [turned-ring.md](../../../turned-ring.md) | Reflect the band in its reading time with coupon adjoints. The cuts can be taken between the two split half-faces in free columns. The basis change for the labelled closed diagram comes from Lemma R(a). |
| L78.1–L78.3, [local-reconstruction.md](../../../local-reconstruction.md) | L78.2(3) is a fixed-$n$ inequality for the full microscopic commutant with a reference space. The lift and truncation arguments are repeated for one ultrafilter. No full-sequence or all-subsequences conclusion is imported. |
| L83.4 ⟨1⟩2, [local-time-limit.md](../../../local-time-limit.md) | Countability uses the weak-operator metric on a separable unit ball for one chain of arcs. LM4 proves the complementary identity directly. L83's lattice speed hypothesis is unnecessary here. |

## Step checks

### Commutation

| Location | Check |
|---|---|
| Setting | DP5 ⟨1⟩1–2 provides the common lower bound and finite ranks at finite cutoffs. The identity and adjoint of a bounded coupon have the claimed limits. Closure under products is unnecessary. |
| LM0 ⟨1⟩1 | Strict interior clearance gives one $\delta>0$ on a slightly enlarged rectangle. Placement at negative lattice time exchanges and negates the two shadow coordinates. The literal displacement in the printed step needs repair A. |
| LM0 ⟨1⟩2 / ⟨2⟩1 | The box projects to intervals of length $s+\omega$. The second cluster and the two gaps leave $s+\omega\le (1-2\delta)n+O(1)$. Choose the least even $l$ satisfying the margin inequality with $\mu=\delta n/4$, adding $O(1)$ slack for rounding. This leaves $l\le n$. |
| LM0 ⟨1⟩2 / ⟨2⟩1, Lemma S ⟨1⟩1–2 | The first reflection keeps the transverse shadow. The second-strip centre can be chosen on the matching parity as in Lemma S. The free row estimate uses $d(4n-2l,2l)$ with both lengths even and comparable to $n$. |
| LM0 ⟨1⟩2 / ⟨2⟩1, Lemma S ⟨1⟩3–4 | In the doubled diagonal torus the ordinary time windows for copies 1 and 4 and copies 2 and 3 are separated by $\mu-1$ on both sides. Integer cuts leave at least $\mu/2-O(1)$ free time at each end. Copies 1 and 4 have spatial separation $l-O(1)$ on a ring of $2l$ and width $\omega\le l-2\mu$. The vertical copies have bands of width $s+O(1)$ at separation $l-O(1)$. The last reflection duplicates those marks on disjoint strands because of the free time at the ends. These checks use $s+\omega+2\mu\le l$, including when $\omega>n/2$. Norms attach to the individual coupons via the half-turn and the transported half-face split. Hölder uses the sum of heat exponents, so the scalar bound after factoring out the product of coupon norms is independent of the number of marks. |
| LM0 ⟨1⟩2 / ⟨2⟩2 and QED | The singleton has $s=0$ and the same diagonal separation gives a strip and clearance. DP4 ⟨1⟩1–QED then uses exactly two strips, their two Hilbert–Schmidt norms, and free row powers. Complex powers of $R^2$ enter with positive real exponents. |
| LM0 ⟨1⟩3 and QED | Apply DP5 ⟨1⟩5 on the exchanged, reflected grid and use even spatial displacements only for $c$. The grid remains dense. The large-box marks stay fixed, so their possibly unbounded relative momenta are immaterial. At every distinct-time point, positive gaps in ordinary time give the DP5 trace limit. Uniform Cauchy bounds there and on a neighbourhood of coincident times give the same Lipschitz limit, and the strip normal-family argument gives the separate analytic extensions. DP5 ⟨1⟩6 applies to one puncture, with a zero trace on a zero limit space. |
| Fact T ⟨1⟩1 and QED | The second derivative is nonpositive on $[0,\pi]$. Its perspective gives concavity and homogeneity. The tangent at $s$ bounds the endpoint value at $\pi$, proving the derivative sign, and symmetry gives the other sign. The chord on $[0,\pi/2]$ in DP2 gives the lower bound. Numerically $v_*\simeq1.782214$. |
| LM1 ⟨1⟩1–2 | Exchange the arcs by time conjugation and reversal of $u$. The shorter arc then has width below one half. Enlarge $A$ on both sides and shrink the positive time collar. Strictness of the original inequality persists, with $G'>r_i'$ because $t'<\min r_i'$. |
| LM1 ⟨1⟩3 / ⟨2⟩1 | Enclose $I$ in a proper open arc of width below one half. DP5 supplies the two singleton readings used by DP2(i) independently of the size of $K$. |
| LM1 ⟨1⟩3 / ⟨2⟩2 and QED | The signs of the factors $e^{\mp\nu/4}$ follow by commuting the heat in opposite directions. A translate of $I$ fits strictly inside a fixed closed subarc of $K$ on an open interval of displacements since $|I|<|K|$. DP5 identifies the translated coupon on that interval. Real analyticity and the dense range of heat give $[z,c]=0$. The frequency components ultraweakly span the commutant by DP2 ⟨1⟩2. The resulting membership is in the time-saturated algebra, where $a$ already belongs. |
| LM1 ⟨1⟩4 / ⟨2⟩1 | For $K=(0,k)$ the two projected windows are contained in $(0,k+t')$ for $\xi$ and $(-t',k)$ for $-\eta$. The gaps in the latter order are $r_1'$ and $r_2'-t'$ and reverse for $\eta$. This gives exactly the four bounds. $K_0$ can contain all the fixed supports with room inside $K$. |
| LM1 ⟨1⟩4 / ⟨2⟩2 | The shrunk side sums are $r_1'+r_2'-t'-2\varepsilon$. The sines at zero real part are evaluated at the lower margins. The complementary identities $r_1'-t'=G'-r_2'$ and $r_2'-t'=G'-r_1'$ give (1). The strict surplus holds uniformly for the compact imaginary segment, including at $u=0$. |
| LM1 ⟨1⟩4 / ⟨2⟩3 and QED | On the positive side the order is $a,c,b_1,\ldots,b_m$. On the negative side the last time interval is $1-t_m+\sigma$ and the order starts with $c,a$. Trace-norm continuity of the positive heat and strong continuity up to zero of the remaining factors justify the two boundary values. Use the identity theorem on the two halves of a common rectangle about the segment. Cycling the rightmost $e^{-iuD}$ across the trace of $\Phi_-$ gives $c_ua$, whereas $\Phi_+$ gives $ac_u$. |
| LM1 ⟨1⟩5 and QED | Keep $C$ fixed as the $t_i$ vary over a real open simplex. Holomorphic uniqueness there follows by iterating the one-variable theorem near a real point, followed by continuation in the connected ordered-real-part tube. Outer heat stays positive at the boundary $t_i=1/2-iv_i$, while inner factors tend strongly to the corresponding unitaries. The resulting words span a unital star algebra, with a single common compact support for each finite list, and test a normal functional. Taking $W=C^*$ gives $\|e^{-D/4}Ce^{-D/4}\|_2^2$. The heat has dense range, and all operators preserve punctures. No use of (A0), of a short gap-to-width ratio, or of multiplicativity of $\pi$ occurs. |

DP2(iii) and (iv) establish implications with different pattern tests. They place no upper bound on commutation windows for a lattice record. The DP7 Fock record has the stated (N) and (A0) and lacks a claim of (DR). If $\chi(u)\ne0$ at $0<u<\operatorname{arsinh}(1)/\pi$, its short supports can approach diametrically opposed points, putting $u$ inside (3) by strictness and continuity. This would contradict DP2(iv) if (DR) held there. The abstract compression test below addresses the $u=0$ concern and the distinction from Repair 6 of the PR166 review. [PR166 argument](../../../reconstruction/diagonal-propagation/propagation.md) · [DP7](../../../reconstruction/diagonal-propagation/extensions.md#3-dp7-group-law-and-locality-do-not-suffice) · [Repair 6](../diagonal-propagation/review-sol.md#repair-6-products-and-the-guides-window)

### Lifts and the net

| Location | Check |
|---|---|
| Notation and V | The postcomposition representation of the word endomorphism algebra is a direct sum of full matrix blocks with multiplicity. A representative extending by zero on absent blocks has the represented norm. Each retained index is present on a set in the ultrafilter. Testing finitely many indices and then using uniform boundedness proves the Gram and weak-entry assertions. |
| H ⟨1⟩1 and QED | Recut at the first cell in the arc, using A1 for both complementary words, including when a geometric endpoint is itself a cell. In the unit Hom space, dual simples form a bijection on the paired blocks. Both images contain the common block projections and full matrices on their own multiplicity factors. This proves mutual commutants, including scalar/full pairs when a segment is empty. |
| W ⟨1⟩1 | The product identity controls the whole output and also controls the adjoint after reversing the order. The weak compression of a lossless lift tends to its target by the Gram limit. Testing the commutator replaces one ket and one bra by the respective finite lifts, with errors bounded by the other coupon's uniform norm. |
| W ⟨1⟩2 / ⟨2⟩1 | Use L78.2 with $H=\mathcal H_1$, its faithful diagonal reference, $K_n$ finite, and the unital represented algebra. L78.2 has no normalisation requirement on the two reduced densities and the minimum is attained by L78.1. |
| W ⟨1⟩2 / ⟨2⟩2 | For each pair choose a maximiser at each size. H identifies the full commutant with the complementary coupon image. Its compression has a weak limit along the chosen ultrafilter and that limit commutes with $U$. This yields uniform convergence on each commutant unit ball for that pair. |
| W ⟨1⟩2 / ⟨2⟩3 and QED | Each truncated vector has norm at most one and error at most the square root of the omitted reference mass. Each amplified matrix entry is contractive. Take the ultralimit with finitely many entries before removing the reference truncation. Positive $p_j$ give convergence on every fixed basis vector at the minimisers. Uniform bounds and the unitary inverse identity yield (1) on all vectors. |
| W ⟨1⟩3–4 and QED | Adjoint closure of $\Pi(J^c)$ gives a von Neumann commutant spanned by unitaries. Lift linear combinations first. Apply the continuous clipping function, with $q(0)=1$, to $x_n^*x_n$. Uniform polynomial approximation preserves (1), including its identity term by the constant identity lift. The resulting lifts are contractions and their target is $x$. |
| LM2 ⟨1⟩1–2 and QED | $J^c$ is closed with the asserted gaps. LM1 and W give the target lift. Each finite-energy phase converges on a basis vector, and the phase operators are contractions with the given kernel convention. Apply this intertwining estimate on each side of the bounded lossless input lift, on fixed vectors, and repeat for its adjoint. Triangle inequality gives (2) in the full microscopic norm. W(ii) applies to any fixed finite list of such lifts at their individually allowed times. Raw coupons yield weak entries only. |
| LM3 ⟨1⟩1–2 | Correct negation lets $\Lambda=m$ and the lower size threshold grow independently. The violating sizes are strictly increasing. Extend the witnesses by zero and choose an ultrafilter containing their support. Contractivity and the strict inclusion of the compact time interval persist at the ultralimit. |
| LM3 ⟨1⟩3–4 | A regular cutoff exists above $L$ by discrete spectrum. The finite input projection gives operator-norm control of its output tails. A uniform rank bound at $L'$ makes all retained membership decisions finite. On one ultrafilter-large set the puncture decisions and cutoff tests are constant. If $L$ itself is an eigenvalue, its retained index set can be a proper subset, as required for the proof. |
| LM3 ⟨1⟩5 and QED | Stabilised finite corners give convergence of the two-sided compressed coupon and its phases even for the varying $u_n$. The lift errors tend to zero uniformly on the fixed finite-dimensional span indexed by $F$. For that span the remaining error is bounded by the tail from ⟨1⟩3, with the same argument for the adjoint. Eventually the fixed $L'$ belongs to $[L,m]$ on the bad sequence, and the strict $\varepsilon/4$ bound gives the contradiction. |
| LM4 ⟨1⟩1–2 | Every closed subarc fits in an intermediate open arc with compact closure. For locality the compact supports have positive gaps even when the open arcs touch at endpoints. For propagation the collar can be shrunk to an intermediate $L$, and shrinking the source only increases both margins. Apply W(iv) and then normality of $\alpha_u$. |
| LM4 ⟨1⟩3 | For each $L\supset\bar J$ take a closed $E\subset J'$ whose complementary closure fits inside $L$. W gives the inclusion in $\mathcal A(L)$. Conversely each compact $E\subset J'$ has positive clearance from $\bar J$, and an enlarged $L$ remains disjoint from $E$. Use LM1 at zero and intersect. |
| LM4 ⟨1⟩4 / ⟨2⟩1 and QED | A compact subarc of an arc of width at most one half is strictly shorter than one half. Thus DP5 applies there. A longer arc is generated by outer algebras of compactly contained longer arcs by inner continuity and isotony. Write those outer algebras as complementary commutants, use covariance on the short complements, then use translation by $-y$ for equality. |
| LM4 ⟨1⟩5 | The concentric algebras give the increasing chain. Concentric enlargements are cofinal among arcs containing the closed centre arc. L83.4 ⟨1⟩2 bounds the strict right jumps by countably many. Covariance transfers the exceptional lengths to all centres. |
| LM4 ⟨1⟩6–7 and QED | Complementary duality places every global commuter in each local algebra. Conversely choose a remote small arc for any closed generator to prove it commutes, and remote arcs for two centre elements to prove abelianness. Restrict $\mathcal Z_0$ to each finite-dimensional energy eigenspace. These representations are normal and jointly faithful. Each normal character of the abelian restricted algebra lifts to a normal character with minimal support in $\mathcal Z_0$, so the supports sum to one. Separability gives countability. Strong continuity of $V$ forces it to fix each orthogonal minimal projection near the identity and hence globally. For the combined algebra the commutant on a minimal summand is scalar. An equivalence between distinct summands would extend by zero to an off-diagonal element of $\mathcal Z_0$, which has none. |

### Diagonal interpolation and the rate

| Location | Check |
|---|---|
| P ⟨1⟩1 | Lemma R(c) uses the comparably sized even diagonal powers and the rectangle bound at all even circumferences. In Lemma S, $2l$, $2\tau_H$, $2\tau_W$, and $4N-2l$ are even. Positive clearance gives a constant lower bound on each side divided by $N$. The reflected argument only samples those bounds at the re-cut sizes. |
| P ⟨1⟩2 | Compare DP4 ⟨1⟩1 line by line. The basis $(0,-2N),(N,N)$ and the closing translation require $N$ even with no orbit condition. Pad each shadow to an even strip of length at least its box projection plus $2\mu$ for $\mu$ a fixed fraction of $\delta N$. Cuts of common parity allow centring within one row and cost $O(1)$ clearance. Since there is at least one other cluster, each strip is shorter than $N$. For fixed transverse displacement the moving strip translates by even rows and the order of the other strips is fixed. The closing translation and their intervening powers make the same $B$ as in DP4. |
| P ⟨1⟩3 and QED | Apply Lemma S to each of the $r$ strips. At least one stationary strip contributes a Hilbert–Schmidt norm and the rest can also be bounded in that norm via $\|XY\|_2\le\|X\|_2\|Y\|_2$. The sum of stationary free row counts is at most $N$. The bound on $\|R\|^k$ uses $d(2N,2N)$ with $R$ Hermitian by R(b). The two complex powers have the same total real exponent as in DP4, at most $N$. This proves the claimed separate strips in both readings with only a fixed-$r$ loss in the constant. |
| LM5 ⟨1⟩1 | The total duration around $X(k)X(k')^*$ is $2\ell_n$. From $a$ there are $2p'$ units to $a^*$ and the reversal puts $c^*$ at $2p'-k'$. Check $k<0$ by placing $c$ at $-|k|$ before $a$. Both outer exponents stay positive for small $\delta$. At $k=0$ the two disjoint insertions commute before any compression and $T_n^0=1$ on the whole space. |
| LM5 ⟨1⟩2 / ⟨2⟩1 and QED | $\ell_0<|I|+2\min r_i\le1-|A|$ gives the two free cuts and $n-\ell_n$ comparable to $n$. The rotated trace has a common pair of bands for both signs. Reflecting the outside strip in an integer column preserves its two mark times and gives a torus with circumference $2(n-\ell_n)$ and time $2\ell_n$. The reflected supports are disjoint from the original supports in their horizontal copies. Apply the same reflected estimate as in DP8 with time $2\ell_n$, checking the norm and parity in repair B. |
| LM5 ⟨1⟩3 / ⟨2⟩1–2 | Reflecting the inside strip gives circumference $2\ell_n$ and time $2\ell_n$. If the centre of $I$ is at offset $d$ from a strip endpoint, the other centre is separated by $2d$ or $2(\ell_n-d)$ modulo $2\ell_n$, hence by $\ell_n+O(1)$ by centring. Time is preserved by reflection. The four shadow centres are spaced by $\ell_n/2+O(\delta n+1)$ before subtracting their widths. They have clearance proportional to $n$ since $|I|<\ell_0/2$. |
| LM5 ⟨1⟩3 / ⟨2⟩3 and QED | Lemma P applies with $r=4$ and even $N=2\ell_n$, irrespective of orbit membership. A time step of magnitude two is two diagonal grid steps. Apply Cauchy inside strips with margins proportional to $n$ and sum the increments. Hermitian symmetry handles the first variable. The four-term expression is exactly the squared-distance polarisation with $k'$ fixed. |
| LM5 ⟨1⟩QED and consequence | Pair the inside strip difference with the bounded outside strip. The four-term identity for $\mathcal K$ yields an $O((k/n)^{1/2})$ squared bound and hence the stated fourth root. For fixed $s>0$ all exponents of direct-time heat in the expanded squared norm are positive for sufficiently small $s$. Use DP5, then send $s$ to zero while the outer heat retains positive duration. This yields the limit commutator by dense range. |

### Intersection and the conditional slope

| Location | Check |
|---|---|
| F ⟨1⟩1 / ⟨2⟩1 | Bend the left $X$ and the right $Z$ of a map $XYZ\to XZ$ to identify its Hom space with $\operatorname{Hom}(YZ\bar Z,\bar XX)$. Resolve a simple intermediate $y$. Bending the two sides back gives the exact stated factorisation. |
| F ⟨1⟩1 / ⟨2⟩2 and QED | Use the copy of the unit in $Y$ for $e$ and the copy of each intermediate simple in $Y$ for $j$. The displayed product is well typed and reduces by $j^*j=1$. Adjoints and multiplication give the ideal generated by $e$. Its image is $XZ$, which contains every simple since $X$ does and $Z$ contains the unit. This makes the ideal full in $\operatorname{End}(XYZ)$. |
| F ⟨1⟩QED | Outside the connected intersection, $X,Y,Z$ are consecutive. The assumed cell counts supply the three full-support words. A common starting cut makes the complements $XY$ and $YZ$, so H and the preceding algebra generation identify their joined commutant. The empty intersection of cell sets gives scalars by the same calculation with the empty word. |
| (Int) | Isotony gives the stated reverse inclusion from the ordinary overlap algebra. Finite equality alone supplies no control on agreement of two different lifts on unitary images of retained inputs. |
| LM6 ⟨1⟩1 and QED | $J_1\cap J_2=(I_1)_\delta$ with length at least $|I|$, and their union has length at most $1-\lambda/3$. Thus the exact assumed (Int) applies to the pair used. The lower bound on $\tau$ follows from DP2 with $G\ge\lambda/3$. The outer algebra of the intersection fits inside $\mathcal A((I_1)_{\delta+\kappa'})$. In the iteration each step has remaining total enlargement at most $\rho$ and nonzero clearance $\kappa'$. The strict inequality for the divided time holds for all large $m$. The group law yields the claimed final arc. |
| LM7 implication ⟨1⟩1–2 and QED | For fixed $\Lambda$ the positive macroscopic heat duration $1/\Lambda$ gives the Hilbert–Schmidt limit by DP5 applied to the squared norm. W identifies both weak limits with $x$. Choose the contractions $e_n$ for large $n$ at that fixed $\Lambda$, then use the heat sandwich at duration one. The norm bound $C\Lambda^{-\theta}$ and uniform contractivity give weak convergence on the whole space by density of the heat range. The enclosing arc algebras are weakly closed. The $M_{2\eta}$ are cofinal for defining the outer algebra as $\eta\downarrow0$. Taking $\delta=\min(|I|,\lambda/3)$ gives the two thresholds LM6 requires. |

## Findings

1. **Minor · LM0 ⟨1⟩1 and its QED.** The printed step places the other marks at negative lattice times but puts the lattice displacement rectangle directly over $nQ$. In general the allowed lattice rectangle is the image under $(\alpha,\beta)\mapsto n(-\beta,-\alpha)$. For the full boxes used in LM1, the positive $\xi$ margin and the negative $\eta$ margin can differ by $t_m$, so even a strictly interior point of $Q$ can be outside the allowed lattice rectangle if the map is omitted. Use referee repair A. This is a grid-placement correction with the same continuum output.
2. **Wording · Lemma H postscript and README, Exact scope, Punctures.** Restrict the negative scope assertion to the absence of a *general* charged analogue. For a simple central puncture with invertible underlying object, finite complementary duality follows by the same block mechanism. In general the exterior coupon algebra can be a proper subalgebra of the commutant. The lack of a bound for general commutant insertions is the obstruction relevant to the lifting argument. See referee check C.
3. **Minor · LM5 ⟨1⟩3 ⟨2⟩1–3 and guide rate row.** The signed time labels in the trace must be placed at negative lattice times for Lemma P. Either sign gives the same shadow separation and derivative bound, but the proof should name the labels. Also take the Cauchy disks in a rectangle with strict uniform margins beyond every unit grid move. Repair B gives both details. In the guide describe the estimate as a comparison of the two orders with small opposite Euclidean time shifts. The finite-size expressions coincide at $k=0$ by locality. The proved rate concerns the approach to that time and the limit consequence concerns the commutator of the weak marks. Keep LM5.
4. **Wording · README question, three-statements table, hypotheses and uniformity.** The commutation row needs $|u|<\tau(r_1,r_2)$, the lift row needs the strict margin window and the unit-space restriction, and the inclusion needs $\bar I\subset J$ with positive margins. Cite the full (L) of DP3 including generation, the unit in $uu$, and the even initial size, and the finite $f$ in (Sq). The LM0 strip constant is for fixed interior clearance and bounded coupon sequences, with their norm product factored out. LM5 also fixes $\ell_0$ and the rounding sequence. The (Int) usage needs the positive overlap and outer-complement length thresholds. A corresponding qualification belongs in the introduction to [intersection.md](../../../reconstruction/local-lifts/intersection.md) for the claim of exact finite intersection.
5. **Wording · README comparison with PR166, L78, L83 and PR149.** The arc-to-gap test is a sufficient way to get the membership premise of DP2(iii). DP2(iv) requires two memberships in $N^{(0)}$, and (A0) asks for that property for all marks. State that the numbered claims of PR166 retain their scopes. On the abstract short-mark domain, the LM1 test actually works under the original full two-or-three-cluster (DR), as in referee check E. W adapts the first equality of L78.3 to one ultrafilter. The L83 analogy and the distinction from its finite Hamiltonian estimate hold. For PR149 say that the complete (C) and (TC) inputs and the readout theorem are unverified. Trace-class heat and neutral covariance are already present.
6. **Minor · LM7 conjecture, before its implication.** The formula uses $M_n(M_\eta)$ for arbitrary $\eta>0$, whereas $M_\eta$ can reach circumference one outside the defined arc domain. Restrict to $0<2\eta<\delta$, which suffices for the implication, or define the full-circle case explicitly. The implication uses only the proper neighbourhoods.
7. **Wording · README Finite size and lifts.md, LM3 Quantifiers.** Display both input and output compression by $P_n(L')$ in the description of $y$ and specify the positive-transfer kernel convention for the phases. The proven existential order permits $L'$ to depend on $u$ as well as $n,c$. LM3 alone does not give the lossless lift of the weak mark. The lift row can cite LM2 for lossless lifting and LM3 separately for the bounded-cut comparison.

No blocking or major finding remains in the mathematical statements with these repairs. The guide's links and headings resolve. The guide correctly keeps $\mathcal A$ separate from PR166's $R$, and it conditions LM6 on (Int). No step invokes (A0), preparation, a passing joint vacuum test, full Haag duality at every arc, a finite real-time support theorem, or the charged turned cone.

## Referee repairs and checks

### A. Displacement coordinates in LM0

**Inputs.** LM0's continuum pattern and compact rectangle $Q'\subset Q$. PR166 DP4, DP5 ⟨1⟩2–6 and the LM0 strip check in ⟨1⟩2.

**Output.** The claimed separate holomorphic bounds and agreement in the stated time convention.

**⟨1⟩1.** Round lattice times and positions from $(t_{\mathrm{lat}},x_{\mathrm{lat}})=n(-t,x)$. The lattice shadow rectangle is the reflected, exchanged image $n(-\beta,-\alpha)$ of the continuum one.

**Proof.** Compute $t_{\mathrm{lat}}\pm x_{\mathrm{lat}}$ before rounding. Rounding moves the shadows by $O(1)$, which does not exhaust the strict clearance on an enlarged compact subrectangle of $Q$.

**⟨1⟩2.** On this image, use the lattice displacements $(2i,2j)$ with $i-j$ even and return to $(\alpha,\beta)=(-2j/n,-2i/n)$.

**Proof.** The lattice time shift is $i+j$ and the spatial shift is $i-j$. The parity restriction makes the latter an even cell translation and leaves a grid of vanishing mesh. DP4 and the LM0 strip check apply on a slightly larger rectangle. Reflection and exchange preserve separate strip holomorphy.

**⟨1⟩3.** The compatible limit at distinct times equals the continuum $f$ of LM0.

**Proof.** Increasing continuum time puts later coupons to the right by DP5 ⟨1⟩5. For $c$ use convergence of even-translation conjugations by DP5 ⟨1⟩3. The other coupons are fixed. Apply DP5 ⟨1⟩2 to the positive macroscopic time separations and ⟨1⟩6 in a single puncture.

**⟨1⟩4. QED.** The strip normal-family and Cauchy argument of DP5 ⟨1⟩5 applies to ⟨1⟩2, yielding a continuous limit even at coincident times, and ⟨1⟩3 identifies it on the required real points.

### B. Reflected marks and Cauchy margins in LM5

**Inputs.** LM5 with the signed product times of ⟨1⟩1, the strict strip-width inequalities, A52.1 ⟨1⟩1, PR166 Lemma S ⟨1⟩4 ⟨2⟩3, DP8 ⟨1⟩1 and Lemma P.

**Output.** The claimed norm of the outside strip and the estimate in LM5 ⟨1⟩3 ⟨2⟩3.

**⟨1⟩1.** The cut bands reproduce the signed product order when the marks at signed time $t$ are placed at lattice time $-t$.

**Proof.** Apply the composition convention in DP5 ⟨1⟩5, on a time circle of length $2\ell_n$. For the turned cut use $(t',x')=(x,-t_{\mathrm{lat}})$ as in DP8 ⟨1⟩1 ⟨2⟩1. Both band boundaries lie in unmarked columns by LM5 ⟨1⟩2 ⟨2⟩1.

**⟨1⟩2.** At an integer $x$ cut the reflected mark is again a split-face coupon at an integer lattice time with unchanged norm.

**Proof.** In the original time frame, transverse reflection with adjoints is the original-time reflection with adjoints followed by a half-turn. It therefore takes the split composite $KbK$ to $\Theta(KbK)$ with $\Theta(g)=(g^*)^\vee$. The half-turn fixes $F$ by $S(F)=F$, and $\Theta$ takes the positive root to the positive root. The same split and norm are preserved, with tensor positions reversed, as in PR166 Lemma S ⟨1⟩4 ⟨2⟩3. Integer $x$ reflection preserves the integer cut parity and the lattice time.

**⟨1⟩3.** The reflected outside-strip estimate is at uniformly bounded aspect. The reflected inside-strip diagonal derivatives are bounded by $C\|c\|^4/n$ in lattice displacement units.

**Proof.** Outside, the two even sides are $2(n-\ell_n)$ and $2\ell_n$. Both are comparable to $n$. The direct reading and Hölder as in DP8 ⟨1⟩1 ⟨2⟩3 bound the squared norm by $C\|a\|^4 a(2(n-\ell_n),2\ell_n)$ using ⟨1⟩2. Inside, the initial centre gap between adjacent shadows is $\ell_n/2-|I|n-O(1)$, which is bounded below by a positive fraction of $n$. The time reversal in ⟨1⟩1 leaves this gap bound unchanged. Choose $\delta$ small enough that the shifts, including the intermediate spatial step of magnitude one and an additional diagonal rectangle of radius proportional to $n$, leave at least half the lower clearance. Use Lemma P for the four clusters at $N=2\ell_n$ and apply the one-variable Cauchy estimate in either lattice diagonal. The available strip margin in the integer index is proportional to $n$.

**⟨1⟩4. QED.** A signed time increment of two has lattice diagonal increments $(-2,0)$ and $(0,-2)$ at fixed final space position. Integrating the two derivative bounds in ⟨1⟩3 and telescoping gives the stated bound for $g$ in its moving second argument. Hermitian symmetry gives the first-argument bound. Neither correction changes the two polarisation identities.

### C. Scope of the complementary algebra

**Inputs.** A1 for a central puncture $p$ with underlying object $a_p$, and the two finite words $X,Y$.

**Output.** A block test showing why the postscript of Lemma H needs a scope qualification.

**⟨1⟩1.** On the block of a simple $x$ in $X$, the right multiplicity space is $\operatorname{Hom}(a_p,xY)\cong\operatorname{Hom}(\bar x a_p,Y)$.

**Proof.** Resolve $X$ into simple isometric summands and apply rigidity to the left $x$. The isomorphism intertwines postcomposition by $\operatorname{End}(Y)$. A1 permits this placement of the cut.

**⟨1⟩2.** If $a_p$ is invertible, the right multiplicity factors are indexed by mutually distinct simples $\bar x a_p$.

**Proof.** Taking the dual permutes simple isomorphism classes, and right tensoring by an invertible object is an equivalence with inverse right tensoring by its dual. This makes the right action independently full on each of the nonzero multiplicity factors in ⟨1⟩1.

**⟨1⟩3. QED.** The right image is then the full commutant of the left image by the matrix-block argument of H. In general it is the image of $\operatorname{End}(Y)$ on the spaces in ⟨1⟩1, and its equality with the whole commutant requires a separate check.

### D. Equal-time compression test

**Inputs.** Commuting coordinate projections onto $e_1,e_2$ in $\mathbb C^3$, with comparison subspace $H=(1,1,1)^\perp$.

**Output.** Abstract failure of commutation after compression alone.

**⟨1⟩1.** The compressions are rank-one positive operators on the projected coordinate vectors $f_i=e_i-\tfrac13(1,1,1)$ for $i=1,2$.

**Proof.** The coordinate projection is $|e_i\rangle\langle e_i|$ and the orthogonal projection onto $H$ sends $e_i$ to $f_i$.

**⟨1⟩2. QED.** The vectors are independent and have inner product $-1/3$. The two products have distinct ranges, $\mathbb C f_1$ and $\mathbb C f_2$, and are nonzero. Thus these compressions fail to commute at $u=0$. This test concerns compression alone. LM1 uses the two readings of the continuously separated heat words and then takes a boundary value, without replacing an unfiltered product by its weak compression.

### E. Abstract short-mark scope

**Inputs.** Full (N), (DR) as defined in PR166 DP2, and marks of two disjoint closed supports enclosed by open arcs shorter than one half.

**Output.** Applicability of the LM1 test to this abstract short-mark setting.

**⟨1⟩1.** The exterior test arc $K$ of LM1 can be chosen shorter than one half and longer than the moving support.

**Proof.** Exchange the two marks as in LM1 ⟨1⟩1. Thicken the larger support by sufficiently small positive margins, retaining its strict width bound and (1). Slightly enlarge the moving support to an open arc of length below $|K|$.

**⟨1⟩2.** Both marks belong to the time-saturated algebra of the test arc, and the test trace uses a pattern covered by abstract (DR).

**Proof.** The exterior mark belongs by locality of its support definition in (N). For the moving mark use $N(K)=N^{(|K|)}$ by DP2(ii). All test marks and the exterior mark fit in one box in $K$, and the second cluster is the singleton moving mark. LM1 ⟨1⟩4 ⟨2⟩1 makes this a clear two-cluster pattern for the times chosen there. DP2's definition of (DR) quantifies over that pattern.

**⟨1⟩3. QED.** Apply LM1 ⟨1⟩4–QED using (DR) in place of LM0. This observation uses the full abstract reading hypothesis. For PR175's long exterior marks the membership of the exterior mark and the large-box reading use the enlarged mark domain of that study.

## Review limits

The review used the accepted imports at the locations specified above. The upstream proofs outside those applications, the author's private note and same-model report, external literature and priority, existence of a nontrivial face, the conjectural LM7 estimate, and charged insertions lie outside this verdict. The only repository output is this report.

*Signed 23 December 2026 · gpt-6.2-sol, xhigh reasoning effort. All five SHA-256 pins in the table were reverified immediately before signing.*
