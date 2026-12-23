# Final recheck of PR166

*23 December 2026 · gpt-6.2-sol, independent referee · Claude Opus 5.6, author*

The five submission files matched the supplied final pins before reading. I also hashed the author’s cross-check and provenance, and matched the five comparison files to the pins in the [first review](review-sol.md). The independently computed unified diff agrees with the supplied diff. The first review covers unchanged numbered arguments.

| File | Verified SHA-256 |
|---|---|
| [propagation.md](../../../reconstruction/diagonal-propagation/propagation.md) | `865bb8d47f14d7c53ea2dc97118591074e895a3463c86615b0f198bdc47248f8` |
| [lattice.md](../../../reconstruction/diagonal-propagation/lattice.md) | `f49d6a7ab6868dbcc9304c83d913fd729d11f5bf019d60b048dff8609fdca81a` |
| [extensions.md](../../../reconstruction/diagonal-propagation/extensions.md) | `9057ceee4f4d0597668b8e397df54c29597132adafea4690295e646981070cf3` |
| [stretch.md](../../../reconstruction/diagonal-propagation/stretch.md) | `c032238ba4aeff302b0fd12dc4753ee5316be39b78bf573d38c426a990402f12` |
| [README.md](../../../reconstruction/diagonal-propagation/README.md) | `026bb19f28e032094780c4b4193b1a09aa710f202d51c140886c522842e9e924` |
| [author-check.md](author-check.md) | `68dd936aa4786c200d9e7f7858eae66c437b33d40f62d188671ca4791bd73c57` |
| [provenance.md](provenance.md) | `aa72f53645ff2f640d530f9eeaec13bc880409c42826c41b03487bb525d6a62d` |
| [review-sol.md](review-sol.md) | `f9b9a1c727eb5588d4db21ac5296e25210eb29f6a4db1bd5f71b8b7d173085b9` |

## Verdicts on the final bytes

| Output | Verdict | Scope |
|---|---|---|
| DP1(i) | Accepted | The bounded extension to (1). |
| DP1(ii) | Accepted | Sharpness for bounded separate strips at the stated boundary point. |
| DP2(i) | Accepted | The real analytic spatial orbit of each heat-smoothed mark. |
| DP2(ii) | Accepted | Equality of the two time-saturated algebras for each short arc. |
| DP2(iii) | Accepted | The window (2) with the two memberships in $N^{(w)}$. |
| DP2(iv) | Accepted | The $N^{(0)}$ window (3), its strict upper bound and the stated quantitative estimates. |
| DP2.1 | Accepted | The theorem on a space with a simple ground and arbitrarily short preparation. Finding 2 concerns its application paragraph. |
| DP2.2 | Accepted | A common positive window for the short-mark algebras of the stated arcs and $w$. |
| DP3(i) | Accepted | Finite bulk value and the claimed heat and square estimates on the specified sizes. |
| DP3(ii) | Accepted | Bounds from (Sq) on $\kappa_m$ and $\varepsilon_{2m}$. |
| DP3(iii) | Accepted | Bounded shapes for even $\ell\ge\nu$ and real $s\ge\nu$. |
| Lemma R(a) | Accepted | General oriented puncture traces and changes of positive basis. |
| Lemma R(b) | Accepted | Diagonal reflection with the adjoint read in the transported frame. |
| Lemma R(c) | Accepted | The even rectangular diagonal trace comparison. |
| Lemma S | Accepted | The uniform Hilbert–Schmidt estimate in both diagonals. |
| DP4 | Accepted with stated repair | The two finite-size bounds. Add the singleton-pattern case in finding 1. |
| DP5 | Accepted | The marked trace limit and its restrictions. $V$ implements limits of the even-translation conjugations of short marks, with classwise phase origins. |
| DP6(i) | Accepted | Composition from (CG) on the space with the generated algebras. |
| DP6(ii) | Accepted | The constant $6$ with (A0) and complementary duality. |
| DP6(iii) | Accepted | Rescaling and the cubic estimate on the supplied circle data. |
| DP7 | Accepted | The abstract Fock record and the short-gap and failure-of-full-cone conclusions. |
| DP8 | Accepted | One pair of strips for both signs of the relative time in the specified neutral marked square traces. |
| DP9(i) | Accepted | Finite-size Gaussian domination and the real Hessian symbol. |
| DP9(ii) | Accepted | The stated mode bound at nonzero temporal frequency modulo $2\pi$. |
| DP9(iii) | Accepted | The stated bound with constant $12$. |
| DP10 | Accepted | The bound for an insertion and one or two disjoint companion clusters. The singleton clause in finding 1 is unused here. |
| README | Accepted with stated repair | Conditional neutral readout with the scope corrections in findings 2–3. |

## Checks of the revised arguments

