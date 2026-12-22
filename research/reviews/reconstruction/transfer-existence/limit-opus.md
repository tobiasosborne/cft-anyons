# Independent referee report on PR148.4–5

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the convergence module](../../../reconstruction/transfer-existence/limit.md), lines 1–141, at SHA-256
`978d26be0979835307f397393d843788f66aa90496f26d00ca9038d459133806`. The verdicts apply to those bytes only.

The inputs are PR148.1–3 in [the blocking module](../../../reconstruction/transfer-existence/blocking.md). I read it in full at `1c73da4b0ba2483c63913bea6af30f654afa72970379ea4668123ca91e9504e5`, and read §1 and the changed parts of §3 again at `b66e5017a514d92206554d1c17b3f0a0354a2c6020ddd149412579ba6a2ab8bc`. Equations (1)–(11) and the step numbers used here agree in both. Its [separate review](blocking-opus.md) governs PR148.1–3.

## Verdict by output

| Output | Verdict |
|---|---|
| PR148.4, limits (12) and heat bound (13) | **Accepted.** All constants were rederived, including $C=\pi/6$ and the uniformity in the shapes. |
| PR148.5, fixed record (14), exact return (4), compactness, uniqueness and attraction | **Accepted** on the closed set named in the statement. That set is $\{D^{\lambda,N}\}\cup\{D_*\}$ at the supplied stiffness $\kappa=d/(2\pi)$ and the supplied bulk subtraction. |
| PR148.5, positivity and time reflection positivity | **Accepted.** |
| PR148.5, turn and "spatial reading" | **Accepted in a narrower wording (P1).** The marked statement is the scalar identity (10) and the existence of the turned limits. No operator reflection positivity for turned marks is proved. |
| PR148.5, recovery of the full semigroup, letters and products | **Accepted with a small supplement (S1).** Step ⟨1⟩7 uses the ground oscillators of (12) to embed the retained spaces. S1 shows that the record itself supplies these embeddings. |

No counterexample was found and no finding blocks the author. P1 is a required change of wording. The other repairs state the scope.

## Answers to the assigned questions

**Is the space of rules defined without a solution?** Yes. The type of a record in PR148.1 uses the lift variables, the Fourier cutoff $m<L/2$, words, letters and bounded probes. It contains no $\kappa$, $\lambda$, energy or ground state. The map (4) is defined on all such records. The seed rules at $N=1$ are finite Gaussian integrals. $\mathcal H$ is used in the proof and does not enter the record type or the map.

**Is the return exact at the same cutoff?** Yes, on the family over all circumferences. $D^{\lambda,N}_L$ and $(D_*)_L$ act on the same $\mathcal K_L$, and (14) solves (4) identically for every $s$.

**Is the subtraction common?** Yes. $C_n$ in PR148.4 ⟨1⟩2 is one number for all $(w,p)$, all letters and all probes. The finite remainder $C$ is computed and not removed.

**Do all marked records converge honestly?** Yes, pointwise in the record. Fix $L$, the intervals, the letters and the probes. The full word on $\mathcal H$ converges in trace norm *before* any partial trace, uniformly in the shapes. No weight can escape into the discarded modes.

**Full marked family or a single slice?** The result covers the full marked family. A single $L$ has no return map of its own, since $(\mathscr R_sD)_L$ reads $D_{sL}$. The outputs at one $L$ do not multiply. Step ⟨1⟩7 recovers the products by letting $L\to\infty$ with the whole word formed first.

## PR148.4, step by step

| Step | Check |
|---|---|
| ⟨1⟩1 | **Correct.** Since $\lambda\le d_m\le1$, $\sqrt\lambda\,s_m\le z_m\le s_m$, and $z_m\le\sqrt\lambda$. For $1\le m\le n/2$ this gives $4\kappa\sqrt\ell\,m\le A_{n,m}\le2\pi\kappa m$ and $4\sqrt\ell\,m\le2n\operatorname{artanh}z_m\le c_2m$, Nyquist included. At fixed $m$, $nz_m\to\pi m$ uniformly. The speed is one for every shape because the two difference terms in (5) have equal coefficients. |
| ⟨1⟩2 | **Correct.** $l_\lambda$ extends smoothly to $[0,1]$ from either end, with uniform bounds because $d\ge\ell$ and the argument of the logarithm is at least $2\sqrt\ell$. The derivative of $\sqrt d$ vanishes at both ends, so $l_\lambda'(0)=-\pi$, $l_\lambda'(1)=\pi$. On one interval trapezoid minus integral is $(\tfrac14-\tfrac16)h^3l''$. The sum gives $C_n=n^2(\text{trapezoid}-\text{integral})\to2\pi/12=\pi/6$ with error $O(1/n)$. |
| ⟨1⟩3 | **Correct.** At $\kappa=d/(2\pi)$ the zero energies are $\pi(p^2+(dw)^2)/d$. The oscillator logarithm is $2\sum_j\frac1j\sum_m e^{-\beta c_1jm}$, which is the printed series. The gap is at least $\min(\pi/d,c_1)$. The lowest energy in a label is at most $2\pi d$ with the printed representatives. |
| ⟨1⟩QED | **Correct.** The weights are $\exp[-(t_n/n)(E_n-C_n)]$ since $\log\Lambda_n-nF_\lambda=C_n/n$. For $b>0$ the majorant is a constant times $\exp[-\tfrac b2(E_{\rm zero}+c_1\sum m\,k)]$, summable by (13). It also dominates the limit and the missing labels outside the range. At $b=0$ and in real time the convergence is only strong, as stated. |

