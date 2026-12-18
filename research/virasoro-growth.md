# Can the circle ground be a positive-weight Virasoro vector?

*18 December 2026. R61, by GPT-6.3 Astra. Gemini 4 Neon independently proposed the character comparison. [Review record](reviews/virasoro-growth.md).*

**Question.** Even if the energy travels at one speed, its first harmonic might create a state of energy one. Can such a shifted ground fit in the heat space of the lattice?

**Idea.** Recover the two Virasoro algebras before fixing their zero points. If the ground weights were positive the descendants alone would exceed the high-temperature bound obtained by turning the height torus.

## 1. Growth of the descendant count

**Inputs.** Let $c_h=1-6/(h(h+1))$ with integer $h\ge3$. Take a unitary cyclic highest-weight representation of the Virasoro algebra with charge $c>c_h$ and highest weight $w=(c-c_h)/24$. Write $\chi(\beta)=\sum_{n\ge0}d_n e^{-\beta n}$ where $d_n$ is its dimension at grade $n$ above the highest vector. The relations are $L_j^*=L_{-j}$ and
$$
      [L_j,L_k]=(j-k)L_{j+k}+\delta_{j+k,0}(c/12)(j^3-j).
$$
Use Antony Wassermann, *Kac–Moody and Virasoro algebras*, [the invariant form, p. 71](https://arxiv.org/pdf/1004.1287#page=71), [Kac determinant and paired factors, p. 72](https://arxiv.org/pdf/1004.1287#page=72), [Friedan–Qiu–Shenker and the Feigin–Fuchs character formula, p. 78](https://arxiv.org/pdf/1004.1287#page=78) with [the theta convention, pp. 70–71](https://arxiv.org/pdf/1004.1287#page=70). In particular $0<c<1$ requires $c=1-6/(m(m+1))$ and a label $1\le b\le a\le m-1$ with $m\ge3$ integral.

**Output R61.1.** One has
$$
              \lim_{\beta\downarrow0}\beta\log\chi(\beta)
                                =\frac{\pi^2}{6}\min(c,1).             \tag{1}
$$

**⟨1⟩1.** For $P(\beta)=\prod_{n\ge1}(1-e^{-\beta n})^{-1}$ one has $\beta\log P(\beta)\to\pi^2/6$.

**Proof.** Expand the logarithm and sum the geometric series to get $\sum_{j\ge1}\beta/(j(e^{\beta j}-1))$. Each summand is bounded by $1/j^2$ and tends to it. Use $\sum_{j\ge1}1/j^2=\pi^2/6$, for example by Parseval on $x$ on $(-\pi,\pi)$.

**⟨1⟩2.** For $c\ge1$, $\chi=P$.

**Proof.** The dimension at each grade is the rank of the Verma form by the cited invariant form calculation and positive definiteness on the cyclic representation. If $c>1$ and $w>0$, the diagonal determinant factors $w+(p^2-1)(c-1)/24$ are positive. Each off-diagonal paired factor on p. 72, equation $(*)$, is a sum of nonnegative terms including $(c-1)(p-q)^2(pq+1)/48>0$ for $p\ne q$. For $c=1$ the only roots are $(p-q)^2/4$, while $w=1/(4h(h+1))$ lies strictly between zero and $1/4$. Thus every determinant is nonzero and the partition numbers give the dimensions.

**⟨1⟩3.** For $c<1$, put $B=m(m+1)$, $u=a(m+1)-bm$, $v=a(m+1)+bm$ and
$$
       \Theta_d(\beta)=\sum_{j\in\mathbb Z}
                          e^{-\beta B(j+d/(2B))^2}.
$$
Then $\beta\log(\Theta_u-\Theta_v)\to-\pi^2/B$.

**Proof.** Expanding the periodised Gaussian into its absolutely convergent Fourier series gives
$$
 \Theta_d(\beta)=\sqrt{\pi/(\beta B)}\sum_{k\in\mathbb Z}
                   e^{-\pi^2 k^2/(\beta B)}e^{i\pi kd/B}.
$$
The coefficients follow by unfolding and integrating the Gaussian. In the difference the constant cancels and the coefficient for the pair $k=\pm1$ is $4\sin(\pi a/m)\sin(\pi b/(m+1))>0$. The tail after removing the common square root is $O(e^{-4\pi^2/(\beta B)})$ by summing a geometric upper bound. This proves the limit.

**⟨1⟩QED.** For $c<1$ the cyclic representation is the irreducible quotient by the radical of the invariant form. The cited character and the change from normalised energy to grade give $\chi=e^{O(\beta)}P(\Theta_u-\Theta_v)$ as $\beta\downarrow0$. Steps 1 and 3 give $\pi^2/6-\pi^2/B=\pi^2 c/6$. For $c\ge1$ use steps 1–2.

## 2. A heat bound on the unit puncture

**Inputs.** Use the diagram input at $d=2\cos\gamma$, $\gamma=\pi/(h+1)$, the crossing assumptions of [A45 §§1–2](path-heat.md) and [A48 §§2–3](charged-heat.md), and $\lambda_0=\gamma/(\pi^2\sin\gamma)$. Let $H$ here be $\lambda_0 D_1$ on the unit heat space of any extraction. Use [R50.2](tilted-torus.md) and [R53.1](cup-casimir.md).

**Output R61.2.** One has
$$
        \limsup_{\beta\downarrow0}\beta\log\operatorname{Tr}e^{-\beta H}
                                       \le\pi^2 c_h/3 .               \tag{2}
$$

**⟨1⟩1.** For fixed $\beta>0$ take target rings of limiting ratio $\beta/(2\pi)$ to the given sizes. On a common further extraction,
$$
 e^{\beta c_h/12}\operatorname{Tr} e^{-\beta H}
            \le Z_{\mathscr L,c_h/12}(i\beta/(2\pi))
             = Z_{\mathscr L',c_h/12}(2\pi i/\beta).
$$

**Proof.** A45.2 step 1 embeds the unit with the same ground into one parity of the closed paths. The two parities have the same energy list by the one-step shift. Pass the trace inequality to the limit by A48.3 and the heat tails of A45.1 as in R50.2 step 3. The half in R50.2 (3) cancels the parity doubling. Apply R50.2 (4) with $u=\gamma/2$ and R53.1 at both lengths.

**⟨1⟩QED.** The right side in step 1 is at most
$e^{(4\pi^2/\beta)c_h/12}(1+C e^{-c_0/\beta})$
for small $\beta$ by A45.1 at time $4\pi^2\lambda_0/\beta$, with $c_0>0$ and constants uniform in the extraction. Take logarithms and multiply by $\beta$. The target extraction may depend on $\beta$ because the source trace is unchanged and the bound is uniform.

## 3. Removing the shift

**Inputs.** Use §2 on the diagram unit and [R33 §§1–2](cup-wave.md) at $\lambda_0$, **assuming (1) of R33 only**. Take the joint local and mode extraction there and further comparisons of [R49.1](first-harmonic.md) and [R54.3](separated-shifts.md). Write $E_m,P_m,L^s_m$ for the limiting modes of R33, $s=\pm1$. They preserve the unit vacuum component by their construction from neutral modes and the unit compression, and this component is the whole unit space by [A84.2](height-vacuum.md). Use the limiting first moment $M(m^2)$ of [R39 §1](three-harmonics.md).

**Output R61.3.** The first-harmonic test (3) of R33 holds. Both ray charges are $c_h$ and for every fixed $m$
$$
           \lim_N\|E_{m,N}\Omega_N\|^2
                         =\frac{c_h}{12}(|m|^3-|m|).                  \tag{3}
$$
This conclusion holds along any sequence satisfying the wave test R33 (1) at $\lambda_0$, without fixing comparisons beforehand.

**⟨1⟩1.** The two mode families commute. On the finite energy span, separately for each sign, they satisfy the Virasoro brackets with central term $B_s j^3+A_s j$ at total index zero for real numbers $B_s,A_s$. Both zero modes kill $\Omega$, as do the positive modes.

**Proof.** By R49.1, $P_0\Omega=0$. Use $H\Omega=0$ and the transfer $-j$ of R33.2 step 3 for the annihilations. R33.2 gives mixed commutation. Apply R33.3 steps 2 and 3, which use only R33 §§1–2, the simple ground and the extraction of scalar coefficients in [R30.1 step 4](vacuum-brackets.md). The first-mode annihilation is used in R33.3 step 1 and its final normalisation, neither needed here. Reality follows by taking vacuum expectations.

**⟨1⟩2.** The coefficients are $B_s=B$ from R54.3 and $A_s=-c_h/12$ for both signs.

**Proof.** For $j>0$, $E_j=L^+_j+L^-_{-j}$ and $E_{-j}=L^+_{-j}+L^-_j$. Hence the two squared norms on the ground are $B_s j^3+A_s j$ for the corresponding creating sign, by step 1. They are equal since $[E_j,E_{-j}]=-2jP_0$ by R33.1. Both states have energy $j$ if nonzero. Multiply either squared norm by $j$ to obtain $M(j^2)=B j^4-(c_h/12)j^2$ from R54.3. Compare coefficients.

**⟨1⟩3.** Set $c=12B\ge c_h$ and $w=(c-c_h)/24$. Replacing each $L^s_0$ by $L^s_0+w$ gives the standard central term of §1 at charge $c$ and ground weights $w,w$.

**Proof.** The coefficient of $j$ changes to $-c_h/12-2w=-c/12$ and all other brackets stay fixed. Use steps 1–2 and R54.3.

**⟨1⟩4.** If $c>c_h$ then $\operatorname{Tr}e^{-\beta H}\ge\chi(\beta)^2$ with the data of §1.

**Proof.** Apply all ordered negative-mode monomials of the two signs to the ground. On fixed grades $(i,j)$ their Gram matrix is the tensor product of the two Verma matrices. Indeed commute the two signs past each other, then reorder in each sign using step 3, dropping positive modes on the ket and negative modes on the bra. At equal grade only the zero-mode scalar terms remain in each sector. Their product is the product of the two highest-weight pairings. Therefore the span has dimension $d_i d_j$ by the rank formula. Different grade pairs are orthogonal by the commuting symmetric zero modes, and the original $H=L^+_0+L^-_0$ before shifting has energy $i+j$ there. Sum the positive heat contributions.

**⟨1⟩QED.** If $c>c_h$, steps 3–4 and (1) give a lower rate $\pi^2\min(c,1)/3$ strictly larger than (2), since $c_h<1$. Thus $c=c_h$. Use step 2 and the full norm convergence of [R32.2](cup-mode-bound.md) to obtain (3), including $m=0$ by ground subtraction. At $m=\pm1$ this gives R33 (3). Every subsequence satisfying R33 (1) admits the further extractions used here and gives the same answer for each fixed mode. Hence the finite norms converge on the original sequence.

**Scope.** The wave test remains an input here. The heat comparison does not assume that the full unit representation consists only of Virasoro descendants.
