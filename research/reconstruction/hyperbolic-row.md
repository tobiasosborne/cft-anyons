# Can the massive row separate an exponentially thin band from the rest of the spectrum?

*18 December 2026. PR22, by GPT-6.3 Astra. [Review](../reviews/reconstruction/hyperbolic-row.md).*

**Question.** For the uniform cups on the periodic $3^{\mathbb Z_4}$ graph, does the positive strip gap of [A42](../path-gap.md) tell us what happens on the ring? The boundary conditions are different. We work directly on the circle, allowing any finite simple bipartite height graph of Perron value above two.

**Idea.** Use just the two-row quotient. On one boundary its local map is a scalar times an isometry. Crossing supplies the other boundary. In the hyperbolic parameter the imaginary direction is compact, so one zero of the first factor in the inversion error gives an exponentially small bound on an entire line. Each zero of a transfer eigenvalue in the remaining strip then costs a fixed amount of unscaled energy. Counting such zeros is the next [step](massive-count.md).

## 1. Two representations of the same local update

**Inputs.** Let $\delta=2\cosh\gamma>2$, $c=\sinh\gamma$, $a(z)=\sinh(\gamma-z)$, $b(z)=\sinh z$, and $M\ge6$ even. Use one of the following Hilbert spaces and its standard orthonormal basis.

- **Heights.** All closed walks of length $M$, both base parities, on a fixed finite connected simple bipartite graph of Perron value $\delta$ with positive weights $\psi$. Use the backtracks $U_i$ of [G4 §§1–2](../graph-circle.md). For walks $u,v$ the row entry is zero unless $v_j\sim u_j$ for every $j$, and otherwise is
$$
 T_M(z)_{v,u}=\prod_j \left(a(z)\mathbf1_{v_{j+1}=u_j}
      +b(z)\mathbf1_{v_j=u_{j+1}}
           \frac{\sqrt{\psi_{u_j}\psi_{v_{j+1}}}}{\psi_{v_j}}\right).
$$
  This is the row of [R45 §1](../path-transfer.md) with hyperbolic weights. Only the finite column argument there will be used.
- **Arrows.** Use $(\mathbb C^2)^{\otimes M}$ with letters $+,-$ of values $+1,-1$. Put
$$
        R=e^{\gamma/2}|+-\rangle+e^{-\gamma/2}|-+\rangle,\qquad
        U=RR^*,\qquad \chi(s)=e^{i\theta s},\quad\theta\in\mathbb R .
$$
  With $s_{M+1}=s_1$ use
$$
       T_M(z)_{v,u}=\sum_s\chi(s_1)
        \prod_{j=1}^M\langle v_j,s_{j+1}|
                    (a(z)1+b(z)U)|s_j,u_j\rangle .
$$
  Let $U_j$ act on the pair $j,j+1$ for $j<M$. Use the order $M,1$ at the seam, multiplying the matrix entry there by $\chi(u_M)/\chi(v_M)$. This is a unitary conjugate of $U$. The arrow flux $r$ is half the sum of the vertical letters.

Write $L_M=\sum_{i=1}^M U_i$, and $S$ for the right cyclic shift, with the extra factor $\chi(u_M)$ for arrows. The physical sign of the Hamiltonian is $-L_M$.

**Output PR22.1.** The rows form a commuting normal family with period $i\pi$. They preserve arrow flux and satisfy
$$
 T_M(z)^*=T_M(\gamma-\bar z),\quad T_M(0)=c^M S,\quad
           T_M(0)^{-1}T'_M(0)=(L_M-M\cosh\gamma\,1)/c .               \tag{1}
$$

**⟨1⟩1.** On open paths or spin words, inserting the two-letter cup in the first or second pair of three positions gives maps $C_1,C_2$ with
$$
 C_i^*C_i=\delta1,\qquad C_1^*C_2=C_2^*C_1=1,\qquad U_i=C_i C_i^* .
$$

**Proof.** In heights the insertion at $j$ has components $\sqrt{\psi_k/\psi_j}$ at neighbours $k$. Its squared norm is the Perron equation and the overlap uses two reciprocal square roots, as in [G5 §3 steps 1–3](../alternating.md). Use fixed endpoints, so the shorter space can be zero. In arrows the insertion uses $R$, with squared norm $\delta$ and product of its two coefficients one. Thus in either case $U_j^2=\delta U_j$ and $U_1U_2U_1=U_1$, with the reversed relation as well.

**⟨1⟩2.** The rows commute.