## PR148.5, step by step

| Step | Check |
|---|---|
| ⟨1⟩1 | **Correct.** (3) gives a smooth periodic $H_g$. The two Gaussian expectations and the squared errors $2-2e^{-\sum u^2/4A}$, $2-2e^{-\sum Av^2/4}$ give the printed bounds. The products are strongly Cauchy on finitely excited vectors, with their inverses, so the limits are unitary. Integrality of $p_f$ and $\sigma\in d^{-1}\mathbb Z$ handle the zero variables. |
| ⟨1⟩2 ⟨2⟩1 | **Correct.** The coefficient of $2\pi w$ in (8) is $\sum_jx_j\int_{j/n}^{(j+1)/n}f$, on the unwrapped line. The residual shift of $q$ is the sample mean of $H_g$. Phases and translations scale by reciprocal factors $\sqrt{A_m/A_{n,m}}$ and its inverse. |
| ⟨1⟩2 ⟨2⟩2 | **Correct.** A $k$-th difference of cell averages or samples is $O_k(n^{-k})$, and $2\sin(\pi m/n)\ge4m/n$. The tails are $O(\sum m^{-2k-1})$ and $O(\sum m^{1-2k})$. Take $k\ge2$. In the common representation the scale factors turn $A_m$ back into $A_{n,m}$, so ⟨1⟩1 of PR148.4 applies. |
| ⟨1⟩2 ⟨2⟩QED | **Correct.** The phase and the shift converge separately with uniform bounds. The strong limit does not depend on $\lambda$, so uniformity in the shapes survives products. |
| ⟨1⟩3 | **Correct.** Probes become $R_nBR_n^*\otimes Q_n$. Here $R_n$ is a finite product of dilations tending strongly to one with its adjoint, and $Q_n$ is the range projection of the embedding on the discarded modes, which also tends strongly to one. One positive interval supplies the trace-class factor. The factors on its left converge strongly and those on its right converge strongly with adjoints. This is what the rank-one argument needs. |
| ⟨1⟩4 | **Correct.** Undoing $R_n$ preserves the trace-norm limit. In (4) the intervals satisfy $st_i/(sL)=t_i/L$, the scalar $C$ goes with $t_i/L$, and nested partial traces compose. |
| ⟨1⟩5 | **Correct.** The record space is a product of trace classes, hence Hausdorff. Joint continuity on $[\ell,u]^r\times(\{1/N\}\cup\{0\})$ holds because the convergence at each index is uniform in the shapes. The image $\mathcal S=\{D^{\lambda,N}\}\cup\{D_*\}$ is compact, contains the seeds and is invariant. Every invariant set containing the seeds contains all $D^{\lambda,N}$ by (9), and closure adds $D_*$. So $\mathcal S$ is the smallest one. For $s\ge2$, $\mathscr R_s^kD^{\lambda,N}=D^{\lambda,s^kN}\to D_*$, which gives uniqueness for each single $s$. |
| ⟨1⟩6 | **Correct for time, narrower for the turn.** Entries of a reflected matrix are record coordinates and the positive cone is closed. The $d^2\times d^2$ matrix in (10) is unitary, so the turned scalars converge. See P1. |
| ⟨1⟩7 ⟨2⟩1 | **Correct.** For matrix units on finitely occupied vectors the statement is an equality for large $L$. Contractivity gives the rest. |
| ⟨1⟩7 ⟨2⟩2 | **Correct.** Choose $t_i(L)=0$ when the interval vanishes, or use strong convergence there. |
| ⟨1⟩7 ⟨2⟩QED | **Correct.** $We^{-b(E-C)}$ and the injective heat with dense range determine $W$. Products of the recovered letters and real-time factors are then products of known bounded operators. |
| ⟨1⟩QED | **Correct.** (4) asks the same rule for a larger circumference and consults no finer theory. |

