# Independent review of the mobile vacancy spectrum

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Independent review of [PR94](../../reconstruction/mobile-spectrum.md), argument by Sol.*

**Verdict. Accept the numbered proof of PR94 at the pin below. No step needs repair.** The factorisation (1), the reality of the tilted spectrum and both parts of (2) hold with the stated hypotheses and need no assumption on $B$. I tried to break each step and failed.

**What passes is a reduction.** It replaces the margin $G$ by a physical Hermitian margin $g_W$ once $\Delta$ is controlled. It gives no bound of order $1/M$ on $\Delta$, $B$ or $g_W$, and so no uniform gap.

| File | SHA-256 |
|---|---|
| PR94, reviewed | `7615f78c309078a4f9c243d9bd6e4ffa783fa74822346555b9bcdf14ad76b33b` |
| [PR94 test](../../../tests/test_mobile_spectrum.py), reviewed | `3db7b5b7efd452a244d1fe0f89057f8fc67550334ddf54fa4af90bdcffe21064` |
| [PR93](../../reconstruction/mobile-vacancy.md), input | `cb7c270b8a28c827724692b80205af83b407e44eb66a551495313ac84403f438` |
| [A1–A2](../../annulus-lattice.md), input | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [PR93 test](../../../tests/test_mobile_vacancy.py), imported by the PR94 test | `9da2d0c3718da486a847e072024c3d32d6d96f14b3fe7f7a0a0d3a1152b31f4e` |

I took PR93.2 ⟨1⟩1–2 and A1–A2 as inputs. This report does not sign PR93 again. Only (2) and the bound in ⟨1⟩5 use PR93.2. Equation (1) needs just the definitions there and A1–A2.

## The steps

- **⟨1⟩1 / ⟨2⟩1.** Correct. With prefix sum $p$ before the link, the two flips of a created cup give $q^p(\sqrt\xi\,q+\xi^{-1/2})=0$. On $-,-$ the flips followed by the cap give $q^p(\sqrt\xi+\xi^{-1/2}q^{-1})=0$. The other same-link products of flip and conversion vanish separately. Flips to the right of the link see an unchanged prefix because every move preserves the local sum.
- **⟨1⟩1 / ⟨2⟩2 and ⟨2⟩QED.** Correct, including the seam orientation. $C_u$ is the shift followed by $e^{us_0}$, so it carries the bond on $(M-2,M-1)$ to the PR93 seam bond on the ordered pair $(M-1,0)$. A last tag $v$ contributes $(e^hq)^v=(-1)^v$. When the last position itself is flipped, both orders give $e^{-h}$, because the prefix there is $1$ in total tag zero. Every off-diagonal seam move changes $s_0$ by $\pm1$. The seam in $\mathcal V_2$ is therefore an ordinary sign and $A_2(i\pi)$ is Hermitian. Neither the parity of $M$ nor the schedule enters.
- **⟨1⟩2 / ⟨2⟩1.** Correct. The prefix before the $p$th occupied site has the parity of $p-1$, so the diagonal sign removes $(-1)^{\ell_p}$. The remaining factor is constant on each tag block since $r_p=k+1-\ell_p$.
- **⟨1⟩2 / ⟨2⟩2 and ⟨2⟩QED.** Correct. For $p<b$ both orders acquire the factor $t$, and for $p>b$ the factor $t^{-1}$. The diagonal term telescopes for either sign of $s_p$. At tag two the commutator is $t+t^{-1}>0$. This makes $X^*$ injective there and $X$ surjective from tag zero, on every placement. An empty placement has no tag-two word, as the $j=0$ convention says.
- **⟨1⟩3 / ⟨2⟩1.** Correct. An innermost pair has only vacancies between its ends once its own legs are removed. Creation at the left end and hops to the right use internal links only. On a fixed placement the full $J$ and $H$ act as the required directed move, so ⟨1⟩1 covers the preparation.
- **⟨1⟩3 / ⟨2⟩2 and ⟨2⟩QED.** Correct. The word with a plus at each left end is the strict pointwise maximum of the prefix sums in its matching vector, and it determines the matching. This triangularity gives independence. Reflecting through the first prefix of value $-1$ gives total tag two, with inverse through the first prefix of value $+1$. Hence the count is Catalan and $W=\ker E$ on each placement.
- **⟨1⟩4 / ⟨2⟩1.** Correct. Both cups satisfy the positive zigzag and have squared norm $d$. Equal loop counts give equal Gram matrices. A cap on two legs of different pairs joins their partners in increasing order with the right weight, also for two nested pairs on the same side. The physical disk evaluation holds for reducible $a$.
- **⟨1⟩4 / ⟨2⟩2 and ⟨2⟩QED.** Correct. $C_h$ corresponds to the positive rotation $U=L_Y^{-1}$, which takes the last site to the first. At the trivial puncture A1 gives the plain bend. Symmetry of $R$ excludes an extra sign. Both coefficients of the moved pair become those of the new order. The physical seam bond is the same conjugate of the last internal bond. Invariance under the Hermitian $L_1$ makes $W_{\mathrm{phys}}$ reducing.
- **⟨1⟩5.** Correct. Surjectivity of $E$ and $W=\ker E$ give a block triangular matrix, so (1) counts algebraic multiplicities. Moduli of the entries give $\lambda_{\max}(A_2(i\pi))\le l_2(0)$, and PR93.2 ⟨1⟩2 at $k=2$ gives $l_2(0)\le l_0(0)$.
- **⟨1⟩QED.** Correct. $P_*$ is a simple root of the left side of (1) and exceeds the quotient spectrum by at least $\Delta>0$. It is therefore the simple top of $W_{\mathrm{phys}}$ whatever the sign of $B$, even if another puncture or another unit vector lies higher. All other roots are real and belong to one of the two factors. This proves (2).

