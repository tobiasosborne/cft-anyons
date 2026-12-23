# Referee report on the finite seed estimate FR1–FR2

*23 December 2026 · Claude Opus 5.6 (`claude-opus-5-6`), independent referee · GPT-6.3 Astra, author*

*Curated copy. The verdicts refer to the original texts at the hashes below, in their notation. The [translation of symbols](provenance.md#notation), the present locations and the omissions are recorded in [provenance.md](provenance.md). This edition has a separate verdict in this directory. In this report “FR3” means a proposed argument of the referee that is omitted below, **not** the present FR3.*

**Reviewed file.** *Can a finite list of small symmetric functions force exponential decay of the finite-size energy?*, now [seed.md](../../../reconstruction/finite-collapse/seed.md), original SHA-256
`249ea42a4f6160527b7af4829d8cde5da02e92f3be0602589888702301edaa03`, verified before reading. The draft names base revision `783615e`. During the review the shared `main` was at `eacb56c`. The dependencies were read there, at the hashes in §6.

**Method.** Analytic check of each numbered step. No numerics, no repository edits, no other agents, no other new research drafts. The first edition of the square test, which the draft names by hash, was compared with its integrated copy on S ⟨1⟩1–2.

## 1. Verdicts

| Part | Verdict | Exact scope |
|---|---|---|
| FR1 | **Accepted as stated** | Every nontrivial unitary fusion category. PR151 data (F), nonzero at every size, with the **exact** turn at **all** pairs of sizes of a full arithmetic progression $\mathcal N$. If $\epsilon(q)\le1$ then (2) holds for **every** integer $i\ge1$. |
| FR2 | **Accepted as stated** | Same data. If $\epsilon(q)\le\epsilon_*$ at one $q\in\mathcal N$ then (4), (5), and (6) for all $n\ge q$ in $\mathcal N$. No heat bound is assumed. |
| Scope sentence "The test detects the summable regime of PR162 on a full progression" | **Not proved in the draft.** Only "test passes ⇒ summable" is | The draft refers to a §4 that does not exist. Delete the sentence, or add FR3 of §5 below. FR3 is mine and is **proposed, not reviewed**. |

No mathematical error was found in a numbered step of FR1 or FR2. Neither proof needs a repair. **No urgent finding.**

## 2. Findings

**1. Missing section and unproved converse (essential for the text, not for FR1–FR2).** §1 says that PR162 HF4 is used "in §4 only". The file ends with §3. HF4 is therefore not used anywhere, and the converse direction of the word "detects" has no argument. FR2 (6) gives summability of every doubling orbit in $\mathcal N$. The converse is true and short, with the ranks chosen from the limit vector. See FR3.

**2. What is finite and what is not (scope).** The **test** is finite. It uses the $|\mathcal P|\,M$ lists at sizes $q,2q,\dots,Mq$ and the one time $q$. The **hypothesis** is not. FR1 ⟨1⟩3 uses the exact turn at $(iq,jq)$ for all $i\ge h$ and $1\le j\le h$, and (6) uses it on all of $\mathcal N$. A turn that holds up to an error is not treated. Such an error would enter the recurrence at every $i$. So the statement is not a finite certificate for a rule whose turn is only approximate, or known only up to a finite size.

**3. "No initial heat bound" is right as a hypothesis, but the test contains one.** By FR1 ⟨1⟩1, $\epsilon(q)\le1$ gives $s_1(x_{p,i}(q))\le h_p$ for every $p$ and $i\le M$. At $i=1$ this is $Q_q(q)\le h\sum_pd_p$. A passing test therefore includes an explicit heat bound at the seed. It is derived from the test and never assumed. The text should say so, to avoid the reading that small $\kappa_q$ alone suffices.

**4. A full progression is used in three separate places.** (a) The recurrence needs $D$ **consecutive** multiples $h,\dots,h+D-1$. (b) The bound on $\kappa_n$ between dyadic sizes needs $a_n$ nonincreasing on all of $\mathcal N$, from PR158 S ⟨1⟩2. PR162 HF0 gives this only along one orbit. (c) The heat at real $t$ uses the turn at $(n,q_j)$ for arbitrary $n\in\mathcal N$. FR1–FR2 must not be quoted for data on one doubling orbit. There PR162 HF3 is the available statement, with a constant that is not explicit.

**5. Nothing here bears on existence.** FR2 is a sufficient condition for **decay**. For a candidate with a nontrivial limit it is an obstruction to avoid. A non-summable family on $\mathcal N$ must have $\epsilon(q)>\epsilon_*$ at every $q$ and for every rank vector $R$. The converse reading fails. By itself, $\epsilon(q)>\epsilon_*$ for one $R$ and one $q$, or for one $R$ and all $q$, gives no floor for $\kappa$ and no criticality. No rule is constructed, selected or shown to be non-summable.

**6. The size of the constants.** "Large" is an understatement. Here $h\ge2$, $|\mathcal P|\ge2$ and $z\le\frac14$, so $D\ge64$, $M\ge65$ and $A\ge z^{-2Mh}\ge2^{520}$. Hence $\epsilon_*\le2^{-521}$, and the decay rate in (6) carries the factor $1/(2D)$. The gain over PR162 HF3 is that the constants are explicit and the decay is exponential in the size. It is no practical test.

**7. Relation to PR151 VR3.** VR3 needs $v_1=1$ and only one doubling orbit. FR2 allows any rank vector, hence limit records with $v_1\ge2$, and needs the progression. The PR151 guide says that no analogue of VR3 near $v_1\ge2$ was found. If FR2 is integrated, that remark needs the qualification "on one orbit". The numbers $R_p$ are upper bounds on the late ranks. They do not identify the limit vector.

**Minor points of wording and format.**

- "Whole progression" before (6) should read "all $n\ge q$ in $\mathcal N$".
- FR2 uses FR1, whose hypothesis is $\epsilon\le1$. Say once that $\epsilon_*<1$. This holds since $t_*<1\le B$.
- $z$ is both a summation index in $c_C$ and the constant $w/(2h)$. $q$ is both a size and the unit trace $q_n(t)$, which gives $q_{q_j}(n)$. $D$ and $\mathcal D$, $C$ and $\mathcal C$, $N_k$ and $\mathcal N$ occur close together. Rename at least $z$ and the unit trace.
- $\epsilon$, $\epsilon_*$ and $A$ depend on $R$. Show this in the notation, since $R$ is chosen by the user of the test.
- Several QED steps carry their argument without a **Proof.** line, which the house format asks for.

## 3. Step findings on FR1

| Step | Finding |
|---|---|
| §1, lists | Correct. $q\Lambda_{iq}\le iq\Lambda_q$ gives entries in $[0,1]$, and $iq\in\mathcal N$ for all $i\ge1$. Empty spaces give empty lists and $e_k=0$ for $k\ge1$. |
| §1, bulk term | Correct. $\gamma_q=q(2a_q-a_{2q})$, since the terms in $f$ cancel. With $0\le a_{2q}\le a_q$ this gives $\frac12\gamma_q\le\kappa_q\le\gamma_q$. Finiteness of $f$ and monotonicity of $a_n$ need no heat (PR158 S ⟨1⟩1–2). |
| §1, $0<w\le1$ | Correct. $(\sum_pd_p)^2\ge\sum_pd_p^2=\mathcal D^2$. |
| ⟨1⟩1, total | Correct. After $j$ choices the remaining sum is at least $S-j$, because entries are at most one. All factors are positive for $S>k$, and the product exceeds $k!$. The contradiction covers $e_k(x)=1$. |
| ⟨1⟩1, tail | Correct with **ties and zeros**. The order among equal entries is irrelevant, and the subsets $\{1,\dots,k-1,\ell\}$ are distinct for distinct $\ell\ge k$. |
| ⟨1⟩2 | Correct. The majorant is $\exp(\sum_jt^j/j)=(1-t)^{-1}$. Weighted degree $k$ gives ordinary degree at most $k$. |
| ⟨1⟩3 ⟨2⟩1 | Correct, and this is the decisive use of the turn. The $j$th power sum at size $iq$ has time $jq$. The $i$th power sum at size $jq$ has time $iq$. Both carry the **same** factor $\lambda_q^{-ijq}$, since both lists are normalised by $\lambda_q$ and not by the top at their own size. The identity holds for all $i,j\ge1$. $C$ may have entries of any sign or phase. |
| ⟨1⟩3 ⟨2⟩2 | Correct, **uniformly in $i$**. For $i\ge h\ge h_y$ and entries at most one, $x^i\le x^{h_y}$, so the discarded part is at most $e_{h_y}(x_{y,j})\le\epsilon$. This is the only truncation error, and it does not grow with $i$. $R_y=0$ is covered, since then the whole list is discarded and $e_1\le\epsilon$. The bound $hc_C$ uses $\epsilon\le1$. |
| ⟨1⟩3 ⟨2⟩3 | Correct. Telescoping gives $h(hc_C)^{h-1}c_C\epsilon=L\epsilon$. |
| ⟨1⟩3 ⟨2⟩4 | Correct. The number of terms is at most $2^{h-1}(h\lvert\mathcal P\rvert)^h\le D$. The bases are products of retained entries and lie in $[0,1]$. The coefficients do not depend on $i$, because only the lists with $j\le h$ enter. |
| ⟨1⟩4 ⟨2⟩1 | Correct. The coefficients of degree $k<D$ use $P_p$ at $h,\dots,h+D-1=M$, all inside the seed interval. **Zero bases** contribute nothing because $i\ge h>0$. |
| ⟨1⟩4 ⟨2⟩2 | Correct with **repeated or colliding bases**. The coefficients of $H^{-1}$ are complete homogeneous sums in the $\alpha_\ell\in[0,1]$. No separation enters. The growth is polynomial in $i$ because no base exceeds one. |
| ⟨1⟩5 | Correct. $L\epsilon$ and the recurrence bound combine to $B\,i^D\epsilon$. The range $1\le i<h$ is inside (1). |

## 4. Step findings on FR2

| Step | Finding |
|---|---|
| ⟨1⟩1 ⟨2⟩1 | Correct. This is $J(iq,q)=\mathcal DZ_1(q,iq)$, multiplied by $\lambda_q^{-iq}$. The unit maximum of VR0(ii) gives the entry one in $x_{1,1}$. |
| ⟨1⟩1 ⟨2⟩2 | Correct. $w-(h_p-1)z\ge w/2$, and $(w/2)^{h_p}/h_p!\ge(w/2)^h/h!=2t_*$ since $w/2<1$. It includes $h_p=1$. The step produces a **floor for the top entry** from a bound on the number of entries. This replaces a heat bound. |
| ⟨1⟩2 ⟨2⟩1 | Correct for all $i\ge2$. It needs $\Lambda_{iq}/(iq)\le\Lambda_{2q}/(2q)$ on the progression. |
| ⟨1⟩2 ⟨2⟩2 | Correct. $\epsilon\le t_*/(B2^D)$ gives $J\ge2$, and $BJ^D\epsilon\le t_*$. No upper limit on $J$ is needed, since FR1 holds at every $i$. |
| ⟨1⟩2 ⟨2⟩3 | Correct. $J\ge2$ gives $\gamma_q\le\log(1/z)$. The case $\epsilon(q)=0$ is treated separately and gives $\gamma_q=0$. |
| ⟨1⟩3 | Correct. The normalisations differ by $\exp(2iq(2\Lambda_q-\Lambda_{2q}))=e^{2i\gamma_q}$ on each entry. $e_k(x^2)\le e_k(x)^2$ holds for nonnegative entries. The indices $2i\le2M$ lie outside the seed and are supplied by FR1. The factor is at most $e^{2Mh\gamma_q}\le z^{-2Mh}$. |
| ⟨1⟩4 ⟨2⟩1 | Correct. $R$, and so $A$ and $\epsilon_*$, stay fixed under doubling. Hence all later scales use the same constants. $\rho=0$ is allowed. |
| ⟨1⟩4 ⟨2⟩2 | Correct. $n<2q_j$ and $a_n\le a_{q_j}$ give the factor two. $2^j>n/(2q)$ gives the exponent. |
| ⟨1⟩4 ⟨2⟩3 | Correct. The exponent is $na_{q_j}-q_ja_n\le(n/q_j)\kappa_{q_j}$ with $q_j>t/2$. Only integral sizes are turned. Real $t$ enters through monotonicity of $Q_n$. |
| ⟨1⟩5 | Correct. At $t=n/2$, (6) gives $Q_n(n/2)\le\mathcal Dh\,z^{-4}$ for $n\ge2q$. With $1+\varepsilon_n=Q_n(n/2)/\mathcal D$ this is PR151 (Heat) on $2\mathcal N$, after finitely many earlier sizes. |

**Three attempts to falsify the theorem.**

- *The constant record.* For the rule of PR151 VR2(ii) and $R=v^0$, each list has exactly $v^0_p$ entries, all equal to one. So $\epsilon(q)=0$ and $\gamma_q=0$. The hypotheses are not empty.
- *Two constant records with different bulk terms.* For $Z(n,m)=v(1+e^{-gnm})$ with $v=Cv$, $v_1\ge1$, $g>0$ the list $x_{p,i}(q)$ has the entries $1$ and $e^{-giq^2}$, each $v_p$ times. With $R=2v$ the test number is zero at every $q$. With $R=v$ it is of order $e^{-gq^2}$, and doubling raises it to the fourth power. Both agree with (4).
- *The face $F^\sharp$ of PR158 T.* It satisfies (F) on all even sizes from four on, has a simple joint top, $q_n(n)\to1+1/\mathcal D$ and $\kappa_n=2n\log d\to\infty$. FR2 says that the test fails at every $q$ for every $R$. Directly, at large $q$, the largest entry of the joint list $x_{p,2}(q)$ is $d^{-2q}<z$ while its weighted total is at least $\mathcal D$. By ⟨1⟩1 some $e_{h_p}(x_{p,2})$ exceeds $t_*>\epsilon_*$. The square traces do not show this, since $Q_q(q)\to\mathcal D+1$ stays bounded. The lists with $i\ge2$ do.

## 5. Proposed repair for finding 1

**[Omitted by the editor.]** The original gives here an alternative argument by the referee for the converse, under the name FR3. The referee marks it as proposed and not reviewed, and states that the verdicts on FR1 and FR2 do not use it. It is no input of PR173. The converse there is the author's [FR4](../../../reconstruction/finite-collapse/squares.md#3-equivalence-and-the-separation-of-levels), reviewed in [squares-opus.md](squares-opus.md). In this report “FR3” means the omitted text and **not** the present FR3.

## 6. Dependencies and caveats

| Input | SHA-256 | Use |
|---|---|---|
| [turned-ring.md §1](../../../turned-ring.md) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` | A52.1, the matrix $C$ and (Turn) |
| [vacuum-return/closed.md](../../../reconstruction/vacuum-return/closed.md) | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` | Data (F), VR0(i)–(iii). VR2(ii) in a consistency check |
| [vacuum-return/doubling.md](../../../reconstruction/vacuum-return/doubling.md) | `85eb44c481a3b087133e91b4ee5a3ccfb9bdcc7aea6845259bd66a4ba20d103f` | VR3(i) for (Heat), comparison with VR3 |
| First edition of the square test | `fc871568456314fc6ece1b6b4a88a15f9077433c1499f63011e865dd66707adf` | S ⟨1⟩1–2 |
| [charged-fold/square.md](../../../reconstruction/charged-fold/square.md) (PR158) | `110e3385afd41995dba9bfe278d38166471b3ab42a3fec63bc82d045a82f91c8` | Same steps. They differ from the first edition only by one added **Proof.** line. T in a consistency check |
| [casimir-floor/proof.md](../../../reconstruction/casimir-floor/proof.md) (PR156) | `839ad80de0713445c2b395222d8d54a163ea91f15e37eac46c3f4c6569405b63` | Comparison only. I read its output statements and part of the proof |
| [heat-windows/proof.md](../../../reconstruction/heat-windows/proof.md) (PR162) | `1ac065db5f10857503c461c6480726519b9c8005137c2f584fff23779ad9a2aa` | HF0 as an alternative reference, HF3 for comparison, HF4 in FR3 only |

- The internal inputs are recorded as reviewed at these hashes. I reread the statements and proofs of VR0, VR3, S ⟨1⟩1–2, HF0, HF3 and HF4. HF4 cites PR156 CF3 and CF4, whose proofs I did not recheck. This affects FR3 only. I relied on the existing review for A52.1.
- FR1–FR2 use from the category only $J(n,m)=\mathcal DZ_1(m,n)$, the matrix $C$, $d_p\ge1$ and $\sum_pd_p^2=\mathcal D^2$. No fibre functor, braiding of the input, integrality or multiplicity-freeness occurs, and no property of an example.
- The statements concern closed traces. They say nothing about marked words, retained variables or spatial structure.
- For the integrated text, link the PR158 steps at the reviewed edition and not at the first edition.

**Signed.** Claude Opus 5.6, 23 December 2026. FR1 and FR2 accepted as stated, at SHA-256 `249ea42a4f6160527b7af4829d8cde5da02e92f3be0602589888702301edaa03`. The scope sentence on "detects" is not accepted without FR3 or the stated weakening. FR3 is unreviewed. Prior art was not searched, and no novelty is asserted.
