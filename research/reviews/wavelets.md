# Referee audit of research/wavelets.md

*Referee Sonnet 5.5, 14 December 2026. Author of the draft Opus, with a proof sketch of W2 by Astra and a replacement of the last step of W2 by the coordinator. Scope is Theorems W1 and W2. Repairs were made to `research/wavelets.md` only.*

## Verdicts

- **W1 is correct** as stated, with one repaired proof (item 5) and notation repairs (item 4).
- **W2 is correct** after the last step was replaced as described below. The rows, both Gram entries and the signs were rederived independently.
- **The coordinator's replacement is sound** and is now the proof in the note. It identifies $\mathrm{sVec}$ directly with an explicit braided monoidal functor and needs no classification of pointed braided categories, no Frobenius–Schur indicator and no dimension count.

## W1, rederived

- **Gate.** In the basis $(e^{(1)}_a,e^{(2)}_a)$ one has $Ge^{(1)}=ce^{(1)}-se^{(2)}$ and $Ge^{(2)}=se^{(1)}+ce^{(2)}$. So $G^*e^{(1)}=ce^{(1)}+se^{(2)}$, which gives $v\iota_a$ and $G(c\,e^{(1)}+s\,e^{(2)})=e^{(1)}$. The three projections $p_0\otimes p_0$, $\sum e^{(i)}_ae^{(i)*}_a$ and $n\otimes n$ sum to $1$, so $G$ is unitary.
- **Coarse and detail supports.** $\Phi$ is isometric by Schur and onto by semisimplicity. The shuffle $\beta_m$ has exactly $m(m-1)/2$ crossings and depth $m-1$. The detail at level $k$ lives in $\mathcal H_{k,w_k}$ and $L_j$ is the subspace with $w_k=\Omega$ for $k\ge j$, so $W_j$ is as stated.
- **Exact inverse and low pass.** $V_j=v^{\otimes m}\circ$ uses only naturality of $c$ in vacuum legs and $c_{1,X}=1$. $\iota\iota^*$ is the projection onto $\mathcal H_z\otimes\Omega\otimes\rho_z$, which is postcomposition with $1\otimes p_0^{\otimes m}$, because $p_0^{\otimes m}g=\langle\Omega,g\rangle\Omega$. This projects onto the single vector $\Omega$ and not onto the larger trivial-charge sector, as the note says.
- **Parseval.** Follows from unitarity of each $U_k$ on the coarse factor.
- **Padding.** None is used. The hierarchy has exactly $2^J$ finest cells and $c,s$ need $\ell',\ell''>0$. The note now states both. Non-dyadic counts or zero-length cells are not covered. The unit $\rho_z$ is the only padding and it is a unitor.
- **Item 5 repaired.** The draft's lemma on strands adjacent at both ends does not apply to the whole window, whose legs interleave at the start. The repair factorises $\beta_m=C\beta_W$ with lengths adding, so that the blocks $W_A$ and $W_D$ are adjacent in the same order at both ends of $C$. Then naturality in cabled arguments slides $T\otimes1$ through $C$. I rechecked the inversion sets directly.
- **Item 4 repaired.** $[\![0\cdots a_i\cdots0]\!]$ was used without a channel. It is now written as an explicit tensor of $i_0$'s and $\iota_a$.
- **Two-anyon example.** All four coefficients and channels were recomputed. Only the third term braids, with channel $c_{a,b}\mu$, and the squares sum to $1$.

## W2, rederived

