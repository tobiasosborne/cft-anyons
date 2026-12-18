# Which Virasoro characters live in the eighteen half-$E_8$ punctures?

*18 December 2026. R71, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Does the ring of heights recover the exceptional minimal-model partition function? How much does that answer hide about a ring with a specified charge?

## 1. Orientation and restriction

**Inputs.** Use the half-$E_8$ resolution $Y=1+x$ at $d=2\cos(\pi/30)$ of [R63.3](uniform-conformal.md), $h=29$, $c=144/145$, with [R68.3](virasoro-branches.md) and [R70](exceptional-rays.md). Use the labels, dimensions and forgetful table of [H3](half-e8-lifts.md), the orientation inputs (Z), (T), (F) of [H6 §1](half-e8-channel.md), and the convention of [R36.2](stress-rotation.md) in which spin is the plus weight minus the minus weight. Thus a puncture $z=(j,b)$ has
$$
 \omega_{j,b}=\exp\left(2\pi i
    \left(\frac{j(j+2)}{120}-\frac25\mathbf1_{b=t}\right)\right),
 \quad j=0,2,4,6,8,10,12,14^+,14^-,\quad b=1,t ,
$$
using 14 for either split in the exponent. We will determine which ray carries the larger extension. Put
$$
 \begin{aligned}
 E_1&=\{1,11,19,29\}, & E_t&=\{7,13,17,23\},\\
 D_j&=\{j+1,29-j\}\quad (j<14),&
 D_{14^+}&=D_{14^-}=\{15\}.
 \end{aligned}
$$

**Output R71.1.** The plus ray has index $q_E$ and the minus ray index 2 over their Virasoro subnets. On every common extraction the stress decomposition in puncture $(j,b)$ is
$$
         \bigoplus_{\substack{1\le r\le27\\r\ {\rm odd}}}
           \ \bigoplus_{s\in E_b,\ u\in D_j}
                           (r,s)\boxtimes(r,u).                       \tag{1}
$$
Reversing the given twists exchanges the two factors in this formula.

**⟨1⟩1.** The nontrivial simple on the residual side of index $q_E$, paired with the residual unit on the other ray, has puncture $(0,t)$.

**Proof.** R70.3 supplies the matching required in R68.3. By R70.2 the pair has dimension $\phi=(1+\sqrt5)/2$. The other nonunit residual dimensions on the side of index two are at least $x=[3]>\phi$, with $[s]=\sin(s\pi/30)/\sin(\pi/30)$. The H3 table gives precisely one puncture of dimension $\phi$.

**⟨1⟩2.** That simple is on the plus ray and its restriction is supported on $E_t$.

**Proof.** In R68.3 take $r=1$ and the label 1 in $D_0$. Every label $s$ of the other restriction must have weight $h_{1,s}$ equal modulo one to $-2/5$ on the plus ray or $2/5$ on the minus ray by step 1. Since $120 h_{1,s}=30(s-1)^2-(s^2-1)$, even $s$ are excluded by parity. For odd $s$ the minus possibility requires $s^2=73$ modulo 120, impossible modulo five. The plus possibility requires $s^2=49$ modulo 120, giving $7,13,17,23$ in range.

**⟨1⟩3.** All four entries occur once.

**Proof.** By R70.2 there are equal multiplicities $a$ for $7,23$ and equal multiplicities $b'$ for $13,17$. By R68.2,
$$
        a[7]+b'[13]=\phi q_E/2=[7]+[13].
$$
Indeed $[7]=y+\phi$, $[13]=x+y+\phi$, $q_E/2=2+x+y$, $y=\phi x$, by H3. Linear independence of $1,\phi,x,y$ gives $a=b'=1$.

**⟨1⟩4.** Dimensions and full turns identify the pairs of residual simples up to swapping the two splits at a fixed $b$.

> **⟨2⟩1.** The pair with restrictions $E_b,D_j$ has the dimension and full turn of $(j,b)$.
>
> **Proof.** For the dimension use R68.3, R70.2 and H3. For the turn again take $r=1$ in R68.3. On $E_1$ the weight is integral. Step 2 gives the value on $E_t$. On $D_j$ it is $-j(j+2)/120$ modulo one by the same weight formula, also for the split. Subtract the minus weight.
>
> **⟨2⟩QED.** The only repeated dimensions in H3 are $y$ on $(2,t),(4,1),(14^\pm,1)$ and $x+y$ on $(8,1),(4,t),(14^\pm,t)$. This follows by independence in step 3. In fifteenths of a turn their exponents in these orders are $10,3,13$ and $10,12,7$ modulo 15. Only the splits remain unresolved.

**⟨1⟩QED.** The two possible names within each split give identical lists. Apply R68.3 with R70.2–3 and steps 2–4. With conjugate turns the sign in step 2 reverses, so the two rays exchange and the argument otherwise stays the same.

## 2. A fixed charge and a closed height path

**Inputs.** In §1 take the Hamiltonian $H_{z,N}=\lambda_0N(\Lambda_N-L_{z,N})$ and positive rotation $U_{z,N}$ by a whole cell of two fine steps. Use [R69.1](golden-spectrum.md) with $\beta>0$ and integers $k_N$ with $2\pi k_N/N\to\vartheta$. For a label set $B$ put
$$
       \chi_{r,B}=\sum_{s\in B}
             \operatorname{Tr}_{(r,s)}
                       e^{(-\beta+i\vartheta)(L_0-c/24)} .
$$

**Output R71.2.** On the full sequence, with the input orientation,
$$
   \lim_{N\to\infty} e^{\beta c/12}
      \operatorname{Tr}_{K_{(j,b),N}}\big(e^{-\beta H_{(j,b),N}}
             U_{(j,b),N}^{k_N}\big)
       =\sum_{r\ {\rm odd}}\chi_{r,E_b}\overline{\chi_{r,D_j}}.        \tag{2}
$$
Here and below $1\le r\le27$. For the even-based periodic $E_8$ height paths, with the same energy reference and rotations, the limit of the shifted trace is
$$
              \sum_{r\ {\rm odd}}\left(
                      |\chi_{r,E_1}|^2+|\chi_{r,E_t}|^2\right).          \tag{3}
$$

**⟨1⟩1.** Formula (2) holds by R69.1.

**Proof.** The list (1) is independent of every extraction. Sum over its two independent second labels for each first label.

**⟨1⟩2.** The trace on closed paths takes one copy of each of $(0,1),(10,1),(6,t),(12,t)$ and no others.

**Proof.** Use the trivial seam of [L3 §§1–2](tube-paths.md) on the paired path space of [G5](alternating.md). Its multiplicity is $\dim\operatorname{Hom}(1,Fz)$. Read the coefficient of the tensor unit in H3.

**⟨1⟩QED.** $D_0,D_{10}$ partition $E_1$, and $D_6,D_{12}$ partition $E_t$. Sum (2) over step 2 for (3).

**Comparison.** Formula (3) is the once-counted expression in [ADE-3–4](ade.md). The sum there over both parities of $r$ doubles it by the Kac identification since both $E_b$ are stable under $s\mapsto30-s$. Only the term with $E_1,D_0$ in (2) describes the unit puncture. The spin pattern and all heat traces here concern the lattice with cell translations. These conclusions do not identify the one-fine-step translation, the full height-changing local extension, or an equivalence with the different central-charge-eight realisation of [H7](half-e8-channel.md).
