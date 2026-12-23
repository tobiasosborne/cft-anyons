# Exact recheck of PR170

Verified SHA-256 hashes

- [proof.md](../../../reconstruction/cut-response/proof.md) — `ba18dabffb73b736f893bb41a556e7c88c45690c2f778d4d6d4f2f9617b91b9f`
- [README.md](../../../reconstruction/cut-response/README.md) — `cca55a041fb8d688fc1ce268c26218b06bfff86f675cd84280ceb5efb42c1bba`
- [provenance.md](provenance.md) — `b292d5dde0bad265631af6bc69e407be18a0f35ac204da0382fe23a6c179b15e`
- [author-check.md](author-check.md) — `e57b6a51266182db1db243e02a406e48773960ee9246fba5f37a7f90c13a5e01`
- [First report](review-sol.md) — `477cfd34c9dcaff60ccadd20ded5cff6c04edaf488ec13c772be6fd30abb22cd`

Read the entire revised proof and compared it with the first-edition text captured during initial review. The changes are the specified (I1) and DR0(i) revision, DR2(v) and its sign case in ⟨1⟩5, the scope and tiling of DR3(v), the configuration argument in DR4, and the separated QED proof lines. The other statements and estimates retain their first-edition content. All relative links and heading anchors in the four revised files resolve. The revised step references and all 13 numbered QED proof lines check out.

| Finding | Disposition | Check |
|---|---|---|
| F1 | **Resolved** | (I1) and DR0 ⟨1⟩1 / ⟨2⟩1–6. A24's inverse has the cap on the left and the cup on the right, exactly as in PR155.0 for the symmetric strand. The transpose fixes $B$ and its real powers, so both quarter-turn formulas give the same Hermitian coupon. The same test applies to $A$. In forward coordinates put the first even vertex at $i=0$ and edge $0$ at $i=1$. The cut slides from $-1$ to $0$, places the first strand last, and reads the across pairs in their cyclic order with the seam pair last. The return cut uses the inverse bend. The same two cut changes occur with time and space exchanged. At period one the edges remain distinct and the cut changes still cancel. The factors alternate, so the positive square roots of the even layer split by cyclicity. The only possible reversal of the resulting cyclic trace conjugates a real value. The row used is $g_1=\mathcal D^{-1}\sum_p d_pf_p$. |
| F2 | **Resolved in the proof. Guide wording remains** | DR2(v) has $0<|I|<\infty$. DR2 ⟨1⟩5 first applies the count when $c(j)>0$ and uses $\Gamma\ge0$ otherwise. DR2 ⟨1⟩6 uses an integral bound at each finite $m$ and obtains the measure claims for a fixed pair. The guide now states the pointwise curvature bound and the uniform signed integral bound. See W1–W2 for the remaining wording. |
| F3 | **Resolved** | DR3(v) fixes $A=B=F$ in its statement. At ⟨1⟩7 / ⟨2⟩1–5, each nonzero period vector of the fine grid has some component of magnitude at least $b$ in $(p,q)$, so an individual square embeds. Its outgoing horizontal and vertical sides each have $b$ ordered strands, and the quotient periods preserve that order. Each strip connects the corresponding sides without crossings, even when the coarse sizes are one. A1 item 3 is the bundle recut with nested cups. Composition in the diamond disks gives equality of the puncture traces, with $mb$ fine periods for $m$ coarse periods. The quarter turn rotates the diamond and fixes each coupon, and the palindromic rows give strict positivity. Four subdiamonds give the two-cell sandwich in ⟨2⟩5. |
| F4 | **Resolved** | DR4 ⟨1⟩2 / ⟨2⟩1–5 identifies both pairings, counts the edges with multiplicity, and uses the lift on the small tori. At a defect the two curve arcs can carry separate colours, as allowed by both terms of the expansion. Connectedness and degree four give the stated component and internal-edge counts. A curve missing the defect set moves monotonically in one coordinate in the lift. The remaining disk curves give $d$ per curve. Parallel primitive essential curves straighten to unitary recuts if their temporal winding is nonzero, with the original horizontal cut giving $k|\alpha|\le2n$. At zero temporal winding they are turned vertical circles and the original vertical cut gives $k\le2m$. In both cases the weights and trace bound give the binomial estimate. The perturbing term is fixed by the turn, so the difference from literal self-turn is the unchanged nonzero difference for $F^\sharp$. PR158 T supplies the joint top only at the even sizes used. See W3 for precision about the uniform quantifier in the guide. |
| F5 | **Resolved in substance. Guide and provenance wording remains** | The guide has PR10's reflected-bond hypothesis, separates nonnegative limiting cut values from signed finite-time integrands, records the controls in DR3(A) and (B), and leaves Problem A open at the same even sizes. The provenance now records the narrower (P) domain for R2 and T3(i), the omitted conjugate-turn block extension, and the replacement of the R3 example. See W4–W5. |

## Final verdicts