> **⟨2⟩1.** Write $R_i(z)=a(z)1+b(z)U_i$. Then
> $$
>     R_1(u)R_2(v)R_1(v-u)=R_2(v-u)R_1(v)R_2(u).
> $$
>
> **Proof.** At generic arguments divide by the three $a$ factors and use step 1. With $x=b/a$ the remaining identity is $x(v)(1-x(u)x(v-u))=x(u)+x(v-u)+\delta x(u)x(v-u)$ by hyperbolic addition. Continue analytically.
>
> **⟨2⟩2.** Stacking rows $T_M(u)T_M(v)$ contracts the open column $R_1(u)R_2(v)$ cyclically in its two auxiliary positions.
>
> **Proof.** The column takes two incoming auxiliary letters and one physical letter into one physical letter and two outgoing auxiliary letters. In heights the letters are consecutive edges with their endpoints. Sum over the common walk as in R45.1 step 2. In arrows the two factors $\chi$ occur at the cut and are the diagonal action of the product of the two characters.
>
> **⟨2⟩QED.** The first identity moves an invertible auxiliary change of basis past each column, interchanging the rows. It is invertible for generic parameters because $R_i(0)=c1$. In heights the change preserves endpoints. In arrows it preserves the sum of the two letters and commutes with the two cut factors. Cancel around the circle and use continuity.

**⟨1⟩3.** The adjoint and periodicity assertions hold.

> **⟨2⟩1.** In heights use the transposed formula.
>
> **Proof.** As in R45.1 step 1, the ratio $\sqrt{\psi_{u_j}\psi_{v_{j+1}}/(\psi_{v_j}\psi_{u_{j+1}})}$ multiplies the second choice and its product over the row is one. Interchanging $u,v$ interchanges the choices after this gauge conversion.
>
> **⟨2⟩2.** In arrows the cyclic product uses the ordinary six-vertex weights $a,b,c$ and the cut phase.
>
> **Proof.** The local sum of incoming letters equals that of outgoing letters. Equal inputs have weight $a$. For opposite inputs, the unchanged ordered pair has weight $a+b e^{\gamma s_j}=c e^{z s_j}$, and the exchanged pair has weight $b$. Only the former reverses $s_j$ on passing to $s_{j+1}$, so these exponential factors cancel around the row. Transposing the vertical indices and reversing all horizontal letters interchanges $a,b$ and preserves $c$. Conjugation of the cut phase cancels the reversal.
>
> **⟨2⟩QED.** Both formulas give the indicated adjoint. Every local matrix changes sign under $z\mapsto z+i\pi$ before the cancellations, and $M$ is even.

**⟨1⟩QED.** At zero all columns pass the ordered letters unchanged, giving $c^M S$. Differentiating one column and undoing the shift acts by $(U_i-\cosh\gamma\,1)/c$ at that adjacent pair as in R45.1 step 3. In arrows, at the first column the remaining ratio of cut phases is precisely the specified seam factor. At all other columns it cancels. Flux conservation follows by summing the ice rule of step 3. Commutation and the adjoint formula give normality and common diagonalisation with $L_M$.

## 2. A two-row bound independent of length

**Inputs.** Keep §1. Put $\phi(z)=\sinh(\gamma-z)\sinh(\gamma+z)$ and define initially away from the zeros of $b$
$$
   F_M(z)=\frac{T_M(z)T_M(z+\gamma)-\phi(z)^M1}{b(z)^M}.
$$

**Output PR22.2.** This is an entire periodic matrix. For all real $y$,
$$
 \|F_M(\pm\gamma/2+iy)\|\le C\,|\sinh(3\gamma/2+iy)|^M .               \tag{2}
$$
The constant can be the number of open two-step walks on the graph or four for arrows, independent of $\theta,\gamma,M$ in the arrow case.

**⟨1⟩1.** On the column of §1 step 2 at $u=z,v=z+\gamma$, the first incoming auxiliary cup passes to the outgoing auxiliary cup with coefficient $\phi(z)$.

**Proof.** Write $a=a(z), b=b(z), h=\sinh(\gamma+z)=a+\delta b$. By §1 step 1, $R_2(z+\gamma)C_1=-b C_1+h C_2$. Acting with $R_1(z)$ gives $ah C_2$.

**⟨1⟩2.** With $e_j=U_j/\delta$, the column from the orthogonal complement of the first cup to that of the last, divided by $b$, is
$$
        K(z)=(1-e_2)(-a1+h U_1U_2)(1-e_1).
$$
Its cyclic contraction equals $F_M(z)$.

**Proof.** Multiply the columns and project. The two middle single-cup terms are killed by the indicated projections. By step 1 the product is block triangular with respect to the incoming and outgoing cup decompositions. The trace of its cup part is precisely $\phi(z)^M$ times the physical identity, since a normalised inserted cup is transported to the outgoing normalised cup and the physical letter is unchanged. For heights the returned auxiliary zero-length path is forced by the physical vertex, with no free boundary sum. For arrows the inserted pair has trivial total character. The remaining cyclic trace contracts $bK$ at each column. This proves entire continuation and periodicity.

