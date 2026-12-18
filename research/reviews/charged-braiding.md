# Independent review of A75

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [charged-braiding.md](../charged-braiding.md) at SHA-256 `b821aa5584005aa6cd03851829581d331f866ccb2f00403df2fdab08abc26682`.*

**Verdict.** A75.1 and A75.2 are accepted on this revision as stated. They hold under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$, on the common extraction and cut line of A70.2, and conditional on the accepted A70 and A71 and on A72 as accepted in [its review](charged-simplicity.md). They inherit A44 (R) and the A68 seam copy caveat. No numbered step needs repair. The realisation of sums on $G$ at §2 ⟨1⟩4 is compressed, and supplement S1 supplies the commutation it needs. The **Scope** paragraph lies outside the numbered argument and is consistent with it. The symbol $\mathcal E$ for the category clashes with $\mathcal E_p(I,J)$ of A72. This is notation only.

## Conventions checked

By A71.2 ⟨1⟩2, $W_{p,q}=T^p_qU_q$ adds $q$ first and conjugates $\pi_{pq}$ to $\rho_q\circ\rho_p$. So the outer endomorphism is the first charge added and the added charge is the left tensor factor. Hence $\rho_x=\rho_{\bar x_1}\circ\cdots\circ\rho_{\bar x_k}$ carries the puncture $\bar x_k\cdots\bar x_1=a_x$, and $\rho_{xy}=\rho_x\circ\rho_y$ with $a_{xy}=a_ya_x$. Labelling by duals turns the order reversal of punctures into a covariant tensor structure, and the contravariance of $K$ cancels that of $f\mapsto f^\vee$. With $A:\rho\to\tilde\rho$ and $B:\sigma\to\tilde\sigma$, $A\times B=A\rho(B)$ maps $\rho\sigma\to\tilde\rho\tilde\sigma$, and (3) is the usual $\sigma(A^*)B^*A\rho(B)$ with the F21 §2 normalisation.

## Findings by step

