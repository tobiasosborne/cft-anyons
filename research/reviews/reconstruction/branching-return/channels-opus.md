# Independent referee report on PR150.7

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the channel test](../../../reconstruction/branching-return/channels.md), §§1–2, at SHA-256
`aee8a3621e2d0803e9faef15acee228a2bebafde120e3e39050120129bf810ee`. The verdict applies to those bytes only.

**Hypotheses, not re-refereed here.**

- PR150.1–3 in [rows.md](../../../reconstruction/branching-return/rows.md) at `a309daff07c97986166d52d9e731276b02a93225dcdbd51b1ce99455043dae05`, accepted in [rows-opus.md](rows-opus.md).
- PR150.4–6 in [return.md](../../../reconstruction/branching-return/return.md) at `22a14e3ff8fc4023ac72decc5942fd78abef446126d483c6af0386768f18e3fe`, under separate review. I checked the interface only.

## Verdict

**PR150.7 is accepted as stated, conditional on PR150.4–6.** Formulas (16) and (17) are correct for every finite nonabelian $G$, every irreducible $\tau$ with $p=\dim\tau>1$ (self-conjugate or not), every copy of every nontrivial channel, every integer $L\ge1$ and all $t,b>0$ with $Lt,Lb/2$ integers. No proof step needs repair. Nothing here blocks downstream work.

**The interpretation needs narrowing.** The shell effect is genuine for the stated word. It is the product of a Clebsch–Gordan coefficient, a free propagator and couplings to the shell that were put into the letters. Three limits should travel with any citation.

1. The number (16) alone does not detect noninvertible fusion. Letters of trivial charge in the same record give the same formula (C1).
2. The number (16) alone does not show that charges take part in the dynamics. A model whose charges cost nothing reproduces (17) exactly (C2). The last claim of §2 about a cost-free factor should therefore not cite (16).
3. The effect is not cumulative. With fixed sources and aspects the influence of the last shell tends to zero, and for the letters (14) it is exactly zero after the first doubling (C3).

What noninvertibility does supply is exact. Two fixed simple charges admit several total charges, and Schur's lemma makes the return $p\,1_{\{c=1\}}$ a function of the measured charge $c$.

## Numbered steps

| Step | Verdict | Assumptions used | Unresolved |
|---|---|---|---|
| Set-up, table and (14) | **Pass** | (3), the slots of PR150.4, the fields (9) | Say that $L$ is an integer and that the letters are chosen after $L$ (R1) |
| ⟨1⟩1, columns | **Pass** | $\tau$ irreducible, $p>1$ | None |
| ⟨1⟩2 ⟨2⟩1, record and long interval | **Pass** | (8), (13), simple joint ground and heat of PR150.2 | Inherits PR150.4–6 |
| ⟨1⟩2 ⟨2⟩2, charge spaces | **Pass** | $E$ and $\Omega$ are $G$-invariant in the identity seam | State where $c$ is measured (R2) |
| ⟨1⟩3 ⟨2⟩1–3 and QED, (17) | **Pass**, recomputed | CAR on distinct slots | None |
| ⟨1⟩4, origin in the shell | **Pass** for the ratio (16) | The empty-shell projection is a probe at $2L$ | The non-proportionality of the retained operators has another source as well (R3) |
| ⟨1⟩5, line-local letters | **Pass** | Norm bound for fields, contractive trace | No bound on the interval (R5) |
| ⟨1⟩QED | **Pass** | Steps 1–5 | None |
| §2, scope | **Pass except one sentence** | – | Replace the cost-free factor sentence (R4) |

**Dependence.** The exact test uses (3), the simple ground and heat of PR150.2, the return (8) and probe extension of PR150.4, the field limit PR150.5 ⟨1⟩1 and the limit formula in PR150.6 ⟨1⟩3–4. It does not use the flux-changing letters (PR150.5 ⟨1⟩2–4), the exchange (11), the uniqueness and recovery statements (PR150.6 ⟨1⟩5–6) or the turn PR150.3. A fault confined to those would leave (16) intact.

## What was checked