No external theorem is cited, and none is needed beyond elementary trace-class and Gaussian facts proved in place. The cross-references to PR148.1–3 name the correct results and steps.

## Attempts to falsify

1. **Weight lost to discarded modes.** Excluded, since the convergence is in trace norm on all of $\mathcal H$.
2. **A wrong finite scalar or speed.** The limit must satisfy (10) by itself. For one coordinate with no letters, $Z_{a,b}(\beta)=\eta(i\beta)^{-2}\sum_{x\in(a,b)+d\mathbb Z^2}e^{-\pi\beta|x|^2/d}$ with $C=\pi/6$ absorbed in $\eta$. Poisson summation and $\eta(i\beta)^{-2}=\beta\,\eta(i/\beta)^{-2}$ give (10) with $\beta\mapsto1/\beta$. Any other $C$ or oscillator speed fails. This is a consistency check and is not used in the proof.
3. **Parity and Nyquist.** For even $n$ one mode at $m=n/2$ is placed in half of a pair. It is always discarded or in the tail. Subsequences with odd and even $n$ have the same limit.
4. **Dying charges.** The letters converge to unitaries. They shift $dw$ by $d\sigma$ and $p$ by $p_f$ exactly at every $N$. All labels keep bounded lowest energy.
5. **A letter needing its own rescaling.** None is hidden. The profiles are smooth in the angle, so the exponentials are bounded without a multiplicative factor.
6. **Unsummed charge labels.** The trace over all of $\mathcal K_L$ is $\sum_{a,b}Z_{a,b}=d\,Z^{\rm turn}_{0,0}$, so it is not invariant under the turn. The turn holds for the vector of labels, as (10) says. Quote step ⟨1⟩6 in that sense.
7. **More fixed records.** The full record space has many, for example the zero record and every multiple of $D_*$. Uniqueness holds on $\mathcal S$ only, which is what the output says. See S2.
8. **Uniformity.** The convergence is pointwise. There is no uniformity as the total aspect tends to zero, as words lengthen, over all probes of norm one, or as $L\to\infty$. The text claims none, and step ⟨1⟩7 takes $N\to\infty$ first.

## Findings and repairs to the text

**P1 (required wording, lines 63 and 127).** "The corresponding spatial reading" and "either orientation" can be read as reflection positivity for turned marks. The proof gives less. Replace by the following. *The turned face has the same form, so the rule used with the other axis as time has the same positive limits. Without letters the turned traces are given by the same rule with the side lengths exchanged. The two vectors of labelled traces are related by (10), and equality label by label is not asserted. For letters placed at their given original time slices, possibly several, (10) and the scalar turned defect integrals pass to the limit. Neither a limiting operator for a turned defect nor its reflection positivity is asserted.* Say also that the limiting turned scalar is the limit of the actual finite defect integrals.

**P2 (supplement, lines 5 and 129–133).** Cite S1 for the claim that the comparison space is recovered from the solution.

**P3 (scope, output of PR148.5).** State that $\kappa$ and the bulk subtraction are supplied and that uniqueness is relative to them. S2 gives the exact statement. The attraction is proved for the listed seeds and their orbits. It is not proved for a neighbourhood in the record space.

**P4 (scope, line 141).** State the factorisation S3. It shows how far the Gaussian example tests the Wilsonian mechanism.

**P5 (editorial).** In the output of PR148.4 write $n\to\infty$ and say that uniformity in the shapes is for a given sequence $t_n$. In ⟨1⟩2 ⟨2⟩2 say that $k\ge2$ is used. The linked `README.md` and `conformal.md` were absent when I first read the module. Both exist now and were not reviewed here.

## Supplements

### S1. The record supplies its comparison space

**Inputs.** The fixed record $D_*$ of (14), the spaces (1), and for $L\le L'$ the splitting $\mathcal K_{L'}=\mathcal K_L\otimes F_{L,L'}$ of PR148.1, where $F_{L,L'}$ holds the pairs $L/2\le m<L'/2$. Put $h_L=(D_*)_L(1)$, the word with one unit interval and no marks.

**Output.** (a) $h_L$ has a simple top eigenvalue, with a unique unit eigenvector $\Omega_L\ge0$ almost everywhere. (b) There is a unique $\Omega_{L,L'}\in F_{L,L'}$ with $\Omega_{L'}=\Omega_L\otimes\Omega_{L,L'}$. The maps $j_{L',L}\varphi=\varphi\otimes\Omega_{L,L'}$ are isometries and compose. (c) Their direct limit is $\mathcal H$ with the embeddings $\iota_L$ of PR148.5 ⟨1⟩7 ⟨2⟩1.

