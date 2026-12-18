# Can distinct surviving charges become the same representation?

*18 December 2026. A72, by GPT-6.3 Astra. [Review record](reviews/charged-simplicity.md).*

**Question.** The decomposition in [A71](charged-fusion.md) displays the expected summands. Could those summands have additional intertwiners?

**Idea.** A local operator invisible to the neutral measurements in a slightly larger region must have a scalar square. For a charged operator its conjugate has the same property. The adjoint formula bounds the number of orthogonal such operators. Time evolution would then supply an operator and its conjugate with opposite energy transfers out of the vacuum.

## 1. No invisible local charge

**Inputs.** Use [A70 §§1–3](charged-spectators.md) and A71 with their uniform cup and buffered crossing hypotheses, $\mathcal D>1$, the common extraction and cut line. Keep the notation $P,G,G_p,M_P,\pi_p$ of A71. Regard operators on these spaces as zero on their orthogonal complements when using the joint extraction. For bounded open intervals $I\Subset J$ of the line and simple $p$ set
$$
 \mathcal E_p(I,J)=
 \{B\in\mathcal F_p(I): B=BP,\quad
          BA=\pi_p(A)B\text{ for every } A\in M_P(J)\}.
$$
Here $\mathcal F_p$ is defined in [A68 §3](charge-support.md). By A70.3 the range of $B$ is in $G_p$. Write $B^\sharp=S_1$ for the conjugate of A70.2.

**Output A72.1.** One has $\mathcal E_1(I,J)=\mathbb C P$ and $\mathcal E_p(I,J)=0$ for $p\ne1$.

**⟨1⟩1.** $M_P(I)\cap M_P(J)'=\mathbb C1_G$ on $G$.

**Proof.** For a self-adjoint $X$ in this intersection, $[X,\tau_t(X)]=0$ for all sufficiently small $|t|$ by [L83.3 (6)](local-time-limit.md) and stationarity of $P$. The integration argument of [A66.3 step 4](arc-cyclicity.md) gives $X\Omega\in\mathbb C\Omega$ by the simple ground. Use separation on $G$ from A66.3, then take real and imaginary parts.

**⟨1⟩2.** Conjugation gives a conjugate-linear bijection of $\mathcal E_p(I,J)$ onto $\mathcal E_{\bar p}(I,J)$. On either space $B^*C$ is scalar times $P$.

> **⟨2⟩1.** The conjugate stays on the same component, with
> $$
>          (B A)^\sharp=\pi_{\bar p}(A^*) B^\sharp,\qquad
>          (\pi_p(A)B)^\sharp=B^\sharp A^* .                            \tag{1}
> $$
> These formulas hold for arbitrary supported endpoints $B=BP$ and local $A\in M_P(J)$, using a common larger chart.
>
> **Proof.** The support argument of A71.1 step 1 uses only that $B^*B$ is supported on $P$, so applies here. Take simultaneous endpoint representatives by A70.2 and joint neutral representatives with clearance as in A70.3 step 1. With $A_n$ on the whole common word the two coupons are $t_n(1_a\otimes A_n)$ and $A_n t_n$ for $a=Fp$. Their conjugates are $A_n^* t_n^\sharp$ and $t_n^\sharp(1_{\bar a}\otimes A_n^*)$ by the definition in [A54.2](arc-fields.md). All channel products and adjoints converge by A70.2. Uniqueness there gives (1).
>
> **⟨2⟩QED.** For an intertwining $B$, equate the right sides of (1). The conjugate is supported inside $I$ by A70.2 and double conjugation gives the inverse. The product $B^*C$ belongs to $M_P(I)$ by polarisation in A70.2, and commutes with $M_P(J)$ by intertwining, including adjoints. Apply step 1.

**⟨1⟩3.** With the inner product of step 2, $\dim\mathcal E_p(I,J)\le d_p^2$.

> **⟨2⟩1.** For a finite orthonormal list $B_i$ one has
> $$
>             \sum_i B_i^{\sharp *} B_i^\sharp\le d_p P .
> $$
>
> **Proof.** Write $T_{i,q}$ for their families. By A70.2 and polarisation $T_{i,\bar p}^*T_{j,\bar p}=\delta_{ij}P_{\bar p}$. Thus the sum of their range projections is bounded by $P_{p\bar p}$. Compress to the unit channel as in A71.1 step 4, substep 1.
>
> **⟨2⟩2.** For each $i$, $B_i^{\sharp *} B_i^\sharp\ge P/d_p$.
>
> **Proof.** Apply the same unit compression formula to the conjugate family, now for one operator. This gives
> $\|B_i\|^2/d_p\le\|S_{i,p}\|^2\le\|B_i^\sharp\|^2$
> by A70.2, where $S$ denotes the conjugate family. Use $\|B_i\|=1$ and the scalar square of step 2.
>
> **⟨2⟩QED.** The list has length at most $d_p^2$. Gram–Schmidt on each finite independent list gives the dimension bound.

**⟨1⟩4.** A nonzero $B\in\mathcal E_p(I,J)$ would give a nonzero endpoint $C$ and real $\nu$ for which $C\Omega$ and $C^\sharp\Omega$ are nonzero eigenvectors of energies $\nu$ and $-\nu$ respectively.