- **Rows.** All six entries of the table were recomputed from the gate action. The weights are $\tfrac1{\sqrt3}$ throughout, and the signs are $L=\tfrac1{\sqrt3}(c,-c,-U)$ and $R=\tfrac1{\sqrt3}(U,-1,1)$. The blocks $U_{2:1}$ and $U_{1:2}$ never reach the target.
- **Gram entries.** $(A,B)$ gives $-\tfrac13c^*c=-\tfrac13U^*$, so $U=1$ by unitarity of $c$. $(B,C)$ gives $\tfrac13c^*U=-\tfrac13$, so $c_{H,H}=-1$. $(A,C)$ gives $-c^*U=U^*$, which is then consistent, and the diagonals are $\tfrac13$.
- **Gauge.** Each tree has its own spectator unitaries, and they differ between trees, but each drops out of its own $\alpha(p_0)$ because $p_0\otimes1\otimes1$ commutes with a unitary on legs $2$ and $3$. The draft's phrase "never acted on again" is true up to braids, as it says.
- **Sectors.** The draft compared only the two-anyon sector without saying why. Added. On no anyon both trees give $1$ and on three anyons both give $0$. On one anyon both give $1-|\varphi\rangle\langle\varphi|$ with $\varphi=(1,1,1)/\sqrt3$ for every category, since the active row is $\varphi$ and the map to $(A',D_2,D_1)$ is unitary there.
- **Equal projections, not amplitudes.** In $\mathrm{sVec}$, $L=-R$, so the amplitudes differ and the projections agree. This is now stated in the note. The converse proves operator equality of $\alpha_L(n)$ and $\alpha_R(n)$ on the whole Fock space.
- **Details.** The wavelets for both trees and the reflection of determinant $-1$ were recomputed and match.

## The replacement of the last step

1. **Lemma.** If $c_{Y,Y}=\pm1$ then $Y$ is simple. Naturality gives $p\otimes1=1\otimes p$ for an idempotent $p$. Multiplying by $1\otimes(1-p)$ gives $p\otimes(1-p)=0$. The image object $pY\otimes(1-p)Y$ is nonzero if both factors are, because $Z\subset Z\otimes Z'\otimes Z'^*$. I replaced the appeal to positive Frobenius–Perron dimensions by this one line. Either works.
2. **Hexagon.** Written with associators, (8.2) of [EGNO, Def. 8.1.1](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=212) gives $c_{s\otimes s,s}=a_{s,s,s}$ when $c_{s,s}=-1$, the two signs cancelling. Then (8.1) gives $c_{s\otimes s,s\otimes s}$ as a composite of associators only. Mac Lane coherence makes it the identity. So the Lemma applies to $s\otimes s$, and self-duality of $s$ gives $s\otimes s\cong1$. The draft's one-label argument is subsumed, since the Lemma already gives that $H$ is simple.
3. **Sole coherence.** Naturality of $c_{s\otimes s,s}$ for $v\colon1\to s\otimes s$ with $c_{1,s}=1$ gives $a_{s,s,s}(v\otimes1)=1\otimes v$. This is exactly the one nontrivial condition for the monoidal structure $J_{s,s}=v^{-1}$ on $F\colon\mathrm{sVec}\to\mathcal C$. The braiding condition holds for $(s,s)$ because both sides are $-v^{-1}$. So no strictification, indicator or classification enters. I did not strictify, since the associator is written explicitly in the two places where it matters.
4. **Consistency.** The same argument with $c_{s,s}=+1$ also gives $(\star)$, so it cannot separate $\mathrm{Rep}(\mathbb Z_2)$ from $\mathrm{sVec}$. The Gram identity does that, through $c_{H,H}=-1$.

The equivalence is braided monoidal. It is **not** claimed to be unitary, since only the underlying linear structure of $v$ was used.

## Removed from the note

- The process header, the "Scope and corrections" list, "Corrections to the sketch", the reference to `fock.md` and the sentence that W2 repairs an Astra sketch.
- The Longo–Roberts reference and the EGNO §8.4 classification reference, which the new proof does not use. The Frobenius–Perron, conjugate-equation and indicator argument is gone.
- "This is the seed of W2" and the claim about double braidings under $c\to c^{-1}$, which were not proved. What is proved is that the conclusion is the same for $c$ and $c^{-1}$.

## Doubts and not verified

- Coherence in the presence of the braiding is used in two steps (suppressing associators in the rows and the identity $c_{s\otimes s,s\otimes s}=1$). I cite [EGNO, Thm 2.9.2](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=57) for monoidal coherence and invoke Joyal–Street for the braided version without a pinned location. The second step only needs monoidal coherence once the braiding is eliminated by the hexagons, so the doubt concerns the first.
- The factorisation $\beta_m=C\beta_W$ in W1(5) is argued by inversion counts and not formalised.
- The converse identifies $\mathrm{End}_{\mathcal C}(X^{\otimes N})$ with even operators on $\Lambda(\mathbb C^N)$ and the braiding with $\Lambda$ of a transposition. This is standard. I checked by hand that $\det R=1$ and that the braid is $-1$ on $|11\rangle$.
- Diagnostic, not a proof. An exact-sign $8\times8$ matrix check of both trees on three cells, with the gates built from the occupation-basis rules and the swap with or without the sign, found $\alpha_L(p_0)=\alpha_R(p_0)$ only for the fermionic swap with $U=+1$. It failed for the other three combinations of swap sign and $U=\pm1$. The script is in scratch and is not committed.
- Whether a unitary braided fusion category has a braided equivalence to $\mathrm{sVec}$ that is unitary is not addressed.
- The register `research/README.md` has no row for W1 or W2. I did not touch it. The new last step was written by the coordinator and checked here by a different model from the author of the rest, so the status is for the coordinator to set on this review.