**⟨1⟩3.** At $z=-\gamma/2+iy$ the norm of $K(z)$ is at most $|\sinh(3\gamma/2+iy)|$.

> **⟨2⟩1.** On the orthogonal complement of the two cup ranges $K(z)$ acts by $-a$. In the span of those ranges the remaining coefficient between the two one-cup complements is $\sinh(2\gamma+z)$.
>
> **Proof.** Use an orthonormal basis of the one-letter space. For each basis vector let $v_i$ be its image under $C_i/\sqrt\delta$. The resulting planes are mutually orthogonal and $\langle v_1,v_2\rangle=1/\delta$. In the corresponding plane take input $(v_2-v_1/\delta)/s$ and output $(v_1-v_2/\delta)/s$, for $s=\sqrt{1-\delta^{-2}}$. The matrix entry is $a/\delta+h(\delta-1/\delta)=\delta h-b$. This is the stated hyperbolic sine.
>
> **⟨2⟩QED.** Both moduli agree at the specified argument. All orthogonal directions have been accounted for, including endpoint spaces where there is no cup.

**⟨1⟩4.** The cyclic contraction costs at most the constant in (2) times the product of the open column norm bounds.

**Proof.** At a cut choose an orthonormal basis of the two-letter auxiliary complement, separately for each pair of endpoints in heights and diagonalising the cut character in arrows. Fix one such auxiliary vector. Prepend it to an input and contract the terminal auxiliary output with the same vector. In heights restrict the input and output to closed words based at the required endpoints. These are contractions into and out of the open word spaces. Between them apply the $M$ columns successively, tensored with identities on the untouched edges, decomposed by their fixed outside paths. This costs at most the product of the norms. Sum over the cut basis, with phases of modulus one in arrows.

**⟨1⟩QED.** Steps 2–4 give the left edge of (2). The adjoint identity in (1) gives $F_M(z)^*=F_M(-\bar z)$ since $M$ is even. This gives the other edge.

## 3. Counting zeros by their cost

**Inputs.** Use §§1–2 and $z=x+iy$. On the cylinder $0\le x\le\gamma$, $y$ modulo $\pi$, let $g(x,y)$ be the harmonic extension with data $\log|\sinh(\gamma+iy)|$ on both boundaries. Set
$$
       f=\cosh\gamma+c\,\partial_x g(0,0),\qquad g_* =g(\gamma/2,0).
$$
For a simultaneous eigenvector let $t(z)$ be its row eigenvalue and $E$ its $L_M$ eigenvalue. Write $q$ for the number of zeros of $t$ in the open cylinder, counted with multiplicity.

**Output PR22.3.** For all sufficiently large even $M$ the eigenvalues have no zeros on either edge. The required threshold for this assertion in arrows can be chosen uniformly over $\theta$ and $\gamma\ge\gamma_0>0$. At each fixed $\gamma$ there are constants $a_0,A_0,C,b_0>0$, uniform in $M$, eigenvector and arrow twist. With $\epsilon_M=C e^{-b_0 M}$ and
$$
                  v(z)=M g(x,y)-\log|t(z)|,
$$
they satisfy
$$
 \begin{split}
 a_0 q-\epsilon_M &\le Mf-E\le A_0 q+\epsilon_M,\\
 v(\gamma/2+iy)&\ge a_0q-\epsilon_M,\qquad
 \frac1\pi\int_0^\pi v(\gamma/2+iy)\,dy\le A_0q+\epsilon_M .
 \end{split}                                                         \tag{3}
$$
For $q=0$, $|v|\le\epsilon_M$ on the entire cylinder. The integral tolerates zeros on the line. Constants may depend on the fixed graph in heights.

**⟨1⟩1.** In a fixed collar $|x|\le r$ of the left edge there is an exponential inversion estimate
$$
    \big\|T_M(z)T_M(z+\gamma)/\phi(z)^M-1\big\|\le C e^{-b_0M}.         \tag{4}
$$
At $x=0$ the decay is uniform for arrows over $\gamma\ge\gamma_0$.

