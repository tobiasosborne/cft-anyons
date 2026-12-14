# Review of `research/fock.md`

*Referee Sonnet 5.5, 14 December 2026. Draft by Opus 5.5 from an Astra argument. K6, K7 and K7′ were rederived independently and nothing in `archive/` was used. `research/wavelets.md` was consulted only for the tree question and is not depended on.*

## Verdict

**K6, K7 and K7′ are correct under the stated hypotheses and are accepted.** Lemma 1 is correct as a normalisation inside its ansatz. One proof gap, item (4) for more than two cells, is closed. One argument, AF simplicity, was replaced by a direct proof. Several unsupported or imprecise statements were removed or narrowed.

## What was checked

- *K6.* Orthonormality of $V_I$ (using $i_0^*i_a=0$), isometry of $J_P$ with no factorial, exact weights $\sqrt{|J|/|I|}$ composing multiplicatively, hence $V_{P''P'}V_{P'P}=V_{P''P}$ for arbitrary interval partitions. Occupancy probabilities $|J|/|I|$ are exact and independent for distinct anyons. Density holds for any sequence of partitions with mesh to zero. Boxes with a repeated cell carry no mass of $f\in C_c(\Delta_p)$ for $h<\delta$. Labels and multiplicities are exactly the ordered label sequence and $\mathrm{Hom}(z,a_1\cdots a_p)$.
- *Full braiding versus a half-braiding.* **A half-braiding on $X$ that is trivial on $i_0$ is enough.** Locality, left-to-right form, order independence, functoriality and intertwining use only multiplicativity of $e$, naturality in the passed-over object $Y$ for arbitrary morphisms of $\mathcal C$, and the unit condition for intertwining alone. The rotation $W$ never needs to be central, since it is moved through crossings only as a morphism of the passed-over block $Y$. No symmetry and no relation to other braidings is used. The reverse half-braiding for braided $\mathcal C$ is $c_{-,X}^{-1}$. The draft's $e^{-1}$ had the wrong direction.
- *Arbitrary many cells.* $U_S=(U_{S''}\otimes1)(1\otimes e_R)$ gives the left-to-right form by induction. The adjacent swap of two splits with arbitrary spectators $L,P,Q$ is the Yang–Baxter step, which is naturality of $e^{(c)}$ in the second variable applied to the morphism $e^{(c')}_Q$, together with multiplicativity. It gives $\tilde U=(1\otimes e_{D_{c'}})U$ and the extra crossing commutes with $T\otimes1$ by interchange. Any two enumerations are joined by adjacent swaps, and any two chains of tree splits by swaps of incomparable nodes. This closes the draft's marked hole.
- *Tensorators.* The family $\alpha$ is strictly monoidal on adjacent blocks, $\alpha(T_1\otimes T_2)=\alpha(T_1)\otimes\alpha(T_2)$. Locality was verified for a split to the left of, inside and to the right of the support of $T$. Functoriality $\alpha_{P''P'}\alpha_{P'P}=\alpha_{P''P}$ follows from path independence. The strictification of $\mathcal C$ is taken from `coherence.md` and not located to a page.
- *Coherence after braiding.* Intertwining composes along chains by K6 (2), and the representation of §4 Step 4 on the dense union is consistent through a common tree refinement.
- *K7′.* The draft cited Bratteli for the ideal structure with the pinpoint unchecked. This is replaced by a direct argument. A nonzero ideal contains a minimal projection of a finite stage, by approximating $x^*x$ and inverting in a corner. Every block reaches every block in one step, since $w'\subset w\otimes a\subset w\otimes X^{\otimes r}$. Hence the ideal contains the unit. The Bratteli multiplicities $\dim\mathrm{Hom}(w',w\otimes X^{\otimes r})$ and the Fibonacci matrix $\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$ were rechecked. The mesh hypothesis is $\max|J|\to0$ along the chain. The draft's "along every branch" does not imply it.
- *Failure of (Q).* The rank of $\alpha(z_w)$ in block $w'$ is $m_w\dim\mathrm{Hom}(w',w\otimes X^{\otimes r})$, strictly below the block rank when $|\mathrm{Irr}|\ge2$. Hence $\alpha(z_w)\ne z^F_w$, and no central projection survives in a simple limit.

## Changes made

- Status line records acceptance. "Why this object" no longer says the three requirements fix $X$.
- Lemma 1 and its proof tightened, with a statement that it normalises an ansatz and does not classify.
- K6 gained a remark that the proof uses only $X=1\oplus X'$. The translation remark was cut to a non-claim.
- K7 restated with an explicit single-split and left-to-right form, a written proof for $|S|>2$ and functoriality along tree partitions. The "(Hole to check)" is removed.
- Item (H) now says exactly what is used. The unbraided induction suggestion $1\oplus F\mathcal I(X)$ was removed because its properties were not sourced. The existence of a lift is left open.
- Bratteli reference removed. Statement about "tree dependence not expected" replaced by a diagnostic.
- "Hexagon" replaced by multiplicativity, in line with `reviews/coherence.md`.

## Diagnostics run

A throwaway script, `/tmp/claude-1000/-home-tobiasosborne-Projects-cft-anyons/ecc94c23-058f-4972-9213-d976f338913d/scratchpad/fockcheck.py`, builds $\alpha$ as dense matrices for $\mathrm{Vec}_{\mathbb Z_2}$ (trivial and fermionic), $\mathrm{Vec}_{\mathbb Z_3}$ with $\omega^{\pm ab}$, and with half-braidings $\omega^{f(a)b}$ for $f=(0,1,1),(0,2,0)$, which come from no braiding. For three cells and random charge-conserving $T$ and ratios, all six split orders agree with each other and with the direct formula, and $\alpha V=VT$ holds, all to $10^{-15}$. For three equal cells reached by two trees the embeddings of $\mathrm{End}(X)$ differ in $\mathrm{Vec}_{\mathbb Z_2}$ (by $2/3$) and $\mathrm{Vec}_{\mathbb Z_3}$ (by $1/3$) and agree in $\mathrm{sVec}$. These are tests and not proofs.

## Open and real doubts

- Existence of a half-braiding lift of $X$ with $i_0$ central for non-braided $\mathcal C$ is unaddressed. It is a condition on $\mathcal C$ and not a consequence of unitality.
- The embeddings depend on the tree, so no net on all intervals follows. A tree-independent dilation $W$ is open, and `wavelets.md` W2 concerns a different gate class.
- Unitary strictification is not located to a page.
- Whether $c$ and $c^{-1}$ give inequivalent nets is open.
- Nothing is claimed about the GNS representation, the vacuum, factoriality or Haag duality.
- `research/README.md` needs a row or status update for K6, K7 and K7′. It is outside this scope and was not edited.