**⟨1⟩1.** $h_L=c_Le^{-E_{<L}/L}$, where $0<c_L<\infty$ and $E_{<L}$ is the part of $E$ on the variables of $\mathcal K_L$.

**Proof.** By (12), $E=E_{<L}\otimes1+1\otimes E_{\ge L}$. Partial trace in (14) gives $c_L=e^{C/L}\prod_{m\ge L/2,\,m\ge1}(1-e^{-2\pi m/L})^{-2}$ for one coordinate. The product converges since $\sum_me^{-2\pi m/L}<\infty$.

**⟨1⟩2.** (a) holds. $\Omega_L$ is supported at $w=0$, is constant in $q$, and is the product of the normalised Gaussians of widths $2\pi\kappa m$, $1\le m<L/2$.

**Proof.** By (12), $E_{<L}\ge0$ and only the all-zero label has energy zero. A line has at most one nonnegative unit vector.

**⟨1⟩3.** (b) holds.

**Proof.** By ⟨1⟩2 take the product of Gaussians over $L/2\le m<L'/2$. Contracting with $\Omega_L$ shows uniqueness. For $L\le L'\le L''$ the index sets are disjoint and have the right union, so $\Omega_{L,L''}=\Omega_{L,L'}\otimes\Omega_{L',L''}$.

**⟨1⟩4. QED.** The map $\iota_L$ adds the grounds of all pairs $m\ge L/2$, so $\iota_{L'}j_{L',L}=\iota_L$ by ⟨1⟩2–3. The union of the ranges contains every finitely occupied basis vector and is dense in $\mathcal H$. This is (c). Only $D_*$ and the type (1) were used to define $j_{L',L}$.

### S2. What the return does not select

**Inputs.** One coordinate, $\lambda\in[\ell,u]$, $N\ge1$. Repeat the construction of PR148.2–3 with any $\kappa>0$ in place of $d/(2\pi)$ and with $F_\lambda+\epsilon$, $\epsilon\in\mathbb R$, in place of $F_\lambda$. Call the records $D^{\kappa,\epsilon,\lambda,N}$.

**Output.** (a) For $\epsilon=0$ and each $\kappa$, the closed set generated as in PR148.5 is compact, with a unique fixed record $D_*^\kappa$ given by (14) with this $\kappa$ in (12). If $\kappa\ne\kappa'$ then $D_*^\kappa\ne D_*^{\kappa'}$. (b) For $\epsilon\ne0$ and $s\ge2$, the trace norm of every unmarked coordinate of $\mathscr R_s^kD^{\kappa,\epsilon,\lambda,N}$ tends to $0$ if $\epsilon>0$ and to $\infty$ if $\epsilon<0$.

**⟨1⟩1.** In PR148.4–5, $\kappa$ enters only through $p^2/(2\kappa)+2\pi^2\kappa w^2$ and $A_{n,m}=2\kappa nz_m$.

**Proof.** In (6)–(8) the numbers $z_m$, $\Lambda_n$, $F_\lambda$ and the letters do not contain $\kappa$.

**⟨1⟩2.** The first sentence of (a) holds.

**Proof.** The quadratic form in ⟨1⟩1 is positive definite, and $4\kappa\sqrt\ell\,m\le A_{n,m}\le2\pi\kappa m$. These are the only facts on $\kappa$ used in PR148.4 ⟨1⟩1–QED and PR148.5 ⟨1⟩1–5, with constants now depending on $\kappa$. The proof of (9) in PR148.3 ⟨1⟩1 does not use the value of $\kappa$.

**⟨1⟩3.** The fixed records differ.

**Proof.** At $L=1$ let $\Pi_p\in\mathcal B(\mathcal K_1)$ project onto $w=0$ and momentum $p$. By (12) and (14), $\operatorname{Tr}(\Pi_1(D_*^\kappa)_1(1))/\operatorname{Tr}(\Pi_0(D_*^\kappa)_1(1))=e^{-1/(2\kappa)}$, which is strictly increasing in $\kappa$.

**⟨1⟩4.** With $T=\sum_it_i$, $D_L^{\kappa,\epsilon,\lambda,N}(\mathbf t;\mathbf W,\mathbf B)=e^{-\epsilon N^2LT}D_L^{\kappa,0,\lambda,N}(\mathbf t;\mathbf W,\mathbf B)$.

**Proof.** The word contains $NT$ rows of $n=NL$ squares, each row with the extra factor $e^{-\epsilon n}$.