> **⟨2⟩1.** On $|x|\le\gamma/2$, let $H_s$ be the periodic harmonic extension from the equal edge values $\log|\sinh(s+iy)|$. Then $\log\|F_M(z)\|\le \log C+M H_{3\gamma/2}(z)$.
>
> **Proof.** Apply the subharmonic maximum principle on the compact cylinder to scalar entries between arbitrary unit vectors, using (2). The extensions exist by the absolutely convergent Fourier series of the smooth data. In particular $\log|\sinh(s+iy)|=s-\log2-\sum_{j\ge1}e^{-2js}\cos(2jy)/j$.
>
> **⟨2⟩2.** On the imaginary axis $\log|\sinh z|-H_{\gamma/2}(z)$ has strictly negative supremum.
>
> **Proof.** It is subharmonic, zero on both boundaries, and has an interior logarithmic pole with value $-\infty$. Use the strong maximum principle and compactness. Its supremum on the axis is continuous for positive $\gamma$ by the Fourier series and the fixed singularity. As $\gamma\to\infty$ the harmonic term is uniformly $\gamma/2-\log2+o(1)$ and the log modulus on the axis is at most zero. Thus the supremum is bounded away from zero on the negative side for $\gamma\ge\gamma_0$.
>
> **⟨2⟩QED.** On this centred strip $\log|\phi|=H_{\gamma/2}+H_{3\gamma/2}$ by the edge values and absence of zeros. Combine the two substeps with the definition of $F_M$. At fixed $\gamma$ the strict margin persists in a small closed collar by upper semicontinuity.

**⟨1⟩2.** The zeros stay a fixed positive distance from the two boundaries. On both edges $|v|\le C e^{-b_0M}$. On $|x|\le r$ one has
$$
                 |v(z)+v(-\bar z)|\le C e^{-b_0M} .                   \tag{5}
$$
Use harmonic continuation of $g$ a short distance across zero in (5).

**Proof.** The adjoint identity gives $t(z+\gamma)=\overline{t(-\bar z)}$. Apply (4) and take log moduli, using $g(x,y)+g(-x,y)=\log|\phi(x+iy)|$. For this last equality extend the edge Fourier series by multiplying the $j$th cosine by $\cosh(2j(x-\gamma/2))/\cosh(j\gamma)$, keeping the constant term. The reflected sum is exactly the series of the log product. Use the adjoint relation also at the other boundary. Shrink $r<\gamma/4$ if necessary.

**⟨1⟩3.** With the zeros $w_j$ repeated, on the cylinder
$$
                     v(z)=h_M(z)+\sum_{j=1}^q G(z,w_j),
$$
where $h_M$ is harmonic of norm at most $C e^{-b_0M}$ and $G$ is the positive Dirichlet Green function with a singularity $-\log|z-w|$.

> **⟨2⟩1.** An explicit kernel is obtained by summing over $w+i\pi l$, $l\in\mathbb Z$, the terms
> $$
>          \log\left|\frac{p(z)-\overline{p(w+i\pi l)}}
>                              {p(z)-p(w+i\pi l)}\right|,
>                  \qquad p(z)=\exp(i\pi z/\gamma).
> $$
>
> **Proof.** The map takes the strip to the upper half-plane. Each summand is positive inside, vanishes on the edges and has the prescribed pole at its source. For $0\le y,\operatorname{Im}w\le\pi$ the tails and their first derivatives away from the poles are bounded by geometric series in $e^{-\pi^2/\gamma}$, by expanding the ratio for small or large $|p(w+i\pi l)|$. The sum is periodic by rescaling both arguments. It extends oddly across the left edge up to the source collar by reflection.
>
> **⟨2⟩QED.** Subtract the sum from $v$. All logarithmic singularities cancel, so the result is harmonic, periodic and has the small edge values of step 2. Apply the maximum principle.

**⟨1⟩4.** $|\partial_x h_M(0,0)|\le C' e^{-b_0M}$, and each summand in step 3 has derivative there between two fixed positive constants.

**Proof.** Extend $h_M$ across the left edge by the same subtraction, on a smaller collar. The reflected sum in (5) is unchanged because each Green kernel is odd there. Thus $h_M$ is exponentially small throughout a fixed disk about zero, giving the derivative bound by the mean formula on circles. For each source the single term at $l=0$ has derivative $2\pi\operatorname{Im}p(w)/(\gamma|1-p(w)|^2)$ at zero. This has positive minimum for $r\le\operatorname{Re}w\le\gamma-r$ and $0\le\operatorname{Im}w\le\pi$. Every other term contributes positively, and the sum is uniformly bounded by step 3 and the clearance.

**⟨1⟩5.** The kernel on the middle line has a uniform positive lower bound and its mean there is uniformly bounded above for all allowed sources.

**Proof.** Positivity and compactness give the lower bound off small neighbourhoods of the diagonal. At the diagonal the divergence is positive. For the upper bound the finitely many nearby images have at most a bounded constant plus $\max(0,-\log|y-\operatorname{Im}w-\pi l|)$ on a period, by the nonzero derivative of $p$ and compactness. These functions have uniformly bounded integrals. Use the geometric bound of step 3 for the tails.

**⟨1⟩QED.** By (1), $c\,\partial_x v(0,0)=Mf-E$. Apply steps 3–5, adjusting constants in (3). The zero-free case follows from the same representation with empty sum.

**Scope.** The separation is around the explicit reference value $Mf$. A count of the states near that value is still required. This argument uses no assumed spectrum of Bethe solutions or infinite-volume pressure formula.
