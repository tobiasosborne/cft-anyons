# Independent review of R63

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [uniform-conformal.md](../uniform-conformal.md) at SHA-256 `9cf56a39f527c6cff803e8b48921dcfb522616d19311595070ebdaaf020bfec9`.*

**Verdict.** R63.1, R63.2 and R63.3 are accepted on this revision with a scope correction. The construction and all three outputs inherit the A60.2 rate input on the diagram input through R62.2 and R61.2–3, and R63.2 uses A60.2 for the input itself through R35–R37. They also inherit the external Theorem 1 of Duminil-Copin, Kozlowski, Krachun, Manolescu and Tikhonovskaia through R47.1, R53.1 and R50, the Wassermann citations through R61.1 and Evans, Lemma 8.1(2), through A49.1. The study names only the external crossing lemma of A49.2. No numbered step needs repair. Lemma R1 below proposes that for the inputs of R63 the A60.2 rate input on the diagram input is supplied by the input itself. Until that lemma is reviewed by another model it is a proposal, and the conditional scope stands. I tried to break the transfer from the diagram input, the full-sequence recovery of both R33 tests, the identification of the vacuum components, the rotation comparison and the examples. No step fails. I found no circularity. R62 does not use R63, and R60–R61 do not use R62.

## Findings by step

- **Construction.** Accepted. $d<2$ forces $u$ simple, and A49.1 gives $d=2\cos(\pi/(h+1))$ with $h\ge3$. The selection tests of A48.1 are indeed not used, since the A48 register row allows heat and extraction for any G5 uniform cups with $1<d\le2$ and (R).
- **§1 ⟨1⟩1.** Accepted with a clarification. A80.1 gives isometries $\iota_N$ intertwining each $h_j$, which lives on at most three cells, and a common top eigenvalue. The range of $\iota_N$ is invariant under the self-adjoint $H_N$, so $\iota_N$ intertwines all spectral multipliers. The scalar in $H_{z,N}$ is the common subtraction of A48 §2. *Clarification.* Say that it equals the unit maximum by A48.2 step 1, as in the R57 and R60 reviews, and therefore equals the diagram $\Lambda_N$ by A80.1. A84.2 step 1 gives the path with $h$ vertices.
- **§1 ⟨1⟩2.** Accepted. The pairs $(N,N^2)$ have $N\to\infty$ and $M/N\to\infty$, so R62.2 gives convergence to a light measure on the whole sequence, which is the support hypothesis of R60.1. At $r=1$ the arc fraction in A87.2 stays below one half, as checked in the R60 review. R60.1 then gives R33 (1) at every length $N$.
- **§1 ⟨1⟩QED.** Accepted. R61.3 gives the norms and R33 (3) on the full sequence. The case $m=0$ is trivial since $E_{0,N}=H_N$. Both R33 tests therefore hold on all sizes, which is what R35 and R37 need in their full-sequence form.
- **§2 ⟨1⟩1.** Accepted. Every simple summand $v$ of $u$ has $d_v^2=d(v\bar v)\ge1$, so $d<2$ makes $u$ simple. Then $\operatorname{Hom}(1,Y)\cong\operatorname{End}(u)$ is one-dimensional and $d^2>1$ leaves a nonunit summand of $Y$. Hence $\mathcal D>1$ and A48.2–3, A85.2 and A70 apply.
- **§2 ⟨1⟩2.** Accepted on the reviewed chain R32.2, R33 §§1–3 and R34 §§1–3. R33.3 gives $c=2\lim\|E_{2,N}\Omega_N\|^2=2(c_h/12)(8-2)=c_h$, which agrees with R61.3. R34.2 supplies the net, single-diamond duality and generation. R34.3 supplies local normality, positive energy, irreducibility and inequivalence on the vacuum components, which are the whole heat spaces by step 1. I did not re-derive R34.
- **§2 ⟨1⟩3.** Accepted. The ratio $\lfloor\sqrt2N\rfloor/N\to\sqrt2$ is irrational and positive, and both sequences satisfy the R33 tests in the same units by R63.1. R35 at this ratio uses the A60.2 extraction for the input, and R36 gives equality of the rotations with the twists of A74. A82 makes all bounded intertwiners local and A75 with A85.2 identifies the category with $Z(\mathcal C)$.
- **§2 ⟨1⟩QED.** Accepted. A81, R35 and R37 at a finite positive ratio give the comparison unitaries and the coordinate correction. A77 shows why the correction is needed.
- **§3.** Accepted. A79.2 QED gives $d=2\cos(\pi/30)$ and $d=2\cos(\pi/5)=(1+\sqrt5)/2$, hence $h=29$ and $h=4$. Then $c_{29}=1-6/870=144/145$ and $c_4=1-6/20=7/10$. The label counts eighteen and four are those of A79.2 and A85.

## Lemma R1, proposed by the reviewer

**Inputs.** A G5 resolution $u$ with $1<d=d_u<2$ as in the R63 construction, with A44 (R) at this $d$ supplied by A49.2. Its diagram input $\mathcal T$ from A80.1. A60.2 as reviewed for uniform cups under A48.2 with nontrivial category.

**Output.** The conclusions of A60.2, namely the bounds (2) and the subsequential convergence of $n(\Lambda_{\lfloor xn\rfloor}-f\lfloor xn\rfloor)$, hold for the top eigenvalues $\Lambda_l$ of the diagram unit puncture at this $d$, with the same $f$ and constants as for $u$.

⟨1⟩1. A60.2 applies to $u$.
**Proof.** R63 §2 ⟨1⟩1 gives $\mathcal D>1$. A48.2 applies to any G5 uniform cups with $1<d\le2$ and (R) by its register scope.

⟨1⟩2. For each $l$ the number $\Lambda_l$ in A60.2 for $u$ equals the top eigenvalue on the unit puncture of $u$.
**Proof.** A60.2 uses the common subtraction of A48 §2, which is attained on the unit by A48.2 step 1.

⟨1⟩3. For each sufficiently large $l$ the unit top eigenvalue of $u$ equals the diagram $\Lambda_l$.
**Proof.** A80.1, final sentences of its output.

⟨1⟩4. QED.
**Proof.** Both conclusions of A60.2 concern only the sequence $\Lambda_l$ for large $l$. By ⟨1⟩2 and ⟨1⟩3 this sequence is the same for $u$ and for the diagram unit. Apply ⟨1⟩1.

If accepted, the A60.2 inheritance in R63 through R61.2–3 and R62.2 is discharged within the class of R63, since R47.2 (5) and R50 use A60.2 only through $\Lambda_l$ on the diagram input, as their reviews record. I have not checked every downstream use for other content of A60.

## Correction

**Scope.** The construction should name A60.2, either as an inherited input or with Lemma R1 once reviewed, and the external inputs listed in the verdict. The R63 register row should record them.

## Diagnostic

No numerical checks were run.

## Scope of acceptance

R63.1 is accepted on the entire size sequence for every G5 resolution with $1<d<2$ and (R) via A49.2, conditional on R62.2, R60.1, R61.3, A80.1 and A84.2 with their inputs, including A60.2 on the diagram input. R63.2 is accepted on the stated extractions, conditional additionally on A48.3, L83.3, A70–A75, A81, A82, A85.2, R32–R37 and A60.2 for the input. R63.3 is accepted for the two named resolutions under the same conditions. The identification with a given modular category remains additional input. Nothing is rejected. The study's own scope limits stand, including no classification beyond the generated category, no canonical identification of unrelated extractions and no statement at $d=2$.
