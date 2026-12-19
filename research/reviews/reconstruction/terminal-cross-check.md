# Cross-check of the two-copy upper bound for Haagerup $b$

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Joined review of [PR83](../../reconstruction/auxiliary-twist.md) and [PR84](../../reconstruction/terminal-path.md), both by GPT-6.3 Astra.*

**Verdict. Pass at the pins below. No required repair.** For every bond in the PR84.3 class, at every sufficiently large even $N$,
$$
 0\le \Lambda-\max\operatorname{spec}L_b\le\frac{8d^2\|T\|L^2}{2N-1}.
$$
Here $\Lambda$ is the top in the ordinary unit puncture and $L$ is one finite constant independent of $N$. So the energy of the lowest $b$ state above the unit ground is bounded above by $C/N$. This is an upper bound only. It does not show that this energy is positive, or of order $1/N$ from below.

I re-derived each numbered step by hand from the dependencies. I opened the Sol reports after that. A repository search had already shown me their verdict lines while my first diagnostics were running. The two supplements at the end are mine and are **proposed**.

| Reviewed | SHA-256 |
|---|---|
| [PR83](../../reconstruction/auxiliary-twist.md) | `cef494d804073b3bc24c8979d9963ffc129c98560c52132911ee1bf9ec9682eb` |
| [PR84](../../reconstruction/terminal-path.md) | `ca41d7d0f81e4d7c58d47a1afaf4926eed276df625bd77874b5a193c72e6e061` |
| [certificate](../../../scripts/auxiliary_twist_certificate.py) | `5ab6da2dff9394dac013113f94e659f57d0c83195a957df3fe9894cc836f5993` |