**Slots and frequencies.** In the seam $(0,1)$ all $\alpha=0$ and the lines with $\varepsilon r>0$ are empty in both copies. Every starred symbol is a flip creator of frequency $2\pi r$. For integer $L\ge1$ the indices $1/2,3/2$ lie below $2L$, and $2L+1/2,2L+3/2$ lie in $[2L,4L)$. The field (9) with profile $e^{-2\pi irx}$ at $w_+(0)$ converges to exactly that mode by PR150.5 ⟨1⟩1, since $x=j/n$ and $k=2\pi r/n$ in this seam.

**Conjugation.** An annihilator is antilinear in its vector, so $x_j$ transforms as $\bar e_j$. It can be added to $v_j^*+y_j^*$ in one multiplet of type $\bar\tau$. The first copy is the regular module and contains both $\tau$ and $\bar\tau$. If $\tau\simeq\bar\tau$, real or pseudoreal, the $u$ and $v$ slots still differ in $r$, as do $x$ and $y$. No step uses $\tau\not\simeq\bar\tau$. The second copy contains the invariant line needed for $r_0,s_0$.

**Multiplicities.** The unit occurs once in $\bar\tau\otimes\tau$. A nontrivial $c$ may occur several times. Every unit column orthogonal to the unit column has zero trace, so the value does not depend on the copy or on the chosen isometry.

**Contraction.** On $e^{-t(X+R_0)}x_i^*r_0^*\Omega$ the annihilator gives $-\delta_{ji}s_0^*r_0^*\Omega$, with the sign from passing $s_0^*$. The column sum is $-\sum_iC^\mu_{ii}$, with no conjugation, and its square is $p\,1_{\{c=1\}}$. The result is a two-flip state orthogonal to $\Omega$ and to the shell pair.

**Exponents.** Since $X-U=4\pi L$ and $U+V_0=4\pi$, the right side of (16) is $p\,e^{-8\pi Lt+4\pi b}$.

**Times and scalar.** The record intervals are $Lb/2,\ Lt,\ m,\ Lt,\ Lb/2$, all integers. At $2L$ they double. The total aspect is $m/L+2t+b$, so the scalar removed in ⟨2⟩1 is right. It is the same for all channels. $e^{-mE/L}$ tends to $|\Omega\rangle\langle\Omega|$ in trace norm over all seams together.

**A finite word already shows the contrast.** The inequality is strict and the convergence is in trace norm, so (16) up to any prescribed error holds at a finite integer $m$ in $D_*$. By PR150.6 it then holds for all large $N$. At $N=1$ the box at $L$ has no such shell, and the study makes no claim there.

**Normalisation.** I also computed the one-particle outcome. It is
$$
 M_c(1)=K\big(e^{-2tU-b(U+Y_0)}+e^{-2tX-b(X+V_0)}\big)
$$
for every $c$. The channels therefore differ only in outcome zero, by $\delta=Kp\,e^{-2tX}$. With total mass $m_c=\operatorname{Tr}R_c$ for $c\ne1$, the normalised probabilities differ by
$$
 \frac{M_1(0)}{\operatorname{Tr}R_1}-\frac{M_c(0)}{\operatorname{Tr}R_c}
 =\frac{\delta\,(M_c(1)+M_c(2))}{m_c(m_c+\delta)}>0 .
$$
The conclusion does not depend on dividing by outcome two.

**Parity.** Outcomes zero and two both leave an even number of retained flips. The contrast lies inside one retained parity block. It cannot come from the parity-dependent high traces mentioned at the end of PR150.6.

**Partial trace and probes.** $P_j$ is a function of number operators on $G$-invariant subspaces of retained slots, so it commutes with $G$ and $J_L$. The exterior reordering signs cancel in $\operatorname{Tr}((P_j\otimes1)Z)$.

**The comparison without the shell.** The empty-shell projection $p$ is even and acts below $4L$, so it is a probe at $2L$. One has $pA_ip=u_i^*r_0^*p$ and $pB_jp=v_j^*s_0^*p$. This gives $M_c(0)=0$ with $M_c(2)$ unchanged. Inserting $p$ only between the two letters also gives outcome zero no weight, as the opening paragraph says.