| Location | Check |
|---|---|
| DP2 ⟨1⟩1 / ⟨2⟩1 | The smaller square is interior to the four shadow distances $1/2-|I|$. Near zero the complex spatial line $(y,-y)$ lies in the DP1 domain. |
| DP2 ⟨1⟩4 / ⟨2⟩2 | The lower distances become $r_1-\varepsilon,r_2-\varepsilon$, the upper distances $r_2-w-4\varepsilon,r_1-w-4\varepsilon$. Both total widths are $G_w-5\varepsilon$. Since $r_i<G_w$, every sine in (2) is positive. Shrinkage maintains a uniform strict margin on $|v|\le|u|$ by monotonicity of the numerator and continuity in $\varepsilon$. The same $\varepsilon$ works for any finite test list in the chosen box. |
| DP2 ⟨1⟩5 | $\psi'(s)<1$ for $s>0$ gives $\tau<r$. Writing $R=\max(r_1,r_2)$, one has $R=G_w-(r-w)$. The sine factors in (2) are at most $\pi r/G_w$ and $\pi(r-w)/G_w$. Since $\operatorname{arsinh} z\le z$ for $z\ge0$, (2) implies $|u|<\sqrt{r(r-w)}$. |
| DP2.2 ⟨1⟩1 | The inverse hyperbolic sine now acts on the square root. Both arguments of sine lie strictly between $0$ and $\pi$ on the compact comparison set, including its boundary. |
| Lemma R ⟨1⟩1 / ⟨2⟩1–QED | Changing the spacetime seam along the band conjugates each elementary rectangle by its possibly different input and output bends. Intermediate bends cancel. The end routes differ by one full recut with inverse signs for inverse shears. A1 gives the stated scalar with the sign chosen by orientation, including zero-space conventions. The arbitrary labelled quarter turn and a fixed generator word give the asserted matrix. |
| Strand translation before Lemma R | The one-strand recut uses the same $u^l$ at both ends. Uniformity of the cyclic row gives the same diagram after the shift. The input and output bend comparison is precisely $UR_lU^{-1}=R_l$. |
| Lemma S ⟨1⟩3 / ⟨2⟩1–QED | Match $p,q$ modulo two. The possible second-strip centres are spaced by two and the shadow fits with margin $\mu-1$. The lattice translation is integral in both $t,x$. The four displayed images follow from the two independent affine reflections and reduction modulo $(l,l),(l,-l)$. The time centres are $(l+1)/2\pm a$ and $1/2\pm b$. The combined displacement is $|a|+|b|\le1$, leaving the gap $\mu-1$ on both sides. |
| Lemma S ⟨1⟩4 / ⟨2⟩3 | Transport $KbK$ and its reading frame together. In the opposed $x$ frame the half-turn dual reverses composition and order of the word. It preserves positive roots because it fixes $F$ and is a star anti-isomorphism. The transverse reflection $(g^*)^\vee$ then preserves the $B$-face split and the norm. The two vertical windows remain in disjoint spatial bands, and reflecting each time strip gives disjoint strand sets in those columns. The positive $B'$ sandwich and the Schatten exponents from the first review still apply. |
| DP4 ⟨1⟩1 | For at least two clusters choose cuts of one parity and use the clear gaps to absorb the rounding. For a fixed even strip length its centres of the chosen parity are spaced by two, giving distance at most one. The total $n$ rows and shifts by two then keep every heat exponent even. The basis orientation and translation signs are as in the first review. Finding 1 gives the separate case where there is no other cluster. |
| DP5 output and ⟨1⟩3 / ⟨2⟩2 | The remaining classwise reference phase cancels on every mark. Bounded representatives modulo $n/2$ add without wrap on an ultrafilter-large set for any fixed triple in a class. A change of reference adds one integer to all $q_i$ in that class. Only the conjugations on the mark spaces are identified with $V$. |
| DP5 ⟨1⟩5 | Placement at lattice time $-nt$ makes increasing continuum times occur from left to right in the trace word. The light-coordinate map $n(-\eta,-\xi)$ preserves clearance and exchanges the two strip estimates. The actual lattice shift $(2i,2j)$ has spatial part $i-j$, so imposing its evenness still leaves dense grid points. The uniform Lipschitz bounds, holomorphic normal-family limit and trace convergence identify the same $h=f$ wherever the times are distinct. |
| DP5 ⟨1⟩6–7 | The time relabelling affects neither the sector estimate nor the square trace. A single puncture reading is an allowed trace combination. In the limit the positive first row of $C$ gives a nonzero unit trace and rules out only one nonzero coordinate, since $\mathcal D>1$. |
| Extensions §1 and DP6 Space | The singularity argument is stated for abstract functions with the two supplied strips. The remark leaves other torus readings open. DP6 is posed on one space, with $\mathcal H_1$ the designated application. On that space the duality and (CG) are assumptions on the short-mark algebras. Preserving all puncture blocks excludes any off-diagonal intertwiner from $R(I)$ on the direct sum, and the paragraph does not assert such an intertwiner exists. |
| DP8 ⟨1⟩1 / ⟨2⟩1 | $(t',x')=(x,-t_{\rm lat})$ has determinant one and retains the $A$ cut at integer $x$. Its positive spatial translation agrees with increasing continuum time, so the conjugation has the stated sign. |
| DP8 ⟨1⟩1 / ⟨2⟩2 | After allocating a collar of $\eta n$ to $J$ and $r_n$ on each side, each other gap retains positive slack. The $I$ strip is their complement and contains all its marks. The $J$ strip is narrower than $n/2$ by a fixed fraction. Time displacement moves its insertion inside that same strip. |
| DP8 ⟨1⟩1 / ⟨2⟩3 and QED | Gluing along an integer $x$ cut reflects the original mark in space and keeps its time. In the direct $t$ frame the reflected coupon is the adjoint-dual image, with the same norm, by the word reflection of A52.2 ⟨1⟩3. The two families occupy disjoint cells. Hölder for the unmarked powers uses total duration $n$ and yields the bound at aspect $2\ell_n/n$. The two buffers and the chosen oriented cut give the trace formula with common weights. |
| DP8 ⟨1⟩2 / ⟨2⟩1–QED | Finite sums of squared entries control the HS bound of each limit. Symmetric padding makes the centre of $J$ opposite its mirror up to $O(1)$. Both shadow separations are proportional to $n$ for small shifts. The HS autocorrelation has positive square weights, so the phase-average argument applies even to the turned strip. The positive factors undoing padding are bounded away from zero at fixed retained ranks. |
| DP8 ⟨1⟩QED | Projecting both heat factors onto the first $M$ ordered levels gives uniformly small HS tails by the stronger trace-norm heat bound. The finite corner convergence gives the claimed strong HS convergence of the middle product, which pairs with the weak HS limit of $\alpha_n$. |

