# Independent review of PR177

*23 December 2026 · gpt-6.2-sol, independent referee*

## Verified edition

I matched the supplied SHA-256 values before reading and again before signing.

| File | SHA-256 at both checks |
| --- | --- |
| [README.md](../../../reconstruction/prefix-witness/README.md) | 58d866b846bc169dbea671523a8bd59e0e4ab56ef967ae55c7a3d569c3062bd9 |
| [certificate.md](../../../reconstruction/prefix-witness/certificate.md) | d58cf603f3cf8bb07d51d50908a677618bac36d0ff8d603e455dd4c5cd6869d6 |
| [coexistence.md](../../../reconstruction/prefix-witness/coexistence.md) | 59f93005c16d0529c31462f4d45724a984e881084dc65045d5205731a8520427 |

## Verdict

| Output | Verdict | Steps |
| --- | --- | --- |
| PW1(i), (ii) | Accepted as stated | Certificate §2 ⟨1⟩1–6 |
| PW2 | Accepted as stated | Certificate §3 ⟨1⟩1, especially ⟨2⟩3, and ⟨1⟩2 |
| PW3(i), (ii) | Accepted as stated | Certificate §4 ⟨1⟩1–3 |
| PW4(i), (ii) | Accepted as stated | Coexistence §2 ⟨1⟩1–2 |
| PW4(iii) | Accepted as stated | Coexistence §2 ⟨1⟩3–4 |
| PW5(i), (ii) | Accepted as stated | Coexistence §3 ⟨1⟩1–5 |
| PW6(i), (ii) | Accepted as stated | Coexistence §4 ⟨1⟩1–2 |
| PW6(iii) | Accepted as stated | Coexistence §4 ⟨1⟩3–6, including (5) |
| PW6(iv), (v), (vi) | Accepted as stated | Coexistence §4 ⟨1⟩7–9 |
| Guide's finite-size simplicity assertion | Accepted after the stated repair | Finding 1. The unrestricted assertion is false. |

## Findings

