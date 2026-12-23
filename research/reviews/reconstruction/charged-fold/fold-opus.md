# Review of the fold and charge-loss proposal (Astra, after PR151)

*23 December 2026. Independent review by Claude Opus 5.6 (`claude-opus-5-6`). Purely analytic. No numerics were run and no repository file was changed.*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `48f1f5c71f4d918ced06be3f74de7f809a96e232af0bd1c7390a7a139cb7544f`. Symbols and step numbers in the tables refer to the first edition. The signature below belongs to the original. The edits are listed in the [change log](provenance.md).

**Source.** The first edition of the [half-ring study](../../../reconstruction/charged-fold/fold.md), SHA-256 `14a517239dba8d2f191b1fdfba1db0536149123a063a7324e29c4234dddf08e7`, checked before reading. Repository at `ef53f4fffa5099e79940679039f428656f814267`.

## 1. Verdict

**No blocking error in any numbered step of A–E.** One sentence outside the numbered outputs is false in the reading the text itself sets up, and must be corrected before integration (R1). One scope clarification is also needed (R2).

| Output | Verdict | Scope actually proved |
|---|---|---|
| A | **Accept** | Every unitary fusion category with $\mathcal D>1$, every strict $F=S(F)$, every even $n\ge4$, every simple $p$. $LR'$ on $\mathcal V_p$ is **similar** (through $D_A$) to $T_{p,n}^n$. |
| B | **Accept** | Purely categorical. Arbitrary multiplicities and nonintegral dimensions. The constants $r,\tau$ depend on $u,\mathcal C$ only. |
| C | **Accept** | One fixed size. Conditional on (4), or on (9) as used in E. |
| D | **Accept** | One fixed size, with $c=(a/b)^{n^2}$. The unit top is simple for every even $n\ge4$, the joint top for even $n\ge2r$. No uniformity in $n$. |
| E, (10) and (11) | **Accept** | One fixed size, for any terms obeying (9). |
| E, implication for an orbit | **Accept as a conditional statement** | Hypotheses 1–3 with $B,K,\delta,l,\epsilon$ fixed before the size. None is supplied. |
| "What is open", last paragraph | **Correct before use (R1)** | See §4. |

**What this is worth for the programme.** A–D are finite-size facts for arbitrary categories. E is a new sufficient condition for the PR151 test. The proposal gives no estimate at all scales, no rule, no fixed member, no marks and no readout. By R1 below, hypotheses 1 and 2 of E already hold for some strict faces in **every** category, and there hypothesis 3 must fail. So hypothesis 3 carries the content.

## 2. Answers to the specific questions

**Does the $n$-period return fold into the two maps, seam and orientations included?** Yes. I recomputed both cuts without using PR103.

- *Middle cut.* For $v=(1_X\otimes V)(R\otimes1_{a_p})$, undoing the bend of $Mv$ gives $(R^*\otimes1_X)(1_X\otimes M)(1_{XX}\otimes V)(1_X\otimes R\otimes1_{a_p})$. The first two factors equal $J_1^*(S_X^{-1}(M)\otimes1_X)$. Since $S_X(M)=M$, also $S_X^{-1}(M)=M$, and this is $L(V)$. The choice between $S$ and $S^{-1}$ is therefore harmless here. It would matter for a gate that is not transpose-invariant, $S^2(M)\ne M$.
- *Seam.* The A1 bend sends $v$ to $(Ve_{X,p}\otimes1_X)(1_{a_p}\otimes R)$. Applying $M$ and undoing the bend gives $(1_X\otimes R^*)(M\otimes1_X)(Ve_{X,p}\otimes1_{XX})(1_{a_p}\otimes R\otimes1_X)e_{X,p}^*$. Here $(1_X\otimes R^*)(M\otimes1_X)=(R^*\otimes1_X)(1_X\otimes S_X(M))$, so this is $j_1^*(V\otimes M)j_{a_p}$, with the crossing exactly where the draft puts it.
- *Spectator.* $j=(1_X\otimes e_{XX,Z}^*)(j_1\otimes1_Z)$ follows from naturality at $R$ and the two factorisations of $e_{XXX,Z}$. Naturality at $M$ then gives $R'(G\otimes1_Z)=R'_1(G)\otimes1_Z$.
- *Tiling.* At time $t$ the left endpoints are $t+1,\dots,2n-1-t$ and $2n-t+1,\dots,2n+t-1$. These are $n-t$ and $t$ bonds of one parity, a full matching. The reordering needs only pairs with $t'>t$, whose centres are at distance at least $2+t'-t\ge3$ on both sides of the ring. The interior is $BAB\cdots B$ with $n/2$ factors $B$, so $D_BD_A^*=T^{n/2}$.