## Guide and records

- The conditional headline keeps the general length test. The singularity wording for DP1 and the arc hypothesis in DP2(iv) are now precise. The DP6 row identifies the generated algebras. The heat comparison follows from DP3, with the first square added as a finite term. The strict joint test implies a positive limiting lower bound by VR5(e), which excludes the decay alternative in CF3. The bottom of $D$ is the negative limit of the bulk-normalised finite-size number. [Guide](../../../reconstruction/diagonal-propagation/README.md) · [VR5](../../../reconstruction/vacuum-return/limits.md#2-the-joint-test) · [CF3](../../../reconstruction/casimir-floor/proof.md#5-cf3-the-floor)
- The momentum bullet now uses distances modulo $n/2$ along the ultrafilter. The phase-origin and gauge qualifications agree with DP5, subject to the wording in finding 3. For $r=\min(r_1,r_2)$, $\tau/r=\psi(s)/s$ with $s=\pi r/(r_1+r_2)$. It tends to one exactly when $s\to0$. The insertion limit in the product paragraph is an entry limit, with the size limit along $\mathcal U$ before the heat goes to zero. The low-energy leakage hypothesis is sufficient for multiplicativity by Repair 6 of the first review and gives equal-time commutation for pairs on disjoint cells. [Guide](../../../reconstruction/diagonal-propagation/README.md#exact-scope) · [Repair 6](review-sol.md#repair-6-products-and-the-guides-window)
- The new definitions of $R$ and $R_w$ make the commutant conclusions precise. The two margins of $I$ in $J$ are the gaps from $I$ to $J^c$. DP2.2 gives the $R_w$ statement, with $0<w<1/2$ and $w$ below the margins. Under (A0), DP2(iv) gives a window uniform over the generator pairs of $R(I)$ and $R(J^c)$ by its lower bound proportional to the smaller gap. The latter inclusion gives (W) under the stated complementary duality. Finding 3 identifies the remaining wording. [Guide](../../../reconstruction/diagonal-propagation/README.md#exact-scope)
- The author’s check accurately describes the mathematical content of repairs 1–6 and verification 7. In particular its contracting-face check chooses $i$ to be the tensor square of the selected unit inclusion, and its kernel check gives the distributional ray cancellation. The adoption list tracks the main proof changes. Its last paragraph overstates the completion of the application and guide wording, as in findings 2–3. The provenance correctly identifies the scope and authorship of the two reviews I performed and the separate author check. I did not verify the private-note hashes or the contents of the same-model report. [Author check](author-check.md) · [Provenance](provenance.md)

## Remaining findings

1. **Minor proof gap, DP4 ⟨1⟩1–2.** The output allows a singleton cluster. Pairwise shadow clearance then imposes no margin on that single strip, and the proof uses a strip $B$ of other clusters. The bound is true in this case by translation invariance and one ordinary trace estimate. Add the separate Lamport case below. DP5 and DP8 use the nontrivial strip argument when testing a moving mark against other insertions. If a singleton is included in (DR), its amplitude is constant. [DP4](../../../reconstruction/diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size)
2. **Scope wording, DP2.1 application and guide.** The application paragraph still says the preparation premise “can hold only on the unit space.” The result about the full sum follows from the puncture projections. An individual nonzero puncture can be tested for its own simple bottom and preparation with its own energy shift, which cancels in time conjugation. Say that the *vacuum application considered here* is on $\mathcal H_1$. In the guide’s puncture bullet, replace “If density holds” by the full DP2.1 premise of preparation by arbitrarily short marks from a simple bottom. This also qualifies the remark that no criterion is given for other punctures. DP2.1’s numbered theorem already has the right scope. [Application](../../../reconstruction/diagonal-propagation/propagation.md#3-dp21-a-sufficient-condition-for-a0-on-one-space) · [Guide](../../../reconstruction/diagonal-propagation/README.md#exact-scope)
3. **Scope and presentation, guide.** The momentum bullet should say that convergence of the unadjusted unitaries is *not asserted*. Some records can have convergent unitaries. The raw-products bullet should say that the argument supplies no finite-size cone or rate. “There is no light cone at finite size” makes an absence claim the proof does not give, and if the finite-size real-time expression is retained, specify the positive-transfer subspace or a unitary convention on the kernel. In the (W) bullet say that the stated commutant inclusions follow from the indicated hypotheses and that local inclusion follows under the extra duality hypothesis. The blanket wording “not proved here” otherwise conflicts with the conditional conclusion in the same paragraph. In the DP3 row specify even circumferences $\ell\ge\nu$ and real times $s\ge\nu$ with the bounded aspect of DP3(iii). In the Answer keep (A0) for marks in the domain $|I|<1/2$, and use the short-generator statement for arbitrary arcs. No change to a mathematical bound is needed. [Guide](../../../reconstruction/diagonal-propagation/README.md)

### Referee repair for DP4’s singleton case

**Inputs.** (L), (Sq), DP4 with exactly one cluster containing the moving mark $c$, the ordinary direct trace of the square in each puncture, and A52.1 ⟨1⟩1.

**Output.** The two asserted holomorphic extensions with the uniform norm bound for singleton patterns.

**⟨1⟩1.** Every allowed displacement by $(2i,2j)$ leaves each puncture trace unchanged.

**Proof.** This is a translation in the square torus by the integers $i+j$ and $i-j$ in $t,x$. It preserves the uniform faces and the $A$ placement of the coupon. Translation of the entire one-coupon diagram is isotopic to the original with the cycles fixed. Apply A52.1 ⟨1⟩1, which permits moving the cuts.

**⟨1⟩2.** The constant amplitude is bounded by $Q\|c\|$ times the largest absolute coefficient of its direct puncture trace combination.

**Proof.** Cut in the $t$ frame at the insertion. The ordinary trace in each puncture is $\operatorname{Tr}_p(cT_{p,n}^n)$. Positivity of $T_{p,n}$ bounds its modulus by $\|c\|\operatorname{Tr}_pT_{p,n}^n$. Sum over the punctures and apply (Sq) after the common normalisation. A fixed alternative basis changes the coefficients by the fixed coordinate matrix of Lemma R(a).

**⟨1⟩3.** In the limit any singleton trace also has constant amplitude.

**Proof.** By (N) its amplitude at any displaced location is $\operatorname{Tr}(V(y)cV(y)^*e^{-D})$. Cyclicity and commutation of $V(y)$ with $D$ give $\operatorname{Tr}(ce^{-D})$. The single cyclic time gap always equals one.

**⟨1⟩4. QED.** The constant functions extend the lattice grid values with the uniform bound and meet (DR) for a singleton if that case is included.

## Scope of the recheck

The mathematical repairs to the diagonal geometry, translation action, time order and turned strips check on the supplied bytes. The outstanding singleton argument and wording are listed above. The verdict remains conditional for arbitrary nontrivial unitary fusion categories. It gives no phase selection, charged exchange, turned momentum inequality, density or stress result, or verification of PR1.

*Signed 23 December 2026 · gpt-6.2-sol. Submission hashes reverified immediately before signing, in the order above:* `865bb8d47f14d7c53ea2dc97118591074e895a3463c86615b0f198bdc47248f8`, `f49d6a7ab6868dbcc9304c83d913fd729d11f5bf019d60b048dff8609fdca81a`, `9057ceee4f4d0597668b8e397df54c29597132adafea4690295e646981070cf3`, `c032238ba4aeff302b0fd12dc4753ee5316be39b78bf573d38c426a990402f12`, *and* `026bb19f28e032094780c4b4193b1a09aa710f202d51c140886c522842e9e924`.
