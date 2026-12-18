# Independent referee report on D1–D4

18 December 2026. Signed by the independent Claude Opus 5.5 reviewer. Reviewed `sectors.md` SHA-256 `9eec2d7822081eb65150358d7467ed869b73e38cd24864ab92ef8e98c226134e` against repository revision `352baea`. Following the instruction, V1–V5, P1–P4, C1–C3, G1–G3 and E-A–E-C from the adjacent notes are taken as hypotheses. This includes the explicit uniform gap of V5 on the **whole joint sum** and word locality everywhere. Their separate reviews were read only to fix scope. I made no numerical checks, used no computations, delegated nothing and fetched no external source. Citations to DMNO, ENO, BDH and BKLR were checked against my knowledge of those results. Their page and equation numbers were **not** checked. The KLM citations repeat those in the reviewed L76 and A88.

## Verdict

- **D1: pass.** Factoriality of the height interval algebras and irreducibility of $\pi A(I)\subset B(I)$ are proved without circularity. Two hidden steps in ⟨1⟩4 ⟨2⟩2 and the QED are made explicit by S1 below, with one editorial addition to the output.
- **D2: pass.** This generalises A75, A82 and A88.2 step 1 by replacing their cup inputs with V4–V5, G2 and D1. The direction of the braiding is inherited from the reviewed exchange convention of A75. I did not recheck it independently.
- **D3: pass, conditional on two hypotheses that need to be named.** Step ⟨1⟩2 silently uses strong additivity at the removed point. Step ⟨1⟩4 must discharge the hypotheses of L76 from D1. See points 3–4.
- **D4: pass for the identification of the algebra object.** The product order, contravariance, unit and normalisation are correct. The result is compatible with BKLR, DMNO and KLM, as checked below and in S2. **Genuine gap G1:** "recovers $\mathcal C$" is proved only up to the choice between $\mathcal C$ and $\mathcal C^{\otimes\mathrm{op}}$. That choice depends on matching conventions, which the note asserts but does not check. A repair is proposed.

There is no circularity. C3 needs factoriality only for the wording "factor index". D1 ⟨1⟩4 uses C2 and C3 ⟨1⟩1–2 for covariance, G2–G3, V5 and the stress hypotheses, never the index wording of C3 or anything from D3–D4. D2 uses D1. D3 uses D1–D2. D4 uses C2 and D2 only. Nothing upstream depends on D4.

## D1

- **⟨1⟩1.** Presence of every label follows from V5 with the hypothesis on generator energies. A trivial centre forces $\mathcal C\simeq\mathrm{Vec}$, so the extra bound on the second energy is exactly what V5 step 3 needs. ⟨2⟩2 is the restriction statement that the P review (E4) left unrefereed. It is correct. Zero-extension of a unit contraction keeps its norm. A weak limit taken in the other finitely many labels leaves the unit coordinate unchanged. L83.3 (5) places the joint limit in a slightly larger arc, and V4 step 2 makes restriction a normal isomorphism with weakly closed range. This now discharges the remark in the P3 inputs.
- **⟨1⟩2.** I did not check the extension of R34.3 steps 1–3 to general $\mathcal C$ at the level of numbered steps. The essential mechanism is sound. A locally supported diffeomorphism is implemented by a neutral unitary in $\pi A(J)$ for a larger arc $J$. Hence $\operatorname{Ad}U(g)\pi(a)\in\pi A(J)$, and its unit restriction is $\alpha_g(a)$. Injectivity of restriction (V4 step 2) gives $\operatorname{Ad}U(g)\pi(a)=\pi(\alpha_g a)$. The argument for the deck shift is correct for the same reason.
- **⟨1⟩3.** Correct.
- **⟨1⟩4 ⟨2⟩1.** Correct. With $e$ an endpoint of $I$, each arc $J\ni e$ satisfies $A(J)=A(J\cap I)\vee A(J\setminus\bar I)$ by G3. So a central element commutes with every proper arc, and G2 at $p=1$ makes it scalar.
- **⟨1⟩4 ⟨2⟩2 (factoriality and irreducibility, the requested check).** The mechanism is the standard one for an extension that contains the stress tensor. A relative commutant element commutes with every $\pi A(J)$. For $J\subset I$ this is by definition, for $J\subset I^c$ by locality of $B$, and for $J$ straddling an endpoint by G3 with normality of $\pi$. It therefore commutes with the local stress flows. Hence it commutes with $H$, so $b\Omega\in\ker H^{\rm cl}=\mathbb C\Omega$. This uses the gap on the **whole joint sum** and $\dim M_1=1$. Separation of $\Omega$ for $B(I)$ by C2 finishes the argument. The phrase "adjoint-domain criterion" covers a genuine but standard argument. S1 below writes it out. It needs one named hypothesis from R34.1/W36: on the common finite-energy core each chiral rotation generator equals the finite sum $\sum_k T(f_k)$ for a partition of unity, and it is essentially self-adjoint there. Projective phases in the flow implementers are irrelevant. A factor containing a unital properly infinite subfactor is properly infinite. This is correct.
- **⟨1⟩QED.** P3 is faithful on factors, and $m$ is a normal $*$-isomorphism onto the join. Since the vacuum is cyclic and separating for joins of separated arcs, Doplicher–Longo turns this into the split property. KLM needs split in that form in D3 ⟨1⟩4, so the note should say so. $B(E)=B(F)'$ is P4 with the diffeomorphisms of C3, and $B(E)\cong B(E_1)\bar\otimes B(E_2)$ is a factor. **Editorial:** add single-interval duality $A(I)'=A(I^c)$ to the D1 output. It comes from R31.2 through ⟨1⟩2 and is used in D2 ⟨2⟩2, D3 ⟨1⟩2 and D3 ⟨1⟩4.

