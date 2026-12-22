# Final verdict on PR148.6–8

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

**PR148.6, PR148.7 and PR148.8 are accepted as written, with no remaining objection in their stated scope.** The verdict covers all of [the conformal module](../../../reconstruction/transfer-existence/conformal.md), lines 1–266, at the first hash below. It closes the findings of the [first Opus report](conformal-opus.md) and corrects one comment there.

| File | SHA-256 |
|---|---|
| `conformal.md`, accepted edition | `7a7ba6c056113e1dbc24797eda2c38c42cd4a11cbeffc937a26a8f6cd0c4c593` |
| `blocking.md`, PR148.1–3, [accepted](blocking-final.md) | `b66e5017a514d92206554d1c17b3f0a0354a2c6020ddd149412579ba6a2ab8bc` |
| `limit.md`, PR148.4–5, [accepted](limit-final.md) | `e9a0c8d78f76773b260a7ec4a0e655cbe3b7f27fd7dff0361a74dc307c565a36` |
| [conformal-opus.md](conformal-opus.md), with R1–R3 | `086fdd739a148842f8473ae8f378eac98504b8c32b7fbb858f7e3193645eb25e` |
| [conformal-author.md](conformal-author.md), check of R1–R3 | `3c66b91073e60d248600d35c4f6daa47a49928790ce1968bae8907f343fd324e` |

The edition reviewed before, `2a2c462e…`, was not available to me. I therefore checked every numbered step of the present text and made no line comparison.

## The changes

| Point | Finding |
|---|---|
| **R1**, PR148.7 ⟨1⟩4 ⟨2⟩1 | **Done and correct.** The cutoff equals one on a neighbourhood of $\operatorname{supp}F$, so $(1-\chi)c_z$ is a test inside the zero arc and the pairing is unchanged for a distribution of any order. The functions $\chi c_z$ stay analytic in $z$ through the arc. The function outside the disk is zero, so all coefficients vanish. |
| **R2**, PR148.8 ⟨1⟩6 ⟨2⟩2 | **Done and correct, including touching closures.** I rederived the kernel $N(v)=\lceil v\rceil$, the four ray terms and the phase $e^{2\pi ip_1\sigma_2}$. The set of first-ray differences is connected and avoids the integers, so one deck shift serves the whole pair. Shrinking the supports first is harmless and R2 does not need it. |
| **R3**, scope of PR148.8 | **Done and correct as now worded.** The lowest $H=1/(4\pi\kappa)$ in residue $(0,1)$ compares transfers **with fixed labels and fixed time units**. See the limit below. |
| **Normaliser**, PR148.6 ⟨1⟩QED | **Correct.** It replaces a wrong comment in the first report. See below. |
| **Tensor order**, PR148.6 ⟨1⟩1 | **Correct.** Right and left are spatial and the right charge is the first tensor factor. This agrees with (15), with the arrows of PR148.7 ⟨1⟩7 and with [PR8 §2](../../../reconstruction/inclusion.md). |
| **R11 attributions** | **Correct.** I read the cited pages of [Toledano Laredo](https://arxiv.org/pdf/math/0106195#page=11). Theorem 5.2.1 is on p. 11, Proposition 5.2.4(i) on p. 12, Corollary 2.2 on p. 4 and footnote 2 on p. 10. The footnote cites Thurston and Epstein for $\operatorname{Diff}(M)_0$. The deck translations are exponentials, which gives the lifted group as in R11 §3 I4. |
| **Interface** | **Correct.** The narrower turn statement in the accepted `limit.md` removes nothing used here. The module uses the full recovered space, (12), (14) and the letters of PR148.5 steps 1–3 and 7. Its final mention of (10) concerns only the common scalar. All internal links and anchors resolve. |

### Correction to the first report

The table of the first report says at PR148.6 ⟨1⟩QED that conjugation by $V$ multiplies neutral letters by scalars. **That is false in general.** It holds for $U=W(f,0)$, by (15).

Write $V=UR$ with $R=F(U^d)$ and $F(z)^d=z^{-1}$. Let $W=W(h,k)$ be a neutral letter in the arc, with $K$ the function (3) of $k$. By (15), $UWU^*=e^{i\int fK}W$ and $W^*RW=F(e^{id\int fK}U^d)$. Hence
$$
 VWV^*=W\,\zeta(U^d),\qquad
 \zeta(z)=e^{i\int fK}\,F(e^{id\int fK}z)/F(z),\qquad \zeta^d=1 .
$$
The Borel function $\zeta$ need not be constant. The output is still in $\mathcal A(I)$, because $U^d$ is a neutral letter of the arc.

The study needs only that $V$ normalises $\mathcal A(I)$, and its proof gives this directly. $\operatorname{Ad}U$ preserves $\mathcal A(I)$ and $R$ is a unitary in it. The reduction to neutral operators times $V^j$, the weakly continuous grade projections and the identification of the character group then hold as printed. No other step of the first report used the false comment.

### What R3 does not show

R3(b) says that different $\kappa$ give different theories. This must be read with labels. For one coordinate put $\kappa'=d^2/(4\pi^2\kappa)$. Exchanging the integers $p$ and $dw$ in (12) carries $E_\kappa$ to $E_{\kappa'}$ and exchanges the two residue labels. So the two transfers are unitarily equivalent once labels are forgotten. The supplied value $d/(2\pi)$ is the fixed point of this exchange. The present scope paragraph makes only the labelled statement. The statement on central charges needs no such reading, since $r$ depends on the chosen presentation of $A$.

