# The lattice annulus of a central puncture

*14 December 2026. [Independent review](reviews/annulus-lattice.md). Argument by GPT-6.3 Astra, refereed, repaired and written up by Opus 5.5.*

**Question.** A ring of sites from a fusion category has a rotation and a heat semigroup. Put a simple object of the centre at the hole. Do rotation and heat still give an exact annulus with simultaneous angle and radius, and where does the charge enter?

**Answer in brief.** Yes (A1, A2). Bending the first block round the puncture through its half-braiding is a unitary that shifts local operators cyclically. Its $N$th power is the inverse twist of the puncture, acting on the source. A Hamiltonian made of translates of one fixed bond therefore commutes with rotation, and heat and angle form one two-parameter semigroup. The spin labels lie in $s_z+\mathbb Z$ modulo $N$ for a simple puncture. The charge enters only at the seam.

## 1. Setting

Let $\mathcal C$ be a unitary fusion category with its standard spherical structure. No braiding on $\mathcal C$ is used. Each object $X$ carries a standard solution $R_X\colon1\to\bar XX$, $\bar R_X\colon1\to X\bar X$ of the conjugate equations, with $\mathrm{ev}_X=R_X^*$. For products take $\overline{XX'}=\bar X'\bar X$ and the nested $R_{XX'}=(1_{\bar X'}\otimes R_X\otimes1_{X'})R_{X'}$.

**Input (S).** These choices form the canonical unitary spherical dual functor [Penneys, Prop. 3.9, Def. 3.11 and Prop. 3.24]. We use two consequences, as in (D) of [G5](alternating.md). For $f\colon a\to X$ the transpose $f^\vee=(\mathrm{ev}_X\otimes1_{\bar a})(1_{\bar X}\otimes f\otimes1_{\bar a})(1_{\bar X}\otimes\bar R_a)$ obeys
$$\mathrm{ev}_X(1_{\bar X}\otimes f)=\mathrm{ev}_a(f^\vee\otimes1_a),\qquad(f^\vee\otimes1_X)R_X=(1_{\bar a}\otimes f)R_a .\tag{T}$$
The trace is faithful, positive and cyclic, $\mathrm{Tr}(xy)=\mathrm{Tr}(yx)$ for $x\colon w\to w'$, $y\colon w'\to w$, and
$$\mathrm{Tr}_{XV}(h)=\mathrm{Tr}_V\big((\mathrm{ev}_X\otimes1_V)(1_{\bar X}\otimes h)(R_X\otimes1_V)\big),\quad\mathrm{Tr}_{w\bar X}(k)=\mathrm{Tr}_w\big((1_w\otimes R_X^*)(k\otimes1_X)(1_w\otimes R_X)\big).\tag{P}$$

Let $z=(a,e)\in Z(\mathcal C)$ with $e_B\colon aB\to Ba$ unitary, natural in $B$, $e_{BB'}=(1_B\otimes e_{B'})(e_B\otimes1_{B'})$ and $e_1=1_a$. The object $a$ may be reducible. The centre has braiding $c_{z,w}=e_{F(w)}$ and the twist $\theta$ of its pivotal structure [NS, pp. 5–6]. Let $Y$ be a site with a vacancy $1\subset Y$ and
$$K_{z,N}=\mathrm{Hom}_{\mathcal C}(a,Y^{\otimes N}),\qquad\langle f,g\rangle=\mathrm{Tr}_a(f^*g).$$
This is a Hilbert space by (S). Since $Y^{\otimes N}\subset Y^{\otimes(N+1)}$, if $Y$ generates then $K_{z,N}\ne0$ for all large $N$.

For $f\colon a\to XV$ put $g=(\mathrm{ev}_X\otimes1_V)(1_{\bar X}\otimes f)\colon\bar Xa\to V$ and
$$L_Xf=(g\,e_{\bar X}\otimes1_X)(1_a\otimes R_X)\in\mathrm{Hom}(a,VX).$$
The strand $X$ is bent down on the left, passes the puncture by $e$ and rises on the right.

## 2. Results

**A1.** Let $X,X',V\in\mathcal C$.

1. $L_X\colon\mathrm{Hom}(a,XV)\to\mathrm{Hom}(a,VX)$ is unitary.
2. $L_X\big((S\otimes T)f\big)=(T\otimes S)L_Xf$ for $S\in\mathrm{End}(X)$, $T\in\mathrm{End}(V)$, and $L_X(fh)=(L_Xf)h$ for $h\in\mathrm{End}_{Z(\mathcal C)}(z)$.
3. $L_{X'}L_X=L_{XX'}$ on $\mathrm{Hom}(a,XX'V)$.
4. For $f\colon a\to X$, $L_Xf=f\,\tau_z$ with
$$\tau_z=(\mathrm{ev}_a\,e_{\bar a}\otimes1_a)(1_a\otimes R_a)=\theta_z^{-1}.$$

Hence $L_Y^Nf=f\,\theta_z^{-1}$ on $K_{z,N}$. The positive rotation $U=L_Y^{-1}$ satisfies $U^Nf=f\,\theta_z$. For simple $z$ put $\theta_z=\omega_z1_a$. If $K_{z,N}\ne0$ then $|\omega_z|=1$ and we write $\omega_z=e^{2\pi is_z}$.

**A2.** Fix $k\ge1$, $N>2k$ and a self-adjoint $B\in\mathrm{End}(Y^{\otimes k})$. Let $B_1$ postcompose with $B\otimes1$, put $B_{j+1}=U^jB_1U^{-j}$, $H_{z,N}=\sum_{j=1}^NB_j$ and $I_j=\{j,\dots,j+k-1\}$ mod $N$.

1. *Locality.* For an arc $I$ of $m<N$ cells starting at $j$, the algebra $\mathcal A_z(I)=U^{j-1}(\mathrm{End}(Y^{\otimes m})\otimes1)U^{1-j}$ depends only on $I$, is plain postcomposition when $I$ avoids the seam, and $U\mathcal A_z(I)U^{-1}=\mathcal A_z(I+1)$. Algebras of disjoint arcs commute, so $[B_i,B_j]=0$ when $I_i\cap I_j=\emptyset$.
2. *Symmetry.* $H_{z,N}$ is self-adjoint and $[H_{z,N},U]=0$. The same $B$ serves every sector.
3. *Momenta.* For simple $z$ and $s\in s_z+\mathbb Z$, the operators $\Pi_s=\frac1N\sum_{l=0}^{N-1}e^{-2\pi isl/N}U^l$ depend on $s$ mod $N$, are orthogonal projections summing to $1$ over $N$ consecutive $s$, commute with $H_{z,N}$, and $U\Pi_s=e^{2\pi is/N}\Pi_s$.
4. *Heat and angle.* Consider nonzero sectors. Let $E_{{\rm vac},N}=\min\operatorname{spec}H_{1,N}$ for the trivial $z=1$, and for fixed $v>0$
$$D_{z,N}=\frac N{2\pi v}\big(H_{z,N}-E_{{\rm vac},N}\big),\qquad A_{z,N}(t,l)=e^{-tD_{z,N}}U^l\quad(t\ge0,\ l\in\mathbb Z).$$
Then $A(t,l)A(t',l')=A(t+t',l+l')$, $A(0,0)=1$, $A(t,l)^*=A(t,-l)$, $A(t,l)^*A(t,l)=A(2t,0)\ge0$, $A(t,l+N)=A(t,l)\,\omega_z$ for simple $z$, and $A(t,l)\Pi_s=e^{2\pi isl/N}e^{-tD}\Pi_s$. Moreover $\|A(t,l)\|=e^{-t\min\operatorname{spec}D_{z,N}}$.
5. *Local factorisation at fixed $N$.* $\mathbb Z/N$ splits into $p\le2k-1$ sets $F_r$ of pairwise disjoint arcs. With $H_r=\sum_{j\in F_r}B_j$,
$$e^{-tD_{z,N}}=e^{\frac{tN}{2\pi v}E_{{\rm vac},N}}\lim_{M\to\infty}\Big(\prod_{r=1}^p\prod_{j\in F_r}e^{-\frac{tN}{2\pi vM}B_j}\Big)^M ,$$
each factor lying in $\mathcal A_z(I_j)$.

The shift $E_{{\rm vac},N}$ is common to all sectors. No charge-dependent constant is subtracted. Contraction of the heat in sector $z$ is equivalent to the hypothesis $H_{z,N}\ge E_{{\rm vac},N}$, and a bound uniform in $N$ to $D_{z,N}\ge-c_z$ for all $N$. Neither is proved here.

## 3. Proofs

**Step 1 (unitarity).** $L_X=\gamma\beta\alpha$ with $\alpha f=g$, $\beta g=ge_{\bar X}$ and $\gamma h=(h\otimes1_X)(1_a\otimes R_X)$. The zigzags give inverses $\alpha^{-1}g=(1_X\otimes g)(\bar R_X\otimes1_a)$ and $\gamma^{-1}k=(1_V\otimes\bar R_X^*)(k\otimes1_{\bar X})$, and $e$ is unitary. Give each Hom space the form $\mathrm{Tr}(x^*y)$ on its source. By cyclicity and the first identity of (P),
$$\mathrm{Tr}_{\bar Xa}\big((\alpha f)^*\alpha f'\big)=\mathrm{Tr}_V\big((\mathrm{ev}_X\otimes1)(1\otimes f'f^*)(R_X\otimes1)\big)=\mathrm{Tr}_{XV}(f'f^*)=\mathrm{Tr}_a(f^*f').$$
Cyclicity and $e_{\bar X}e_{\bar X}^*=1$ make $\beta$ isometric. The second identity of (P), with $w=a$, gives $\mathrm{Tr}_a\big((\gamma h)^*\gamma h'\big)=\mathrm{Tr}_{a\bar X}(h^*h')$. So $L_X$ is a unitary.

**Step 2 (covariance).** For $T$ this is the interchange law. For $S$, (T) with $a=X$ gives $\alpha\big((S\otimes1)f\big)=\alpha f\,(S^\vee\otimes1_a)$. Naturality moves $S^\vee$ through $e_{\bar X}$ to $1_a\otimes S^\vee$, and $(S^\vee\otimes1_X)R_X=(1_{\bar X}\otimes S)R_X$ by (T). For $h$, a morphism of the centre satisfies $e_B(h\otimes1_B)=(1_B\otimes h)e_B$, so $h$ passes through $\alpha$, $\beta$ and $\gamma$ to the right.

**Step 3 (composition).** Let $f\colon a\to XX'V$ and $g\colon\bar Xa\to X'V$ as above. Then $L_{X'}L_Xf$ applies, in order, $1_a\otimes R_{X'}$, then $1_a\otimes1_{\bar X'}\otimes R_X\otimes1_{X'}$, then $e_{\bar X'}$ and $e_{\bar X}$, then $1_{\bar X'}\otimes g$ and $\mathrm{ev}_{X'}$. The insertion $R_X$ commutes past $e_{\bar X'}$ by interchange. The two cups give $R_{XX'}$, the two half-braidings give $e_{\bar X'\bar X}$ by multiplicativity, and $\mathrm{ev}_{X'}(1_{\bar X'}\otimes\mathrm{ev}_X\otimes1_{X'})=\mathrm{ev}_{XX'}$. The result is $L_{XX'}f$.

**Step 4 (full turn).** Take $V=1$. By (T), $g=\mathrm{ev}_a(f^\vee\otimes1_a)$, naturality gives $(f^\vee\otimes1_a)e_{\bar X}=e_{\bar a}(1_a\otimes f^\vee)$, and (T) again turns $(f^\vee\otimes1_X)R_X$ into $(1_{\bar a}\otimes f)R_a$. Interchange leaves $f\tau_z$. Step 3 and nesting give $L_Y^N=L_{Y^{\otimes N}}$.

For the twist, naturality of $e$ on the morphism $R_a\colon1\to\bar aa$ of $\mathcal C$ and multiplicativity give $(e_{\bar a}\otimes1_a)(1_a\otimes R_a)=(1_{\bar a}\otimes e_a^{-1})(R_a\otimes1_a)$. Hence
$$\tau_z=(\mathrm{ev}_a\otimes1_a)(1_{\bar a}\otimes c_{z,z}^{-1})(R_a\otimes1_a),$$
the left partial trace of $c_{z,z}^{-1}$, which is $\theta_z^{-1}$ in the ribbon category $Z(\mathcal C)$. This agrees with the source. With $\sigma=e$, $\mathrm{db}_{-1}=R_Y$ and $\mathrm{ev}_1=\mathrm{ev}_Y$, our $L_Y$ is $E^{(N,1)}_{z,Y}$ of [NS, p. 10]. Their Lemma 2.5 gives $(E^{(N,1)})^N=E^{(N,N)}$ and Lemma 2.7 gives $E^{(N,N)}(f)=f\theta_z^{-1}$ [NS, pp. 11–12]. For simple $z$ with $K_{z,N}\ne0$, the scalar $\omega_z$ is an eigenvalue of the unitary $U^N$.

**Step 5 (A2).** Item 2 of A1, iterated, shows $U(T\otimes1_Y)U^{-1}=1_Y\otimes T$ for $T$ on the first $N-1$ cells. So $\mathcal A_z(I)$ is plain postcomposition off the seam. Since $U^N$ acts on the right, it commutes with every postcomposition and with $U$, so $\mathcal A_z(I)$, $B_{j+N}=B_j$ and $UH_{z,N}U^{-1}=H_{z,N}$ follow. Disjoint arcs are rotated to two arcs avoiding the seam, which act on disjoint tensor factors and commute. Each $B_j$ is a unitary conjugate of the self-adjoint $B_1$, self-adjoint because $\langle f,(B\otimes1)g\rangle=\langle(B\otimes1)f,g\rangle$.

Item 3 uses $U^N=\omega_z=e^{2\pi is}$ and the finite Fourier transform. Item 4 follows from $[D,U]=0$, self-adjointness of $D$ and unitarity of $U$. For item 5, arcs $I_i,I_j$ meet only when the cyclic distance of $i,j$ is below $k$. Each meets at most $2k-2$ others, and a greedy colouring gives $p\le2k-1$. Terms within one $F_r$ commute, so $e^{-sH_r}$ is the product of the local factors. The Lie product formula for the $p$ layers finishes the proof. $\square$

## 4. Remarks

- *Vacuum sector.* For $z=1$ we have $e=1$, $\tau_z=1$ and $K_{1,N}=\mathrm{Hom}(1,Y^{\otimes N})$, and $L_Y$ is the plain rotation $r$ of [G3](vacuum-circle.md). Nothing beyond the ring itself is recorded.
- *Puncture versus site lift.* Only $z$ carries a half-braiding. The site $Y$ stays in $\mathcal C$ and its strands never cross. A site lift as in [K7](fock.md) and [H5](half-e8-lifts.md) puts a half-braiding on every cell for the refinement. Taking $Z(\mathcal C)$ as input would change $Y$ and $K$ altogether.
- *Seam.* For $z\ne1$ the cut carries $e$, a twisted boundary condition. For instance in $\mathrm{Vec}_G$ the grading of $a$ twists the ring and the half-braiding shifts its momenta. Whether $K_{z,N}$ carries a primary of a limit, a defect sector or neither is not decided.
- *No limit.* No CFT, scaling limit, operator-algebraic limit, gap, or primary content is claimed.
- *Half-$E_8$.* Take $z=(12,1)$, simple in the centre with $F(z)=x+y+t$ reducible [H4](half-e8-lifts.md). In the orientation of [H6](half-e8-channel.md), $\theta_z=e^{4\pi i/5}$, so $s_z=2/5$, and $K_{z,N}\ne0$ for $N\ge1$ with $Y=1\oplus x$. The mirror orientation gives $s_z=3/5$.

## Open

- Positivity $H_{z,N}\ge E_{{\rm vac},N}$ and any bound on $D_{z,N}$ uniform in $N$.
- The tube-algebra decomposition of the full cyclic space into the $K_{z,N}$.
- Defects at the seam from module categories.

## References

- [NS] S.-H. Ng and P. Schauenburg, *Congruence subgroups and generalized Frobenius–Schur indicators*, [arXiv:0806.2493v3](https://arxiv.org/pdf/0806.2493#page=5). Centre, braiding $c_{X,Y}=\sigma_X(Y)$ and twist on pp. 5–6. $E^{(m,l)}_{X,V}$ on p. 10. Lemma 2.5 and Remark 2.4 on p. 11. Lemma 2.7 on p. 12.
- [Penneys] D. Penneys, *Unitary dual functors for unitary multitensor categories*, [arXiv:1808.00323](https://arxiv.org/pdf/1808.00323#page=12). Prop. 3.9 and Def. 3.11 on p. 12, Def. 3.21 and Facts 3.22–3.23 on p. 15, and Yamagami's balanced duals on p. 2.