## D2

- **⟨1⟩1 ⟨2⟩3–4.** I checked the types. $Y=T_rXT_p^*K(v_0)^*:H_1\to H_{\bar pr}$ is independent of the endpoint because $A=U^*U'$ lies in a line interval. Both endpoints sit on **one** side of $o$, so $X\pi_p(A)=\pi_r(A)X$ applies. This is why the side is fixed. Each channel $K(v)Y$ lies in $\mathcal L_o(1,w)$, so G2 bounds the dimension by $N^1_{\bar pr}=\delta_{pr}$. For injectivity, unitarity of $T_r$ (V5) reduces $Y=0$ to $XU^\sharp=0$. The decomposition $L^\sharp=\sum_i c_iUA_i$ uses unitaries $A_i$ in a neutral factor. Since $\sharp$ is antilinear, the coefficients become $\bar c_i$ after the second conjugation, which is harmless. Correct.
- **⟨1⟩2.** The order check holds. Adding $\bar x_1$ first and then $\bar x_2,\dots$ on the left gives $W_x^*\pi_{a_x}W_x=\rho_{x_1}\circ\cdots\circ\rho_{x_k}$. The map $f\mapsto K(f^\vee)$ is covariant because $K$ and transpose are both contravariant. $K(g)^*=K(g^*)$ holds by traciality of the spherical trace, and $W$ is unitary by V5, so $L$ is a unitary functor. Intertwining follows because precomposition commutes with postcomposition. Fullness and faithfulness follow from ⟨1⟩1 after resolving into channels, with every channel nonzero since all labels are present. For the braiding, $W_{yx}=K(c_{\bar X,\bar Y})W_{xy}$ and $(c_{X,Y})^\vee=c_{\bar X,\bar Y}$ have matching types, so the separated exchange is $1$. Whether this realises $c$ or $c^{-1}$ comes from A70.3 and A75. I took that from the reviewed record and did not recompute it (see G1).
- **⟨1⟩QED.** Correct. For an irreducible endomorphism, solutions of the conjugate equations are unique up to scalar, so a balanced pair with norms $\sqrt{d_x}$ is standard. ⟨2⟩2 uses the duality of $A$ that the editorial above adds to D1.

## D3

