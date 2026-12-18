# Independent review of A68

*Signed by Claude Opus 5.5 (dispatch claude-opus-5-5), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [charge-support.md](../charge-support.md) at SHA-256 fa9c709ae674509dae1feda610731574400392fe5dc8d0c6d2e8740eec0b5a75.*

**Verdict.** A68.1, A68.2 and A68.3 are accepted on this revision. The hypotheses are those of A48 §§2–3 with uniform cups, buffered crossings and $\mathcal D>1$ on one fixed joint local extraction. Applicability stays conditional on the A44 (R) input inherited through A48 and A53. No numbered step needs repair. Two steps rely on a fact that the text leaves implicit, and a short supplement below makes each explicit. The sentence in **Scope** about keeping the conjugate endpoint is an unproved remark and is outside the accepted scope.

## Findings by step

- **A68.1 ⟨1⟩1.** At sources $20n$ and targets $n$ the ratio is $x=1/20$ and the source chart has length $|I|/20<\min(1/2,x)$ for every proper $I$. A65.2 then gives injectivity of the unit coordinate even when $|I|>1/2$, where A62.1 alone would not. Successive subselection for the finitely many target punctures keeps the earlier maps by the persistence clause of A62.1. The original inner algebras persist because on any further subsequence $\mathcal R\subseteq\mathcal R_{\rm sub}\subseteq\mathcal W_{\rm sub}\subseteq\mathcal W=\mathcal R$ by the two sides of L83.3 (5). This settles the concern about subsequences in §1. The conclusions concern the algebras of the original extraction.
- **A68.1 ⟨1⟩2 (joint against coordinate surjectivity).** The proof does not assemble a joint statement from coordinatewise surjections. ⟨2⟩2 takes one joint lossless generator, lifts its joint finite action to one bounded coupon and extracts one source weak limit $A$. A62.2 ⟨1⟩2 applied in each target copy gives $\Phi_z(A)$ equal to the $z$ coordinate of that same generator. So the joint generator equals $\bigoplus_z\Phi_z(A)$. The joint map has kernel $\bigcap_z\ker\Phi_z=0$ because $\Phi_1$ is injective. Its range is therefore a von Neumann algebra by the argument of A62.2 ⟨1⟩4. Together with ⟨2⟩1 and the definition (5) of $\mathcal A(I)$ this gives equality of the range with $\mathcal A(I)$. Restriction to $H_1$ is then $\Phi_1$ composed with the inverse of the joint map, hence injective.
- **A68.1 ⟨1⟩3.** A58.2 states that $V(x)$ acts separately on each puncture and moves the joint net covariantly. Rotation therefore commutes with restriction to $H_1$ and transports injectivity from centred arcs. The step cites A58.2 without quoting this clause. Supplement S1 records it. Nested arcs and time translates are correct as written, since $D=\bigoplus_z D_z$.
- **A68.1 ⟨1⟩QED (common lifts).** A66.1 gives $\mathcal M'\subseteq M(L)$ for every proper $L$. For overlapping $I,K$ a component of $I\cap K$ contains a proper arc $L$, and injectivity on $\mathcal A(I)$ and on $\mathcal A(K)$ identifies both lifts with the lift in $L$. Commutation of the lift with $\mathcal A(K)$ follows because the commutator lies in $\mathcal A(K)$ and restricts to zero. Accepted.
- **A68.2 ⟨1⟩1 (kernel propagation).** The kernel of a normal homomorphism is a weakly closed ideal, so $R_I$ is central in $M(I)$ and $Q_J$ is a kernel projection on $J$ by compatibility. In ⟨2⟩2 the time intertwining of A68.1 places $\tau_t(R_I)$ below $R_{I'}\le Q_J$ for small $|t|$. Boundary uniqueness for $D_1\ge0$ then gives invariance of $Q_JH_1$ under all times, as in A65.2 ⟨1⟩2. A66.2 applies since $Q_J$ is a stationary projection in a proper arc algebra.
- **A68.2 ⟨1⟩2.** With $I\Subset J$ one has $R_I\le Q_J$. Since $Q_J\in\mathcal M'$ has a common lift killed in $z$ on $J$, it is killed on every $K$, so $Q_J\le R_K$. Interchanging gives equality of all $R_I$. Accepted.
- **A68.2 ⟨1⟩3 and ⟨1⟩QED (bound (1)).** The lift $\widehat R$ lies in a lossless algebra on a slightly larger basis region, so L78.3 supplies unitary representatives of $2\widehat R-1$ on the full sequence. Real parts and $u\mapsto(1+u)/2$ give positive contractions converging with adjoints. On an arc of fraction below $1/2$ the A53.2 (5) exponent satisfies $c(N-m)/(N\tau)\ge c/(2\tau)$, with $T_0,L_0$ met for large $N$ at $\tau\le 1/(2L_0)$. The $z$ expectation tends to $\omega_{z,\beta}(\pi_z(1-S_z))=0$ by weak convergence of the words and the uniform heat tails. The constants of A53.2 are uniform in $z$, so $C$ is $K$ times the number of punctures and $1-\prod_zS_z\le\sum_z(1-S_z)$ gives (1). The identification of the A53 heat time with $\beta$ holds up to the fixed normalisation of A48 and only renames $c$. Accepted.
- **A68.3 ⟨1⟩1.** The exterior representatives of $\widehat P$ are joint words on an arc disjoint from the fixed coupon support, and A54.2 gives exact intertwining at each size. Both coupon maps and the words converge with adjoints on the full sequence, so L78.3 ⟨1⟩1 passes both products. The square $B_n^*B_n=\pi_1(t_n^\sharp t_n^{\sharp*})$ is a bounded word in the support, and its joint weak cluster point lies in $\mathcal A(I)$ by the weak side of L83.3 (5) with unit coordinate $B^*B$. Accepted.
- **A68.3 ⟨1⟩2 (exterior commutant implementation).** With $N_n$ the commutant of the joint word algebra on the cells of $K$, the finite bicommutant gives $N_n'$ equal to that word algebra. Its subsequential compressions lie in $\mathcal A(J)$ through a basis region between $K$ and $J$. The second identity of L78.3 (4) in the form $\mathcal R(N)=\mathcal W(N')'$ then gives $\mathcal A(J)'\subseteq\mathcal R(N)$. Elements of $\mathcal R(N)$ have uniformly bounded representatives converging with adjoints on the **full** sequence, so no subsequence enters $\mathcal F_z(I)$. The finite sector projections commute with the word actions and satisfy $e_{z,n}V_n=V_ne_z$, so $e_{z,n}X_ne_{1,n}\in N_n$ implements $e_zXe_1$. These are exterior intertwiners from $1$ to $z$ for the words on the cells of $K$. A54.2 writes each as $B_z(t_n)$ with $\|t_n\|\le\sqrt{d_z}\sup_n\|X_n\|$ on the cells of $K^c$, which lie in a fixed compact subarc of $I$ because $K\supset\overline{I^c}$. Accepted.
- **A68.3 ⟨1⟩3.** The projection $[\mathcal A(J)'\Omega]$ lies in $\mathcal A(J)''=\mathcal A(J)$ and is the least projection there fixing $\Omega$. The lift $\widehat P$ fixes $\Omega\in H_1$. For another such $E$ the element $(1-E|_{H_1})P$ lies in $M(J)$, kills $\Omega$ and vanishes by separation on $H_\Omega$ from A66.3. Order reflection through the isomorphism of A68.1 gives $E\ge\widehat P$. Accepted.
- **A68.3 ⟨1⟩QED (exact orbit in every arc).** For every proper $I$ a proper $J\supset\overline{I^c}$ exists, so (2) holds for every $I$ and $z$. The inclusion $e_z\overline{S}\subseteq\overline{e_zS}$ and $e_zX\Omega=e_zXe_1\Omega$ give the reverse inclusion. The step calls $P$ a minimal central projection by A66.3 without deriving it, and it uses that $S_z$ is central in $\mathcal M$. Supplement S2 supplies both. The final assertion for $P=1$ follows from $B^*B\in M(I)$ and separation. Accepted.

## Supplements

These are added steps for the record. They change no claim.

**S1.** *Inputs.* A58.2 and the joint net $\mathcal A$. *Output.* For every real $x$ and $A\in\mathcal A(I)$ one has $(V(x)AV(x)^*)|_{H_1}=V_1(x)(A|_{H_1})V_1(x)^*$.

**⟨1⟩1.** $V(x)=\bigoplus_zV_z(x)$.

**Proof.** A58.2 states that the action is separate on each puncture.

**⟨1⟩QED.** Restriction to the reducing subspace $H_1$ commutes with conjugation by an operator that $H_1$ reduces. Hence a nonzero element of the kernel of restriction on a rotated arc rotates back to a nonzero element of the kernel on the centred arc, and A68.1 ⟨1⟩1–2 exclude it.

**S2.** *Inputs.* A66.3, A68.2 and $P$ the projection onto $H_\Omega$. *Output.* $\pi_z(P)\ne0$ if and only if $P\le S_z$.

**⟨1⟩1.** $S_z$ lies in the centre $\mathcal M\cap\mathcal M'$.

**Proof.** A68.2 gives $S_z\in\mathcal M'$ and the kernel description places $S_z$ in $M(I)\subseteq\mathcal M$.

**⟨1⟩2.** For every central projection $Z$ one has $ZP\in\{0,P\}$.

**Proof.** $ZP$ commutes with $\mathcal M|_{H_\Omega}$, whose commutant is $\mathbb CP$ because A66.3 gives the restricted global algebra $B(H_\Omega)$. A projection in $\mathbb CP$ is $0$ or $P$.

**⟨1⟩3.** $\pi_z(P)=0$ if and only if $PS_z=0$.

**Proof.** By A68.2 the kernel on $M(I)$ is $(1-S_z)M(I)$, and $P\in M(I)$ by A66.3. So $\pi_z(P)=0$ exactly when $P=(1-S_z)P$.

**⟨1⟩QED.** By ⟨1⟩1 and ⟨1⟩2, $PS_z$ is $0$ or $P$. By ⟨1⟩3 the first case is $\pi_z(P)=0$ and the second is $P\le S_z$.

## Scope

- **Accepted.** A68.1 for every proper arc and every puncture on the fixed extraction, including arcs longer than half a turn. A68.2 with a single central $S_z$ for all arcs and the bound (1) at sufficiently small $\beta$, hence $S_*\ne0$. A68.3 with the closure in (2), allowing coupon norms to grow with accuracy, and full-sequence convergence with adjoints of the single endpoint map.
- **Conditional.** Everything inherits A44 (R) through A48 and A53. The suppression of seam multiplicities in A68.1 ⟨1⟩2 ⟨2⟩QED is accepted as stated on the identical coordinate comparisons of A48.3. A reader using a multiplicity space should rederive the commutant in A68.3 ⟨1⟩2 there, since $N_n$ then also contains maps between seam copies.
- **Not accepted or not reviewed.** The **Scope** sentence on keeping the conjugate endpoint through A54.3 has no proof in the study. Equation (1) does not decide whether $P\le S_*$, and the study does not claim it. Whether $P=1$, identification of sectors and conformal covariance remain open.
