# Referee report on PR153.1–4, the rectangular trace equations

*22 December 2026 · Referee Claude Opus 5.6 · Author of both sources GPT-6.3 Astra. Work by hand, without numerics.*

> **Curated copy.** The signed original has SHA-256 `d63b1de08f1a784f1223326dc43897c7cd82248a43f63deff9e8a3d866304809`. Its signature covers that text and the source hashes below. It covers neither this copy nor the [edited studies](../../../reconstruction/rectangular-traces/README.md). Verdicts, step checks and findings are unchanged. Section labels of the sources are replaced by the register labels, links are relative, and the supplementary lemmas R1–R3 of the original section 7 are moved to [their own study](../../../reconstruction/rectangular-traces/comparison.md). Every change is listed in the [edition record](edition.md#changes-in-the-reviews).

| Source read | SHA-256, verified before review | Parts refereed |
|---|---|---|
| First source | `6050cea6d511ea6aeadd8c03cc0c7091c0cf1106e3bf751775d96ec4be6049c3` | §§A, B, C, now [PR153.1–3](../../../reconstruction/rectangular-traces/grid.md) |
| Second source | `cc6dfbc52ba5f0572c0bd1db9a8a59ecc8a9c598c69318f4c3170eb03da1df7c` | §A, now [PR153.4](../../../reconstruction/rectangular-traces/integer.md) |

No other section of either source is covered by any verdict below.

## 1. Verdicts

| Output | Verdict | Kind of statement |
|---|---|---|
| PR153.1, positive lift | **Accept** | Proved for every nontrivial unitary fusion category, given the cited inputs. The choices ($k$, cone, decompositions) are not canonical. |
| PR153.2, finite rectangles | **Accept** | Proved for all $L,M\ge1$, with no limit. The Gaussian weights, the flux sum and the holonomies are supplied. |
| PR153.3, limit, vacuum and heat | **Accept** | Proved. The RT3 hypotheses are verified, so its conclusions hold here without further condition. |
| PR153.4, integer rectangular amplitudes | **Accept** | Proved for every nontrivial unitary fusion category, given the cited inputs. Existential in its integer thresholds. |
| PR149 RT3, as used by both | **Pass** at `0acee2bf…` | A reviewed implication. I rechecked its three steps. |

**There is no blocking finding.** I looked for a counterexample in the Galois action, the denominators, the signs, the coefficient tails, the orientation and the vacuum, and found none. No repair is essential. Section 6 lists corrections of wording and citation.

**What is established.** For every nontrivial unitary fusion category there are nonnegative self-adjoint $D_p$, $p\in\operatorname{Irr}Z(\mathcal C)$, with ordinary integer multiplicities, trace-class heat, a joint ground that is simple and in the unit puncture, and one $\kappa>0$ such that $\mathcal Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}$ satisfies $\mathcal Z(b)=S\mathcal Z(1/b)$ for **all** $b>0$. The two proposals prove this by different routes.

**What is not established by these sections.** Covariance under a shear, a rotation, a cone or common speed, spatial locality, marked words under the turn, an energy density, a finite-range interaction, stability of the rule, or any recovery of $\mathcal C$. Neither text claims these in the refereed parts. In particular this is not a spatially local CFT and does not touch PR0.

## 2. The categorical inputs, common to both

Write $\mathsf C$ for the matrix of A52.1 and $S=\mathsf C^{-1}$.