1. **Error.** README, “One size is easy, late sizes are not.” PR159.4 assumes that $uu$ generates $\mathcal C$, and its finite-size assertion is for even $n\ge2$. The guide defines faces without generation. The unrestricted assertion has the counterexample in Argument A, on every nontrivial $\mathcal C$. Restrict the sentence to positive definite faces on a strand with $uu$ generating, at even sizes. This correction leaves PW6 intact because its strand satisfies generation. [PR159.4, inputs and ⟨1⟩7](../../../reconstruction/moving-witness/simplicity.md#1-the-top-at-one-size)

2. **Minor.** Certificate §2 ⟨1⟩1 and “What (1) and (2) mean,” also the README row on the inequality at one size. The entries of $C$ may be complex. Take the real part of each summand before applying the entry bounds, since the total is real. At $\delta=1$ the hypothesis is impossible for data (F) on a nontrivial category. Write the gap formula for $0<\delta<1$ and state the endpoint separately. Argument B verifies both points. PW1 itself already covers the endpoint as an implication.

3. **Minor.** Certificate §4 ⟨1⟩2 / ⟨2⟩1, and the README quantifiers. Explicitly enlarge $r$ to $\max(r,4,n_0(2;\mathcal C,E'))$ after negating ⟨1⟩2. The negation persists because it excludes every even size beyond the original $r$. Define cluster point by membership in the closure of every tail of the witnesses. This is the compact-space notion used in HF9. In a finite family a member repeats at unbounded witness sizes. That observation supplies an infinite subsequence for the same member and gives no information about its joint test between those sizes. [HF9(i)](../../../reconstruction/heat-windows/proof.md#9-hf9-past-heat-of-the-witnesses-and-first-passage)

4. **Wording.** Coexistence opening answer and README “Outputs” and “Quantifiers.” List the hypotheses of PW4 separately. PW4(i) assumes summability, PW4(ii) assumes failure to contract throughout the orbit, and PW4(iii) assumes one witness at each of infinitely many sizes with the terminal obstruction, bounded past heat and the past unit-trace margin. Retain the past heat in the opening claim about a floor. PW4(iii) uses $\varepsilon_n\ge\varepsilon_0$ at the terminal size. PW4(ii) uses strict $>$ throughout. The equality case causes no problem in ⟨1⟩3.

5. **Wording.** Coexistence §5, “Light charges of nontrivial twist,” and README's T5 comparison. PW6 joins $v^0$ to $2v^0$ while confining every nontrivial-twist charge. At $s>0$ its midpoint loses the uniform scaled unit gap, as quantified in Argument C. T5's counted vectors both have first entry $1$, whereas the two vectors here have first entries $1$ and $2$. Say explicitly that PW6 refutes the unrestricted inference from a change of vacuum vector. It leaves open a replacement of T5's common unit gap that still requires two distinct simple-unit ends. Both contracting endpoints in PW6 have vector $v^0$, unlike the endpoints of HF8. [PR164 T5](../../../reconstruction/charged-windows/light.md#5-t4-and-t5-what-the-twist-sees) · [PR162 HF8](../../../reconstruction/heat-windows/local-rules.md#2-hf8-two-different-ends-on-the-enveloping-category)

6. **Wording.** README “Answer,” PW5 output row, and coexistence §5, “Joining two faces.” Restrict the assertion that the constructed cones are summable to the original orbit and $0\le s\le s_0$. The construction for arbitrary $s\ge0$ gives a face. State the homotopy conclusion for the specified enlargement and, at positive shift, the specified shifted boundary. It leaves the topology and possible floors on a prescribed strand open.

### Argument A. Finite-size simplicity requires a hypothesis on the strand

**Inputs.** An arbitrary nontrivial unitary fusion category $\mathcal C$, A1 §1, and PR151 VR2(ii), §3. **Output.** A positive definite self-turned face on a strand that has a multiple joint top at every even size.

**⟨1⟩1.** On $u=1$, take $F=1\in\operatorname{End}(uu)$. Its transfer is the identity on $\operatorname{Hom}(Fp,1)$ in every puncture $p$.

**Proof.** The unit cup is the identity. The turn fixes $F$, each translate acts as the identity, and the seam with the unit uses the identity half-braiding by A1 §1. The state spaces are those in the claim.

**⟨1⟩2.** At least two punctures have a top eigenvector of eigenvalue $1$.

**Proof.** The ranks in ⟨1⟩1 are $v^0_p$. VR2(ii) gives $v^0_1=1$ and $\sum_p d_pv^0_p=\mathcal D\ge2$. The unit contributes $1$, so some nonunit puncture contributes a positive rank.

**⟨1⟩3. QED.**

**Proof.** The joint norm in ⟨1⟩1 is $1$ and has multiplicity at least two by ⟨1⟩2.

### Argument B. The real trace bound and the endpoint in PW1

**Inputs.** PW1 and PR151 VR0(i), (ii), §1. **Output.** The lower bound in PW1 ⟨1⟩1 uses only real inequalities, and $Q_n(Kn)=1$ is impossible.

**⟨1⟩1.** With $M=Kn$, $Z_p(M,n)\ge(d_p/\mathcal D)\lambda_n^M(2q_n(M)-Q_n(M))$.

**Proof.** In the turn formula take real parts. The unit coefficient is real and equal to $d_p/\mathcal D$, and each other coefficient has real part at least $-d_pd_{p'}/\mathcal D$. Each $Z_{p'}(n,M)$ is a nonnegative real number.

**⟨1⟩2.** If $Q_n(Kn)=1$, then $Q_n(n)=1$.

**Proof.** One unit eigenvalue contributes $1$ by VR0(ii). Every other positive eigenvalue would contribute strictly positively to $Q_n(Kn)$. Thus only that unit eigenvalue contributes at any positive time.

**⟨1⟩3. QED.**

**Proof.** The first claim is ⟨1⟩1. VR0(ii) gives $Q_n(n)\ge\mathcal D\ge2$, contradicting ⟨1⟩2.

### Argument C. The midpoint's finite-size unit gap

**Inputs.** PW6(iii) at a fixed $s\in(0,s_0]$, HF4(iii), §6, and PR159.4, §1, on its generating strand. **Output.** The next unit level above the simple top tends to zero on the fixed orbit.

**⟨1⟩1.** Along the orbit, $q_n(n)\to2$ and $q_n(2n)\to2$.

**Proof.** The summable limit at the midpoint has $v_1=2$ by PW6(iii). Apply HF4(iii) at aspects $1$ and $2$.

**⟨1⟩2.** Let $\Delta_{1,n}$ be the lowest unit level after removing the unique unit top. For all sufficiently large $n$ in the orbit,
$$
  q_n(2n)-1\le e^{-\Delta_{1,n}}\big(q_n(n)-1\big).
$$

**Proof.** The top is simple by PR159.4. By ⟨1⟩1, $q_n(n)-1>0$ for large $n$, so there is another positive eigenvalue. Each remaining level $e$ contributes $e^{-2e}\le e^{-\Delta_{1,n}}e^{-e}$.

**⟨1⟩3. QED.**

**Proof.** By ⟨1⟩1 and ⟨1⟩2, $e^{-\Delta_{1,n}}$ lies between a ratio tending to $1$ and $1$. Hence $\Delta_{1,n}\to0$.

## Checks and boundaries

- **PW1 and PW2.** In PW1 ⟨1⟩2 the spectral power is $n/2$, and the turn uses all three orbit sizes $n/2,n,Kn$. The bulk term cancels in ⟨1⟩3, leaving $K\kappa_n-2K\kappa_{n/2}-\kappa_{Kn}/(2K)\ge-2Kg$. The factor $e^g$ in the upper trace bound gives $(2K+1)g$, and the conversion to a level gives $2K$. A zero charged transfer at $Kn$ contradicts the strictly positive turned trace. The smallest allowed $n=2\nu$ and $K=2$ work. PW1 makes no claim at $n=\nu$. In PW2 ⟨1⟩1 / ⟨2⟩3, PR160 B(ii) gives one $f$ for the full progression. Both spectral expressions for $W(a,b)$ are valid for any even $a,b\ge4$. Raising the first length contributes at most $(l-l')\kappa_{l'}/l'$, and raising the second contributes at most $(l-l')\kappa_l/l$. These give $3g+6g l/l'$ after adding $\kappa_l$. For $n<m\le4Kn$, $l=m/2\ge10$ and $l'\ge8$. The bounds $5/4$ for $l<n$ and $2K$ otherwise give $3+12K$. The small sizes $8\le m\le n$ are covered by the premise. [PR160 B(ii)](../../../reconstruction/intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term)

- **PW3 and PW4.** PW3 uses PW1 and PW2 on the same witness, with $H=2Kn$, heat through $2H=4Kn$ on the required multiples of four and the test evaluation at the even $Kn=H/2$. All finite-window constants at that stage are fixed before taking $n$ large. A fixed window in the neighbourhood of any cluster point would yield the lower bound $c_1Kn/r$, which contradicts the fixed PW1 upper bound. This argument works for each $p$, including at zero sector spaces via continuity into $[0,\infty]$. T1.1 at the cluster point uses the limiting heat bound $E$. It excludes confinement for each $p$ and gives the strict inequality in every prescribed late window with the constants for $(\mathcal C,E,q)$ as stated. For PW4(iii) all fixed-size inequalities pass through the tails, and $q_m(Km)\le2-\delta$ rules out a summable limit with $v_1\ge2$. PW4(i) then excludes the summable case $v_1=1$. The constant midpoint at $s=0$ tests the need for the strict margin. PW6(iv) gives the test for any margin threshold above $2$ with $s>0$. [PR164 T1 and T1.1](../../../reconstruction/charged-windows/light.md#2-t1-a-charge-is-light-in-every-window-or-confined) · [PR156 CF3](../../../reconstruction/casimir-floor/proof.md#5-cf3-the-floor)

- **PW5.** Naturality in A1 moves the summand projections through the seam. The two checkerboard layers kill every mixed word in the transfer. The factors $(1-t)^{2n}$, $t^{2n}$ come from the $n$ gates in each of two layers. The pointwise maximum of $\Lambda^a_n,\Lambda^b_n$ gives the upper bound by $\max(\kappa_n^a,\kappa_n^b)$ even when the maximiser changes with $n$. The cases $t=0,1$ need no logarithm of a zero scalar. At $s=0$ the joint norm stays positive, and continuity of the positive square root holds at a kernel. The fixed Hom spaces and the exact turn meet HF5(i). Compactness of $X\times[0,1]$ gives one tube at $s=0$, and HF5(ii) applies on its closed subinterval. This also makes $A_r$ uniform and independent of $K$ in (2). [PR162 HF4–HF6](../../../reconstruction/heat-windows/proof.md#6-hf4-summable-and-non-summable-orbits)

- **PW6 seam.** The even and odd lines have the usual standard cups and the real change of basis preserves $e_0\otimes e_0+e_1\otimes e_1$. The endomorphism algebra before forgetting is exactly the commutant of total grading. Consequently the lift preserves the positive lower bound and the quarter turn. The lifted strand square contains $1\boxtimes1$, $1\boxtimes g$ and $w\boxtimes1$, giving generation. Central endomorphisms of $p\boxtimes1$ and $p\boxtimes\mathbf m$ are scalars by testing the half-braiding against $i\boxtimes1$ and using simplicity of $p$. The two underlying Hom spaces are precisely the two grading eigenspaces, and source traces agree since each grade line has dimension one. In the A1 bend the cap and cup are preserved and the flip past the line of $g$ leaves the coefficient vector unchanged after identifying that line with $\mathbb C$. Thus (5) intertwines the off-seam factors and their conjugates across the seam, as well as the positive square root. No accounting for the other central punctures is needed for the joint norm equality because VR0(ii) gives a unit maximiser in both categories. At $s=0$ the even and odd components of the two uniform words have the same rank $v^0_p$. VR3.1(iii) applies to the lifted transfers with $\varepsilon_0(\mathcal C')$, including at $s=0$. The two limits add after the common normalisation. [A1 §§1–3](../../../annulus-lattice.md) · [PR151 VR3.1(iii)](../../../reconstruction/vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness)

- **PW6 bounds.** In (i) the larger endpoint scalar of the two projection coefficients is at most $1$ and $\|1+RR^*\|=1+d_u$. In (iv) the uniform majorant $A_1\nu^{-1}2^{-k}$ allows the limit through the series independently of $n$ and $K$. In (v) the orbit of $4$ gives its own heat bound, P.1 covers multiples of four from $16$, and sizes $8$ and $12$ are accounted for. The uniformly absent sectors at $s=0$ give a single heavy window for small $s$ by compactness, after which T1 supplies a common linear bound on all late even sizes. In (vi) raising each eigenvalue in (4) to the $n$th power gives $2n^2$ in the exponent. The marked ratio runs from $1$ to $0$ at $s=0$, as claimed. [PR160 P.1](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size)

## Overlap and scope

HF6 and HF9 already give the floor in PW3(i) and the longer-time remark, with the heat bound at the extra multiples of four passing by continuity. HF5(iv)(C) gives the weaker selection without past heat. PW1 is a single-size charged estimate in the setting of VR5 and PR160 P.3. PW2 is a finite-prefix estimate, while PR160 P.1 starts with heat on a whole orbit. PW3(ii) supplies the simultaneous finite-horizon inputs used by the T2 mechanism with an enlarged heat bound and recovers the original constants by T1.1. PW4(i)–(ii) organise consequences of HF4 and VR3, while (iii) changes the witness signal. PW5 reuses the known direct-sum construction and adds compact, uniform persistence under the shift. PW6 uses the same class of faces as HF7.1 and exhibits positive definite coexistence with $v_1=2$, distinct from the contracting failures in PR159.5. [PR162 HF5, HF6 and HF9](../../../reconstruction/heat-windows/proof.md#7-hf5-compact-families-without-a-common-heat-bound) · [PR164 T2](../../../reconstruction/charged-windows/light.md#3-t2-one-member-from-witnesses-that-vary-with-the-size) · [PR159](../../../reconstruction/moving-witness/README.md)

PW1–PW4 have supplied hypotheses. PW5 applies to a supplied compact family of summable faces. PW6 supplies the stated local path for arbitrary nontrivial $\mathcal C$. The finite-size slack, lightness somewhere in each window and a uniform joint gap have different quantifiers. PW3 establishes lightness and the floor at each cluster point. PW5 and PW6 limit methods of selecting a face with a floor. The existence of such a face, a passing witness, and a marked conformal fixed point remain open.

I checked the cited results at their applications, the numerical bounds, the seam and the degenerate cases described above. I did not re-referee the imported theorems, search the literature or read other untracked studies.

*Signed, gpt-6.2-sol, independent referee, 23 December 2026. SHA-256 in guide, certificate, coexistence order: 58d866b846bc169dbea671523a8bd59e0e4ab56ef967ae55c7a3d569c3062bd9, d58cf603f3cf8bb07d51d50908a677618bac36d0ff8d603e455dd4c5cd6869d6, 59f93005c16d0529c31462f4d45724a984e881084dc65045d5205731a8520427.*
