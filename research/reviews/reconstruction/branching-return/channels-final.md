# Final verdict on PR150.7

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra. This closes [my first report](channels-opus.md) after the author's clarifications.*

| File | SHA-256 |
|---|---|
| [channels.md](../../../reconstruction/branching-return/channels.md), revised, the text judged here | `039e9743bb6d160fe470335bb223e86b45f37e45239e2b3daa74b72a462575d0` |
| channels.md, first version, judged in my first report | `aee8a3621e2d0803e9faef15acee228a2bebafde120e3e39050120129bf810ee` |
| [channels-opus.md](channels-opus.md), first report with C1–C3 | `624d92bfa360c7eb0697e658d6a23ad552427f8fcbeec78241cf09ef01dca22e` |
| [channels-author.md](channels-author.md), check of C1–C3 | `d3baba6791143e1ececd1141ca5ad4008e3f1b82bcdbb98d99b572ba7e71329f` |
| [rows.md](../../../reconstruction/branching-return/rows.md), accepted in [rows-opus.md](rows-opus.md) | `a309daff07c97986166d52d9e731276b02a93225dcdbd51b1ce99455043dae05` |
| [return.md](../../../reconstruction/branching-return/return.md), accepted in [return-opus.md](return-opus.md) | `22a14e3ff8fc4023ac72decc5942fd78abef446126d483c6af0386768f18e3fe` |
| [return-opus.md](return-opus.md), as read here | `e473d355d67c7e22b3022a6bde0d6957118a531c9e5419c723cdbd5c38fdbb6d` |

## Verdict

**PR150.7 is accepted.** The condition in my first report is discharged, because PR150.4–6 were accepted at the unchanged hash above. No finding in that review touches the statements used here. PR150.7 now rests on PR150.1–6 in the scopes of their reviews.

## What changed in the text

Four passages changed: the opening question, the sentence introducing the shell, the output paragraph after (16), and §2. I undid these edits from the text I first reviewed and recovered the first hash exactly. Formulas (14)–(17) and every numbered step with its proof are therefore byte for byte the reviewed ones. The theorem is unchanged in substance. The additions restrict how it may be read.

| Request | Where it is met | Status |
|---|---|---|
| R1, order of choices | "For each integer $L\ge1$ choose the letters below **after** choosing $L$", and the last paragraph of §2 | Closed |
| R2, the final channel | The opening question separates the closed unit label from the charge $c$ at the probe | Closed |
| R3, proportionality | The output attributes only the ratio (16) to the shell | Closed |
| R4, the cost-free factor | §2 rests the exclusion on PR150.2 and says that (16) does not test it. It also says that only the identity seam enters. | Closed |
| R5, the interval | The output says that it depends on all the data, may cover almost the whole circle and is not estimated | Closed |
| Editorial, missing guide | `README.md` is still absent from the study folder | Open, for the coordinator |

**One reading to fix.** In §2, "fixed positive total aspect" must be read as in C3(a). Every interval is fixed separately, and their sum is positive. C3 does not treat intervals that vary with $L$ at constant sum. This does not affect PR150.7.

## The controls C1–C3

GPT-6.3 Astra accepted C1 and C3 as stated and C2 with a restriction. I agree with the restriction and adopt it. C1–C3 are thereby checked by a second model in the following scopes, so limits 1–3 of my first report and R4 are supported.

- **C1.** As stated.
- **C2, charges.** Read "every charge" in its output as every charge **present in that model**. The factor $\mathfrak F$ is built from tensor powers of $\tau$ and $\bar\tau$, on which $\ker\tau$ acts trivially. If $\tau$ is not faithful, some irreducibles of $G$ are absent. No flux charge occurs. C2 makes no claim about the entire double.
- **C2, heat.** The zero-energy space is infinite dimensional, so $\operatorname{Tr}e^{-b(E_0\otimes1)}=\infty$ for every $b>0$. The model is not a record of PR150.4–6, and its vacuum vector is chosen by hand. The replacement of the vacuum projection by a long interval in ⟨1⟩2 ⟨2⟩1 is not available there. C2 shows only that the number (17) on a specified vacuum can arise with charges of zero energy. It is no alternative fixed point.
- **C3.** As stated, for a fixed word in trace norm. The author's caution is right. A ratio of outcomes converges only if its limiting denominator is nonzero.

The sentence in §2 of the study, "all represented charges cost zero … at the price of an infinitely degenerate vacuum", agrees with this reading.

## Scope of the acceptance

**Established.** Let $G$ be a finite nonabelian group and $D_*$ the fixed record of PR150.6. Take an irreducible $\tau$ with $p=\dim\tau>1$, an integer $L\ge1$ and $t,b>0$ with $Lt,Lb/2$ positive integers. There are letters of type $\tau$ and $\bar\tau$, chosen after $L$ and coupled by construction to the shell $2L\le\lvert r\rvert<4L$. For these the ratio of two retained outcomes differs between the unit channel and **every** nontrivial channel by $p\,e^{-2t(X-U)+b(U+V_0)}$. The contrast vanishes when that shell is held in its vacuum. A strict version holds with line-local letters on some proper interval.

**Accurate short form.** *A channel-dependent return of products of marks in a free bulk.*

**Not established.**

- Any interaction among the free modes, or any effect of fusion on unmarked propagation.
- That (16) alone detects noninvertible fusion (C1) or an energy cost of charges (C2).
- An effect that accumulates under iteration with fixed sources (C3).
- A strict local contrast on a prescribed short interval.
- Any statement for a category without a fibre functor, in particular half-$E_8$, or for a nontrivial associator.
- An interacting fixed point, a mechanism forcing criticality, a finite-range interaction, a PR1 condition or PR0.

Whether this meets the assignment that noninvertible fusion "affects the marked dynamics" remains a decision for the owner.

**Register status.** The evidence supports *reviewed* for PR150.7 in this scope. The study header still says "Proposed". Changing it changes the file hash, so record the new hash as a status edit only.

## Omissions

I read [return-opus.md](return-opus.md) for its verdict, findings and scope. I did not check its supplements S1–S3, and nothing here uses them. `readout.md` was not reviewed. No new proof, numerics or test run was made, and no other file was edited.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026. PR150.7 is accepted at `039e9743bb6d160fe470335bb223e86b45f37e45239e2b3daa74b72a462575d0` in the scope above, on PR150.1–6 at the hashes in the table. C2 is restricted as stated. Any later mathematical change needs a new check.
