# Review of `research/periodic-bank.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied the argument for W18 as a brief. The referee rederived every step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [A1 and A2](../annulus-lattice.md), [W10](../anyon-bank.md), [W13](../crossing.md), [H10](../generator.md) and Penneys, Prop. 3.9 and Def. 3.11, read in the PDF. Nothing in `archive/` was used. At that time the passages marked *(referee)* had no second reader. See the [second reading](#second-reading-by-sonnet-55).*

## Verdict

**W18 items 1 to 5 and 7 are correct and accepted** for a unitary fusion category under (S), any lift $D$ of $Y$ with unitary half-braiding, any cyclic slot word and any puncture, with central vacancy for items 4 and 7. The statement holds for the algebra of natural families $\mathfrak A_n$, not for single punctures. Two repairs were needed. The dual half-braiding on $\bar E$ had to be shown unitary with $R_E$ and $\bar R_E$ central (Lemma 0), and injectivity does not need the vacancy. **Lemma 0, the monodromy formula in item 3 and item 6 are referee additions.** The second reading below covers them.

The brief's choice of $\bar E$ is right. Monodromy exists for vectors and is invisible to observables. No missing gauge was found.

## What was checked

- *Typing of the bend.* $b_E(k)=(1\otimes\bar R_E^*)(k\otimes1_{\bar E})$ is the inverse of $\gamma$ in A1 Step 1, so it is unitary for trace forms on sources. The effective puncture is $z\otimes\bar E$ with $\bar E$ on the right of $a$.
- *Dual half-braiding.* The half-braiding that makes $\bar R_E$ central equals the transpose $(e_{\bar X})^\vee$. This uses naturality of $e$ at $R_X$, the zigzag and the nested solutions for $\bar XE$ and $E\bar X$. Unitarity then follows from $f^{\vee\dagger}=f^{\dagger\vee}$ [Penneys, Prop. 3.9 (1), p. 12]. Unitarity in turn makes $R_E$ central, which the Yoneda step needs.
- *Retained cell across the cut.* Both sides reduce to $\varphi=\alpha(h)e^z_{\bar Y}$ followed by a map $\bar E\to\bar Y\bar EY$. Centrality of $\bar R_E^*$ turns $(1\otimes\bar R_E^*)(e^E_Y\otimes1)$ into $(\bar R_E^*\otimes1)(1\otimes e'^{-1}_Y)$. Naturality of $e'$ at $R_Y$ closes the identity. It is exact, with no phase, and the normalising coarse rotation absorbs it.
- *Detail across the cut.* $E$ and $E'$ are the same object $D^{\otimes K}$ with the same nested solution. $\Phi_X$ is natural in arbitrary $X$, so Yoneda applies. At $X=F(z\bar E)$ each factor is the image of a centre morphism, with $e^D_{F(w)}=F(c_{D,w})$ and $e^z_{\bar Y}=F(c_{z,\bar D})$. Unitarity of $\chi_0$ follows from unitarity of $\Phi_X$ for all $X$ and faithfulness of the trace. The order of composition is $\chi_{p+1}=\chi_p\chi$.
- *Monodromy* *(referee)*. A1 (4) on both sides gives $\chi_M=(\theta_z^{-1}\otimes1)\theta_{z\bar E}$, which is $\omega_w/\omega_z$ on channel $w$. It is central, so $\iota$ is single valued, and it is trivial on the vacancy channel.
- *Sector mixing.* The resolution through orthonormal $v_{w,\alpha}$ is unitary by cyclicity of the trace. No dimension weights are needed because every form is the unnormalised trace on the source.
- *Injectivity.* A simple $z\subset w\otimes E$ always exists since $E\ne0$. The central vacancy only identifies the channel $w=z$.
- *Empty detail.* $\varepsilon=\bar R_E^*(i^{\otimes K}\otimes1)$ is central and $\varepsilon\varepsilon^*=1$, so $1_z\otimes\varepsilon^*$ is an isometry onto the channel $z$. Naturality of $T$ gives the intertwining.
- *Locality.* The cut $p=r_{k_m}+1$ lies outside the hull. The coarse arc then sits at the end of the word, avoids the coarse seam and acts by plain postcomposition. W10 (5) needs no condition on end letters. Indices were checked mod $N$, using that $U^N$ acts on the source.
- *Circuits.* Gates on overlapping arcs whose union is proper lie in the arc algebra of the union, by rotating it off the seam. The light cone grows by $g-1$ per layer and per side.
- *Periodic words* *(referee)*. Item 3 at $p=s$ with $w^{(s)}=w$ gives $\mathrm{Ad}$ covariance. The rotation unitaries themselves are not mapped to one another.

## Corrections to the brief

1. *Unitarity of $\bar E$.* The brief bent $E$ with the standard Frobenius reciprocity and used $e^{\bar E}$ without showing it unitary or that $R_E$ is central. Lemma 0 supplies both.
2. *Injectivity.* It holds for every $K\ge0$, by $z\subset w\otimes E$. The vacancy is not needed.
3. *Weights.* No categorical dimension weights are required.
4. *The object in (2).* The brief said $E$ changes cyclically. As an object it does not change. Only the labelling of its factors does, and $\chi$ is an automorphism.
5. *Normalisation.* The unnormalised map at cut $p$ is $\iota\circ\mathrm{Ad}\,U^{k(p)}$. Cut independence holds after the coarse relabelling, as the brief intended.

## Attempts to break it

- *Full turn.* Composing $M$ cut moves returns to the reference cut with the central $\chi_M$, not the identity. No contradiction arises, since only $\mathrm{Ad}$ enters $\iota$.
- *Wrong bend.* With $E$ in place of $\bar E$ the types do not match the source. A left bend through $R_E$ would put $\bar E$ left of $a$. It was not examined.
- *No central vacancy.* Items 1 to 3, 5 and 6 survive. Item 4 fails in general, as in [K12](../central-vacuum.md).
- *Whole circle.* For $m=N$ the hull is not proper and A2 (1) gives nothing, so item 5 is stated only for $m<N$.

## Not checked

- An explicit formula for $\chi$ in move (b).
- Fusion rules and crossing matrices of $(2,1)$ for half-$E_8$. Only $\bar D\cong D$ was derived, from H10 and $x=\bar x$.
- Any dynamics, vacuum or limit. No numerics were run.

## Second reading by Sonnet 5.5

*14 December 2026. Sonnet 5.5, a different model from the writer. Consulted were AGENTS.md, README.md, the overview, the register, A1, A2, W10, the study and this review. Nothing in `archive/` was read and nothing was delegated. The referee text was treated as a claim to check. Every step below was rederived.*

### Verdict

**W18 items 1 to 7 are correct as stated, including Lemma 0, move (b), the monodromy and item 6.** The hypotheses are a unitary fusion category with (S), a lift $D$ of $Y$ with unitary half-braiding, any cyclic slot word and any puncture $z$, with central vacancy for item 4 and the intertwining in item 7. The underlying object $F(z)$ and $Y$ may be reducible. W10 (3) to (5), A1 (1) to (4) and A2 (1) are used as registered. No error was found. Two proof gaps and several loose statements were repaired in the study, all of bookkeeping and exposition, none of substance. With W10 and A1 reviewed as in the register, W18 is ready for a row. The statement is for natural families over all punctures only. No dynamics, vacuum or limit is claimed.

### What is established, kept apart

- *State transport.* $\Psi^{(p)}_z\colon K_{z,M}\to K_{z\otimes\bar E,N}$ is a unitary of Hilbert spaces for every cut. It is natural in $z$. Moving a retained cell across the cut changes nothing. Moving a detail changes it by precomposition with $F(\chi)$, with $\chi$ unitary in $\mathrm{Aut}_{Z(\mathcal C)}(z\otimes\bar E)$. A full turn gives $(\theta_z^{-1}\otimes1)\theta_{z\bar E}$. So transported vectors depend on the cut.
- *Observable embedding.* A natural family commutes with precomposition by every morphism of $Z(\mathcal C)$, so $\Psi^{(p)*}T\Psi^{(p)}$ is the same for all $p$. This is the only single valued object, and it is $\iota$.
- *Sector algebra.* $\iota$ maps $B(K_{w,N})$ into $B(K_{z,M})$ as $T_w\otimes1$ with multiplicity $N_w$. The sector label is not preserved. Fine sector $z$ sees exactly the coarse $w\subset z\otimes\bar E$.
- *Rotation convention.* Everything is in the convention of A1, where $L_Y$ passes the strand through $e_{\bar Y}$ and $L_Y^N=\theta_z^{-1}$. Details are gathered right by $e^D$ and bent right through $\bar R_E$. Reading cuts the other way inverts the relations and changes nothing. The scalar $\omega_w/\omega_z$ inverts if the twist is defined oppositely. A mirror convention was not examined.

### Rederived

- *Lemma 0.* I expanded $(e_{\bar X})^\vee$ with $f=e_{\bar X}$, $a=E\bar X$ and the nested solutions of $\bar XE$ and $E\bar X$. The pieces $(\bar R_X^*\otimes1)(1\otimes e_{\bar X}\otimes1)(1\otimes R_X)$ collapse to $e_X^{-1}$ by naturality of $e$ at $R_X$, and the remaining caps and cups are those of $e'_X$. So $e'_X=(e_{\bar X})^\vee$ and it is unitary by $(f^\vee)^*=(f^*)^\vee$. Centrality of $\bar R_E$ needs no unitarity. It follows from the zigzag and interchange. Centrality of $R_E$ does, because $e'^{-1}_X$ is then the adjoint formula. The wording that $e'$ makes $\bar R_E$ central is correct and not circular.
- *Move (a).* Both sides reduce to $(1\otimes\bar R_E^*\otimes1)(\varphi\otimes1)(1\otimes P)$. The step $P=(1_{\bar Y}\otimes e'^{-1}_Y)(R_Y\otimes1)$ is naturality and multiplicativity of $e'$ at $R_Y$, and it is exact.
- *Move (b).* I retyped $\Phi_X$. Postcomposition by $\varphi\colon X\to X'$ passes through $b_E^{-1}$, $(e^D)^{-1}$ by naturality of $e^D$, $L_D$ by A1 (2) and $b_{E'}$, so Yoneda applies. Unitarity of $\chi_0$ uses all $X$. At $X=A$, $g=1_A$ gives only $\mathrm{Tr}(\chi_0^*\chi_0)=\mathrm{Tr}1$, so one needs $\mathrm{Tr}(\chi_0\chi_0^*p)=\mathrm{Tr}(p)$ for every positive $p\in\mathrm{End}(A)$, which is what $g$ ranging over $\mathrm{Hom}(A,A)$ gives, then faithfulness. The nested solutions of $D\otimes D^{K-1}$ and $D^{K-1}\otimes D$ are the same, since both are $K$ nested copies of $R_D$.
- *Monodromy.* A1 (4) for $z$ and for $z\bar E$ and naturality of $\Psi$ give $\chi_M=(\theta_z^{-1}\otimes1)\theta_{z\bar E}$. Naturality of $\theta$ gives the scalar on each channel.
- *Item 6.* From $U^t\Psi U^{-s}=P_\chi\Psi$ and its adjoint, $U^s\iota(T)U^{-s}=\Psi^*P_\chi^*(U^tTU^{-t})P_\chi\Psi$, and $P_\chi$ commutes with natural families. $\mathrm{Ad}\,U^t$ preserves natural families.
- *Item 5.* The step $U^{-m}(T_0\otimes1)U^m=1\otimes T_0$ passes the seam, so A2 (1) alone, which only describes arcs off the seam, does not give it for $T_0$ not of product form. It follows from $L_Y^m=L_{Y^{\otimes m}}$ (A1 (3)) and A1 (2) with $X=Y^{\otimes m}$. The index $k(p)=k_m$ holds mod $N$ because $U^N$ commutes with natural families. Both points are now in the study.
- *Items 1, 2, 4, 7.* Resolution through $v_{w,\alpha}$ is isometric by cyclicity and $\sum vv^*=1$. $N_w$ is Frobenius reciprocity with $\bar R_E$ and $R_E^*$ central. $\varepsilon\varepsilon^*=1$ and $\varepsilon$ is central. Circuit enlargement is $g-1$ per layer and side.

### Attempts to break it

- *Diagnostic in $\mathrm{Vec}_G$.* I wrote an uncommitted script that builds $L$, $\beta_w$, $b_E$, $e'$ from the formulas of the study with no group-theoretic shortcut, for $G=\mathbb Z_n$ ($n=2,3,4$, all characters on $B$) and $G=S_3$. The $S_3$ sites are $Y=1\oplus B$ with $B$ the three transpositions or the two 3-cycles, with and without a sign twist, so $B$ is not simple. The punctures include the adjoint object (reducible in $Z(\mathcal C)$), the two-dimensional irreducible with $F(z)=2\cdot\delta_e$, the induced 3-cycle objects, the sign object and the transposition objects. Words of length 3 to 6 with details at either edge were used. Checked were unitarity of $\Psi^{(p)}$ for all $p$ including $p=M$, cut independence of $\Psi^{(p)*}T\Psi^{(p)}$ for postcomposition and rotated arc operators, exactness of (a), the relation (b) with $\chi_0=\Phi_A(1_A)$ computed by the Yoneda formula, unitarity and centrality of $\chi_0$, A1 (4), the monodromy formula, item 4, the explicit hull formula of item 5 for every cyclic arc including arcs through the coarse seam and the reference cut, and item 6 for $cdcd$. There were no failures in 270 $\mathbb Z_n$ and 145 $S_3$ cases of the first group of checks, with fewer cases for items 4 to 6 in $S_3$ because of cost. The check is not exhaustive.
- *The test has teeth.* Replacing $e'$ by its inverse or by the trivial half-braiding made 54 and 21 of 145 $\mathbb Z_n$ cases fail. The step $\chi_0$ is a nontrivial centre automorphism, for instance a swap of detail labels for $K=2$, and $\chi_M$ is nontrivial.
- *Rotation and the embedding.* $\iota(U^t)\ne U^s$ for periodic words, with $|\iota(U^t)-U^s|\ge 2$ in all cases tried, as the study says. Only $\mathrm{Ad}$ covariance holds.
- *Edge cases by hand.* $K=0$ gives $\chi_p=1$. $N=1$ is covered by the proofs. Without central vacancy only item 4 and its use in item 7 fail.

### Limits

- The diagnostic is for trivial associator and all quantum dimensions equal to one. It does not probe dimension weights, a nontrivial associator, or unitarity of $e'$ in a non-pointed category. For those the proof of Lemma 0 and Penneys Prop. 3.9 (1) carry the whole argument.
- Half-$E_8$ was not tested. That $D=\mathbb 1\oplus(2,1)$ is the only lift, has central vacancy and satisfies $\bar D\cong D$ rests on H10 as registered, and its fusion rules and crossing matrices are not checked.
- The mirror convention, the left bend through $R_E$ and details crossing one another were not examined.
- The script is scratch and uncommitted, since this reading was confined to two paths. It is a falsification test and not part of the proof.
- Not checked are W13 and H10 beyond their use as context, and any dynamics.
