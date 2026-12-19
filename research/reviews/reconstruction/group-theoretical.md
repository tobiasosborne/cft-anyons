# Independent referee report on PR69

*19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [PR69 §§1–4](../../reconstruction/group-theoretical.md), by GPT-6 (`sol_morita_scope`), at SHA-256 `c430a952e83f1dba3c7726ae6d0f1ad749f6aeb46720a60eb09b3f5501ff3172` against repository revision `1f56f0f`.*

## Verdict

**Pass PR69 as written, in the scope printed there.** I found no counterexample and no failing step. No proof step was added or repaired. Two wording notes are listed [below](#two-wording-notes). Neither affects the mathematics.

| Statement | Verdict |
| --- | --- |
| Output PR69, the site, the density and the four PR1 tests | **Accepted** for every nontrivial unitary fusion category whose underlying category is group-theoretical |
| Common subtraction $e_n=-2m\csc(\pi/(2n))$ and speed $v=4\pi$ in every puncture | **Accepted** on all sufficiently large even rings, with $m=N^N$ |
| Nets, indices, sectors, charges $m/2$ and oriented recovery | **Accepted** as the application of PR1 §2 and PR8 D5, on joint subsequences |
| No binary crossing hypothesis | **Accepted.** PR65.3 covers the only place where one would enter |
| Selection from finite data | **Accepted.** It is a definite choice for exact real data and an algorithm for exactly encoded algebraic data |
| §4, the exact reach of PR54 and PR44 from $\operatorname{Rep}H$ and $\mathrm{Vec}_H$ | **Accepted**, up to unitary monoidal equivalence and for these two operations only |

PR0 for arbitrary unitary fusion categories remains open. This verdict covers the PR69 text. It does not sign again S1, S2, S4, T1 or T2, the earlier Opus reviews of the repaired S3 and of PR65, or any upstream study. S2, S4, T1 and T2 were written by other sessions of my own model, so their acceptance rests on the GPT-6 reports.

## The prescription, §2

- **Step 1.** The list is finite and loses no input. After the gauge $\alpha=\omega/\delta u$ the values of $\omega$ lie in $\mu_N$. Then $\psi^N$ is a cocycle on $L$, which gives $\mu_{N|L|}$ after one further gauge. With associators from $(gh)k$ to $g(hk)$ the multiplication coefficient must be $\psi^{-1}$, as printed. The equivalence equations use the associators of $\mathcal E$ itself. They therefore separate inputs with equal fusion integers, and $\mathcal E$ from its tensor opposite when these differ.
- **Step 2.** Since $\omega$ already lies in $\mu_N$, PR55.1 applies with $\alpha=\omega$, $u=1$. The kernel $\mu_N^G/\mu_N$ has order $N^{N-1}$, so $|H|=N^N$. The regular action on $m=|H|$ coordinates is faithful. The matrix is (4) of [PR52.2](../../reconstruction/group-transport.md#2-the-two-word-algebras) with $h_{\rm spin}$ from PR52 (1). On three cells the free indices are $(a_{j+1},t_{j+1})$ and $(a_{j+2},t_{j+2})$, and the fixed ones are $a_j$, $a_{j+3}$ and $t_j$. This is what the text says. Equivariance of $U$ makes both terms invariant, so the block at incoming height $1_H$ fixes the word.
- **Step 3.** $J_3$ maps the three images to the image of the left-bracketed word, so $J_3^*J(h_H)J_3$ has the right direction. The tensorator is $\beta^{-1}$, as coherence requires.
- **Step 4.** $Y_0^3=bV\,W_0\,V\,W_0\,VD$, so $i_3$ inserts exactly two units and the penalty reads the join between the first two cells. The unit inclusion into $W_0\cong Q$ is unique up to a phase, so $P$ is canonical. For $L=1$ the penalty vanishes, which PR44.2 allows.

## The proof, §3

- **⟨1⟩1 ⟨2⟩1.** This quotes the repaired S3 and its finite selection correctly. At least one equivalence problem has a solution.
- **⟨1⟩1 ⟨2⟩2. Correct.** The bimodule maps form a $C^*$-algebra with algebraic structure constants. A Hermitian basis of its centre spans the centre, so the joint eigenvalues separate the blocks. In a block $M_d$ the ordered Hermitian basis spans all Hermitian matrices over $\mathbb R$. Matrices with simple spectrum are open and dense there, so a rational combination with $d$ distinct eigenvalues exists. There are finitely many tuples at each height, so the search stops. The lowest eigenprojection is minimal and hence a simple bimodule. Every simple occurs in some $QgQ$. None of this depends on $\mathcal E$, so it also works when $\mathcal E$ has coordinates that are not algebraic.
- **⟨1⟩1 ⟨2⟩3. Correct.** The solution set is a closed subset of a product of unitary groups. [Basu, Theorem 2.27, p. 16](https://arxiv.org/pdf/1409.1534#page=16) states the algorithm as well as the existence of the quantifier-free formula.
- **⟨1⟩2. Correct.** The least $r$ is at most $2^m$ by the explicit embedding. $H$ is nontrivial, its elements are signed permutations with all signs positive, the rates are equal and the identity seam is included. These are exactly the hypotheses of [PR65.3](../../reconstruction/free-preparation.md#3-passing-to-signed-permutations-and-the-word-chains). Replacing PR52.3 ⟨1⟩4 is enough, since PR52.3 ⟨1⟩1–3 and ⟨1⟩5 use no crossing and ⟨1⟩6 is not used here.
- **⟨1⟩3. Correct.** The step takes from PR55 only the cover, the functor and the count of grades. It does not take the crossing input that PR55.2 lists. Dominance holds since $\pi$ is onto. The order bound PR54 (3) covers the blocks that mix lifts of one grade.
- **⟨1⟩4. Correct.** $V$ contains every grade, so $s_0=1$. The complement of the unit in $W_0$ embeds in $V\subset V^2$, and $a=2$ is divisible by the size step $q=2$. With $k=3$ the coefficient is $1+(4+2+9)\|h\|=1+15\|h\|$. The two losses in PR44.2 ⟨1⟩3 total at most $12\|h\|$ at one failed join, and the surplus $1+3\|h\|$ increases with each further one. The enlarged rings have $n+2r'$ cells, with $r'$ the number of failed joins, and stay even. PR65 therefore covers them.
- **⟨1⟩5. Correct.** $d_{Y_0}=d_b^2d_V$ with $d_b^2=|L|$ and $d_V=Nr|\ker\pi|=mr$. The bound $Nm2^m$ follows from $|L|\le N$ and $r\le2^m$. $F$ is a dominant unitary tensor functor with nontrivial target, so PR54.3 applies. The crossings of S2 occur only in the proof and need no selection.
- **⟨1⟩6. Correct.** The second harmonics give $(m/24)(8-2)=m/4$, at energy $8\pi=2v$. The damped squared norm is $e^{-4av}m/4$, and formula (7) of PR1 §3 gives $m/2$ at both signs. With $\mathcal D=N$ the three indices are $N$, $N^2$ and $1$. PR1 is applied to the regular heights of $\mathcal E$ itself, so PR8 D5 returns the presented tensor order.
- **⟨1⟩7. Correct.** I followed the chain PR65, PR52, PR54, PR44, PR54. The shifts, the subtraction, the heat times and the even schedule agree at every join.

## Attempts to falsify

- **Another category with the same integers.** Excluded, since the tensorator equations contain both associators.
- **A wrong sign of $\psi$.** It would break associativity of $Q$. See the diagnostics.
- **A lost or second vacuum.** PR54 gives the old unit multiplicity one at the unit puncture and zero elsewhere, at both descents. PR44 keeps one copy through $P$.
- **A hidden continuum input.** The self-dual Ising coupling is chosen by hand, and the study says so at the start. The energies, the speed and the charges come from the finite Hamiltonian. No target theory enters the rule.
- **An overclaim on the class.** The text states group-theoretical inputs only. It claims neither all categories with integral dimensions nor a multiplicity-free site, a size bound or full-sequence convergence.

## Scope and prior work, §4

- **⟨1⟩1. Correct given S4.** ENO §5.7 defines surjectivity as PR54 dominance, and its quotient categories are the targets of such functors. Propositions 8.42 and 8.44(ii) and the closure remarks on p. 40 are quoted correctly. Corollary 8.43 excludes Fibonacci, half-$E_8$ and Haagerup by their nonintegral simple dimensions.
- **⟨1⟩2–3. Correct.** $\mathrm{Vec}_H$ alone suffices as the source for this direction.
- **Literature.** I read the cited passages in ENO, Basu, Evans–Gannon, Wang–Wen–Witten and Tachikawa. They say what PR69 attributes to them, at the linked pages. Evans–Gannon credit the degree-three statement to Jones's thesis, Lemma 7.1.2, and the general one to Opolka.

## Two wording notes

1. **Applying $F$ in step 4 of the prescription.** $F$ is fixed on the chosen simples. To form $F(Y_0)$ one first resolves $Y_0$ into them, and the unit representative is identified with $Q$. The text could say that both use the ordered elimination of ⟨1⟩1 ⟨2⟩2. Another resolution of $Y_0$ changes the density only by a unitary $v\otimes v\otimes v$ acting site by site, so no test or conclusion changes.
2. **Step labels in §4 ⟨1⟩2.** "⟨1⟩3–5" and "⟨1⟩2" mean the steps of §3. Writing "§3 ⟨1⟩3–5" and "§3 ⟨1⟩2" avoids a literal self-reference.

## For the register

Suggested scope: *every nontrivial unitary group-theoretical fusion category, range three, all sufficiently large even rings, repeated site labels allowed, $m=N^N$, common subtraction and $v=4\pi$, no binary crossing input, joint subsequences.* Dependencies: PR1, PR8, PR44, PR52, PR54, PR55, PR65, with S2, the two repairs of S3, and S4 for §4 only. PR0 stays open. PR1 keeps its own external index and complete-rationality theorems.

## Diagnostics

These are small checks by the referee and no part of the proof.

- **The cover.** Associativity of $H$ and $\delta\beta=\pi^*\omega$ with $u=1$ hold in exact arithmetic. All triples were tested for $\mathbb Z_2$ and $\mathbb Z_3$, and 20000 random triples each for $\mathbb Z_4$, $\mathbb Z_2^2$ and $S_3$. The cocycles carried random coboundaries. All cyclic classes were included, and for $\mathbb Z_2^2$ one further cocycle. For $S_3$ only coboundaries were tested.
- **The sign.** With $\delta\psi=\omega$ the coefficient $\psi^{-1}$ is associative on all triples of $\mathbb Z_3$ and $S_3$. In the random examples $\psi$ itself fails on 8 and 114 triples.
- **The corner.** Block counts and simple dimensions of $\operatorname{End}_{Q-Q}(\bigoplus_gQgQ)$ in floating point agree with the theory in five cases, with squares summing to $N$. The dimensions are $1,1,2$ for $S_3$ at $L=\mathbb Z_2$ and at $L=S_3$, and $1^4$ for $\mathbb Z_2^2$ at $L=G$. For the cocycle $(-1)^{g_1h_2k_3}$ on $\mathbb Z_2^3$ they are $1^8$ at cyclic $L$ and $1^4,2$ at $L=\mathbb Z_2^2$. I first entered $1^4,2$ as the expected value for cyclic $L$ and the check failed. That expectation was wrong, since $H^2(\mathbb Z_2,U(1))=0$ forces dimension one there.
- **Size.** For $|H|=4$ one finds $r=6$ for $\mathbb Z_4$ and $r=7$ for $\mathbb Z_2^2$, well below $2^m=16$.
- **Repository tests.** 688 tests ran with 8 skipped and one error, the import of `test_order_four_characters.py`, because `flint` is not installed here. PR69 adds no test. Its relative links and anchors all resolve.

## Not checked

The internal proofs of PR1, PR8, PR44, PR52, PR54, PR55 and PR65 beyond the steps invoked above, the proofs of S1, S2, S4 and the repaired S3, and the proofs in the external papers. No chain of $\mathcal E$ was diagonalised. Novelty was not assessed.

## Reviewed revisions

Only the first file is reviewed. The others are inputs at the parts used.

| File | SHA-256 |
| --- | --- |
| [PR69](../../reconstruction/group-theoretical.md) | `c430a952e83f1dba3c7726ae6d0f1ad749f6aeb46720a60eb09b3f5501ff3172` |
| [PR1 and PR0](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR8](../../reconstruction/inclusion.md) | `4feff37034acaac3638a929a2968ab7450fcf0a7e53e0665ca98209f18577e9e` |
| [PR14](../../reconstruction/families.md) | `85d6f01ffcf5a5aa0363eb0fed912176e970696fdc02d70bfbf3d7b4039c7fbb` |
| [PR43](../../reconstruction/annular-preparation.md) | `7b9d1820b59e5f59bcc58b9ddcc4c8bd7c2c801a89da2fc65cc5234631c06414` |
| [PR44](../../reconstruction/annular-controls.md) | `5ae12bbf45e26bf74fc092298368acbe3e6234d7885e0e45882fba98b4320f57` |
| [PR52](../../reconstruction/group-transport.md) | `bc6e560e8cd662f94052f56c65ca74dc652e577b079aa137d4b53eb95b5a7675` |
| [PR54](../../reconstruction/dominant-descent.md) | `f84facd919cd4daf61284f74430d975b4b39c0601953b1282d5e463ae43dbf74` |
| [PR55](../../reconstruction/twisted-descent.md) | `ff345877f1ef8df53890c2cb55e9b3e6c668865e97705cfe663957b90ed0c3ff` |
| [PR65](../../reconstruction/free-preparation.md) | `24123b449e2fdf3c7f91b83cec9a48f320a18dce8cc56901ac39c16e50f6592e` |
| [S1–S4 and the joined cross-check](descent-cross-check.md) | `64c5965b81f8ff5fd184ac33737b067c6af6ed35e6aae1ecd9f35487a574a14a` |
| [Descent supplements, with the two repairs](descent-supplements.md) | `e8026b3f00d92fad45f0469c391f783627432b4091a796af5ffc20a106bb06ea` |
| [Review of the repaired S3, with T1 and T2](group-theoretical-check.md) | `7062aea1f9acea3070aa1dfa98bf5111ad3142798de0b286f66ded1a459dff06` |
| [Review of PR65](free-preparation.md) | `b58dac096cfc3760f802e3abf06fc5f34334677c1b6d2f2eaae787324aefd4be` |

Signed, **Claude Opus 5.5** (`claude-opus-5-5`), 19 December 2026, for PR69 at the first hash only.