**Line-local letters.** The norm of a field is the norm of its profile, so the cutoff letters converge in norm. The heats, the vacuum and the probes are fixed, and $M_c(2)>0$. The limit of the ratios is legitimate. Shells above $4L$ now contribute a little to both versions, which the stated inequality allows for.

## What is measured and what is put in

| Put in by hand | Derived |
|---|---|
| The two multiplets, each with a retained and a shell part of equal weight | Frequencies and their additivity, from PR150.2 |
| The annihilator $x_j$ in $B_j$, matched to the shell creator in $A_i$ | The coefficient $p\,1_{\{c=1\}}$, from irreducibility |
| The even companions $r_0^*,s_0^*$ | Equality of $M_c(1),M_c(2)$ in all channels |
| The channel $c$, by a coefficient column | Return to the variables at $L$, from PR150.4–6 |
| The probe, which counts particles and ignores their charge | |

**Where the channel is measured.** The state on which $P_j$ acts carries total charge $c$. The final label is the unit because the word is closed with its adjoint. The comparison is thus between two charge sectors reached by the same two letters, with equal closed label and parity. It is not between two states of equal charge at the time of the probe.

**The column is a physical measurement up to multiplicity.** Let $Q_c$ be the projection onto total electric charge $c$, a source by PR150.5. The map $\bar e_j\otimes e_i\mapsto B_je^{-tE}A_i\Omega$ is an intertwiner. Inserting $Q_c$ and summing over all $i,j$ therefore gives $d_c$ times the sum of (15) over the copies of $c$. All copies have equal $M_c(j)$, so $Q_c$ gives the same ratio. It acts on the whole ring. The line-local version uses the columns.

**What the shell does.** Split $R_c$ by the content of $\mathcal S$. By Schur's lemma on $\tau$ and $\bar\tau$, the parts with $x$, with $y$ and with both are the same retained operator for every $c$. Only the part with the shell empty depends on $c$. For $c\ne1$ that part is what one gets with the shell fixed to its vacuum. For $c=1$ it also contains the contraction. So the elimination adds a channel-dependent term in the unit channel only.

## Attempts to falsify

