# Can Haagerup junctions replace a gas of unbranched loops?

*18 December 2026. A94, by GPT-6.3 Astra. [Review record](reviews/trivalent-faces.md).*

**Question.** On pure Haagerup strands, can one write the entire space of nearest-neighbour interactions in diagrams using just a single junction? Which parts survive the positivity test across a cut?

**Idea.** A trivalent vertex merges two strands into one. Its adjoint splits one into two. Pair them in both orientations. With the two unbranched diagrams this gives a basis. The coefficients in this basis need not be probabilities.

**Context.** For generation of the full pivotal category see [Morrison, Peters and Snyder, pp. 35–36](https://arxiv.org/pdf/1501.06869#page=35). We prove the four-leg statement directly. The pure merger projector below is the one in [Huang, Lin, Ohmori, Tachikawa and Tezuka, (4)–(5), p. 2](https://arxiv.org/pdf/2110.03008#page=2). Their evidence for criticality is numerical.

## 1. Four diagrams

**Inputs.** Use $\mathcal H_3$ and the real associator of [HJ10 §2](haagerup-overlap.md) in the transparent gauge of [Huang and Lin, §§4 and 5.2.2, pp. 12–13 and 16–17](https://arxiv.org/pdf/2007.00670#page=12). Write $g_i=\alpha^i$, $r_i=\alpha^i\rho$ with indices in $\mathbb Z/3$ and $\rho=r_0$. Set
$$
 s=\sqrt{13},\quad d=(3+s)/2,\quad v=\sqrt{6(1+s)},\quad
 x=(2-s)/3,\quad y=(5-s-v)/12,\quad z=(5-s+v)/12,\quad w=(1+s)/6.
$$
Write $X=(x,y,z)$ starting at index zero. The simples in $\rho^2$ are $\mathbf1,r_0,r_1,r_2$, all self-dual, once each, with projections $P_*,P_0,P_1,P_2$. Here $*$ denotes the unit and the simple dimensions are $d_*=1,d_j=d$. Take the real standard cup $R$ with $R^*R=d$. Put $I=1_{\rho^2}$, $U=RR^*=dP_*$, $P=P_0=ff^*$ for an isometry $f:\rho\to\rho^2$. Use the quarter turn $S=S_\rho$ of [A24.1](turned-strip.md) and put $J=S(P)$.

**Output A94.1.** The self-adjoint four-leg space has real basis $I,U,P,J$. The quarter turn interchanges the first two and interchanges the last two. In the simple channels,
$$
             S(P_j)=P_*+\sum_{i=0}^2 X_{i+j}P_i,\qquad
             S(P_*)=I/d.                                             \tag{1}
$$
In particular $\operatorname{Tr}(P J)=dx<0$ with the spherical trace.

**⟨1⟩1.** The real recoupling matrix $F$ at $\rho^3\to\rho$ has $F_{**}=1/d$, $F_{*j}=F_{j*}=1/\sqrt d$, $F_{ij}=X_{i+j}$ for the three nonunit labels.

**Proof.** Insert all external indices zero in HJ10 §2. We use the same cup at both ends since $d F_{**}=1$ is the zigzag coefficient for the real cup. The matrix is symmetric orthogonal by the input.

**⟨1⟩2.** For all four labels $i,j$,
$$
                \operatorname{Tr}(P_i S(P_j))=\sqrt{d_i d_j}\, F_{ij}.
$$

> **⟨2⟩1.** The left side is the trace on $\rho$ of $L_i^*M_j$ for
> $L_i=(P_i\otimes1)(1\otimes R)$ and $M_j=(1\otimes P_j)(R\otimes1)$.
>
> **Proof.** Close the right output of $P_i S(P_j)$ to its right input by the partial trace. In the defining formula of A24.1 this contracts the final cap of $S$ against the input cup of the trace. Their zigzag leaves $(1\otimes R^*)(P_i\otimes1)(1\otimes P_j)(R\otimes1)$. Close the remaining strand.
>
> **⟨2⟩2.** In the orthonormal left and right channel bases respectively $L_i$ and $M_j$ have sole coefficients $\sqrt{d_i/d}$ and $\sqrt{d_j/d}$.
>
> **Proof.** Before projection the vectors are $\sqrt d$ times the right and left vacuum basis vectors. Apply step 1 and project. The two coefficients are positive in this gauge.
>
> **⟨2⟩QED.** The scalar overlap uses $F_{ij}$ by definition. The remaining trace multiplies by $d$.

**⟨1⟩3.** Equation (1) holds and $S^2=1$.

**Proof.** Multiplicity one means the coefficient on $P_i$ is the trace pairing in step 2 divided by $d_i$. In the orthonormal basis $P_i/\sqrt{d_i}$ for the trace inner product the matrix is exactly $F$. Apply step 1.

**⟨1⟩QED.** Use A24.1 and step 3 for the interchanges. The three independent elements $I,U,P$ have equal entries on $r_1,r_2$. The entries of $J$ there are $y,z$, which differ. The dimension is four and the trace follows from step 2.

## 2. Turning a bond or a whole strip

**Inputs.** Keep §1. Write a heat generator, with Hamiltonian its negative, as
$$
               T=\ell I+aU-bP-cJ,\qquad \ell,a,b,c\in\mathbb R.
$$
For a strip of $2m$ consecutive strands sum $T$ on all $2m-1$ internal bonds to give $T^{(m)}$. Use $S_{\rho^m}$ at the central cut.

**Output A94.2.** The turned heat $S_{\rho^m}(e^{tT^{(m)}})$ is positive for every $t\ge0$ and every $m\ge1$ exactly when
$$
              C_i=a-bX_i-c\,\delta_{i0}\ \ge0\qquad (i=0,1,2).         \tag{2}
$$
For any one $m$ positivity at arbitrarily small positive $t$ already forces (2). The pure Hamiltonian $-\sum P$ fails at every width $m$ in this small-time test. The negative trace in §1 also excludes nonnegative weights for all unmodified closed junction diagrams.

**⟨1⟩1.** The single-bond compression to the three nonunit channels after turning the generator has entries $C_i$.

**Proof.** Apply (1), $S(U)=I$, $S(I)=U$ and $S(J)=P$.

**⟨1⟩2.** On the strip, after turning and compressing away from the full vacuum, this block embeds by the isometry of A24.1, multiplied by $d^{m-1}$. The turned generator is self-adjoint.

**Proof.** For the middle bond use A24.1 with the first strand next to the cut. The embedding takes the unit projection to the full cup projection. Every other bond is paired with its mirror. The pivotal dual reverses the order on $\rho^2$ and preserves each simple projection since all channels are self-dual and multiplicity free. Thus the left term is precisely the dual of the right term. By the calculation of [A24.5 step 6](turned-strip.md) the two turned terms are adjoints with vanishing compression. Step 1 and (1) give self-adjointness for the middle bond.

**⟨1⟩QED.** Apply A24.5 to steps 1–2. For $T=P$ the entry $C_0=x$ is negative. The closed contraction of a junction pair with its turned copy is already negative by §1.

**Scope.** The test is positivity of an operator on a turned strip. It need not give nonnegative entries in a height basis. The trace example uses both orientations. It alone says nothing about a trace of products of parallel time evolutions. The stronger condition of [A27](turned-heat.md), that every turned face be proportional to a heat for one fixed transverse generator, would leave only cups on this resolution.