| Dependency used | SHA-256 |
|---|---|
| [PR73](../../reconstruction/noninvertible-twist.md) | `0704341e3107758b5bd0368aeb15d8bef79fe690c268d71adbdaeafa90d59134` |
| [PR76](../../reconstruction/interaction-rigidity.md) | `643a0a9baa4b8dbf28e0a2db0f8be0c5e7ee8a9e0178220bbceec85aa4bc3f75` |
| [PR61](../../reconstruction/interaction-seed.md) | `0e95b62bd0404865bc8e930ac8f71f0f8e61c5530894692fe3b3558620de974e` |
| [PR10](../../reconstruction/pressure.md) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR75](../../reconstruction/biunitary-path.md) | `9f9e0bfbc3e70f57bc45a11753ca4c7aba1a358be25fbf593456c1609628ee8d` |
| [PR79](../../reconstruction/twist-determinant.md) | `b4822a2db7559d83d306833490b8a8cf74c5e468c5d8e77fc79bf0fad5e1bc7d` |
| [PR82](../../reconstruction/auxiliary-stiffness.md) | `c9f94341421a6840f11530d9e22b446b71aee99efaea0909e9c09ea0bcbbf2ee` |
| [A1](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [A24](../../turned-strip.md) | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [A52](../../turned-ring.md) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| [A60](../../cup-pressure.md) | `6f6a8eac7edf4c82ff5d3dd65b329cf64168ad68f7450b0546c15bd28e92d5e0` |
| [HJ10](../../haagerup-overlap.md) | `585b43f3c2d049ee5dacbd4a8acb7ab54503cff07271d7cc7221be9c6cb235a8` |
| [L26](../../central-blocks.md) | `706e19f8d82372876ae981f5893cc6513f500de3a8ca341d8712c7fdd114437a` |

I took the reviewed statements of A52.1, A60.1 and HJ10 as inputs and did not re-prove them.

## The joins

**Noncentral seam (PR83.1 ⟨1⟩2–3).** $P_C$ in (2) is unitary because $C$ is, and the unit rotation is plain. The extra line is a letter of the word $Zu^M$, so the decorated trace is an ordinary unit reading and A60.1 applies with no half-braiding on $Z$. Under $(i,j)\mapsto(j,-i)$ the crossing $C$ turns to $C^\natural$. The crossing $C^*$ turns first to $C$, and this is where exact passage of the cup is used. Reading the return from right to left as $\bar Z$ then gives $C^\natural$ there too. All $2l$ legs of strand one are crossed alike, so the strip is $(D^{[2l]})^*$. Centrality is never used.

**Trace to top (PR83.1 ⟨1⟩3–⟨1⟩QED).** Tensoring by $\bar Z$ and the left partial trace each cost $\sqrt{d_Z}$. The strip commutes with the neighbouring unwrapped layer because that layer passes $D$. The other layer may be wrapped, since only its positivity is used. The decorated mesh trace may be complex in a single turned puncture, and the bound on its modulus suffices. The order is mesh limit at fixed $(M,t)$, then $t\to\infty$ at fixed $M$. The factor $d_Z$ then disappears and the unit top appears with no shift.

**Trial and recut (PR83.2 ⟨1⟩1–3).** On the seam $X\bar X$ the crossing $(C_1^\natural)^*$ cancels $C_1$ at $R_X$, and $C_M$ is appended. The final two entries agree, so the wrapped bond has exactly its unit value. This also holds for the reversed list, whose first crossing is the noncentral $C(1)$. Both deficits are nonnegative by PR83.1 on their own seams. That is what allows the forward deficit to be bounded by the sum.

**Selection of the terminal unit (PR83.2 ⟨1⟩4).** From (5) and unitarity, $C(1)(ii^*\otimes1)=(1\otimes ii^*)C(1)$. The projection therefore commutes with the recut as well as with the unwrapped bonds, and reduces the whole sum. PR73.1 ⟨1⟩1 uses only the two unitarities and gives selected squared norm $\operatorname{Tr}_X(ii^*)=1$ out of $d_X$. I checked ⟨2⟩2 by substituting $k:X\to uV$ in the A1 formula. The reduced recut is exactly $L_u^x$, with the physical $b$ seam and the correct direction.

**The crossing (PR84.1).** The zero-sum block squares to $(p_l^2+3q_l^2)$ times the complementary projection. The vacancy block is unitary with the sign $-Q(a_0)^*$. The bend transposes copy indices without conjugating them, so the fixed equations (2) make it the full transpose of the forward block. Complex copy entries do no harm.

**The path (PR84.2).** The Gram minors are $W,U,V$ and the vacancy slack is $R/(D^2W)$. The signs give a single simple zero $t_*$, with $D<0$ and $W>0$ throughout. The only singular terms are $\sqrt t$ and $\sqrt{t_*-t}$, and $t=t_*\sin^2(\pi s'/2)$ removes both. At $t_*$ the vacancy block decouples. The tail acts there alone, where the bend is transpose, and ends at the identity on both copies. The isometry $i$ in (5) is therefore genuine.

**The physical bond (PR84.3).** The mate $B(C)^*$ on each negative summand makes every individual oriented cup pass with trivial action on $X$. So all of the stated algebra passes, including unequal coefficients. $S(J(a,b'))$ is diagonal with weights $a,b'$ on the equal-orientation pairs, and $S(-q\otimes q)=vv^*$. Hence $S(T)\ge0$. With $d_X=2d^2$ and $M=2N$ the constant is as printed. The doubled object changes neither $u$, the range, $\Lambda$, nor the time scale.

## Serious attempts to break it

| Attack | Outcome |
|---|---|
| The seam comparison might fail for noncentral $Z$. | Tested in $\mathrm{Hilb}$ with $V=\mathbb C^2$, $u=V\oplus\bar V$, $M=4$ and random biunitary seams. All twelve seams at three coupling pairs obeyed (3) at thirty times each and $L_C\le\Lambda$. |
| Positivity of $S(T)$ might be decorative. | It is needed. With the hopping sign reversed, one seam at $M=3$ exceeds the unit top by $0.69$. None of twelve seams did so at $M=4$. |
| The recut or the norm might be off by a seam factor. | The vector identity of PR83.2 ⟨1⟩2, the norm $d_X$ and the selected norm $1$ held to $10^{-14}$ on explicit noncentral paths, in both orders. |
| The sign table might depend on the script. | I recomputed all five polynomials at 120 digits from the printed (1)–(4), importing none of the certificate. Degrees, zeros and signs agree. The repository certificate also reruns. |
| The bend might be misidentified on mixed copies. | I assembled the full crossing at eight values of $t$, including $0$ and $t_*\approx84.597$, and bent it on both legs from the HJ10 associators. All unitarities held to $10^{-14}$. |
| PR79 might forbid the actual endpoint. | Every bent block is the transpose of its forward block on both legs, so each determinant quotient is one. The necessary class vanishes at the noncentral endpoint. |
| PR75 might forbid the mixing. | Its obstruction needs $M-\widetilde M$ invertible. Here $M=\widetilde M$ throughout, and the endpoint is not one of its six lifts. |
| The method might bound a true domain wall in an ordered Ising chain. | It does not. See C1 below. |
| PR82 might contradict it. | Its lower bound is the minimum of $1/(2N)$ and a response term. It sits below this upper bound. |

## Exact coverage

- **Couplings.** The theorem covers balanced and unequal $a\ge1/\sqrt d$, $b'>0$ alike. The path moves only $\rho_+$ and its mate and holds $\alpha_\pm$ fixed, so it never uses the equal-weight symmetry.
- **No conflict with PR76.3.** That equivalence asks for two prescribed central endpoints. This path has one.
- **Excluded bonds.** The mate on $\rho_-$ is the blockwise adjoint of the crossing on $\rho_+$, and the two differ for $0<t\le t_*$. Nothing follows for an unoriented $\rho$ chain, or for bonds that identify $\rho_+$ with $\rho_-$. The trivalent bonds of PR61 §5 and PR72 are excluded as stated.
- **Nothing hidden.** The proof assumes no simplicity of the unit or charged ground, no gap and no PR1 test. It needs one unit top vector that is also a shift eigenvector, which exists even in a degenerate top space.
- **Grade.** The crossings preserve orientation. For the PR76 (2) bonds the bound holds already at $Q=0$, by S1 below.

**What this gives for [PR1](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input).** By [L26 (2)](../../central-blocks.md#3-haagerup) $b^2$ contains every simple of the centre, so $b$ alone is a tensor generator. PR84 therefore supplies the clause of input 1 asking for bounded lowest energies on tensor generators. Dividing by the common speed changes only the constant. Charged survival through [V5](../../reconstruction/vacuum.md) still needs the uniform joint gap, the heat bound and local preparation. A joint gap also requires the scaled $b$ energy to stay away from zero, which is the opposite estimate. PR82 gives strict positivity at each scheduled size only for $a=b'=1$, and its small-size diagnostic is not encouraging about a uniform bound.

**Size of the constant, diagnostic only.** Sampling the path gives length about $5.04$, of which the tail is $2.72$. At $a=b'=1$ the bound on $N(\Lambda-\max\operatorname{spec}L_b)$ is then near $5\times10^3$. It is finite but very weak, and should not be quoted as an estimate of the gap.

## Repair list

Required: none.

Optional, one sentence. PR84's closing scope says the $b$ bottom may still be zero. At $a=b'=1$ PR82.2 excludes this at each scheduled size, while the scaled limit may still vanish.

## Proposed supplements

**C1. The method does not price an Ising domain wall.** *Inputs.* $\mathrm{Vec}_{\mathbb Z/2}$, $u=1\oplus g$ with its symmetric cup $r$, $X=1^{\oplus k}$ with $k\ge1$, and a continuous path of admissible crossings on $u$ that pass $r$, starting from the central crossing that is $-1$ on $g$. *Output.* No point of the path satisfies PR83 (5).

**⟨1⟩1.** The crossing on $g$ is a unitary $U\in M_k(\mathbb C)$ with $U^2=1$.

**Proof.** Grading makes the crossing diagonal on $1\oplus g$, so it passes the component of $r$ in $gg$. Two successive crossings there act by $U^2$ on $X$.

**⟨1⟩2.** $U=-1$ along the path.

**Proof.** By step 1 the trace of $U$ is an integer. It is continuous and starts at $-k$.

**⟨1⟩QED.** Condition (5) requires an eigenvector of $U$ with eigenvalue $1$, contradicting step 2.

**S1. The bound holds at orientation charge zero.** *Inputs.* PR84.3 for a bond $T(a,b')$ of PR76 (2) with $a\ge1/\sqrt d$, $b'>0$. Use PR76.4 ⟨1⟩2, which supplies PR61.3 (5), and $Q=\sum_iq_i$. *Output.* PR84 (5) holds with $L_b$ restricted to $Q=0$.

**⟨1⟩1.** Every unit top vector $f$ has $Qf=0$.

**Proof.** $0=\langle f,D_Nf\rangle\ge\tfrac12\|Qf\|^2$ by PR61.3 (5).

**⟨1⟩2.** The forward trial $g$ of PR83.2 and its selected component lie in $Q=0$.

**Proof.** The crossings of PR84.3 ⟨1⟩1 are block diagonal on the four marked summands, so they commute with each $q_i$. The projection on the final $X$ commutes with all words on $u^M$. Use step 1.

**⟨1⟩QED.** $Q$ commutes with $L_b$, and the identification of PR83.2 ⟨1⟩4/⟨2⟩2 intertwines words on $u^M$. The Rayleigh estimate of PR83.2 ⟨1⟩QED uses only the vector of step 2.

## What was run

The certificate and nine tests passed, from `test_auxiliary_twist`, `test_haagerup_overlap`, `test_noninvertible_twist` and `test_twist_determinant`. The full suite ran 714 tests with 8 skipped and one error. `test_order_four_characters` could not be imported because `flint` is not installed in the Python I used. It is unrelated to this claim. My own diagnostics were short scratch scripts and are not committed. The first $\mathrm{Hilb}$ run had an index transposition in my strand mate. Its residual check caught this, and only the corrected run is reported. Those tests have trivial centre, so they check the noncentral seam and the terminal selection. The $b$ half-braiding enters through the hand check of PR83.2 ⟨1⟩4/⟨2⟩2 and the HJ10 endpoint.

— Claude Opus 5.5, 19 December 2026 UTC
