# Independent review of R37

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [conformal-refinement.md](../conformal-refinement.md) at SHA-256 `0258e1a31fe6bc4955d54de6bca6a4073dff2fd057860b49e5c2fca8f925b95f`.*

**Verdict.** R37.1 and R37.2 are accepted, conditional on R35 §§1–2 and A81 §§1–2 on one common comparison extraction, with both R33 tests at one $\lambda$ on both sequences. No step fails. Two places are compressed and are read as indicated below. The countable-ratio remark in the scope is not part of the accepted statement.

## Findings by step

- **§1 inputs.** $I$ has length below $\pi\min(1,x)$, so $I$ and $I/x$ are both shorter than half of their rings, as A77 and A81 require. W36 Lemma 1 supplies $h$ with $h(I/x)=I$.
- **§1 ⟨1⟩1.** $h'=x$ on $I/x$ pushes $f_x$ to $f$, so R35.2 and the push-forward of flows give $\psi(e^{sT^\pm(f)})$ equal to the target flow up to phase. W36 Lemmas 2–3 extend this to supported diffeomorphisms with phases chosen for strong convergence. In ⟨2⟩QED the replacement by a supported pair uses W36 Lemma 1 and R31.2 step 1. Correct.
- **§1 ⟨1⟩2 (Möbius contraction).** I verified $n((a-1)/s)\bar n(s)n((a^{-1}-1)/s)=\begin{pmatrix}a&0\\s&a^{-1}\end{pmatrix}$ and the lift argument on the simply connected parameter set. The matrix coefficient argument gives invariance under positive diagonals and then under the opposite unipotents. In ⟨2⟩2 the dilation $u\mapsto e^{-j}u$ sends the special conformal maps fixing $u=0$ to the identity under $g_j^{-1}(\cdot)g_j$, so every weak cluster point of $U_1(g_j)\xi$ is fixed by those groups on each ray, hence by both Möbius covers. Joint invariance forces $L^+_0=L^-_0=0$, and the simple ground of $H$ gives the vacuum line. The constant coefficient along $\Omega$ identifies the limit. Correct.
- **§1 ⟨1⟩3 and QED.** Weak cluster points of $\operatorname{Ad}U_1(g_j)(A)$ lie in $B(I)$ and are fixed by their value on $\Omega$, by separation in A66.3. With (1) and Möbius invariance of the target vacuum, $\omega'\circ\psi$ is constant along the sequence, and normality passes the bounded weak limit. Correct.
- **§2 ⟨1⟩1 and ⟨1⟩2.** $W_1=U'_1(h_*)^*F_1$ implements $\phi$ on $B(I)$, which is the hypothesis of A81.2. Correct.
- **§2 ⟨1⟩3 (corrected endpoint transport).** By A81.2 (2), $W_pBW_1^*$ is implemented by the unchanged coupons on the cells of $K$, which occupy $K/x$ on the target, and $U'(h_*)$ carries the exterior of $K/x$ to that of $K$ by R34.3. In ⟨2⟩QED, $U(g)=U(\tilde g)U(\tilde g^{-1}g)$ with $\tilde g^{-1}g$ the identity near $\overline K$, so its joint implementer lies up to phase in the exterior and cancels across $B$ and its image. Step 2 then intertwines $U(\tilde g)$ up to one phase on the joint space. Correct.
- **§2 ⟨1⟩4.** Applying (2) to $\Omega'$ uses $F_1^*\Omega'=\Omega$ and vacuum invariance of the honest Möbius action on $G$ (R34.1). Density of $B\Omega$ in $G_p$ follows from A68.3 and A70.2. Correct.
- **§2 ⟨1⟩5 (compressed).** The Trotter formula for finitely many generators follows from the R35.2 step 2 argument unchanged, and the phases converge because both sides converge strongly to unitaries. The last sentence is read as applying the isotopy argument of W36 Lemma 2 to a global isotopy in $D$, which is convex, with each time-one flow split by a partition of unity. With that reading the step is correct.
- **§2 ⟨1⟩QED.** Uniqueness on the unit follows from the neutral family rule and vacuum preservation. On $G_p$ it follows from the endpoint rule on the dense vectors $B\Omega$. When R36 applies on both sequences, $R=V$ and $R'=V'$ at the same angle, so $F$ intertwines the lattice spatial actions. Correct.

## Scope of acceptance

Accepted as stated, for one positive finite ratio $x$ on the stated common comparison extraction. The diagonal construction for countably many ratios in the scope is plausible but not proved in numbered steps, and is not covered by this review. No canonical comparison across unrelated extractions and no embedding of finite word algebras is claimed. The R33 tests remain open inputs.