## The brief, on the actual marks

Each conclusion was tested on the operators $W(f,g)$ of PR148.5 on the full recovered space, not on retained compressions.

| Test | Result and place |
|---|---|
| Local products | (15) is the strong limit of the sampled products (8). Letters of one interval multiply to one letter up to a phase. PR148.6 ⟨1⟩2. |
| Exchange across cuts | One turn changes a letter by $e^{2\pi ip_fw}$, with $w$ taken after the shift, and moves $q$ by $-2\pi\sigma$. Both are trivial for neutral letters on the joint space and for height letters on the height space. General charged letters keep their specified lifts. PR148.6 ⟨1⟩3. |
| Charge preparation | One letter maps the oscillator space at $(0,0)$ unitarily onto that at any $(p,w)$. The currents of any arc are total there. PR148.7 ⟨1⟩4–5. |
| Hidden factors | The neutral commutant on the punctured circle is one scalar per residue. PR148.7 ⟨1⟩6. |
| Braiding | With $x$ on the right, $U_xU_y=c_{x,y}U_yU_x$ for the grades $-x,-y$, so $T_{y,x}^*c_{x,y}T_{x,y}=1$. The orientation agrees with $e^{iP_{\rm ang}}=e^{2\pi ipw}=\theta_{a,b}$. PR148.7 ⟨1⟩7 and PR148.8 ⟨1⟩3. |
| Normalisations | $2A_m=mD^2$, $[J_m,J_{-m}]=m$, $H=L_0^++L_0^-$ and $L_0^+-L_0^-\in pw+\mathbb Z$ per coordinate. The central scalar is $(m^3-m)/12$ per coordinate. |
| Energy and integration | Hypotheses (A), (V), (H) and (B) of R10 hold on the same $\mathcal E$. Hence R10 B1–B4 and R11 I1–I4 apply. The factor $2\pi$ between turns and radians is right. |
| All ray actions | The derivative of $k_t$ in PR148.8 ⟨1⟩5 cancels the operator term of (22). What remains is one imaginary scalar on the whole joint space. Every charged letter therefore moves by pushing its two densities forward, with no phase depending on the input sector. Products of flows give both universal covers. |
| Locality and additivity | R2 with the allowed grades, and splitting of compact primitives. The deck shift is trivial on both vacuum nets. PR148.8 ⟨1⟩6. |
| Local stress | Only weak commutation with current squares on the finite span is used, with that span a core. PR148.8 ⟨1⟩7. |
| Time | $e^{itE}$ and $e^{-(t/l)E}$ come from (14). The scalar $\pi r/6$ equals $2\pi c/12$ at $c=r$, a consistency check. |

## What is proved and what is given

**Proved, with the inputs below.** Let $\mathcal C=\mathrm{Vec}_A$ with $A$ nontrivial finite abelian and trivial associator, in a chosen cyclic presentation. The transfer recovered from the fixed record of PR148.5 is the time evolution of additive local conformal word and height nets on the cylinder. Its charged letters move covariantly. Their exchange, fusion, twist and residues are those of $Z(\mathcal C)$. The ray charges are $c_+=c_-=r$.

**Not assumed.** No Hamiltonian, target spectrum, stress, current algebra or CFT enters. The currents and stresses are defined from the recovered variables and their relations are proved.

**Taken as given.**

- PR148.1–5 in the scopes of their final verdicts.
- [E1 §3 step 6](../../../energy.md#3-proof-of-e1), [R10](../../../chiral-energy.md), [R11](../../../integration.md) and [A1](../../../annulus-lattice.md) under their registered reviews. I checked their hypotheses here and did not review them again.
- Toledano Laredo's theorem and the results of Thurston and Epstein behind generation by flows. I did not check these external proofs. PR148.8 inherits this dependence for the group action and the covariance under all diffeomorphisms.
- [PR8 §2](../../../reconstruction/inclusion.md) and [A75 §2](../../../charged-braiding.md) for the exchange convention only.

**Supplied.** The compact lifts, the absence of vortices, the Gaussian square costs, the stiffness, the bulk subtraction and the cyclic presentation. The Gaussian class makes conformality an explicit computation. No general mechanism that forces conformality is shown, and the step does not select the stiffness.

**Excluded.**

- Exhaustion of the localised sectors, Haag duality, strong additivity, the split property, two-interval indices and complete rationality.
- Recovery of the category from the inclusion, as in PR8 D5.
- A finite categorical site, a finite-range interaction, any PR1 condition and PR0.
- Nontrivial associators and noninvertible fusion.
- An operator statement for turned defects, which PR148.3 and PR148.5 also exclude.

## Status of the supplements and omissions

R1–R3 were written by an Opus referee and accepted by GPT-6.3 Astra at the hashes above, with R3(b) in the labelled sense. That is their review by a different model. I checked them again and agree. This report adds no result to the study. The two displayed remarks above only correct the first report and explain its scope.

I did not review the study's README, the shared documents, PR149 or PR150. The README and the register still call PR148.6–8 proposed, which is for the coordinator to update. No numerics or tests were run. Scripts only hashed files, checked links and extracted the text of the cited paper.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for the accepted edition of `conformal.md` at the exact hash above. **Status: accepted, no residual objection.**