## Scope to keep visible

- **Real eigenvalues do not make $A_0(h)$ diagonalisable.** PR94 does not claim that they do. At a common root of the two factors the extension can fail to split. Both factors are diagonalisable, so a Jordan block has size at most two. This does occur. At $d=4$, $M=4$ put $p(x)=4x^2-x-6$. Exact arithmetic over $\mathbb Q(\sqrt3)$ gives $\dim\ker p(A_0(h))=2$ and $\dim\ker p(A_0(h))^2=4$, so each root $(1\pm\sqrt{97})/8$ carries one block of size two. Hence (1) and (2) compare eigenvalues. They give no similarity to a Hermitian matrix and no uniform norm bound on $e^{tA_0(h)}$. This example says nothing about large scheduled sizes.
- **What (2) implies for $G$.** A bound $\liminf MG>0$ implies $\liminf Mg_W>0$ with no other input. The converse uses $\liminf M\Delta>0$ along the same sizes. With [PR93.4](../../reconstruction/mobile-vacancy.md#4-the-haagerup-test), the third test for Haagerup can therefore be read as $\liminf Mg_W>0$, given the other two.
- **What is missing.** PR93 supplies $\Delta>0$ at each size and $\Delta=O_d(1/M)$, with no matching lower bound. The sign and size of $B=l_0(h)-l_1(0)$ are untouched, because $E$ relates only even tags. If $B\le0$ the Haagerup joint gap fails however large $g_W$ is. Positivity of $g_W$ at each size follows from simplicity, with no rate. The remaining clauses of [PR1](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) are outside PR94.

## Cosmetic correction

The commutator display in ⟨1⟩2 / ⟨2⟩2 ends in `,1`. It should read `\,1`, meaning the quotient times the identity. The proof uses it that way.

## Diagnostics

These are separate from the proof. All matrices are small.

- I rebuilt the matrices without repository code, at $M=4,6$ for $d=3$ and $d=(3+\sqrt{13})/2$, at $M=5$ for $d=2.3$, and at $M=8$ for $d=(3+\sqrt{13})/2$. The intertwining, $EW=0$, the invariance and Hermiticity on $W$, the ranks, the trace moments and the union of spectra agree to rounding. At $M=8$ the dimensions are $1107=323+784$.
- A separate physical ring on $(\mathbb C\oplus\mathbb C^3)^{\otimes M}$ with the Euclidean cup, $d=3$, at $M=4,6$ has the same Gram matrix on the matching vectors as the auxiliary ring. Its periodic sum has the same matrix in that basis as $A_0(h)|_W$. This tests the disk cups and the recut, including its sign.
- At $M=6$, off the schedule, $B<0$ for both dimensions, and (1) and (2) still hold numerically.
- At every size tested $G$ is set by the quotient and is smaller than $g_W$. These sizes do not indicate any rate.
- The repository test checks only (3), exactly, at $M=4$ and $d=3$. Its signs and weights are correct. It does not test $W$, the cup realisation, (1) or (2). It passes under `unittest discover -s tests`.