| Part | Verdict | Accepted scope |
|---|---|---|
| DR0(i) | **Accepted** | (P), any unitary fusion category, every $n,m\ge1$, real powers varying by column. The common turned matrix is Hermitian, smooth in the power and positive whenever that coupon has positive turn, in particular at $0,1$. |
| DR0(ii) | **Accepted** | (P), all finite sizes. The time error is uniform in the powers at fixed $n$. The Hessian and first derivatives are of the finite-time pressure. Convexity passes to the log norm by the time limit. |
| DR0(iii) | **Accepted** | (P), even ring sizes as in (4), arbitrary real powers. |
| DR0(iv) | **Accepted** | (P), any nonempty set of erased edges. The joint puncture action gives the open-word norms, including one cell and two adjacent cuts. |
| DR1(i) | **Accepted** | (P), all integer sizes. The positive moments, including the zeroth moment of the erased word at one cell, give the bulk limit, convexity, monotonicity and comparison bounds. |
| DR1(ii) | **Accepted** | (P), $N\ge2$ and $1\le j<N$. The nonnegative two-cut values, their middle-distance minimum and the antipodal limit hold. |
| DR1(iii) | **Accepted** | (P), same $N,j$. The integrated finite-time response has absolute integral at most $\omega$ and converges by the four corners after integration. |
| DR1(iv) | **Accepted** | (P), integers $n,K\ge1$. The dyadic bound follows by telescoping the open-word differences. The stated strict-face constant holds. |
| DR1(v) | **Accepted** | (P), the explicit implications (a)–(d) including $N=4$ and the $n=1$ bound in (c). |
| DR2(i) | **Accepted** | (P), even $N\ge4$, every finite integer $m\ge1$, every real uniform background and $1\le j\le N/2$. The coefficient in (7) is the curvature at those same parameters. |
| DR2(ii) | **Accepted** | Same hypotheses. Equation (8) bounds the signed integral over background power. |
| DR2(iii) | **Accepted** | Same hypotheses. The odd-distance sign holds at every background, and the monotonicity and nonnegativity in the stated range hold when $S(B^s)\ge0$. |
| DR2(iv) | **Accepted** | Same hypotheses. The middle-interval sum and its integral are signed upper bounds. |
| DR2(v) | **Accepted** | Same hypotheses. The measure estimate is for each fixed $N,m$ on an interval of finite positive length, and the almost-everywhere liminf is for each specified sequence with a fixed pair. |
| DR3(i) | **Accepted** | (P), even $n\ge4$. The price bound for profiles with a cut and the stipulated plateau. |
| DR3(ii) | **Accepted** | (P), even $n\ge4$. The clipped-profile identity at finite $m$ and the limit of its integrated values. |
| DR3(iii) | **Accepted** | (P), even $n\ge4$. The three constants follow under the stated extra response bounds along a time sequence at each pair and size. |
| DR3(iv) | **Accepted** | (P), even sizes in the definition of $f(s)$, all $n\ge2$ in (10), and $n\ge3$ with even $l\ge2$ in (11). |
| DR3(v) | **Accepted** | The uniform positive self-turned face $A=B=F$, the nested cup, integer $b\ge1$ and $n\ge2$ in (12). The trace identity itself includes $n=m=1$. |
| DR4 | **Accepted** | For each nontrivial category and the strand of PR158 T, on its fixed doubled strand with $A=B=F_\eta$. The perturbed faces have both positivities and conjugate turn. The finite window in (13) and the all-size lower requirement on $K$ hold as stated. This gives a worst-case growth requirement for constants uniform under (P), and leaves Problem A for literal self-turn open. |

## Remaining wording

These edits affect the guide or source description. All proof parts above are accepted on the verified proof bytes.

- **W1. Guide opening answer.** Replace the answer paragraph with “**Answer.** The uniform bound remains **open**. An $O(1/n)$ bound for the response to erasing two opposite gates would suffice. The distance-dependent estimate proved here is for infinitesimal changes in a uniform background.” The existing “controlled only for infinitesimal changes” overlooks the constant strong-defect bound in DR1(iii). In the general scope paragraph replace “marks” with “marked returns or propagation” to distinguish those open questions from the gate insertions treated here.
- **W2. Guide DR2 scope cell.** Replace it with “(P), even $N\ge4$, finite $m$. The proved size- and time-independent coefficient applies to the signed integral over $s$.” This avoids turning a statement about the proved bound into an exclusion of possible pointwise bounds.
- **W3. Guide DR4 growth language.** At the head of the fourth answer bullet use “For bounds uniform under (P), the examples in DR4 force the coefficient for erased gates to grow at least like $e^\omega$, with the category and strand fixed. DR2 bounds the signed integral for infinitesimal marks with coefficient $\omega/2$ in front of $1/j$.” In the DR4 table use “The positive perturbations in DR4 force any uniform coefficient $K$ for $X_n\le K/n$ or $a_{2n}\le K/n$ under (P) to grow at least like $e^\omega$.” The requirement is on a uniform coefficient and is witnessed by the specific family.
- **W4. Guide DR3 scope cell.** Replace the control sentence with “(A) and (B) are **unverified** hypotheses. The size-independent estimates are uniform when $\|g\|_1$ or $L$ is uniformly bounded over the pairs and sizes, respectively.” One common function $g$ suffices, but the proof only needs a common bound for its integral.
- **W5. Provenance, DR3(iv)–(v) row.** Replace the first two sentences in the Changes cell with “The bulk $f$ is per cell, as in T3(i). In the block statement this replaces the per-vertex $f_*=f/2$ of T3(ii).” T3 used both conventions with different symbols.

The author check pins the unchanged first report and gives a verdict for every numbered portion of Additions A, B and C. Its list of editorial repairs and the two revised hashes do not extend that verdict to the editor's proof. The provenance links the first review to its original files and records the source-scope changes described above.

The recheck does not verify DR3(A) or (B) for a family of faces, a decay estimate for strong defects on strict faces, heat, a joint vacuum, marked propagation, or a fixed point. The PR158 T input is used in its reviewed scope. This was an analytic recheck.

**gpt-6.2-sol, independent referee, 23 December 2026**

Signed for proof `ba18dabffb73b736f893bb41a556e7c88c45690c2f778d4d6d4f2f9617b91b9f`, guide `cca55a041fb8d688fc1ce268c26218b06bfff86f675cd84280ceb5efb42c1bba`, provenance `b292d5dde0bad265631af6bc69e407be18a0f35ac204da0382fe23a6c179b15e`, and author check `e57b6a51266182db1db243e02a406e48773960ee9246fba5f37a7f90c13a5e01`.