- **§1 ⟨1⟩1.** At ⟨2⟩1 the family of $K(v)W_x$ is $K(v\otimes1_q)T^x_q$ by iterating A70.3 (2) and its channel resolutions. At ⟨2⟩QED, $K(vv'^*)=K(v')^*K(v)$, so $B_h$ is a sum of polarised neutral squares of charge $w$ endpoints, local by A70.2. Then $K(v'\otimes1_q)^*K(v\otimes1_q)=K(vv'^*\otimes1_q)$ gives (2). Formula (2) is used later with reducible $q=a_x$, which the direct sums of A70.2 cover.
- **§1 ⟨1⟩2.** The induction uses $\rho_x\circ\rho_p$ for the last letter and the first line of A70.3 (2) with $B=U_p$. Intertwining of $B_h$ uses $W_xW_x^*=P_{a_x}$ and $K(h)\pi_{a_x}(A)=\pi_{a_{x'}}(A)K(h)$.
- **§1 ⟨1⟩3.** I checked $J_v^*J_{v'}=U_w^*K(v'^*v)U_{w'}=\delta_{v,v'}P$ and $J'_{v'}J_v^*=W_{x'}^*K(vv'^*)W_x=B_{vv'^*}$. The compressions $J'^*_{v'}ZJ_v$ are local arrows between simple endomorphisms built from the same fixed $U_w$, so A72.2 applies. The count $\sum_wN_w(a_x)N_w(a_{x'})=\dim\mathrm{Hom}(a_{x'},a_x)$ and independence from $G_w\ne0$ give the bijection. Composition uses $K(f'^\vee)K(f^\vee)=K((f'f)^\vee)$, and adjoints use the unitary dual functor.
- **§1 ⟨1⟩4 (tensor composition).** The adjoint of the A70.1 naturality $K(1\otimes f^{\vee*})T^{y'}_{a_{x'}}=T^{y'}_{a_x}K(f^{\vee*})$ gives $K(f^\vee)T^{y'*}_{a_x}=T^{y'*}_{a_{x'}}K(1_{a_{y'}}\otimes f^\vee)$. Then $K(1\otimes f^\vee)K(g^\vee\otimes1)=K(g^\vee\otimes f^\vee)$ and $(f\otimes g)^\vee=g^\vee\otimes f^\vee$ under $\overline{XY}\cong\bar Y\bar X$. The product standard solutions of the canonical unitary dual functor make this identification coherent.
- **§2 ⟨1⟩1 (separated words).** For one letter each, with $p=a_x$ on the right and $r=a_y$ on the left, A70.3 (3) reads $T^p_rU_r=K(c_{p,r})T^r_pU_p$, which is the claim. I verified the two-letter case $x=(x_1,x_2)$ by hand. The two interchanges give $K(1_{p_2}\otimes c_{p_1,r})K(c_{p_2,r}\otimes1_{p_1})=K(c_{p_2p_1,r})$ by the hexagon, with $K$ reversing the order. The general block interchange is the same induction.
- **§2 ⟨1⟩2 (dual of the braiding).** I checked both naturality identities with $c_{\bar XX,\bar Y}=(c_{\bar X,\bar Y}\otimes1_X)(1_{\bar X}\otimes c_{X,\bar Y})$ and $c_{X,\bar YY}=(1_{\bar Y}\otimes c_{X,Y})(c_{X,\bar Y}\otimes1_Y)$, together with $c_{\cdot,1}=1$. Substituted into the nested evaluations, both sides of (T) of A1 reduce to the displayed map. Graphically both are two nested caps crossing once with the $X$ arc over the $Y$ arc. Since (T) determines the transpose, $(c_{X,Y})^\vee=c_{\bar X,\bar Y}$ and not its reverse.
- **§2 ⟨1⟩3.** $L(c_{X,Y})=W_{yx}^*K(c_{a_x,a_y})W_{xy}=W_{yx}^*W_{yx}=1_G$ in the separated order, which forces $\rho_x\rho_y=\rho_y\rho_x$. Every local unitary transport is $L(\alpha)$ for a unitary $\alpha$ by A75.1, and then $(B\times A)^*(A\times B)=L((\beta\otimes\alpha)^*c_{X,Y}(\alpha\otimes\beta))=L(c_{X,Y})$ by naturality. The orientation agrees with F21 §2 and with the direction of A70.3 (3) recomputed in the A70 review.
- **§2 ⟨1⟩4.** Formal sums with matrices of arrows are the additive envelope, and projections split by full faithfulness in a semisimple category. For sums realised on $G$, A69.2 applies because its output names the vacuum component. The exchange of separated realised sums needs their commutation, which the step leaves implicit. See S1.
- **§2 ⟨1⟩QED.** Hexagons and coherence transfer through the strict fully faithful tensor functor of A75.1. Accepted.

## Scope

- **Accepted.** A75.1 as a fully faithful unitary strict tensor functor from words in present simples of $Z(\mathcal C)$, with coherent identifications, to localised endomorphisms of $\mathfrak A$ on the cut line with local arrows, including changes of endpoint choices. A75.2 that the separated exchange in the F21 §2 convention equals $L(c_{X,Y})$, independent of separated realisations and local unitary transports. The extension to a braided equivalence of $\mathcal E$ onto the category generated by words, finite sums and subobjects with local arrows, with a formal zero object.
- **Conditional.** Acceptance of A70, A71 and A72. A44 (R) through A48, A53 and A54.3, and the A68 seam copy caveat. All objects are relative to the fixed extraction, the cut line and $P$.
- **Not claimed and not accepted.** Arrows that are bounded intertwiners but not local. Line Haag duality or strong additivity. Transport through the cut and the exchange after a full winding. Absence of further sectors. That every simple of $Z(\mathcal C)$ is present. Conformal covariance.

## Supplement

**S1.** *Inputs.* Present-simple words $x_i,y_j$ realised on $\mathfrak A$ by A75.1, with every $\rho_{x_i}$ localised in a bounded interval $I_R$ and every $\rho_{y_j}$ in a bounded interval $I_L$ strictly left of $I_R$. Isometries $s_i\in M_P(I_R)$ and $s'_j\in M_P(I_L)$ with $\sum_is_is_i^*=\sum_js'_js_j'^*=1_G$ from A69.2. Put $\sigma=\sum_is_i\rho_{x_i}(\cdot)s_i^*$ and $\tau=\sum_js'_j\rho_{y_j}(\cdot)s_j'^*$. *Output.* $\sigma\tau=\tau\sigma$ on $\mathfrak A$.

**⟨1⟩1.** $\rho_{x_i}(s'_j)=s'_j$, $\rho_{y_j}(s_i)=s_i$ and $s_is'_j=s'_js_i$.

**Proof.** A71.2 makes each letter endomorphism the identity on intervals disjoint from its support, so the same holds for compositions. Locality of the neutral net gives the commutation.

**⟨1⟩2.** $\rho_{x_i}\rho_{y_j}=\rho_{y_j}\rho_{x_i}$.

**Proof.** A75.2 ⟨1⟩3 with $x_i$ to the right of $y_j$.

**⟨1⟩QED.** For $A\in\mathfrak A$, ⟨1⟩1 gives $\sigma\tau(A)=\sum_{i,j}s_is'_j\rho_{x_i}\rho_{y_j}(A)s_j'^*s_i^*$ and $\tau\sigma(A)=\sum_{i,j}s'_js_i\rho_{y_j}\rho_{x_i}(A)s_i^*s_j'^*$. These agree by ⟨1⟩1 and ⟨1⟩2.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then the study at the stated SHA with A1 (T) and (S), A54.2, A69.2, A70, A71, A72, F21 §2 and the signed reviews of A70 and A71. I recomputed the composition order of $\rho_x$ and $a_x$, the matrix units in §1 ⟨1⟩3, the tensor formula, the two-letter block interchange, both naturality identities in §2 ⟨1⟩2 and the separated exchange. I ran no numerics. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