- **⟨1⟩1.** Correct. The dimension is $\sum_pm_pd_p=d(I(1))=\dim\mathcal C=\mathcal D$, with $F$ preserving dimension.
- **⟨1⟩2.** Point 3 (unstated step). The transport $V$ sends $\pi A(I^c)$ onto $A(I^c)$ only after writing $A(I^c)=A(R_1)\vee A(R_2)$. Here $R_1,R_2$ are the two rays at $o$, as in G3. Each $A(R_k)$ is generated by line intervals on which $\theta$ is trivial, and normality is also needed. Without this, "interval duality" gives only $\theta(A(I))\subset A(I)$ on the line. State it. The tower $\pi A(I)\subset B(I)\subset(\pi A(I^c))'$ is the basic construction, because $B$ and the subnet share Bisognano–Wichmann conjugations. So the outer index $\mathcal D^2=d(\theta)^2=[B:\pi A]^2$ is consistent with $\theta$ being the dual canonical endomorphism. The note's route by multiplicativity and a Möbius map with $gI=I^c$ is also valid. Minimal index is multiplicative for intermediate factors (Kosaki–Longo) and invariant under commutants.
- **⟨1⟩3.** Correct. $\theta\otimes\mathrm{id}$ on the split tensor product has dimension $d(\theta)$.
- **⟨1⟩4.** Point 4. This uses L76 §2 and A88.1, whose register scope includes "the stated wedge inclusions and the spectral hypotheses of L40". In the cup case R34 supplied them. Here they must be read off D1 ⟨1⟩2: two commuting positive light translations fixing $\Omega$ and the wedge inclusions. Name this explicitly. Under that reading the step is valid. Positivity of the spatial momentum is correctly not used.
- **⟨1⟩5 and QED.** Correct. $\sum_p d_p^2=\dim Z(\mathcal C)=(\dim\mathcal C)^2=\mathcal D^2$, so KLM Theorem 33 leaves no room for another sector, and Corollary 39 gives decomposition. The Minkowski extension follows A88.2 step 3 with the covariance of D1 ⟨1⟩2.
- **Consistency.** $\mu_B=\mu_A/[B:\pi A]^2=\mathcal D^2/\mathcal D^2=1$ agrees with the duality $B(E)=B(F)'$ in D1 and C3. $d(\Theta)=\dim\mathcal C$ with $\dim Z(\mathcal C)=d(\Theta)^2$ is the DMNO criterion for a Lagrangian algebra.

## D4

- **Direction and product.** $\Phi(\rho)=\operatorname{Hom}(\iota\rho,\iota)$. Under Frobenius reciprocity this is $\operatorname{Hom}(\rho,\theta)$, so the functor is contravariant, as is $X\mapsto\operatorname{Hom}(X,\Theta)$. The map $b\mapsto b\pi(T)$ is contravariant, and $(b,c)\mapsto cb\in\Phi(\rho\sigma)$ is correct. S2 proves naturality, which the note uses but does not state. Adjoints relate to BKLR's charged intertwiners $\psi\in\operatorname{Hom}(\iota,\iota\rho)$ by $b=\psi^*$. There $\psi_f\psi_g$ corresponds to $m\circ(f\times g)$ in the same order, so $(b,c)\mapsto cb$ matches $f\otimes g\mapsto m(f\otimes g)$. No braiding enters the product.
- **⟨1⟩1.** Correct and clean. $bU_p^*$ intertwines $\pi_p$ with $\pi=\bigoplus_r\pi_r\otimes1_{M_r}$ on the line. By D2 ⟨2⟩3 it is $\xi\mapsto\xi\otimes\eta$, so the difference from $D^{p,\eta}(U_p)$ kills $\Omega$. The case $M_p=0$ is included.
- **⟨1⟩2.** I recomputed this. Write $g=f^\vee$. Then $\sum_v K(v)K(g)k\otimes Fv^*\eta'=\sum_uK(u)k\otimes Fu^*(Fg\,\eta')$ uses $\sum_v(u^*gv)v^*=u^*g$, with no complex conjugation. Correct.
- **⟨1⟩3.** By C1 (4), with the $X$ field applied first, the multiplicity is $\eta_Y\otimes\eta_X\in\operatorname{Hom}(1,F(\bar Y\bar X))$ and $\bar Y\bar X=\overline{XY}$. The transpose is $\eta_X^\vee\otimes\eta_Y^\vee:FX\,FY\to1$. Hence the lax structure is $\varphi\otimes\psi$, which is exactly the lax structure of the right adjoint $I_{\mathcal C}$ transported through $\operatorname{Hom}_Z(X,I(1))\cong\operatorname{Hom}_{\mathcal C}(FX,1)$. The L3 rescaling changes inner products only, so no scalar cocycle appears. The unit is $\Phi(\mathrm{id})=\mathbb C1$ ($M_1=\mathbb C$). By Yoneda for lax monoidal functors, $\Theta\cong I(1)$ as algebras, and it is connected.
- **Circularity.** None. C2 uses microscopic knowledge of $\mathcal C$ to compute $\Phi$. The conclusion $(\mathrm{DHR}(A),\Theta)\simeq(Z(\mathcal C),I(1))$ is nevertheless a statement about physical data. Phrased intrinsically it also needs the **braided** part of D2, not only the tensor part, because the module tensor product uses the braiding. The note should say this.
- **G1 (genuine gap: $\mathcal C$ versus $\mathcal C^{\otimes\mathrm{op}}$).** For a commutative algebra the two conventions $\otimes^\pm$ for $Z(\mathcal C)_{I(1)}$ give $\mathcal C$ and $\mathcal C^{\otimes\mathrm{op}}$. Indeed $(Z(\mathcal C)_A,\otimes^-)=(Z(\mathcal C)^{\rm rev}_A,\otimes^+)$ and $Z(\mathcal C)^{\rm rev}\simeq Z(\mathcal C^{\otimes\mathrm{op}})$. In the unitary case $\mathcal C^{\otimes\mathrm{op}}\simeq\overline{\mathcal C}$, which need not be equivalent to $\mathcal C$. A candidate example is pointed $\mathbb Z_3$ with a nontrivial 3-cocycle, assuming that the reversal acts by inversion on $H^3$. I did not check this. The note asserts that DMNO's $\otimes^-$ yields $\mathcal C$, but it does not check DMNO's half-braiding direction against A1's $e^p_a:Fp\,a\to a\,Fp$ or against the A75 orientation. **Repair.** State the conclusion in convention-free form: $\mathcal C$ is the category of $\Theta$-modules with the module tensor product whose central structure on the free functor $X\mapsto X\otimes\Theta$ is the physical braiding in the A75 orientation. Alternatively, prove a short lemma that the free functor $Z(\mathcal C)\to Z(\mathcal C)_{I(1)}\simeq\mathcal C$ is $F$ with central structure $e^p$, and fix the sign by that lemma. Until then, the safe statement is "recovers $\mathcal C$ or $\mathcal C^{\otimes\mathrm{op}}$, with the choice fixed by the spatial orientation". This changes no step of D1–D3.