| Point challenged | Finding |
|---|---|
| Is $S$ the full turn, or only its unit column? | The full matrix. A78.1 gives $\mathsf C_{wy}=\mathcal D^{-1}d_w\chi_w(y)$, which is symmetric. DIL7a ⟨1⟩2 gives unitarity. So $S=\overline{\mathsf C}$ and $Se_1=\mathbf d/\mathcal D$, as in RT3. |
| $S^2=J_0$ | From $\chi_w(\bar y)=\overline{\chi_w(y)}$ and orthogonality of rows. Independently Ng–Schauenburg (1.12)–(1.13). |
| Orientation | Every vector used in either construction is fixed by $J_0$, and there $\overline Sv=SJ_0v=Sv$. Both orientations give the same equation. |
| Normalisation | $\mathcal D=\sum d_i^2$, not its root. This is the canonical normalisation of the centre, $s=\tilde s/\dim\mathcal C$. |
| PR153.1 (A1) | By A78 symmetry and (26), the $z_\sigma$ column of $\mathsf C$ is $\sigma(\mathbf d)/\sigma(\mathcal D)$. It is real, so it is also a column of $S$. Then $S\sigma(\mathbf d/\mathcal D)=\overline{\mathsf C}\,\mathsf C e_{z_\sigma}=e_{z_\sigma}$. The sign is safe because $\sigma(\mathcal D)=\sum\sigma(d_i)^2>0$. |
| PR153.4, $\sigma_u(S)=SG_u$ | Dong–Lin–Ng (4.4) is $\sigma(s)=G_\sigma s=sG_\sigma^{-1}$. With $G_u:=G_\sigma^{-1}$ the right rule and $G_uG_v=G_{uv}$ hold. $G_{-1}=S^{-1}\overline S=J_0$. It survives conjugation because the Galois group is abelian and $G_u$ is an integer matrix. |
| Generality | No integrality of $d_p$ or $\mathcal D$, no multiplicity-freeness, no braiding or fibre functor on $\mathcal C$, and no condition on the twist order is used. If all embeddings act trivially on the dimensions, the $z_a$ in PR153.1 all equal $1$. The ground stays simple because $\gamma_1>\gamma_a$ for $a\ne1$. |

**What is used of $\mathcal C$.** PR153.4 uses only a symmetric unitary $S$ with $S^2=J_0$, its signed Galois action and the positive unit column. PR153.2–3 use the dimension field, the Galois columns of $S$ and $N$. So the closed traces are blind to the difference between inputs with the same $S$, in particular Morita equivalent ones.

## 3. Step checks, PR153.4

"Second check" is a derivation different from the one in the text.

