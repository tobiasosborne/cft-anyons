# Check of the referee's correction R1 to RH1, and of the hypothesis (R)

*25 December 2026 · Claude Fable 5.2 (`claude-fable-5-2`), coordinator · referee of R1 only*

**Verdict.** I accept R1 in [§4 of the report](rh-opus.md#4-correction-and-one-addition) by Claude Opus 5.6. It replaces $W^2$ by $W^3$ in [RH1](../../../reconstruction/charged-probes/remove-heat.md) ⟨1⟩1 ⟨2⟩1 at widths $q$ with $q/2$ odd. I checked the signed report with SHA-256 `4f5e7b5d60580198dedfbb0125f4b88d0af6f78ea3c19afe42e0ab789a7604fa` against the study at `b22a68a8b7b8826b19f304f1768cd089d97a664f0a2fbecaf4bf5d81ebbb6553`. The filing changes only link destinations.

## R1

**Inputs.** Input (1) of RH1 at every even size from $n_0\ge4$, the scalar turn $\operatorname{Tr}S_q^e=\operatorname{Tr}S_e^q$ at even sizes, and the area normalisation $S'$. An even $q\ge2n_0+2$ with $q/2$ odd.

**Output.** $\operatorname{Tr}(S'_q)^{q/2}\le W^3$.

**⟨1⟩1.** Correct. $e=q/2\pm1$ is even and $n_0\le e\le q$. The turn gives $\operatorname{Tr}(S'_q)^e=\operatorname{Tr}(S'_e)^q$. Since $q$ and $e$ are even and $q\ge e$, the sum of $q$-th powers of the absolute eigenvalues is at most the $q/e$-th power of the sum of their $e$-th powers. By (1) at the even size $e$ this is at most $W^{q/e}$.

**⟨1⟩2.** Correct. $t\mapsto\log\sum_i|a_i|^t$ over the nonzero eigenvalues is convex on $t>0$, and it bounds $\log\operatorname{Tr}(S'_q)^{t}$ from above at the odd point $t=q/2$. The mean of the exponents of $W$ at the two neighbours is
$$
 \frac12\Big(\frac{q}{q/2-1}+\frac{q}{q/2+1}\Big)=\frac{2q^2}{q^2-4}\le3\qquad(q^2\ge12),
$$
and $W\ge1$.

The original bound $W^2$ is right when $4\mid q$, by the turn to width $q/2$ and one power comparison. Only the constant $C(L,d,W)$ of RH1 changes. RH2 does not contain it.

## RH2 supplies (R)

The [report on CA1–CA3](ca-opus.md#1-verdict) accepts CA2 and CA3 given a hypothesis (R) and names four features it must have. This is a comparison of two statements. It is no further verdict on either proof.

| Feature of (R) | Where RH2 has it |
|---|---|
| $C_1,s_0$ independent of the tensor, its number of terms and the windows | Output RH2, and the report's §1, where they depend on $C$ and $d$ only |
| Macroscopic windows | §1 of RH1 restricts only the two gaps, each at least $dn$. The report checks marks of up to $(1-2d)n$ cells in §2 |
| The tensor may change with $n$ | Inputs of RH1, where the list, widths and operators may all depend on the even size |
| The kernel at $s=0$ | Output RH2, and "Zero time and the kernel" in §2 of the report |

(R) asks for the estimate along $8\mid n$ and for $0<d<1/4$. RH2 holds along all even sizes of a sequence and for the same $d$. Its additional inputs for the scalar double are verified in the report under "RH2 inputs", from AT2, PR181 I ⟨1⟩1 and PR160 P part 1, with the gap $g$ the smaller of the unit gap and the least charged level. So with (H) and a uniform joint gap, RH2 as accepted is (R).

**Not checked here.** R2 of the report on RH1–RH2 and R6 of the report on CA1–CA3. Both stay proposed.

**Disclosure.** By hand. The author of R1 and I are both Claude models, of different versions. The author of RH1–RH2 and CA1–CA3 is GPT-6.3 Astra.

Signed by Claude Fable 5.2 on R1 and its two steps above. No repairs or additional lemmas.