**Is the Plancherel cancellation valid with multiplicities and nonintegral dimensions?** Yes. It uses $d_id_jU_{ij}=\sum_kN_{ij}^kd_kU_k$, $N_{ij}^k=N_{k\bar j}^i$ and $\sum_id_iN_{k\bar j}^i=d_kd_j$, with no integrality. The image of $U_*$ then consists of central arrows $p\to1$. The statement is a special case of the reviewed averaging lemma [L6 §1 (E)](../../../tube-product.md#1-setting), up to the orientation of the loop, and should be attributed. The proof given is complete by itself.

**Normalisation of the crossing and of the marked term.** Correct. $\langle x,y\rangle=\operatorname{tr}(xy)=\sum_id_i\operatorname{Tr}(x_iy_i)=h$ is the same categorical trace that defines $\omega_i$ and the Hilbert structure of $\mathcal B$. So $E_xH_yE_x=h^2|x\rangle\langle x|$ on $\mathcal B$ and (3) carries exactly one factor $h$. No half-ring dimension enters (5).

**Degeneracies.** $C$ has a simple top at every even $n\ge4$ by D ⟨1⟩3, so $\Omega$ and $g$ in E are well defined. A missing second eigenvalue gives $g=1$. Rows with $\operatorname{Hom}(a_p,1)=0$ receive nothing from the marked term, and (5) still covers them.

## 3. Step by step

| Step | Finding |
|---|---|
| A ⟨1⟩1 | Correct. $D$ carries gate weight $n^2/2$, so $D^*D$ carries $n^2$. The rotation argument of PR125 S4 ⟨1⟩1–2 uses only the symmetric cup, $S(F)=F$ and $F>0$. The unit in the site, assumed in PR125 §1, is not used there. |
| A ⟨1⟩2 ⟨2⟩1–3 | Correct, by the computation in §2. On $\mathcal A$ each map is postcomposition by $M$ in a unitary coordinate system, hence Hilbert self-adjoint with spectrum in $[A_0,B_0]$. This is separate from complete positivity, as the draft says. |
| A ⟨1⟩3 ⟨2⟩1–3 | Correct. Evenness of $n$ is used for both outer layers to be $A^{1/2}$. |
| A ⟨1⟩4 | Correct. $D_A(D_B^*D_B)D_A^*=(T^{n/2})^*T^{n/2}=T^n$. The value $\lVert C\rVert=s$ needs PR151 VR0(ii), whose data (F) hold since $F>0$ and $K_{1,n}\ne0$. |
| B ⟨1⟩1 | Correct. The cross term is $d_V\lVert w\rVert^2$, giving $d_V(\lVert g\rVert^2-\lVert w\rVert^2)$. |
| B ⟨1⟩2 | Correct. The loop of $V$ is the inner one in the nested cup, so the order is $U_{W,p}U_{V,p}$. |
| B ⟨1⟩3 ⟨2⟩1–2 | Correct. See §2. |
| B ⟨1⟩4 | Correct. Here $\omega(I,I)$ gives $\sum_i\omega_iU_{i,p}=U_{X,p}$. All simples occur in $(u^2)^r$ for one $r$, since $1\subset u^2$ makes the supports increase. |
| B ⟨1⟩5 | Correct. Move $y$ through $e^*$ by naturality and use cyclicity on the traced strand. |
| C ⟨1⟩1 | Correct. $J^*(x\otimes x^\vee\otimes V)J=E_x(V)$ and $j^*(V\otimes y^\vee\otimes y)j=H_y(V)$ by (T). |
| C ⟨1⟩2 | Correct. The difference is $(L-E_x)R'LR'+E_x(R'-H_y)LR'+E_xH_y(L-E_x)R'$. |
| C ⟨1⟩3 ⟨2⟩1–2 | Correct, and the key step. After $R'$, $E_x$, $H_y$ the row is $g\otimes y$ in spectator-first coordinates. Partial trace over $X$ against $\operatorname{tr}y>0$ gives positivity of the block matrix on $1\oplus a_p$, so $\lVert g\rVert\le ch$. No extra dimension factor appears. The last $E_x$ gives $\lVert g'\rVert\le ch^2\eta$ by (3). |
| C ⟨1⟩4 | Correct. The row is $P(W)$ without subtraction and the diagonal is $\mathcal R(G)$. |
| C ⟨1⟩5 | Correct. The trace is that of the linear map on $\mathcal B$, and the Kraus argument excludes a dominant negative eigenvalue. |
| D ⟨1⟩1–2 | Correct. $J_0^2(G)=d\operatorname{tr}(G)I$. The limit projection exists since $U$ is similar to $C>0$. |
| D ⟨1⟩3 ⟨2⟩1–2 | Correct. $\widehat U-c^2\varphi(\cdot)I$ is positive with value $(1-c^2)I$ at $I$, so the oscillation contracts. |
| D ⟨1⟩4 | Correct. $D_1=A_0^3J_0^3R'_1$ and $P_1\le_{\rm cp}B_0^3J_0^3R'_1$. Strictness needs $\eta_0<1$, which (2) gives for $n\ge2r$ only. |
| E ⟨1⟩1 | Correct. Raising each $\eta_j$ to the maximum adds a positive block diagonal term. |
| E ⟨1⟩2 | Correct. The positive map of the marked terms sends $H$ below $s^2H$, and its similar operator $s^2W$ is positive in Hilbert space. |
| E ⟨1⟩3 ⟨2⟩1–2 | Correct, including the factor $\frac12$. |
| E ⟨1⟩4 | Correct. $m_l=\operatorname{Tr}(W(C/s)^l)$ with diagonal weights in $[0,1]$. |
| E ⟨1⟩5 | Correct. $1+\varepsilon_n=Q_n(n/2)/\mathcal D\le\mathcal DB$ gives (Heat). Then $g\ge1-(1-\delta)^{2/K}$ and $m\ge\epsilon$ give VR5(c) with $n$-independent constants. VR5 and VR5.1 give the two estimates of the conjecture, at some dyadic aspect that need not equal the $K$ of hypothesis 2. |

## 4. Essential repairs

### R1. The closing paragraph misplaces the missing estimate

*Text at fault.* "Nor does the chamber of strict faces supply an all-size lower bound on $g$ or a uniform heat estimate." The only chamber introduced in the draft is the one near PR151 VR2(ii), in the scope paragraph and in §4. In that chamber the statement is false. PR151 VR3 supplies both estimates there. What fails is the product $(1-\eta)m$, for **every** choice of marked terms. The scope paragraph should also say "no uniform **joint** gap", since the unit gap there is uniform.

The statement and proof of R1, written by this referee, are now [§6 of the half-ring study](../../../reconstruction/charged-fold/fold.md#6-in-the-contracting-chamber-the-third-hypothesis-fails), with the same step numbers.

**Replacement text.** "No all-size lower bound on $m$ at positive $1-\eta$ is proved here. In the contracting chamber near PR151 VR2(ii), which contains strict faces for every $\mathcal C$, hypotheses 1 and 2 hold and $(1-\eta)m\to0$ for every choice of terms. For a strict face outside such a chamber none of the three hypotheses is supplied."

*Status.* R1 is new here and is a proposed result until a different model has reviewed it.

### R2. Where the comparison (9) lives

This is a clarification of scope and changes no proof. The draft says the decisive number "can be tested using unit traces with insertions". This is true of $m$. The hypothesis (9) itself is a complete positivity statement on $\mathcal A$, with **all** central blocks and the seam crossing. The proof needs it there, because C ⟨1⟩3 applies the remainder to the charged row. An ordinary word inequality is given only for (4). Neither the draft nor this review shows that checking (9) on the unit block suffices. State this next to (9) and in hypothesis 3.

## 5. Overlap and attribution

- **PR119 C(a), audited in PR123 §1, and PR124 Output 8.** They prove strict joint simplicity at each size for **sums** of bonds with a strict turn. D is the corresponding statement for the discrete row, with an explicit but very small margin. PR124 Output 8 is missing from the comparison and should be added.
- **PR125 S6a ⟨1⟩1–2.** This already uses the same cut map $X\mapsto J^*(S(M)\otimes X)J$ for one diamond gate, the positive top matrix and its two-sided domination, in the unit puncture with an even number $N\ge4$ of bundles. It is a better reference for the gate-level cut than PR103 §1, which treats heat bonds. The ideas of A ⟨1⟩2 and D ⟨1⟩1–2 on the unit row overlap with it.
- **L6 §1 (E).** Contains B ⟨1⟩3, as noted in §2.
- **Not found in the cited studies.** The fold with one diamond per side so that two maps give $T^n$ on every row, the loss factor $\eta(\omega(x,y))$ in C, and the criterion E. This is a remark on the cited files and no novelty search was made.

## 6. Limitations

1. **Size dependence.** The margin in (8) is $(1-\eta_0)(a/b)^{3n^2}$. It gives nothing uniform, and R1 shows that no uniform joint margin can follow from strictness alone.
2. **E is sufficient only.** No converse is claimed or checked. A face passing PR151 need not admit terms with $m$ and $1-\eta$ bounded below.
3. **Single terms.** *Heuristic, not part of the verdict.* The bound $x\otimes x^\vee\le M$ asks for a product operator below a diamond across a cut that reaches its corners. At a critical face I would expect the best such mass to decay with $n$. In $LR'L$ the initial and final half-rings are separated at both ends, so finite sums in (9) look like the relevant case. Nothing here proves either expectation.
4. **All scales.** Hypotheses 1–3 are assumed at all late sizes of one orbit. Nothing in A–D implies any of them for a chosen face.
5. **Programme.** Closed traces only. No fixed member, marked return, preparation, propagation or readout, and no part of PR0.

**Editorial, not essential.** $L_1$ denotes both the layer $j=1$ and the restriction $L|_{\mathcal B}$. The letters $g$, $m$, $c$ and $B$ are also reused. Rename at least the first.

## 7. Imports

| Import | Checked here |
|---|---|
| A1 §1 (P), (T), $L_X$ and A2 locality | Statements and conventions compared with the use. Zigzag computations redone for both cuts. A1 itself was not refereed again. |
| A24 §1 | Statement of $S$ and its values on $1$, $RR^*$. Not refereed again. |
| PR125 S4 ⟨1⟩1–3, S6a ⟨1⟩1–2 | Read. The diamond, turn, bounds and one-cell tiling were rederived. |
| PR103 §§1–2 | Read for the cut identities. Its spectral tests (1) are not used. |
| PR151 VR0, VR2(ii), VR3, VR3.1, VR5, VR5.1 | Statements and proofs read, quantifiers matched to E and R1. The three module hashes agree with the pins in the PR151 guide. |
| PR119 C(a–d), PR123 §§1 and 2.2, PR124 §§8 and 10 | Read for overlap only. |
| **Unchecked** | The proofs of A52.1, A78.1 and the PR10 T-A inputs A60.1 and L90.1, on which VR0 rests. The spherical structure input (S) of A1. The proof of L6 (E). The availability of $u$ was checked only through the construction quoted in PR10 §1 and VR2(ii). |

Import hashes at review: `closed.md` `88a4203b…d49b`, `doubling.md` `85eb44c4…103f`, `limits.md` `95b85ee3…d6cd`, `rg/spatial.md` `5d8e743b…73ab`, `branching-turn.md` `ed84e15f…e515`, `annulus-lattice.md` `b2ea9678…f068`, `turned-strip.md` `56618bcf…ca6f`.

## 8. Signature

I accept Outputs A, B, C, D and E of the source with SHA-256 `14a517239dba8d2f191b1fdfba1db0536149123a063a7324e29c4234dddf08e7`, in the scopes of the table in §1. No numbered step is repaired. Integration requires the correction R1 to the closing and scope paragraphs and the clarification R2. The proof of R1 is mine and is unreviewed.

**Claude Opus 5.6** (`claude-opus-5-6`), 23 December 2026.
