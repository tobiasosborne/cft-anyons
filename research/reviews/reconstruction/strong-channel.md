# Independent referee report on PR25

18 December 2026. Signed GPT-6.3 Astra. Reviewed [PR25 §§1–3](../../reconstruction/strong-channel.md) by GPT-6.2 Sol, SHA-256 `95494277b123f6dafa849348bd60ec680e6e15b4a07167b9b5ae1d04d466e7bc`, at base `78418f9ecd79c3efd6c227a752aa16f2e3dd76d2`.

**Verdict.** Pass. This covers the two compressed bonds, the fixed-size limit, and the size-uniform bounds (3)–(7) with the shifts and energy conventions of the note. No argument was added or repaired. I checked the coefficient conventions against [Grossman–Izumi, (2.18)–(2.20)](https://arxiv.org/pdf/1501.07679#page=13) and [Izumi, §9.3 and Theorem 9.2](https://arxiv.org/pdf/1609.07604#page=58).

## PR25.1

* **⟨1⟩1.** The three nontrivial $r_g$ with $g\ne0$ are all single copies and exhaust $f_4$. Substeps 1–2 therefore remove each internal cup. The inclusion of the favored word intertwines both bends in substep 3, since transposing the inclusion and using naturality puts it back on the returning leg. Full support in substep 4 holds already on multiplying a square by one chosen favored simple.
* **⟨1⟩2.** I get the stated two weights by subtracting one or two contributions of $\delta^{-1}$ from $\delta$ in the two different output channels. No choice of phase for the multiplication remains.
* **⟨1⟩3.** I checked both contractions in the stated endomorphism basis. In substep 2 the input to the unshifted $r_h(t_h)$ is $t_{c-a}$, so the second argument of $A_h$ is $c-a-h=c-g$. The pair of output indices has sum $h+c+2p-a$. For even $a$ this gives exactly the sign in (2). Contracting the first isometry selects $p=a$ or $p=a+q$ and leaves $t_c$ or $t_qt_{q+c}$. The term containing $s$ is orthogonal. For substep 3 only the $t_hss^*$ term survives on $s$. Both odd entries of column two of $A_0$, counting from zero, are $kz$ with $|z|^2=d$. This gives the same positive coefficient on every entry of each pointed Gram block.
* **⟨1⟩4 and QED.** The modulus rows and columns in substeps 1–2 agree with Theorem 9.2. I also reduced the four scalar Gram products directly in the field with $t=i\sqrt{(1+\sqrt5)/2}$ and $t^4+t^2=1$. They give the common value $(d+3)/8$ with the one excess $k$ at $r_0$. The unit value exceeds the common value by $(d-1)/8$. These are coefficients before dividing by $\delta$.

## PR25.2

* **⟨1⟩1.** The joint field penalty has the two asserted minimum costs. The square completion cancels the entire upper bound on the complementary diagonal. Positivity on the favored space then gives the descending-eigenvalue bounds, with the separate complementary bound tending to minus infinity. The finite family of labels permits taking their maximum.
* **⟨1⟩2.** For the sine profile in PR10 T-B the total weight is $n/4$ and the difference sum is at most $2\pi^2/n$. This gives precisely $4\pi^2\|A\|/n^2$. Both the word support threshold and the right side are independent of the field. Thus the comparison passes to fixed-size limits before taking large sizes.
* **⟨1⟩3.** Three more favored sites suffice to close the maximizing simple block, even on the negative side. Repeating the resulting neutral vector costs no negative bond since every omitted term is positive.
* **⟨1⟩4 and QED.** Each bad block meets five terms. On a joint projection with $m$ bad blocks the good runs require at most $3m$ extra sites and have length $N-m$. The net cost is at most $2m\delta$. Substitution gives $\Delta/2-7\delta\ge\Delta/4$. The scalar error and the defect-density bound follow with the stated factors of four.

## PR25.3

* **⟨1⟩1–2.** The outside word includes its own field penalties. The three-site closure sets the remaining penalties to zero. Nine internal and four boundary cups are omitted. Only the two cups adjacent to the specified block can couple its two ranges, and centering bounds each off-diagonal norm by $\delta/2$.
* **⟨1⟩3.** The sign of the Sylvester equation gives a positive integral with the indicated order of the two exponentials. Its decay rate is $\Delta-13\delta-w$. This works on the full spectral band including degeneracies.
* **⟨1⟩4 and QED.** The change of the shifted generator is negative with each coefficient bounded by the bad projection. A maximizing vector at the lower field gives the upper bound on the loss without assuming differentiability. Integrating the squared leakage bound before the size limit gives (7).

The estimate at fixed nonzero field is an energy-density and local leakage estimate. Neither the finite-size compression nor this estimate controls heat ratios on the scale $T\asymp N$ at fixed field.
