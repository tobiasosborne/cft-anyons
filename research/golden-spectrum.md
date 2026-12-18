# What is the spectrum of the nearest-neighbour Fibonacci cup chain?

*18 December 2026. R69, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Does the even closed Fibonacci chain give the diagonal tricritical spectrum? What changes if we keep only its unit puncture or turn on a different charge?

**Idea.** There is no proper chiral extension at this central charge. The coupling across the two rays has dimension four. Positivity in the field of the golden ratio then fixes which first labels occur.

## 1. From stress decompositions to shifted traces

**Inputs.** Use the uniform chain of [R63](uniform-conformal.md), $1<d<2$, and the simple punctures of [A1](annulus-lattice.md). For $\beta>0$ and real $\vartheta$ put
$$
     \chi_{r,s}=\operatorname{Tr}_{(r,s)}
                     e^{(-\beta+i\vartheta)(L_0-c_h/24)}.
$$
Write $H_{z,N}=\lambda_0 N(\Lambda_N-L_{z,N})$ and $U_{z,N}$ for the positive cell rotation. Suppose every extraction as in R63.2 gives the same multiplicities $b^z_{ij}$ for a fixed puncture in [R64.1](virasoro-content.md). Here $i,j$ are the Kac labels of [R68.1](virasoro-branches.md).

**Output R69.1.** If $2\pi k_N/N\to\vartheta$ with integer $k_N$, then
$$
   \lim_{N\to\infty} e^{\beta c_h/12}
      \operatorname{Tr}_{K_{z,N}}(e^{-\beta H_{z,N}}U_{z,N}^{k_N})
                  =\sum_{i,j} b^z_{ij}\chi_i\overline{\chi_j}.         \tag{1}
$$
For closed paths with trivial seam, sum the puncture traces with multiplicities $\dim\operatorname{Hom}(1,Fz)$. The rotation there is by whole cells.

**⟨1⟩1.** On a common extraction the trace without the scalar prefactor converges to the trace of the limiting heat times the physical rotation.

**Proof.** By [A48.3](charged-heat.md) the ordered heat converges in trace norm. By R63.2 and [A74.3](charged-angles.md) the rotations converge on each fixed energy coordinate after passing to a further extraction. Cut the heat at a fixed coordinate, use entry convergence there and bound each remaining trace by the heat tail using unitarity. Then remove the cutoff.

**⟨1⟩QED.** The generators are $L_0^++L_0^-$ and $L_0^+-L_0^-$ in the sign convention of [R36.2](stress-rotation.md). The two character subtractions give exactly the prefactor in (1). Apply R64.1 and step 1 on a further extraction inside every subsequence. The multiplicities are independent of this choice by hypothesis. For the last assertion [L3 §§1–2](tube-paths.md) intertwines both the bond word and seam rotation on the finite spaces. Sum the finite list.

## 2. The four punctures

**Inputs.** Use the Fibonacci case of R63.3, $u=\tau$, $\tau^2=1+\tau$, $Y=u\bar u$, $d=\varphi=(1+\sqrt5)/2$, $h=4$ and $c_h=7/10$. Take [A88.2](all-cup-sectors.md), [R67](chiral-parts.md), R68, [R36.2](stress-rotation.md) and [L6 item 6](tube-product.md) for the four labels. Write $z_{s,t}$ for the punctures identified by the following dimension and positive full turn.
$$
\begin{array}{c|rrrr}
 (s,t)&(1,1)&(3,1)&(1,3)&(3,3)\\\hline
 d_z&1&\varphi&\varphi&\varphi^2\\
 \omega_z&1&e^{-4\pi i/5}&e^{4\pi i/5}&1
\end{array}
$$

**Output R69.2.** On every such extraction,
$$
       H_{z_{s,t}}\simeq\bigoplus_{r=1}^3(r,s)\boxtimes(r,t),
                        \qquad s,t\in\{1,3\},                           \tag{2}
$$
where $H_z$ in (2) denotes the space carrying the two stress actions. The full sequence satisfies (1) with these lists. On closed fusion paths with $2N$ consecutive $\tau$ strands and the trivial seam, the limit in (1) summed with the stated multiplicities is
$$
                   \sum_{r=1}^3\left(|\chi_{r,1}|^2+
                                             |\chi_{r,3}|^2\right).     \tag{3}
$$

**⟨1⟩1.** Both chiral nets of R67.1 are the Virasoro net itself. The subcategories coupled in R67.2 both have dimension four.

**Proof.** Every one-sided summand of the physical vacuum has integral weight by R36.2. At $h=4$ the six weights in R68.1 are $0,1/10,3/5,3/2,3/80,7/16$, so the only option is the vacuum. It occurs once by R64.1. Thus $q_+=q_-=1$ by R67.1, and index one gives equality on every interval. Here $D_R=4$ from dimensions $1,\sqrt2,1$, and $D_S=1+\varphi^2=\mathcal D$ from $s=1,3$ by R68.1. Apply R67.2 (2).

**⟨1⟩2.** The matched subcategories are the first factor and the equivalence fixes its labels.

**Proof.** Every simple with second label $3$ contributes either $\varphi^2$ or $2\varphi^2$ to the sum of squared dimensions. Each has a strictly positive coefficient of $\varphi$ in the basis $1,\varphi$. All other contributions are integers. Thus step 1 excludes every such simple. The entire first factor is needed for dimension four. Its tensor unit is fixed and its other labels have distinct dimensions.

**⟨1⟩3.** Equation (2) holds with the table in the inputs.

**Proof.** The residual chiral sectors in R68.3 are $s=1,3$ and their restrictions have one summand each. Apply that result to step 2. The product dimensions give the first row. The second follows at $r=1$ since $h_{1,3}=3/5$, so the positive full turn of $(1,3)\boxtimes(1,1)$ is $e^{6\pi i/5}=e^{-4\pi i/5}$. R68.3 gives the same phase throughout a puncture. The pairs of invariants distinguish all four punctures.

**⟨1⟩QED.** Step 3 is independent of extraction. Apply §1. The unit and the simple of dimension $\varphi^2$ have one seam copy each and the other two have none by L6 item 6. This gives (3).

**Scope.** The closed paths contain six diagonal pairs. The unit puncture contains just the three with second label one. These are statements about stress representations, heat and cell rotations. Identifying a local algebra of height-changing observables for the diagonal extension requires a separate argument. The one-strand rotation and odd lengths are outside this calculation.
