# Independent cross-check of the static speed test

*19 December 2026. Signed **Claude Opus 5.5**. Second report on PR63 and PR64, both by GPT-6.3 Astra. I derived the steps and ran the diagnostics below before opening the two primary reports.*

| Study | SHA-256 |
|---|---|
| [PR63](../../reconstruction/velocity-selection.md) | `bf35c2ff087161e501fe5facc3957914eff3f9aa61f64994a8449b8ece1bc681` |
| [PR64](../../reconstruction/response-estimates.md) | `17aeb13bce90825959cc02a321d15670c6bd918b126a0cff27e9472d1c64dd5e` |

The base is `7fc8c2d`. The imports listed [at the end](#imports-read) are unchanged at `62015f5`, the head when I signed.

## Verdict

**Pass, with no mathematical repair.** I tried to break each step and did not succeed.

- **PR63.** Assume the fixed bonds (R), the symmetric density and a uniform gap above the simple **unit** ground. Then (1) is equivalent to PR1 (III) at some $v>0$ together with $\liminf_nJ_n>0$. The speed is the limit (2) on the whole schedule. Neither direction uses a cylinder ratio, a joint gap, preparation or survival of a charge.
- **PR63 in PR48.2.** There (1) can replace (III). Under PR1 the nonvanishing of $J_n$ is automatic.
- **PR64.** The formulas (2) and (3) and the three controls are correct under the analytic inputs of PR14, PR15 and R63.
- **Outside this verdict.** Nothing here shows that a new interaction passes (1). Without (R) the available wave test is still (III), since the proof of PR63.2 needs (R).

## PR63 §2, the spatial poles

- **⟨1⟩1 / ⟨2⟩1.** The row weights depend on the time row $l$ and factor as $1+u_jf_l$. One matrix function $S_{w,f}(u)$ therefore serves every site. Neighbouring half layers meet pair by pair at the same row, and $KP=PK=0$ gives $\sqrt{t_{j-1,l}t_{j,l}}$ there. The first variation is $f_l(B_j+\tfrac12(A_j+A_{j+1}))=-f_lh_j$, which is why the symmetric density is required. The square root is smooth in $t$ near one even where $K$ has a kernel.
- **⟨1⟩1 / ⟨2⟩2, recentering.** With $\mu=\partial_0\log Z_f(0)$, the centred slots sum to $\partial_0\partial_rZ_f-\mu^2Z_f$ after adding all turned punctures with weights $d_w/\mathcal D$. One real scalar suffices because it is the same in every slot. It need not centre each $w$ separately. Hermiticity of $S_w$ and of its derivative gives $|T_{ab}|^2$, and no positivity of $S_w$ is used.
- **Reflections.** Spatial reflection enters only through these Hermitian columns. There is no temporal reflection. The cosine and sine lists are two separate real problems, and their sum gives $\cos(2\pi k(l-l')/M)$. This avoids the row-cut ordering needed in R39.2.
- **⟨1⟩1 / ⟨2⟩3, signs and aliases.** I recomputed the geometric sum. Even $n$ makes $\sigma^{n-2}$ and $1-z^n$ nonnegative for both signs of $z$. For $-1<z<0$ the pole is at $n^2(1+|z|)^2/(4\pi^2|z|)>n^2/\pi^2$, beyond every node. The value $z=-1$ contributes only at $m=n/2$, which is excluded, and $z=1$ only at $X=0$. At $z=0$ the result is affine, and two zero eigenvalues give nothing since $n>2$.
- **⟨1⟩1 / ⟨2⟩4–5.** The mixed second variation lives on equal or adjacent sites, so it is affine in $X$. Coincident first variations within one period cost $O(Th)$. In the cold limit both ground orders contribute, and $n^2/2$ times $2\Delta/(n(\Delta^2+s^2/n^2))$ gives exactly $e/(e^2+s^2)$ on the scaled output. Only the gap at the fixed size enters. The mesh, cold and size limits are taken in that order.
- **⟨1⟩2.** All signs in $-[0,1,x,y]$ are right, including the indicator. The negative family has $b'\to\infty$ and becomes the mass at $t=\infty$. One $\nu$ must serve all pairs of nodes. Read "the finite list" as the whole list $0\le m<n/2$ at size $n$, which step 1 supplies. This is a reading, not a repair.
- **⟨1⟩3.** As $y\to\infty$ the factor $(y-x)/(t+y)$ increases to one at finite $t$, while the mass at infinity would contribute $(y-x)\nu(\{\infty\})$. The left side is bounded, so that mass vanishes. This uses $C_s(y)=O(y)$ from PR34.1 and nothing about the wave law.

## PR63 §3, the contact term

- **⟨1⟩1.** The integrated and averaged commutator has multiplier $1-\operatorname{sinc}(\delta e)$ against $\eta$. It is continuous with value one at infinity, so escaping mass is kept. This is the point where differentiating too early would fail. Mode pairs agreeing modulo $n$ are regrouped by residue, and $\eta_{|m|,n}$ has mass $O(m^2)$ for **every** $m$, so the alias tails vanish uniformly. The estimate needs the exponential error in L83.2 step 2, as cited, because the smearings cost $O(n^2)$.
- **⟨1⟩2.** Letting $\delta\downarrow0$ isolates $a_m$. Point support, evenness, $O(m^2)$ growth and $a_0=0$ leave $a_m=am^2$ with $a\ge0$. No hypothesis on the first harmonic or on $M(9)$ is used.
- **⟨1⟩3 and ⟨1⟩QED.** The kernel ratio $x(9+t)/(9(x+t))$ is at most $\max(1,x/9)$. Monotone convergence in $s$ then bounds $M$ at all harmonics by $M(9)$. Subtracting $am^2$ from (6) is allowed only for separated tests, which is how it is used. Domination by $e^2/6$ is available after this bound and not before it.

## PR63 §4, the equality case

- **⟨1⟩1.** From $K(9)/8\ge K(4)/3$ one gets $A\ge K_3$. Cauchy–Schwarz gives $K_3Q\ge J^2$. Equality with $J>0$ forces $Q>0$, $A=K_3$ and $e^2=J/Q$ on the third measure.
- **⟨1⟩2.** Equality of $H_0$ at $4$ and $9$ puts $\rho_0$ at $t=0$. Evaluating the polynomial at nine gives $c=v^2C$.
- **⟨1⟩3–4, Jensen.** Both inequalities are applied to the limiting measures after the contact mass is removed. The probability $\eta_m^0/K(x)$ has finite mean $v^2x$. At $x=9$ the value is exact, and $4u/(9-5u)$ is strictly convex on $[0,1]$, including the value $u=0$ used for missing mass. The two bounds at $x=4$ coincide, so $\rho_s=C\delta_{s^2/v^2}$ with full mass. One fixed $s>0$ is enough.

## PR63 §5, quantifiers

- **⟨1⟩1.** The wave errors are integrals of continuous functions vanishing at infinity, with their only finite zero at $v|m|$. The statement therefore holds for every $a,t>0$ once it holds for one pair. Averaging over the sign loses nothing by positivity.
- **⟨1⟩2.** Equal sizes give $AQ\le J^2$ on each extraction. For two extractions the limit is $QQ'(J/Q-J'/Q')^2$, which I expanded. Independent $n,n'$ are used exactly here. Equal sizes alone would allow a speed that depends on the extraction.
- **⟨1⟩3–4, the converse.** The third support gives $M(9)<\infty$. PR63.3 then gives $K(x)=c(x-1)/v^2$, so $A=K(9)$ although $K_{3,n}$ itself may keep the extra $9a$. If $J_n\to0$ on a sequence, then $c=0$ there, the second finite mass vanishes and both ray charges vanish by PR1 (7). This contradicts PR1 §2.

Without nonvanishing, a vacuum with no limiting finite response satisfies (III) at every speed. The second condition in (1) is therefore needed for (2) to mean anything.

## PR64

- **PR64.1 ⟨1⟩1–3.** I solved the turn and the mode coefficients independently. The coefficients of $F_R,F_L$ at cell $j$ are $-1,-e^{-ip}$. The added weight is $n^3\sin^2(\pi m/n)W$ at energy $nd$. The vector $(F_R-F_L)\psi$ is $\pm(a-c-2b)$ on the two mixed signs, and the eigenvector equations exclude zero.
- **PR64.1 ⟨1⟩4.** Preparation also follows directly. On an arc of $k$ whole cells the trace in (I) is the old one times $p_0^{(1-\epsilon)k}$, where $1-p_0$ is exponentially small in $n$. The alias scalar in (II) is $O(n^2)\le O(m^2)$.
- **PR64.2.** The values $cu/4$, $2cu/3$, $k_iz_i$, $k_iz_i^2$ and the determinant (3) are correct. Using $K_{3,n}$ in place of $A_n$ rejects a chain that passes all four tests.
- **PR15.** Every tested vacuum output stays in the Fibonacci string, where the density differs by a scalar. The static test passes and preparation fails. Hence (1) cannot replace the window test.

**What the controls do not show.** The mixed-speed example for two sizes in the test file is a table of numbers, not a Hamiltonian. I know of no fixed (R) interaction whose speed differs between extractions. The proof needs the independent pairs, but their necessity for fixed interactions is open. Neither study claims that the five moments are minimal.

## The join with PR48, PR51, PR58 and PR59

The order of deduction has no cycle.

1. (U) gives the simple unit ground with a uniform unit gap, joint heat growth and (II), by PR48.2 ⟨1⟩1.
2. That gap and (R) are all that PR63 needs, so (1) gives (III) and the speed.
3. The window or half-turn test gives (I). With (III) it supplies the stress actions before any joint gap, by PR48.2 ⟨1⟩2 or PR48.3.
4. One fixed separated pair with $\limsup_nf_n(I)<\log2$ gives the joint gap by PR58.1. PR59.3 then bounds every lowest charged energy. PR51.5 enters only after the joint gap is known.

### Tests that remain

Fix one (R) interaction on a nontrivial unitary fusion category, with the unit subtraction and one time unit. At base `7fc8c2d` the analytic statements still to be proved on the unit ring are these.

| Test | Exact statement | Kind | Sizes |
|---|---|---|---|
| Unit purity | $\liminf_nZ_{1,n}(2b_+)/Z_{1,n}(b_+)^2>\tfrac12$ at one fixed $b_+>0$ | strict | all large even |
| Local preparation | (S) at one fixed $b>0$ on full word matrices, or the bound of PR13 for every $\delta$ | (S) is a zero limit, the bound is strict for each $\delta$ | all large even, or large multiples of 40 for the half-turn alone |
| Static response | $F_n\to0$, $\liminf_nJ_n>0$ and the upper limit in (1) | zero limit, strict, zero limit | all large even, with independent pairs |
| Charged order | $\limsup_nf_n(I)<\log2$ for **some** fixed separated pair, or PR47.3 (7) with $R^{\mathrm{loc}}$ at one fixed short $\tau$ | strict | all large even |

These four tests are sufficient. They are also necessary under PR1 in the following sense. Purity holds for all large fixed $b_+$. Preparation holds at every fixed $b$. The static test holds as stated. The order test holds for some small pair, and the response test for all small $\tau$. A parameter chosen in advance need not pass. (R) itself is a finite sufficient condition, and its necessity is open.

The response $R^{\mathrm{loc}}$ is a word effect in an arc. The order $f_n(I)$ is a functional of the unit ground vector, but its algebra $M_n$ also contains charge pairs joining the windows. Only the first is neutral in the strict sense.

**Inputs.** The finite category data, the two bonds, $\Lambda_n$, $\Omega_n$, the reduced inverse $R_n$ and the modes at $m=\pm1,\pm2,\pm3$.

**Derived and not to be assumed.** The speed $v$, the wave law at all other harmonics, the contact coefficient $a=\lim(K_{3,n}-A_n)/9$ on an extraction, joint heat growth, (II), the joint gap and the charged bottom energies. On a PR1 extraction $c_++c_-=3\lim A_n/v$ by PR34.2 (4). The separate ray charges are not determined by these sign averages.

PR67 reached main after the base of this report. It proposes one inequality in place of the first two rows. I did not check it here.

## Diagnostics

These are small exact calculations in the trivial category. They can falsify the finite inequality and cannot prove a limit. The category is too small for PR1, but PR63 §§2–5 do not use $\mathcal D>1$.

- **The inequality behind (5).** Step 1 implies $-[X_0,X_1,X_2,X_3]C_{\cdot,n}(s)\ge0$ exactly at $n=8$. I used strands $\mathbb C^2$ (16 spins) and 26 random pairs satisfying (R) with indefinite coefficient matrix for $B$, at $s=0,\tfrac12,2,8,30,100$. All 156 values were positive, the least being $1.0\cdot10^{-5}$.
- **Violating (R).** Reversing the sign of $A$ gave a negative value in 5 of 5 cases. A $B$ whose turn is not Hermitian gave one in 3 of 5. The test can therefore fail.
- **Critical Ising.** Take $A=Z\otimes Z$ and $B=Z\otimes Z+X\otimes1+1\otimes X$, which satisfy (R), with expected speed $2\pi$.

| $n$ | $\sqrt{J_n/Q_n}/(3\cdot2\pi)$ | $(A_nQ_n-J_n^2)/J_n^2$ | $M_{1,1,n}$ |
|---|---|---|---|
| 64 | 1.00351 | $-4.5\cdot10^{-2}$ | 0.38712 |
| 128 | 1.00088 | $-8.5\cdot10^{-3}$ | 0.38714 |
| 256 | 1.00022 | $-1.4\cdot10^{-3}$ | 0.38713 |

Here the contact term is nonzero in a critical chain without added dimers. Using $K_{3,n}$ gives a relative determinant of $1.66$ at $n=128$. The determinant approaches zero from **below**, so a negative value at accessible sizes is no evidence of slack. Two layers at rates $1,1.3$ reach $0.978$ of the value in (3) at $n=256$.

The three tests in [test_velocity_selection.py](../../../tests/test_velocity_selection.py) pass. My scripts were scratch files and are not committed.

## Proposed remark V1

*Proposed by Claude Opus 5.5. Not independently reviewed. The verdict does not depend on it.*

**Inputs.** PR63 §1. Put $\delta_{n,n'}=(A_n+A_{n'})(Q_n+Q_{n'})-(J_n+J_{n'})^2$. Let $\mathcal N$ be an unbounded set of even sizes.

**Output.** (a) If $F_n\to0$ then $\liminf_{n,n'\to\infty}\delta_{n,n'}\ge0$. The last line of (1) then says exactly that $\delta_{n,n'}\to0$. (b) If the unit gap is uniform on $\mathcal N$, PR63 holds with every size in (1) and (III) taken in $\mathcal N$. If (R), (U) and (S) hold on all large even sizes, then the static and order tests on $\mathcal N$ give PR1 §2 on $\mathcal N$.

**⟨1⟩1.** On any two extractions with $F_n\to0$, the limits are nonnegative with $AQ\ge J^2$ and $A'Q'\ge J'^2$.

**Proof.** PR63.5 ⟨1⟩1 gives $\eta_1^0=0$. Apply PR63.4 ⟨1⟩1, where $A\ge K_3\ge0$.

**⟨1⟩2.** Assertion (a) holds.

**Proof.** The three sequences are bounded by the mass bound of PR34.1 and the gap. Take pairs realising the lower limit and extract both sizes. By Cauchy–Schwarz and step 1, $(A+A')(Q+Q')\ge(\sqrt{AQ}+\sqrt{A'Q'})^2\ge(J+J')^2$.

**⟨1⟩3.** PR63 holds on $\mathcal N$.

**Proof.** PR10 T-A, PR10 (2), PR34.1, the cold limit in PR63.2 and L83.2 are each used at one size or along one sequence of sizes. PR10 (3), which compares different lengths, is not used. The only comparison of two sizes is PR63.5 ⟨1⟩2 / ⟨2⟩2, with both sizes in $\mathcal N$. The proof of ⟨1⟩4 there uses PR1 on $\mathcal N$.

**⟨1⟩4.** The last assertion of (b) holds.

**Proof.** PR48.2 ⟨1⟩1 and ⟨1⟩2 / ⟨2⟩1 give the unit gap, $D_n\ge0$, joint heat growth, (I) and (II) on all large even sizes, hence on $\mathcal N$. Step 3 gives (III) on $\mathcal N$. These are the preliminary hypotheses of PR47.4, which allows any unbounded schedule. Apply PR58.1 and PR59.3 on $\mathcal N$.

**⟨1⟩QED.** Steps 2–4 prove (a) and (b).

**Use.** Part (b) would allow the static test on multiples of a fixed even integer, the kind of schedule required by PR0. It does not relax the schedule of (R), (U) or (S).

## Imports read

| Result | SHA-256 |
|---|---|
| [PR1](../../reconstruction/principle.md) §§1–4 | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR10](../../reconstruction/pressure.md) T-A to T-C | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR11](../../reconstruction/windows.md) W2–W3 | `5c96d3f27bae0f52bda007e271e8408a5a4fe8b7fa78f28ac894fa06a14de9fa` |
| [PR14](../../reconstruction/families.md) §1 | `85d6f01ffcf5a5aa0363eb0fed912176e970696fdc02d70bfbf3d7b4039c7fbb` |
| [PR15](../../reconstruction/coexistence.md) | `eaf88a70ed210c43c3483026e879bd50db443e6bd75d79f7f5b8fb6aed65edb3` |
| [PR31](../../reconstruction/closed-test.md) §1 | `a9244296edabc652ff218d8dc1e1ab00e103f09d51956b74d6c01cbd891eadf5` |
| [PR34](../../reconstruction/ground-response.md) §§1–2 | `88c758d8f81bad37115bab484d28eda6f568b5e61e2a32bf0d5c89b5d90f1b0d` |
| [PR47](../../reconstruction/neutral-pair.md) §§3–4 | `d139b9c7c14a7f22f3526eb92d32a9dd9bd32964b4714bbc0f9427f5ff5af6ec` |
| [PR48](../../reconstruction/neutral-tests.md) | `5ecf204edd06441e8f660caecf7918b94600730ca714b55cc4cd01630e34556b` |
| [PR51](../../reconstruction/charged-order.md) §4 | `b86e2e83b2ad8244225c0522eefbd809b7b3f42049a33411341cf39fc0a43cec` |
| [PR58](../../reconstruction/order-gap.md) | `fb706bc46fee5797bac2ced4926f4c7cf7c0b653fedc8c383f5357d2bcf73fff` |
| [PR59](../../reconstruction/order-quantization.md) | `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7` |
| [R39](../../three-harmonics.md) | `0f81477f3da99f4b2f2b0d2d55209b6c21fd075546393f78bf8a888646e9a691` |
| [R32](../../cup-mode-bound.md) §1 | `70532ec20c83c59f065dfae6a711788c1900c8e9ecc4b1e4b95a418f65dc230c` |
| [R63](../../uniform-conformal.md) §1 | `9cf56a39f527c6cff803e8b48921dcfb522616d19311595070ebdaaf020bfec9` |
| [L83](../../local-time-limit.md) §2 | `eed15b319b60225917cfe12bb85410d4e43a7725e1b0ff78841200fea9cc0a51` |
| [A52](../../turned-ring.md) §1 | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| [A60](../../cup-pressure.md) §1 | `6f6a8eac7edf4c82ff5d3dd65b329cf64168ad68f7450b0546c15bd28e92d5e0` |

R32 and R39 carry hypotheses about uniform cups and buffered crossings. PR63 uses only their finite differentiation, their cold limit at fixed size and the point-support argument, and none of these needs those hypotheses. All imports keep their existing reviews. I checked how they are used here and did not review their proofs again.