| Step | Finding |
|---|---|
| ⟨1⟩1/⟨2⟩1 | **Correct.** $SH(1/t)=(t^{-1}SA(1/t)+S^2A(t))/\vartheta_3(t)^2$, and $S^2A=A$ since $J_0$ commutes with all $G_n$ and fixes $u_j$. Holds for every $B$. |
| ⟨2⟩2 | **Correct.** The factors $t^{-1}\cdot B\sqrt t\cdot\frac12\cdot\sqrt t/(Nk_j)$ give $B/(2Nk_j)$. Pairing $n,-n$ uses $G_{-v}u_j=G_vu_j$. *Second check:* $SG_vu_j=\sigma_v(Su_j)$, so $(b_{jm})_p=\operatorname{Tr}_{\mathbb Q(\zeta_N)/\mathbb Q}\big(\zeta_N^m(Su_j)_p\big)$. This is visibly rational and periodic in $m$. No integrality of dimensions enters. |
| ⟨2⟩3 | **Correct.** All exponents are integral: $Ml^2/B^2$, $Mk_j^2n^2$, $Mm^2/(N^2k_j^2)$ and $MB^2(2l+1)^2/4$. The dual term starts at $B^2/4>k_r^2$. The terms $n\ge2$ start at $4K^2>(K+r)^2$, which is exactly $K>r$. The product formula shows $\vartheta_3$ has no zero in the disc. |
| ⟨2⟩4 | **Correct.** The two error ratios are at most $C e^{-\pi(4K^2-k_r^2)t}$ and $C e^{-\pi(2K+1)t}$ on $t\ge1/2$. |
| ⟨2⟩5 | **Correct.** On $[1,2]$ both arguments $t,1/t$ are at least $1/2$. For $t\ge2$ use $t-1/t\ge\frac34t$. $K$ is fixed before $B$, and the common denominator of the $b_{jm}$ does not depend on $K$ or $B$, so there is no circularity. |
| ⟨2⟩6 | **Correct.** $H(t)=(SH)(1/t)>0$ for $t<1$. |
| ⟨1⟩2 | **Correct.** Euler's identity turns $\prod(1+x^{2n})^{-8}$ into $\prod_{\rm odd}(1-x^{n})^8(1+x^n)^8$, and $16+8=24$. *Second check:* $\vartheta_2=2x^{1/4}(1+\dots)$, $\vartheta_3=1+2x+\dots$, $\vartheta_4=1-2x+\dots$ give $L=x^{-1}(1+24x+\dots)$. |
| ⟨1⟩3/⟨2⟩1 | **Correct.** Both numerator series are products of two Gaussian sums, hence $O(1/x)$. |
| ⟨2⟩2 | **Correct.** $\operatorname{Re}\,1/\sinh(x-i\phi)=\sinh x\cos\phi/(\sinh^2x+\sin^2\phi)$. For $x\le\lvert\phi\rvert\le\pi/2$ the second fraction is at most $(1+\pi^{-2})^{-1}$ times the first. So $c$ is positive and independent of $M,m$. |
| ⟨2⟩3 | **Correct.** $A_m=\pi^2mb/M^2-\pi^2K^2/M$, so $cm>C+\pi^2K^2/M$ is the condition needed. $C$ depends on $H$ only. In the centre all other terms carry at least one more power of $q'$, with $\lvert q'\rvert\le e^{-\pi^2/(2M^2x)}$. |
| ⟨2⟩4 | **Correct.** $A/z+nz-2A/x=A(z-x)^2/(x^2z)=-A\phi^2/(x^2z)$ exactly. *Second check:* the coefficient for $e^{A/z}$ is $\sqrt{A/n}\,I_1(2\sqrt{An})\sim A^{1/4}n^{-3/4}e^{2\sqrt{An}}/(2\sqrt\pi)$, which equals the stated prefactor. |
| ⟨2⟩5 | **Correct.** Signs cannot persist at large order because $Se_1>0$ entrywise. Finitely many labels give one threshold. |
| ⟨1⟩4/⟨2⟩1 | **Correct.** The tail coefficients are positive integers, so their sum diverges and dominates. Raising the truncation only adds positive terms on $(0,\infty)$. |
| ⟨2⟩2 | **Correct.** $\binom{l}{k-j}/\binom{N'}{k}=(k)_j(N'-k)_{d-j}/(N')_d$, also when an entry vanishes. This is Pólya's theorem in two variables. At $y=1$ the limit is $p_d>0$. |
| ⟨2⟩3, ⟨1⟩5 | **Correct.** The factor $(1+q)^{24\ell}$ comes from $n=1$ in $P_0(q)^\ell$. One $\ell$ serves all components. $a=a_m+\ell b>0$, $h_p=M(k_j^2-K^2)$ and $m(0)=e_1$. |

The order of choices is $K$, then $B$, then $M$, then $m$, then $\ell$. Each depends only on earlier ones.

## 4. Step checks, PR153.1–3

### A

| Step | Finding |
|---|---|
| Inputs | **Correct.** A real $u+v\zeta$ with $u,v\in R$ has $v=0$. $N/\mathcal D\in R$ is arranged by one integer denominator of $1/\mathcal D$. $R$ has a power basis, so traces are integral. $R$ is a full lattice in $\mathbb R^A$. |
| ⟨1⟩1/⟨2⟩1 | **Correct.** $\sum_{j\ge1}(2-\omega^j-\omega^{-j})x^{j-1}=(2-\omega-\omega^{-1})(1+x)/[(1-x)(1-(\omega+\omega^{-1})x+x^2)]$. *Second check:* direct expansion gives $2+2c$ at $m=1$ and $2+4c+4c^2$ at $m=2$, with $c=\cos(2\pi a/N)$, as the formula says. |
| ⟨2⟩2 | **Correct.** After removing periods, the sum of $j'$ distinct $N$th roots is largest for consecutive ones. At $j=3$ and $a\ne1$, a negative $1+2c$ has modulus at most one, against at least two at $a=1$. This uses $N\ge6$. |
| ⟨2⟩3–4 | **Correct.** The ratio tends to $\lambda_1/\lambda_a<1$. Since $a$ is odd and $N$ even, $\zeta^{2a}$ has order $N/2\ge3$. Every $m\ge1$ includes $j=2$ or $j=3$. $\rho$ does not depend on $k$. The bound $k$ comes from the $k$ products with one nontrivial factor, each at least one. |
| ⟨1⟩2/⟨2⟩1–2 | **Correct.** The support function estimate places the unit box inside the hull. Finite generation is Gordan's argument. No nonzero $b_i$ has $\sigma_1(b_i)=0$. |
| ⟨2⟩3–4 | **Correct.** The clearance is $\frac12(1-\rho(1+\epsilon))\sigma_1(b_i)$ in maximum norm. $\delta$ is chosen from the finite list before $k$, so all $m\ge1$ are covered at once by $\sigma_1(t_m)\ge k$. |
| ⟨1⟩3 | **Correct.** $B/\mathcal D=N^{k-1}(N/\mathcal D)(N/\lambda)^k$, and $N/\lambda$ is the product over $j\ne\pm1$. $\lambda_1<\lambda_a$ gives positivity. |
| ⟨1⟩4–5 | **Correct.** Real dimensions are invariant under duals, so $\sum_qN_{Xq}^pd_q=d_Xd_p$. The recursion closes from the right with $b_*=1$. |

### B

| Step | Finding |
|---|---|
| ⟨1⟩1 | **Correct**, from $S^2e_{z_a}=e_{z_a}$. |
| ⟨1⟩2 | **Correct.** $(NL/M)^{2k}(M/L)^{2k}=N^{2k}$. $\Theta$ has $4k$ coordinates, which is what the $k$ zero modes of $P$ require. |
| ⟨1⟩3 | **Correct**, including $r$ or $s$ equal to $1$ or $2$. $4\sin^2=2\cosh w-2$ and the twisted zero mode gives $\lambda_a$. |
| ⟨1⟩4 | **Correct.** The spatially twisted modes never vanish since $0<a/N<1/2$. |
| ⟨1⟩5 | **Correct.** The weight is $\Phi(B\prod t_{m_j})$ times powers of $x_j$. The sum over embeddings is taken at fixed occupations, so signed conjugates are combined before positivity is claimed. |
| ⟨1⟩6–7 | **Correct.** The transfer is diagonal with strictly positive weights, and does not involve $M$. Reflection positivity here is the Gram identity for one positive operator. It says nothing about space. |

At finite size $Z(L,M)$ is not a function of $M/L$. The exact finite identity is $Z(L,M)=SZ(M,L)$. RT3's (Turn) appears only in C, as the text says.

### C

| Step | Finding |
|---|---|
| ⟨1⟩1 | **Correct.** The boundary term at first order is $4\pi/(2\pi il)^2=-1/(\pi l^2)$, the next vanishes, and $\sum_{n\ne0}e^{2\pi in\alpha}/n^2=2\pi^2B_2(\alpha)$. |
| ⟨1⟩2 | **Correct.** Both branches have the same $f=2kN\overline\omega$. $\gamma_1-\gamma_H=2\pi k(N-1)(N-2)/(3N)>0$, and $\gamma_1-\gamma_a=2\pi k(a-1)(N-1-a)/N>0$ for $1<a<N/2$. |
| ⟨1⟩3 | **Correct.** The limits $2\pi N$ and $2\pi/N$ of the two mode costs and the uniform lower bound hold, including the endpoint residue $r/2$. |
| ⟨1⟩4 | **Correct.** The multiplicity bound uses (A5) at every occupation. $T^{\sigma_1}(x)^k\le(1-x)^{-4k}$. The majorant works for every $b\ge b_0$. |
| ⟨1⟩5 | **Correct.** Dominated convergence on one diagonal basis gives trace norm. No spectral weight escapes, and the vacuum vector is the same at all late sizes. |
| ⟨1⟩6 | **Correct.** The bulk factor $e^{fLM}$ is symmetric in $L,M$, so one subtraction serves both readings. Uniformity on compact $b$ covers irrational aspects. |
| ⟨1⟩7 | **Correct.** RT3 applies with $N_q=\delta_{q1}$ and $\mathcal D>1$. |

*Second check of (C1).* [Lemma R2](../../../reconstruction/rectangular-traces/comparison.md#2-r2-the-limiting-turn-without-a-grid) proves the limiting turn from the classical theta transformation, without any grid. It reproduces $\gamma_a$, $\gamma_H$, $N^{2k}$ and $\lambda_a^{-k}$.

## 5. Do the two solve the same constraint?

**Yes.** Both verify exactly the inputs of RT3, with the full matrix $S$ and at every real aspect. The solutions are different.

| | PR153.2–3 | PR153.4 |
|---|---|---|
| Origin | Gaussian determinants on grids with twisted seams, and a flux sum | Signed Galois lattice sum, then a scalar multiplier |
| Finite rectangles | An exact identity for all $L,M$ with a stated determinant rule | None stated |
| Spectrum | Also a common spacing (R3), but with empty levels. The first multiplicity in a sector can exceed one. | Common spacing, all levels occupied from the first onwards, first multiplicity one, first levels separating the duality orbits |
| Mechanism of positivity | Trace over embeddings at fixed occupations | Circle method for large orders, Pólya for the finite remainder |

**Neither is stronger as a statement that such trace data exist.**

- *From PR153.4 to rectangles.* [Lemma R3(i)](../../../reconstruction/rectangular-traces/comparison.md#4-r3-finite-rectangles-and-a-common-grading). Any solution of RT3's inputs gives exact finite rectangles, one transfer for each $L$ and an exact closed return. So PR153.2 adds an explicit rule, not solvability.
- *From PR153.3 to PR153.4.* Lemma R3(ii). The limit of PR153.3 has a common spacing $\pi/(3N)$. One multiplication by $R$ gives form (1) of PR153.4 with every level occupied. What PR153.3 does not give is first multiplicity one and the separation of orbits. Those are the genuine extra of PR153.4.
- *The cone.* [Lemma R1](../../../reconstruction/rectangular-traces/comparison.md#1-r1-positive-integers-without-the-cone). PR153.2 and PR153.3 need only (A5) and integrality. The cone and the objects $W$ matter only for later sections of that source, which are not part of this edition. Any nonnegative integer vector is the dimension vector of $\operatorname{Hom}_Z(p,W)$ for some $W$, so this realisation adds no constraint on closed traces.

**Reading.** Both solutions have the structure RT3 warns about. In PR153.3 the direct modes have scale $2\pi N$ and the turned ones $2\pi/N$. In PR153.4 the multiplier is $L(t/M)L(Mt)$. The turn exchanges reciprocal scales. The scalar conditions of RT3 are therefore satisfiable for every input and give no evidence for a cone or for locality.

> **Editor’s note, not part of the report.** The independent [check of R1–R3](comparison-sol.md) accepts the lemmas and narrows three phrases of this section. “Exact closed return” means common rescaling of both lengths at fixed aspect, with no spatial or marked return. “Form (1)” covers the grading, the turn and positivity from each first occupied level, and neither first multiplicity one in other sectors nor separated first levels. The simplification of PR153.2 excludes its specific tensor products (A4).

## 6. Findings, none blocking

1. **PR153.1, citation.** Standard dimensions equal Frobenius–Perron dimensions by L6 **§3, Item 1**, using ENO Lemma 8.3 and Proposition 8.12. The text cites L6 §2.
2. **PR153.2, wording.** "No energy levels, generator or dispersion are inputs" should be weakened. By (B5) the supplied costs (B1) determine $\omega$ exactly. They are the lattice Gaussian field with twisted seams. The mathematics is unaffected, but the rule must be described as supplied.
3. **PR153.4, wording.** The absence of a Hamiltonian is formal in the same way. The levels are placed by the choice of $k_j,B,M,m,\ell$. The Scope paragraph should say that the spectrum is designed.
4. **PR153.4, citation.** Add Ng–Schauenburg p. 8, (1.12)–(1.13), for $S^2=J_0$ with this normalisation, and Dong–Lin–Ng pp. 7–8 for the dual in their $\tilde s_{ij}$ and for $p^+=\dim\mathcal C$. These fix the orientation remark.
5. **PR153.1, scope sentence.** Say that B and C do not need the cone (R1), so that a reader can check them separately.
6. **PR153.4, links.** The relative links to `research/` need rebasing on integration.
7. **Both, for the register.** Record the output as "RT3's closed inputs are satisfiable for every nontrivial unitary fusion category". It should not be recorded as a conformal fixed point or a spatial return.

## 7. External sources, read at the source

| Source | What I verified | Applicability |
|---|---|---|
| [ENO, arXiv v11](https://arxiv.org/pdf/math/0203060#page=42) | Corollary 8.54, p. 42. Lemma 8.3, p. 30. Proposition 8.12, p. 32. | Any fusion category over $\mathbb C$, hence $\mathcal C$ and $Z(\mathcal C)$. |
| [Ng–Schauenburg, arXiv v3](https://arxiv.org/pdf/0806.2493#page=24) | (1.12)–(1.13), p. 8. (5.1), p. 20. Proposition 5.7, p. 24, with the order of the twist. | Any spherical fusion category. The unitary spherical structure is one. |
| [Dong–Lin–Ng, arXiv v7](https://arxiv.org/pdf/1201.6644#page=22) | §1.3–1.4, pp. 7–8. (4.2)–(4.6), pp. 21–22. Lemma 4.2 names the canonical normalisation used. | Any modular category, here the centre. The congruence property of $T$ is not used. |
| [Conrad's notes](https://math.stanford.edu/~conrad/121Page/handouts/cyclotomic.pdf#page=2) | Theorem 2.1, p. 2, via A49 §1. | All $N$. |
| [DLMF §20.5(i)](https://dlmf.nist.gov/20.5#i), [§20.7(viii)](https://dlmf.nist.gov/20.7#viii) | 20.5.1–4 with $q=e^{\pi i\tau}$, and 20.7.30. The latter is used only in R2. | $\operatorname{Im}\tau>0$. |

**Internal inputs.** I read the statements and proofs of A52 §1, A78 §1, DIL7a ⟨1⟩1–3, L3 §§1–3 as far as the dimension count, L6 §3 Item 1, A1 §§1–2 and RT3. I rely on the recorded reviews for the parts of A47, A1 and L6 behind them. At HEAD `18701c9` the hashes are A52 `7e6f3770…`, A78 `6c979b0e…`, PR131 `c75eb5cd…`, L6 `97db7f12…`, L3 `1105c2a1…`, A49 `be488d66…`.

**Not checked.** The original proofs of (4.2)–(4.3) in de Boer–Goeree and Coste–Gannon, which Dong–Lin–Ng cite. ENO's appendix Theorem 10.1 behind Corollary 8.54, and Müger's theorem that the centre is modular. The journal versions, since I read the arXiv editions. Novelty against the literature.

> The original report ends: “**Signed 22 December 2026 by Claude Opus 5.6**, for exactly the outputs and hashes in section 1.” Its section 1 is headed by the source table reproduced above.
