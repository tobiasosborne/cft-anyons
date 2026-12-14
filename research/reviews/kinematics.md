# Referee audit of research/kinematics.md

*Referee Sonnet 5.5, 14 December 2026. Author of the draft Opus. Scope is Proposition A and Theorem B and the claims around them. Repairs were made to `research/kinematics.md` only. Material added by the referee is marked (R) there.*

## Verdicts

- **K1 (Proposition A)** is **correct as a theorem**, after repairs to hypotheses and presentation. Necessity and sufficiency were rederived independently.
- **K2 (Theorem B)** is **correct**, after repairs. Part (i) and part (ii) were rederived independently. Part (ii) now rests on the new Proposition A′, which fills a gap in how typed schemes enter.

## Main objections and what was done

1. **Positivity gap in A.** The draft derives $k_x\ge0$ and then applies a uniqueness result for characters positive on simples. Non-negative is not positive. The cited statement ([EGNO, Prop. 3.3.6(3)](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=70), checked) does say non-negative values are forced strictly positive, but a direct argument is cleaner. From $(*)$ one gets $r_1=k_1^2$, $k_1>0$ from $k_x^2=k_wk_1$ with $w\subset x\otimes x$, and $k_xk_{\bar x}=k_1^2>0$ for dual pairs. So every $k_x>0$ and $\kappa_x>0$. Repaired. Support of the fine block is a consequence of $[F]=k[X]$, so only the coarse $X$ needs full support. The hypothesis $F\ne0$ was missing and is now stated.
2. **Hilbert-space unitary.** The draft's $U_N$ lands in $\mathcal H_{sN}^{\ell,r}$, which is the fine chain only for $F=X^{\otimes s}$. Target restated as $\mathrm{Hom}(r,\ell\otimes F^{\otimes N})$. The reordering of $K$ factors is spelled out.
3. **(Q) versus total charge.** The draft's sentence that (Q) "makes $\alpha$ compatible with the sector labels" blurs a strong local condition with the weak global one. (Q) is a condition on every interval algebra and every $w$. It is stronger than conservation of the total charge of the whole chain. The note now says so and claims nothing under the weaker condition. Necessity uses only (L) for $p=q=1$ and (Q) for $n=1,2$, which is also recorded.
4. **Mixed types.** The draft claims that for adjacent types the proof of A "goes through verbatim" and gives $\kappa^{(t)}=\kappa^{(u)}$. The identity is right. From a word $tu$ one gets $k^t_wk^u_1=r_w=k^t_1k^u_w$. But "verbatim" is wrong, and the step is unnecessary once all words are required, because the words $t$ and $tt$ alone give the single-type argument for each $t$. Sufficiency for typed schemes (unitaries $W_t$ and tensor products) was not stated at all. Both are now Proposition A′. The restricted-word case (for example only the words arising from one seed) is flagged as not claimed. I believe a single mixed word $tu$ would suffice by the bookkeeping above, but this was not written out or independently checked.
5. **Theorem B (ii).** The proof is sound. Checked points are $|\sigma(d_x)|\le d_x$ ([EGNO, Prop. 3.3.4(1)](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=70), which is stated for simple $X$ as used), the equality case (needs $m_1\ge1$ and $\sigma(d_1)=1$), $\rho_t\ne0$, $\rho_t=\prod\rho_{t_i}$ since $\sigma$ fixes $k_t$, and the maximising type with $s\ge2$ and finitely many types. The statement "$\rho^*=0$" in the draft is equivalent to the strict inequality now written out. Added the remark that $d_x\in\mathbb Q\iff d_x\in\mathbb Z$ (algebraic integers), so the dichotomy is exhaustive (R): a full-support typed scheme with refinement exists iff $\mathcal C$ is integral. Part (i) was verified by hand, including the Frobenius reciprocity step $\sum_xd_xN^w_{xy}=d_wd_y$, and the examples $\mathrm{Rep}(S_3)$, $\mathrm{Vec}_G$ and the Ising $A,B$ scheme.
6. **Overclaims removed or softened.**
   - "Refinement creates anyon pairs out of empty coarse sites" and the Levin–Wen split/fuse remark. (Q) only allows pair content, since the image of the vacuum block is the trivial-charge block. Moreover, the draft's identification of the image of $p_1$ with that whole block holds only for $m_1=1$.
   - "Kinematics alone selects only frozen states." No such claim is proved. Replaced by a statement that two states are exactly compatible and nothing is claimed about others.
   - The Ising "irrational anyon is frozen" now says only that the number of $A$ sites is preserved by that substitution.
   - Gauge language ("gauge for the net but physical once a state is fixed") reduced to the verified identities $\alpha\circ\mathrm{Ad}(u^{\otimes n})$ and $\mathrm{Ad}(Y^{\otimes n})\circ\alpha$.
   - "Incomplete infinite tensor product" and "$\xi$ selects a sector" removed, since only isometric inductive limits were checked.
   - Circle. The arc net is well defined and translation covariant (sketch checked, proper arcs $n<N$ only). Everything on the commutant and the tube algebra is demoted to open.
   - The standalone claim that the obstruction is the $K_0$ identity is restricted to the class (L), (Q).
7. **Removed as instructed.** The Fibonacci "falsifiable next question" (rational backward orbit of $f(t)=(2t+t^2)/(1+t^2)$) and the half-density asymptotic bullet. I checked that the recursion $t'=(2t+t^2)/(1+t^2)$ is the correct one for $X=p+q\tau$ and that $\rho_j=\rho_{j+1}^2>0$ makes $\rho_j=\rho_0^{2^{-j}}$ correct, but nothing from them is used. A one-paragraph link to `research/intervals.md` replaces them, with no assumption that its results hold.
8. **Citations.** Checked against the sources. [EGNO Thm 2.9.2](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=57), Prop. 3.3.4(1), Prop. 3.3.6(3), Def. 3.5.5 are as stated (pdf pages 57, 70, 76, with Def. 3.5.5 phrased for fusion rings). [Reutter, Thm 1](https://arxiv.org/pdf/1906.09710#page=1) is as stated. The first page of [Feiguin et al.](https://arxiv.org/pdf/cond-mat/0612341#page=1) contains the fusion-tree chain, and the first page of [Evenbly–White](https://arxiv.org/pdf/1605.07312#page=1) the unitary-circuit wavelets, but the sentence "overlapping filters spread supports" was not checked in the text. [Müger II, §5.1, p. 30](https://arxiv.org/pdf/math/0111205#page=30) defines the tube algebra and relates minimal central idempotents to simple $B$–$B$ morphisms. The further identification with simple objects of the double was **not** found on that page and is not asserted in the note.

## Not verified

- The explicit details of the unitary $U_N$ beyond the Schur-lemma computation, which is routine.
- Existence of `research/intervals.md` and all of its content.
- The circle statements beyond the sketch.
- That every local refinement is of the form $\mathrm{Ad}\,W^{\otimes n}(\cdot\otimes1)$. This is stated as open.
- A single mixed word sufficing in Proposition A′ (item 4).

**Integration check.** Astra checked Proposition A′ separately. The words $t,tt$ are available by assumption. They suffice for the rank comparison in A. The maps from the individual unitaries tensor over any mixed word because their auxiliary factors have trivial charge. The final step of A now uses a maximum and a dual pair directly in place of uniqueness of the positive character.