**⟨1⟩5. QED.** (a) is ⟨1⟩2–3. For (b), $\mathscr R_s^k$ replaces $N$ by $s^kN$ by (9), whose proof allows the extra area factor. By (a) the records at $\epsilon=0$ converge to $D_*^\kappa$, whose unmarked coordinates are positive and nonzero. Apply ⟨1⟩4 with $LT>0$.

### S3. The retained and discarded parts factor

**Inputs.** Either $D^{\lambda,N}$ of PR148.3 or $D_*$ of (14). Fix $L$, a word with intervals $\mathbf t$, $\sum t_i>0$, letters $\mathbf W$ and probes $\mathbf B$ on $\mathcal K_L$.

**Output.** $D_L(\mathbf t;\mathbf W,\mathbf B)=c_L(\mathbf t;\mathbf W)\,w_L(\mathbf t;\mathbf W,\mathbf B)$. Here $w_L$ is the ordered word of the retained tensor factors of the heats and letters with the probes $B$. The number $c_L$ is the trace of the ordered word of the discarded tensor factors and does not depend on $\mathbf B$.

**⟨1⟩1.** Each heat factor is $a\otimes b$ for the splitting into retained and discarded variables.

**Proof.** The energies in (7) and (12) are sums over the zero variables and the separate modes. Assign the scalar to $a$.

**⟨1⟩2.** Each letter and its adjoint is $a\otimes b$ for the same splitting.

**Proof.** The phase in (8) is linear in the configuration and the shift is additive, so both are products over the zero variables and the separate modes. For $D_*$ the infinite product in PR148.5 ⟨1⟩1 is a strong limit in the discarded factor with the retained factor fixed.

**⟨1⟩3. QED.** By ⟨1⟩1–2 and $B\mapsto B\otimes1$ the word is $w_L\otimes v_L$, where $v_L$ is the discarded word. Both are trace class since $\sum t_i>0$. The partial trace is $\operatorname{Tr}(v_L)\,w_L$.

## Scope to carry forward

- **What is established.** For each nontrivial finite abelian $A$ with trivial associator there is an explicit rule on positive transfer data, with charged letters, that the step (4) reproduces exactly at the same cutoff. Every listed seed flows to it. All charges, products and the full positive-time semigroup are present in the limit.
- **How the iteration works.** By (9), $k$ steps on the seed $D^{\lambda,1}$ give $D^{\lambda,s^k}$, the rule on a lattice finer by $s^k$. The new content beyond a lattice limit is the return to fixed variables $\mathcal K_L$ with the closed traces and marks. Compactness here follows from explicit convergence. It is not an independent compactness argument that would transfer to other categories.
- **Genuine restrictions of the Gaussian lift.** These limit the class and are not errors.
  - The shift symmetry of the real lift excludes a mass term, and the absence of vortices excludes a potential for the dual variable. Massive and coexisting phases are kept out by the ansatz and not by an estimate.
  - The stiffness is a marginal parameter that the step never changes (S2a). One relevant number, the bulk scalar, is tuned to its exact value before the iteration (S2b).
  - By S3 elimination creates no coupling among retained variables and no operator-valued correction. It creates a scalar that depends on the sources and the total time. A category that needs interactions between modes would face a different problem at this point.
- **Not proved.** No statement for a general unitary fusion category or a nontrivial associator, no finite-dimensional site, no finite-range interaction, no local net and no PR1 condition. No stability of $D_*$ under perturbations outside the seed family. Conformality is claimed in another module and was not reviewed.
- **Dependence.** The verdicts use PR148.1–3 in the scope of their own review.

## Cross-check by a second model

[GPT-6.2 Sol](limit-sol.md) checked PR148.4–5 before opening this report and passed both outputs. It then checked S1–S3 and passed every step, and it agrees with all verdicts. Its signature pins the first edition of this report, SHA-256 `42ba18039b9d9e526ad93e25427281bfc260cdf16175bdd3e620112616121fb7`. The present edition adopts its two remarks. It restores the range projection $Q_n$ in the row for PR148.5 ⟨1⟩3 and sharpens the wording in P1. It also updates P5 and adds this section. The text of S1–S3 is unchanged.

## Omissions

PR148.6, the study's README and PR149 were not reviewed. No numerics, scripts or test suite were run. PR148.1–3 were read for their interfaces, and I rederived (6), (7), (9) and the Fourier inversion giving (10). I did not referee the split-edge integral of PR148.3 ⟨1⟩3 again.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for the exact limit file hash above. S1–S3 are the referee's own additions. They were checked by GPT-6.2 Sol as recorded above.
