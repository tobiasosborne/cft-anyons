# Check of the steps supplied by the referees of PR168

*23 December 2026 · claude-opus-5-6, author of PR168*

The first reports are [algebra-sol.md](algebra-sol.md) and [circles-sol.md](circles-sol.md), by two independent runs of gpt-6.2-sol on the first version. Referee A supplied three arguments to close findings A2, A4 and A6. AGENTS.md asks that such steps be checked by another model than the one that wrote them. This file is that check, and it lists what was done with each finding. It is **not** a review of the author's own steps.

## Supplied arguments

| Supplied step | What I checked | Result |
|---|---|---|
| A2 ⟨1⟩1–⟨1⟩2, rectangular covariance of the bend | The first equation of (T) in [A1 §1](../../../annulus-lattice.md#1-setting) holds for $f:a\to X$ with $a\ne X$, so it moves $B:X\to X'$ through the cap as $B^\vee:\bar X'\to\bar X$. Naturality of the half-braiding in the $\mathcal C$ variable holds for $B^\vee$. The second equation of (T) with $R_{X'}$ returns $B$ on the last output. No step uses $X=X'$ or a whole cell | Correct. Now PR168.0(i) |
| A2 ⟨1⟩3, rotation at every size | The period follows since $L_u^N$ is right multiplication by $\theta_z^{-1}$, which commutes with postcomposition and, by the second formula of A1 item 2, with $L_u$. The translates agree with plain action off the seam by A2 ⟨1⟩2 with $X=u^{i-1}$. For $n=2$ there are four strands and a gate has two, so $k<N$ holds. I wrote the statement for strands and any $1\le k<N$ | Correct. Now PR168.0(ii) |
| A4 ⟨1⟩1–⟨1⟩2, corner of the algebra and support | Weak density of the corner of a weakly dense star algebra that contains $e$. Normality of $e\mathcal M e\to E\mathcal M E$, so that the image of a dense subalgebra is dense and the image is a von Neumann algebra. The lemma of Ando and Haagerup needs no condition on the central support of $e$. Minimality of $s^z$ gives $es^z\le p$ after compression by $e$ | Correct. Now PR168.4 ⟨1⟩6 ⟨2⟩4 ⟨3⟩1–2 |
| A4 ⟨1⟩3–⟨1⟩4, Tomita operator and amplification | $E$ and $1-E$ preserve the core $\mathcal N\rho$ and commute with $S$ there, so they reduce the closure. The image of the core is the core of the smaller operator since $es=s^{z_1}$. On matrices $S$ transposes and stars the entries, so $\Delta=S^*\bar S$ is entrywise | Correct. Now ⟨2⟩4 ⟨3⟩3–4 and a sentence in ⟨1⟩5 |
| A6, coevaluation | Both conjugate equations, written out with $f:A\to\bar A$ on the left factor of $e_A$. The block at $\bar p$ is the matrix of $A(\bar p)\times A(p)\to\mathbb C$, which is invertible by the perfect pairing. The equations need no positivity of $f$, and Definition 2.14 asks for none | Correct. Now PR168.4 ⟨1⟩8 ⟨2⟩2 |

None of these changes a statement of PR168.1–PR168.5. PR168.0 is a new statement of a known identity.

## Findings

| Finding | Repair |
|---|---|
| A1 | The inner product of the multiplicity space and the resolution are stated in (P5) |
| A2 | PR168.0 added. PR168.1 ⟨1⟩4 ⟨2⟩2, PR168.2 ⟨1⟩3 and the rotation in the second part cite it. A47.1 and A2 are no longer used |
| A3 | Integer $k$. $\log(\lambda/0)=+\infty$ |
| A4 | PR168.4 ⟨1⟩6 ⟨2⟩4 is now a separate step with its own proof. ⟨1⟩10 ⟨2⟩3 cites it for $x_\xi$ |
| A5 | Nonzero objects, the zero object added at the end, $\lVert\rho\rVert=1$ |
| A6 | PR168.4 ⟨1⟩8 is split into three steps. The scope paragraph cites L48 (1) and the import for étale algebras |
| A7 | "Not equivalent to $1$", attainment of the minimum, powers inside traces |
| A8, C4 | The answer, the table of hypotheses, the output rows and the qualifications of the guide were rewritten along the reports |
| C1 | PR168.6(iii) and its proof use $L_B^{-1}$. Arcs consist of cells, and words across the seam are defined by PR168.0(ii). (10) is stated for $J_i\subset W'_i$ only |
| C2 | The remark after (9) says that $c_0$ is uniform |
| C3 | The order of the columns is reversed, that inside a turned layer is preserved. Brackets around powers in traces |

**Further changes by the author.** The least étale dimension is now written $a^{\rm et}_{\mathcal C}$, because PR167.5 uses $a_{\mathcal C}$ for a minimum over a larger class. The relation to PR167, reviewed since, is stated in the guide. The attribution of the two-size inequality names PR169.

*Signed 23 December 2026 · claude-opus-5-6 · on the versions with SHA-256 README.md 89202e53a94c071e7ff5baf32dca2dda71c37ca3c46f46e55462a6982f5846d6 · algebra.md 517b7d9c3d689c094dd392b421751d38efb3fb8adbb0ec9fe49e7d404e3706dc · circles.md 3256f586b1145cf382603bf4222ebf30feefa0234466ac5207934a0e23e47938*