> **⟨2⟩1.** Choose $I\Subset I'\Subset J'\Subset J$. For all sufficiently small $|t|$,
> $B(t)=e^{itD_p} B e^{-itD_1}\in\mathcal E_p(I',J')$ and $B(t)^\sharp=B^\sharp(t)$.
>
> **Proof.** Apply A70.2 to the translates with the clearance in $I'$. For $A\in M_P(J')$, its backward translate belongs to $M_P(J)$ and is represented there compatibly by A68.1 and L83.3 (6). Use the intertwining identity for that translate.
>
> **⟨2⟩2.** The span of $B(t)$ for $|t|<\epsilon$ with a fixed sufficiently small $\epsilon>0$ has a time eigenoperator $C\ne0$.
>
> **Proof.** This span is finite-dimensional by step 3. Take a basis at finitely many times in the open interval. Small shifts in either direction keep those times in the interval, so preserve the span, and iteration gives invariance for all times. Translation preserves the scalar inner product since $P$ is stationary. Matrix entries are continuous by evaluation on $\Omega$. Simultaneous diagonalisation gives a continuous character $e^{it\nu}$ on a common eigenvector.
>
> **⟨2⟩QED.** By ⟨2⟩1 and conjugate linearity, $C^\sharp$ has the opposite character for small times, hence all times. Step 2 gives nonzero scalar squares for both. Apply them to $\Omega$ of energy zero.

**⟨1⟩QED.** For $p\ne1$ both lowest energies are strictly positive by [A48 §§2–3](charged-heat.md), contradicting step 4. For $p=1$ the endpoints are neutral words by A54.2. Use step 1 and the local representatives of $P$ from A68.2 step 3.

## 2. Intertwiners of the simple labels

**Inputs.** For present simple $p,r$ use A71.2 endomorphisms $\rho_p,\rho_r$ on $\mathfrak A$ and common bounded intervals of the cut line. A local intertwiner is an element $X$ of some $M_P(I)$ with $X\rho_p(A)=\rho_r(A)X$ for every $A\in\mathfrak A$. On the circle a net intertwiner means any bounded $T:G_p\to G_r$ commuting through the joint neutral actions on every proper arc, including arcs containing the cut.

**Output A72.2.** Both spaces of intertwiners are zero for $p\ne r$ and scalar for $p=r$, using a fixed endpoint for each label. Thus the present simples are irreducible and mutually inequivalent as representations of the circle net on these components. The local intertwiner multiplicities in A71.2 (3) are exact.

**⟨1⟩1.** A local intertwiner from the identity to $\rho_w$ vanishes for nonunit simple $w$ and is scalar for $w=1$.

**Proof.** For such an intertwiner $Y$, choose $I$ with clearance around $Y$ and $U_w$. The operator $U_w Y$ is an endpoint there by the product construction in §1 step 2. It belongs to $\mathcal E_w(I,J)$ for any larger bounded $J$ with $I\Subset J$, by multiplying the intertwining identity by $U_w$. Apply §1 and use the unitarity on $G$ and $U_1=1_G$.

**⟨1⟩2.** There is an injective linear map from the local intertwiner space for $p,r$ to the one from the identity to $\rho_{\bar p}\rho_r$.

> **⟨2⟩1.** Let $V$ be the unit isometry of A71.2 (3) for $\rho_{\bar p}\rho_p$ using $v_0=\bar R_p/\sqrt{d_p}$. Then
> $$
>        V=d_p^{-1/2} U_{\bar p}^* U_p^\sharp,\qquad
>        \rho_{\bar p}(X)V=d_p^{-1/2} U_{\bar p}^*(U_p X^*)^\sharp.
> $$
>
> **Proof.** The definition of $V$ and the normalised adjoint in A70.1 at $v_0$ give the first equality. Use the definition of $\rho_{\bar p}$ and (1) for the second.
>
> **⟨2⟩QED.** Send $X$ to $\rho_{\bar p}(X)V$. It is local by A71.2, and intertwines by applying $\rho_{\bar p}$ to the intertwining identity and using $V$. If it vanishes then $(U_p X^*)^\sharp=0$ by its component support and unitarity of $U_{\bar p}$. Double conjugation and unitarity of $U_p$ give $X=0$.

**⟨1⟩3.** The asserted local intertwiner spaces have the stated dimensions.

**Proof.** Resolve $\rho_{\bar p}\rho_r$ by A71.2 (3) for the object $r\bar p$. Composing with the adjoints of the local isometries embeds the space from the identity into the sum of the spaces in step 1. The unit occurs with multiplicity $\delta_{pr}$ by rigidity and simplicity. Step 2 gives the upper bound. The identity attains it when $p=r$. Applying the same resolution to a general product now gives exactly the multiplicities of its displayed simple summands.

**⟨1⟩4.** For every circle net intertwiner $T$, $X=U_r^*T U_p$ is a local intertwiner.

**Proof.** Choose a bounded interval $I$ with clearance around both endpoints. On its open circle complement $I^c$ both endpoints intertwine by the exterior property of A54.2 and A70.2, using joint inner generators and normality. Thus $X$ commutes with $M_P(I^c)$. Its zero extension to $H_1$ commutes with $M(I^c)$ since $P$ reduces that algebra. By A66.1 it lies in $M(K)$ for any bounded interval $K$ with $I\Subset K$ in the cut line. Compress back by $P$. The intertwining identity on $\mathfrak A$ follows on local intervals from that of $T$, then by norm continuity.

**⟨1⟩QED.** Step 4 is injective by unitarity. Apply step 3, using the identity also on the circle when $p=r$. The commutant criterion for irreducibility gives the circle assertion.

**Scope.** The line statement uses local arrows. The circle statement uses all bounded intertwiners of the whole circle net. Nothing here assumes that intervals avoiding a chosen point generate the circle algebra, or excludes additional sectors outside this list.