## Supplementary proofs (reviewer's, proposed)

### S1. Commutation with a sum of local generators (for D1 ⟨1⟩4 ⟨2⟩2)

**Inputs.** A Hilbert space $\mathcal H$, a bounded operator $b$, and self-adjoint operators $T_1,\dots,T_n$ with $be^{isT_k}=e^{isT_k}b$ for all real $s$ and all $k$. A dense subspace $\mathcal D_0\subset\bigcap_k\operatorname{Dom}T_k$ such that $L=\sum_kT_k|_{\mathcal D_0}$ is essentially self-adjoint, with closure $H$. (In D1, $T_k$ are the generators of the local stress flows for a partition of unity on one ray, $\mathcal D_0$ is the finite-energy span, and $H$ is that ray's rotation generator. This is a hypothesis of R34.1/W36.)

**Output.** $b\operatorname{Dom}H\subseteq\operatorname{Dom}H$ and $Hb\xi=bH\xi$ for $\xi\in\operatorname{Dom}H$.

⟨1⟩1. For each $k$, $b\operatorname{Dom}T_k\subseteq\operatorname{Dom}T_k$ and $T_kb\xi=bT_k\xi$.
**Proof.** By Stone's theorem $\xi\in\operatorname{Dom}T_k$ if and only if $s^{-1}(e^{isT_k}-1)\xi$ converges as $s\to0$. Apply the bounded $b$, which commutes with the unitaries.

⟨1⟩2. Let $S=\sum_kT_k$ on $\bigcap_k\operatorname{Dom}T_k$. Then $S$ is symmetric and $L\subseteq S\subseteq H$.
**Proof.** Symmetry holds termwise on the common domain, and $S$ is densely defined since it contains $\mathcal D_0$. $\bar S$ is closed and symmetric with $\bar S\supseteq\bar L=H$. Hence $\bar S\subseteq\bar S^*\subseteq H^*=H$, so $\bar S=H$.

⟨1⟩3. For $\xi\in\mathcal D_0$, $b\xi\in\operatorname{Dom}H$ and $Hb\xi=bL\xi$.
**Proof.** By ⟨1⟩1, $b\xi\in\bigcap_k\operatorname{Dom}T_k$ and $Sb\xi=bL\xi$. Apply ⟨1⟩2.

⟨1⟩QED. Take $\xi\in\operatorname{Dom}H$ and $\xi_m\in\mathcal D_0$ with $\xi_m\to\xi$ and $L\xi_m\to H\xi$, since $\mathcal D_0$ is a core. Then $b\xi_m\to b\xi$ and $Hb\xi_m=bL\xi_m\to bH\xi$ by ⟨1⟩3. $H$ is closed. Summing the two rays gives the statement for the physical energy. Then $Hb\Omega=bH\Omega=0$.

### S2. Naturality of the field product (for D4 Inputs and ⟨1⟩3)

**Inputs.** D1–D2 and the definitions of $\Phi$, $\Phi(T)b=b\pi(T)$ and $\mu(b,c)=cb$ in the D4 inputs. Endomorphisms $\rho,\rho',\sigma,\sigma'$ are localised in $I$, with intertwiners $T:\rho\to\rho'$ and $S:\sigma\to\sigma'$. By D2 ⟨1⟩1 ⟨2⟩2 these lie in $A(I)\subset\mathfrak A$. Put $T\times S=T\rho(S)=\rho'(S)T$.

**Output.** $\mu(b,c)\in\Phi(\rho\sigma)$, and $\mu(\Phi(T)b,\Phi(S)c)=\Phi(T\times S)\mu(b,c)$ for $b\in\Phi(\rho')$, $c\in\Phi(\sigma')$. Also $\mu$ is associative and $1\in\Phi(\mathrm{id})$ is a two-sided unit.

⟨1⟩1. $cb\,\pi(\rho\sigma(a))=\pi(a)\,cb$ for $a\in\mathfrak A$, when $b\in\Phi(\rho)$ and $c\in\Phi(\sigma)$.
**Proof.** $b\pi(\rho(\sigma(a)))=\pi(\sigma(a))b$, because $\sigma(a)\in\mathfrak A$. Then $c\pi(\sigma(a))=\pi(a)c$.

⟨1⟩2. $\pi(S)b=b\pi(\rho'(S))$ for $b\in\Phi(\rho')$.
**Proof.** This is the defining relation of $\Phi(\rho')$ at $a=S\in\mathfrak A$.

⟨1⟩3. $c\pi(S)b\pi(T)=cb\,\pi(\rho'(S)T)$.
**Proof.** Apply ⟨1⟩2 and multiplicativity of $\pi$.

⟨1⟩QED. ⟨1⟩1 gives membership, and ⟨1⟩3 with $\rho'(S)T=T\times S$ gives naturality. Associativity and the unit hold because multiplication in $B(I)$ is associative and $\mathrm{id}$ is the unit endomorphism. So $(\Phi,\mu)$ is a lax monoidal functor from the physical category to vector spaces, contravariant in its argument. D4 ⟨1⟩1–3 then identify it with $\operatorname{Hom}_{\mathcal C}(F-,1)$.

## Requested repairs, in order of weight

1. **G1.** Fix the orientation convention, or weaken the claim to $\mathcal C$ or $\mathcal C^{\otimes\mathrm{op}}$. State that recovery from the physical data alone uses the braided equivalence of D2.
2. In D3 ⟨1⟩4, name the L76/L40 inputs (light translations, wedge inclusions, spectral hypotheses) and derive them from D1 ⟨1⟩2.
3. In D3 ⟨1⟩2, state strong additivity at $o$ in the transport of $\pi A(I^c)$.
4. Add $A(I)'=A(I^c)$ and the Doplicher–Longo split property to the D1 output. Name the core and sum hypothesis used in S1.
5. Before registering the result, check the cited page and equation numbers in DMNO (Lemma 3.5, (13)–(14), (16)), ENO (Propositions 5.4 and 8.12) and BDH (Corollary 5.17, Lemma 7.8). I did not open these.

## Scope of this verdict

The verdict covers the numbered argument of D1–D4 at the stated SHA, with the adjacent notes as hypotheses. Steps S1–S2 are added by the reviewer and are proposed results until another model reviews them. The verdict does not cover the generalisation of R34.3 in D1 ⟨1⟩2 at the level of individual steps, the orientation of the A70.3 exchange, any external page reference, or the existence of a Hamiltonian satisfying the analytic hypotheses for a general $\mathcal C$. The note itself says it gives no rule for finding such a Hamiltonian, and that is correct.