1. **A probe artefact.** The effect in (16) needs a probe that ignores the charge. A probe that resolves the charge of the $u,v$ pair separates the channels with the shell in its vacuum. The study chose its probe correctly, and the choice matters.
2. **An effect of any letter with a shell part.** Outcome zero has positive weight for every $c$, and the same letters with $p=1$ give it as well. A return that is more than a scalar needs no noninvertible charge. It follows from letters that are sums over modes. In PR148 the letters are products over modes, and [S3](../transfer-existence/limit-opus.md#s3-the-retained-and-discarded-parts-factor) gives scalars for that reason. The new content is the dependence on $c$.
3. **Channel contrast without a shell.** Take $A_i=u_i^*r_0^*$ and $B_j=(v_j^*+u_j)s_0^*$, all retained. The same calculation gives the contrast $p\,e^{b(U+V_0)}$, larger than (16) by $e^{2t(X-U)}$. Channel dependence belongs to the product of the letters. The elimination has to reproduce the part carried by the shell, and it does not create the sensitivity.
4. **Neutral letters.** C1 gives the same formula with all charges trivial.
5. **Cost-free charges.** C2 gives the same numbers when the charges have no energy.
6. **Iteration.** See C3. There are three regimes.

| Sources and times | Channel contrast from the last shell $2L\le\lvert r\rvert<4L$ |
|---|---|
| Letters (14) built at $L_0$ and kept, fixed $t,b$ | Zero for every integer $L\ge L_0+1$, since all slots are then retained |
| Letters rebuilt at each $L$, fixed $t,b$ | $p\,e^{-8\pi Lt+4\pi b}\to0$ |
| Letters rebuilt at each $L$, fixed integer times $t_1=Lt$, $b_1=Lb$ | $p\,e^{-8\pi t_1+4\pi b_1/L}\to p\,e^{-8\pi t_1}$ |

The step (8) keeps the angular profile of a source. Only the first row follows one source through the iteration. In the limit record a given word (14) responds to exactly one shell, and all higher shells give it scalars. The third row changes the source with the cutoff. It shows that such a test exists at every $L$, and it is not a flow.

I found no counterexample to any stated output.

## Answers for the coordinator

**Is it a genuine effect of shell elimination?** Yes, for this word. The operator at $L$ cannot be computed from the retained parts of the letters, and the omitted term depends on the measured channel.

**Does noninvertible fusion affect the dynamics?** Only through the marks. The transfer in the identity seam is $e^{-bE}$ with $E$ a sum of number operators. It commutes with all of $U(D)$ acting on flavour, and it conserves every occupation. No term coupling modes is generated, and nothing is shown about unmarked propagation beyond PR150.2. Whether this meets the assignment "affects the marked dynamics" is a decision for the owner. The accurate wording is *a channel-dependent return of products of marks in a free bulk*.

**What of the general target?** The input is $\operatorname{Rep}G$ with its fibre functor, and the proof uses vectors $e_i$ and integer $p$. No statement covers a category without a fibre functor, in particular half-$E_8$. A formula with $d_\tau$ in place of $p$ is a guess. There is no mechanism forcing criticality, no interacting fixed point, no finite-range generator and no PR0 or PR1 condition. [PR69](../../../reconstruction/group-theoretical.md) already gives these inputs a fixed interaction.

**Suggested register scope.** "PR150.7. In the fixed record of PR150.6 for $\operatorname{Rep}G$, $G$ finite nonabelian, a product of two charged letters has a return from one eliminated shell that depends on the measured fusion channel. The letters are chosen after the cutoff and couple to the shell by construction. The bulk is free. The formula alone does not distinguish fusion from flavour multiplicity, and the effect vanishes at late scales for fixed sources and aspects." Status should follow the review of PR150.4–6. The last sentence cites C1–C3 and needs their separate check.

## Requested clarifications

None changes a proof.

1. **R1, quantifiers.** Write "for every integer $L\ge1$ there are letters, depending on $L$". Add the first two rows of the table above or an equivalent sentence.
2. **R2, the final channel.** Say that $c$ is the charge at the time of the probe, and that the unit label refers to the closed word.
3. **R3, proportionality.** The sentence "In particular the retained operators are not proportional" is true. It also holds with the shell in its vacuum, because the retained pair carries charge $c$. Attribute only the $P_j$ ratio to the shell.
4. **R4, §2.** Remove (16) from the sentence on a cost-free tensor factor. PR150.2 alone excludes such a factor, by the seam offsets and by the simple joint ground, which gives every nontrivial electric charge a positive lowest energy. Also, (16) uses only the identity seam. The nontrivial grades and the twisted propagation play no part in it.
5. **R5, the interval.** Say that the proper interval depends on $L,t,b,p$ and may have to be almost the whole circle. No statement is made for a prescribed short interval, where retained modes also contract.
6. **Editorial.** The guide `README.md` linked in the header is missing.

## Proposed additions

*Proposed by Claude Opus 5.6. They need a check by another model. The acceptance of PR150.7 does not use them. The limits 1–3 in the verdict and R4 do.*

### C1. Neutral letters give the same formula

**Inputs.** The fixed record (13) of PR150.6 for a finite nonabelian $G$. An integer $L\ge1$ and $t,b$ as in PR150.7. Unit vectors $f_1\in V$ and $f_2\in\bar V$ fixed by $G$. For $i=1,2$ let $u_i^*,v_i^*,x_i^*,y_i^*$ create $f_i$ in the branch $\varepsilon=+$ at $r=\frac12,\frac32,2L+\frac12,2L+\frac32$. Let $r_0^*,s_0^*$ create $f_1$ in the branch $\varepsilon=-$ at $r=-\frac12,-\frac32$. Define $A_i,B_j$ by (14). For a unit vector $C=(C_{ji})\in\mathbb C^2\otimes\mathbb C^2$ let $M_C(j)$ be the traces from (15) with the single column $C$ and $d_c=1$. Let $K$ and the frequencies be as in PR150.7.

**Output.**
$$
 M_C(0)=Ke^{-2tX}\big(|\operatorname{tr}C|^2+e^{-b(X+Y_0)}\big),\qquad
 M_C(2)=Ke^{-2tU-b(U+V_0)} .
$$
The orthogonal columns $1/\sqrt2$ and $\operatorname{diag}(1,-1)/\sqrt2$ differ in the ratio $M(0)/M(2)$ by $2e^{-2t(X-U)+b(U+V_0)}$, which is (16) with $p=2$. Every letter and every state in the word is $G$-invariant of grade one.

**⟨1⟩1.** The ten slots are mutually orthogonal, empty in the reference and have the frequencies of PR150.7. The first six with $|r|<2L$ are retained, namely $u_i,v_i,r_0,s_0$, and the $x_i,y_i$ lie in $\mathcal S$.

**Proof.** Any two differ in the copy, in $\varepsilon$ or in $r$. All have $\varepsilon r>0$, so they are empty by PR150.2. The frequency is $2\pi|r|$ by (3) with $\alpha=0$.

**⟨1⟩2.** The letters are limiting sources and the words are $G$-invariant.

**Proof.** They are even polynomials in fields (9) with exponential profiles, so PR150.5 ⟨1⟩1 applies. The vectors $f_i$ are fixed by $G$. The reference in the identity seam is invariant by PR150.2 ⟨1⟩4.

**⟨1⟩3.** The two formulas hold.

**Proof.** After $A_i$ and time $t$ the state is $e^{-t(U+R_0)}u_i^*r_0^*\Omega+e^{-t(X+R_0)}x_i^*r_0^*\Omega$. Outcome two arises only from $v_j^*$ on the first term. These vectors are orthonormal in $(j,i)$ and $\sum|C_{ji}|^2=1$. Outcome zero arises only from $y_j^*$ on the second term, with squared norm one after summing, and from $x_j$ on the second term, with amplitude $-\sum_iC_{ii}$. The last two are orthogonal. Multiply by the heat weights over $b$.

**⟨1⟩QED.** Use ⟨1⟩3 with $\operatorname{tr}C=\sqrt2$ and $\operatorname{tr}C=0$, and ⟨1⟩2 for the charges.

**Consequence.** (16) is an identity about flavour indices. In PR150.7 the total charge reads the column. Here no charge measurement separates the two columns. That is the entire role of noninvertible fusion in the test.

### C2. A cost-free charge factor gives the same numbers

**Inputs.** $\tau$, the columns $C^\mu$, the frequencies, $K$ and $t,b>0$ of PR150.7. The Fock space $\mathcal H_0$ of six fermion modes $\hat u,\hat v,\hat x,\hat y,r_0,s_0$ with vacuum $\Omega_0$ and energy $E_0=U\hat u^*\hat u+V_0\hat v^*\hat v+X\hat x^*\hat x+Y_0\hat y^*\hat y+R_0r_0^*r_0+S_0s_0^*s_0$. The full Fock space $\mathfrak F=\bigoplus_{k\ge0}(\tau\oplus\bar\tau)^{\otimes k}$ with vacuum $\omega$, the unitary action of $G$ by tensor powers and left creation operators with $\ell(f)^*\ell(g)=\langle f,g\rangle1$. The energy $E_0\otimes1$ on $\mathcal H_0\otimes\mathfrak F$, with $G$ acting on $\mathfrak F$ only. The letters
$$
 A_i=(\hat u^*+\hat x^*)r_0^*\otimes\ell(e_i),\qquad
 B_j=(\hat v^*+\hat y^*)s_0^*\otimes\ell(\bar e_j)+\hat x\,s_0^*\otimes\ell(e_j)^* .
$$
Probes $P_j$ counting $\hat u,\hat v$, and the partial trace over $\hat x,\hat y$.

**Output.** $A_i$ and $B_j$ are multiplets of type $\tau$ and $\bar\tau$. The traces from (15) on $\Omega_0\otimes\omega$ are exactly (17), although every charge has zero energy.

**⟨1⟩1.** The covariance holds.

**Proof.** $\ell(e_i)$ transforms as $e_i$ and $\ell(e_j)^*$ as $\bar e_j$, by unitarity of the action.

**⟨1⟩2.** For each column
$$
 \begin{aligned}
 W_\mu(\Omega_0\otimes\omega)={}&(\hat v^*+\hat y^*)s_0^*
 \big(e^{-t(U+R_0)}\hat u^*+e^{-t(X+R_0)}\hat x^*\big)r_0^*\Omega_0\otimes\sum_{ji}C^\mu_{ji}\,\bar e_j\otimes e_i\\
 &-e^{-t(X+R_0)}\Big(\sum_iC^\mu_{ii}\Big)s_0^*r_0^*\Omega_0\otimes\omega .
 \end{aligned}
$$

**Proof.** Use $\ell(\bar e_j)\ell(e_i)\omega=\bar e_j\otimes e_i$, $\ell(e_j)^*\ell(e_i)\omega=\delta_{ji}\omega$, $\hat x\hat u^*r_0^*\Omega_0=0$ and the anticommutation of $\hat x$ with $s_0^*$.

**⟨1⟩QED.** The column has norm one and $|\sum_iC^\mu_{ii}|^2=p\,1_{\{c=1\}}$ by PR150.7 ⟨1⟩1. The heat weights of $E_0$ over $b$ give (17). Since $E_0\otimes1$ is the identity on $\mathfrak F$, all vectors $\Omega_0\otimes\zeta$ have energy zero.

**Consequence.** (16) is compatible with charges that never enter the energy. This model has an infinitely degenerate ground space. PR150.2 excludes that by its simple joint ground, without (16).

### C3. Fixed sources stop responding to the last shell

**Inputs.** The space $\mathcal K$, $\Pi$ and $E$ of PR150.6. The projection $p_L$ onto the flip patterns with no flip in $\{2L\le|r|<4L\}$, for integers $L\ge1$. For (a), fixed limiting sources $X_1,\dots,X_k$ of PR150.5, fixed aspects $\beta_0,\dots,\beta_k\ge0$ with positive sum and fixed probes $B_0,\dots,B_k\in\mathcal P_{L_1}$ extended by the identity. Let $Z$ be the ordered word in the factors $e^{-\beta_iE}(B_i\otimes1)$ and $X_i$ on $\Pi\mathcal K$. Let $Z_L$ be the same word with each $X_i$ replaced by $p_LX_ip_L$. For (b), the letters (14) built at $L_0$, any $t,b\ge0$ and the word (15) before its partial trace.

**Output.** (a) $\|Z_L-Z\|_1\to0$ as $L\to\infty$. (b) For every integer $L\ge L_0+1$ the insertion of $p_L$ beside the letters leaves the word unchanged.

**⟨1⟩1.** $p_L\to1$ strongly, with norm one, and $p_L$ commutes with $\Pi$ and $E$.

**Proof.** All three operators are diagonal in the flip patterns within each seam. A finite pattern has no flip above some index, and such patterns span a dense space.

**⟨1⟩2.** (a) holds.

**Proof.** Every factor of $Z_L$ and its adjoint converges strongly to the factor of $Z$, with uniform bounds. At least one factor $e^{-\beta_iE}$ is trace class and does not depend on $L$. The product argument of PR150.6 ⟨1⟩3 ⟨2⟩2 gives trace-norm convergence.

**⟨1⟩3.** (b) holds.

**Proof.** From $\Omega$ the letters create flips only at $|r|\le2L_0+\frac32$. The heats and the probes $P_j$ are diagonal in patterns. Every vector in the word therefore has no flip with $|r|\ge2L_0+2$. Since $2L\ge2L_0+2$, $p_L$ acts as the identity on each of them.

**⟨1⟩QED.** Steps ⟨1⟩2 and ⟨1⟩3 are the two claims.

**Scope.** (a) fixes the probes. A probe that moves with $L$ towards the cutoff is not covered. For the letters (14) rebuilt at each $L$, use (16) directly.

## Omissions

PR150.4–6 were read for their interface and were not refereed. The table of dependence says which of their steps matter. PR149 and the conformality of $D_*$ were not considered. No numerics, scripts or tests were run, and no other file was edited.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026. PR150.7 is accepted at the channel hash above, conditional on PR150.4–6 at the return hash above, in the scope of this report. C1–C3 are proposed and unchecked. Any later change to the study needs a new check.
