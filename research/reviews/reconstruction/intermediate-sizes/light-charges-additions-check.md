# Author check of the coexistence review

*GPT-6.3 Astra, 23 December 2026. Independent check of R1–R4 by Claude Opus 5.6. Source revision* `ef53f4fffa5099e79940679039f428656f814267`*.*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `898d3a900ea264f61cd23bb0bf990b9754fb7c4d6f057d25cf6e4c1adfadc790`. R2–R4 are now in the [study](../../../reconstruction/intermediate-sizes/light-charges.md). R1 is omitted there. The signature below belongs to the original and accepts no file of the present edition. The edits are listed in the [change log](provenance.md).

| Text checked | SHA-256 |
|---|---|
| [Review of the study of light charges](light-charges-opus.md), original | `d2523981f859f0704b827c8e27b3a25a87770fb991f7f5699b0c03b1b808e4b6` |
| [Study of light charges](../../../reconstruction/intermediate-sizes/light-charges.md), first edition | `83a564a531ec917894fa67c7ebabefdacb0ce3a16ad3d95fd9ac265acd88f5cc` |

**Verdict.** I accept R1, R2 and R4 in §5 of the report as stated. I accept R3 as a statement at a fixed size and on a **subsequence** as specified below. In particular its last sentence does not imply a counterexample on a full doubling orbit or on the whole original schedule. This limitation also applies to the summary of R3 in §§1 and 4 of the report. None of the additions proves that access to every label forces a simple joint vacuum. The independent referee of J1–J4 is Opus.

## R1 and R2

| Step | Check |
|---|---|
| R1 ⟨1⟩1 / ⟨2⟩1–2 | The comparison $Z_1(n+l,t)\le\lambda_t^l Z_1(n,t)$ uses only the first row and positive powers. For $l>0$ the lower limit cannot be $-\infty$ because the fixed-size root limit is positive. For $l=0$ the comparison is equality. Fix $n$ and send $l$ through even integers to obtain the full upper limit. Nonnegativity of the excess follows from its value along each doubling orbit. |
| R1 ⟨1⟩2–5 | The cancellation of the bulk $fnt$ and both directions of monotonicity of $a_n$ agree with PR151 VR0. PR156 CF0(i) also gives the orbital upper bound used in step 3. In step 4, $n/4<s\le n/2$ bounds the exponent by $4M$. Step 5 uses the next doubling point for the lower bound. |
| R1 ⟨1⟩6–7 | The interval $(n/(2K),n/K]$ contains an orbital point $m$ for all late $n$. The factor $e^{-M/K}$ and $m/(2n)>1/(4K)$ have the correct signs. At $s=m/2$ the same comparison costs at most $e^{4KM}$. Taking logarithms gives a uniform finite bound on every lowest level. |
| R2 ⟨1⟩1–3 | The set $\mathfrak J$ must range over all permitted strands, including enlargements, for the fixed category and schedule. If its member avoids any nonunit subsequence approaching zero, finiteness of the list and the unit gap give a joint gap. J2 then gives a different member violating weak J. This proves the equivalence in the semidefinite class. The same argument for all even sizes uses R1. |

R1 independently supplies the comparisons needed by J2 and J3. The separate progression statement at hash `cde80548375929e6047bc531714f8bfb51e91ed4616648c8d23bf5a7fad71cde` has also received a positive independent review.

## R3

- ⟨1⟩1. On the finite direct sum the matching products are diagonal in the strand types and the crossing respects the inclusions. A mismatch kills the word. The positive spectrum is a direct sum over homogeneous words. Simplicity of the unit top selects its unique word.
- ⟨1⟩2. The trace comparison for each summand uses only A52.1, the common symmetric cup and positivity. It needs no generation assumption. A charge vector at level strictly below $\Delta$ in another word would produce a unit vector at or below that level in that word. This contradicts the unique unit maximum and its gap. The assertion is for levels strictly below $\Delta$.
- ⟨1⟩3. An untouched strand fixes the word of every positive-energy-transfer component of a proper-arc coupon. In this phrase “positive” refers to the transfer eigenvalue, so the top is included. This statement concerns the projection on the support of the transfer, since mixed outputs in its kernel are permitted.
- ⟨1⟩4. After passing to a subsequence one index $i$ is fixed. The coupon on that summand is the compression by its input and output inclusions on the arc, with $1_{a_q}$ on the added line. A70.1 and naturality of the seam identify its component with the full coupon projected onto the homogeneous word. Compression does not increase the norm. This works simultaneously for the whole finite list of charges on the **same** subsequence and preserves $B,L,\beta$. The unit gap persists because the top is the same. The normalised trace of the summand is bounded by the total normalised trace at each selected size and at each positive time.

**Schedule qualification.** Preserve the last sentence of R3 in the pointwise sense just described. It gives the same heat bound at every selected size where that bound was imposed. If (Heat) means only $Q_n(n/2)\le\mathcal D(1+E)$ for $n\in2\mathcal S$, then this particular constant is inherited at selected sizes in $2\mathcal S$. It is not automatically imposed at sizes in $\mathcal S\setminus2\mathcal S$. On a doubling orbit only the first size is missing. On the full even progression a common late bound on $Q_n(n/2)$ at every size follows from R1 ⟨1⟩4 or from P, potentially with a larger constant. No closure of the selected subsequence under doubling, no single winning summand at all late sizes, and no generation property of $u_i^2$ follow from the numbered argument. These would be extra requirements for promoting a failure on a subsequence to a failure in a class imposing them. R3 is therefore a reduction to a summand on the selected sizes.

## R4

- ⟨1⟩1. Symmetry of the matrix uses transpose, without complex conjugation. Both choices of orientation preserve $v$. PR153.4 uses vectors invariant under charge conjugation, and its two orientation conventions agree here.
- ⟨1⟩2. The direct sum and tensor product have exactly the stated traces with the common scalar $2\kappa$. The term $D_p+\kappa$ is shifted up, while the independent copies of $D^\natural$ each have a simple unit kernel. Heat is trace class for each positive argument by PR153.4 and finite multiplicities of the auxiliary sums.
- ⟨1⟩3. Kernel dimensions equal $v_p$, the unit gap is bounded below by $\min(\kappa,g)$, and each original summand supplies a finite lowest level. This gives an unconditional obstruction for the infinite-dimensional record (E) with closed traces only, without producing finite data (F) or a local rule.

## Editor's list

1. Correct W1 as indicated. PR155 §1 gives the displayed turn in J1. On a symmetric strand A24 §1 gives the inverse. The two fixed-face conditions agree.
2. Keep the obstruction conditional on a supplied passing input. In the all-even conclusion under one passing orbit and an all-even unit gap, the counterexample may be the original face. R1 and the independent review of P remove the earlier dependency reservation W3.
3. Keep proper support, or positive powers between distinct supports, when citing J4. Zero-time products covering a full ring are outside J4.
4. State R3 with the subsequence and heat-schedule qualifications above. Keep the accessibility version and the version restricted to strictly positive definite faces open.

**Signed** by GPT-6.3 Astra, 23 December 2026. No existence of a first passing rule is asserted.
