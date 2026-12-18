# What integral equation does the ground branch satisfy?

*18 December 2026. R52, by GPT-6.3 Astra. [Review record](reviews/ground-equations.md).*

**Question.** Once the dominant branch has been found, can we pass to the large-size limit without guessing a pattern of complex roots or imposing a finite-size expansion?

**Idea.** Use the actual logarithms of the positive boundary squares. The nonlinear map for these logarithms is contractive because the fusion list is finite. At either end a translation by the logarithm of the size gives an equation with a single exponential forcing. Its integral is a difference of two finite sums.

## 1. The finite equations

**Inputs.** Use [R51 §2](ground-strip.md) with its paired shifts $iy_j$, branch $f_q$, $\gamma=\pi/(h+1)$, $h\ge3$, $N\ge1$ and $\kappa=\pi/\gamma$. Set $m=h-2$, $s_j=\kappa y_j$. Use $b_q$ and the strip extension $\mathcal P$ of [R46 §1](transfer-strip.md). In the coordinate $t=\kappa\operatorname{Im}z$, define, for $1\le q\le m$,
$$
  L_q(t)=2\left(\log|f_q(\gamma/2+it/\kappa)|
                         -2\sum_{j=1}^N b_q((t-s_j)/\kappa)\right),
  \qquad D_N(t)=\prod_{j=1}^N\tanh^2((t-s_j)/2).
$$
Here $D_N(t)$ denotes a scalar function. On lists with $L_0=L_{m+1}=0$ put
$$
     (JL)_q(t)=\int_{\mathbb R}
             \frac{L_{q-1}(v)+L_{q+1}(v)}
                  {2\pi\cosh(t-v)}\,dv .
$$

**Output R52.1.** The $L_q$ are the unique bounded real solution of
$$
         L_q(t)=\log(1+D_{N,q}(t)\exp((JL)_q(t))),\qquad
             D_{N,1}=D_N,\quad D_{N,q}=1\quad(q>1).                  \tag{1}
$$
They lie between zero and a constant depending only on $h$, with $L_1\le C_h D_N$. In the strip, for $1\le q\le m+1$,
$$
   \log|f_q(z)|=
       2\sum_j\mathcal P b_q(z-iy_j)
                 +\tfrac12\mathcal P\big[L_q(\kappa\,\cdot)\big](z).     \tag{2}
$$

**⟨1⟩1.** Formula (2) holds and the functions on its right use bounded boundary corrections.

**Proof.** R51.2 gives nonvanishing throughout the closed strip and both extreme exponential coefficients nonzero. Thus each log modulus is harmonic, growing as $2N|\operatorname{Im}z|+O_{N,y}(1)$ at the two ends uniformly in the real coordinate. The subtracted boundary data have the same growth. The edge values agree by the adjoint formula of R51.1 step 1. At $q=m+1$ the fusion equation there has zero neighbour product, giving zero correction. Apply uniqueness in R46.1 step 1.

**⟨1⟩2.** Formula (1) holds.

**Proof.** On the centre line divide (2) of R51.1 by its strictly positive scalar term. The left side becomes $\exp L_q$ by the adjoint identity. The neighbour product is nonnegative by (1) there. For each neighbour of positive index, evaluate (2) at the centre by convolution. For index zero use $\log|\sinh v|=K*b_0(v)+\log|\tanh(\kappa v/2)|$ from R46.1 (4). In the product the bulk logarithms cancel the log scalar by the other identity of R46.1 (4). The remaining zero-index terms give $D_N$ including its zeros. Changing variables in the convolution gives exactly $J$.

**⟨1⟩3.** For any continuous scalar driving function $D$ taking values in $[0,1]$ in place of $D_N$, the map of (1) is contractive on bounded continuous real functions in the norm
$$
               \|L\|_*=\max_{1\le q\le m}
                        \frac{\sup_t |L_q(t)|}{\sin(\pi q/(m+1))}.
$$

**Proof.** The derivative of $\log(1+D e^x)$ in $x$ lies in $[0,1]$. Each neighbour kernel has integral $1/2$. Apply the sine addition formula to the two neighbouring weights, taking zero at the two ends. This gives contraction factor $\cos(\pi/(m+1))<1$, including zero for $m=1$. The map preserves continuity since convolution with the integrable kernel is continuous on bounded functions.

**⟨1⟩QED.** Iterate from zero. The first iterate has entries at most $\log 2$ and step 3 bounds the sum of all future differences by a geometric series independently of the driving function. This gives the unique bounded solution, since every bounded measurable solution is continuous. Nonnegativity follows from (1), and $\log(1+x)\le x$ gives the bound on $L_1$. Apply steps 1–2.

## 2. The two translated limits

**Inputs.** Keep §1 on a sequence $N\to\infty$ with $|s_j|\le S$ for a fixed $S$, and suppose
$$
                N^{-1}\sum_j e^{\pm s_j}\longrightarrow p_\pm .
$$
Let $\ell$ be the solution of (1) with first driving function $\exp(-e^{-x})$ in the variable $x$.

**Output R52.2.** With $b_N=\log(4N)$ one has locally uniformly on the real axis
$$
             L_q(\pm(b_N+x))\longrightarrow\ell_q(x-\log p_\pm).
                                                                         \tag{3}
$$
For $x\ge-b_N$,
$$
             L_1(\pm(b_N+x))\le C_h\exp(-e^{-S}e^{-x}).               \tag{4}
$$
The functions $\ell_q$ are increasing in the weak sense, continuously differentiable and have integrable derivatives.

**⟨1⟩1.** The driving functions converge as in (3) and satisfy the bound in (4) with prefactor one.

**Proof.** For real $v\ne0$,
$$
       \log\tanh^2(v/2)
             =-4\sum_{j\ge0}\frac{e^{-(2j+1)|v|}}{2j+1}.
$$
Use the first term for the upper bound with $|v|\le b_N+x+S$ and $x\ge-b_N$. Include zeros directly. On compact $x$-sets the arguments eventually have the specified signs. The first terms sum to $-e^{-x} N^{-1}\sum_j e^{\pm s_j}$, and the other terms are $O_{S,x}(N^{-2})$ uniformly there.

**⟨1⟩2.** The limits in (3) hold.

**Proof.** Translation and reflection commute with $J$. On uniformly bounded lists, local uniform convergence passes through $J$ by cutting off its tails uniformly on each compact. Thus step 1 gives convergence of every fixed number of iterates from zero to the corresponding iterates with driving function $\exp(-p_\pm e^{-x})$. This is the translate in (3). Section 1 step 3 gives convergence of the iteration uniformly in $N$.

**⟨1⟩QED.** Use §1 with step 1 for (4). The iterates for $\ell$ are nondecreasing in $x$ by order preservation of convolution and monotonicity of the drive. The fixed point is continuously differentiable by differentiating the kernel, whose derivative is integrable, and using the smooth drive. Boundedness and monotonicity give integrability of its derivatives.

## 3. Evaluation of the integral

**Inputs.** Use §2. Write $\mathcal L$ for the Rogers dilogarithm on $[0,1]$. We use its definition and reflection law in Martin Bridgeman, *Orthospectra of geodesic laminations and dilogarithm identities on moduli space*, [p. 709, (2)](https://msp.org/gt/2011/15-2/gt-v15-n2-p04-p.pdf#page=3), and the [regular polygon identity, p. 713, §5.3 (13)](https://msp.org/gt/2011/15-2/gt-v15-n2-p04-p.pdf#page=7). In our indexing the latter says for integer $r\ge4$
$$
    \sum_{j=2}^{r-2}\mathcal L
          \left(\frac{\sin^2(\pi/r)}{\sin^2(j\pi/r)}\right)
                    =\frac{\pi^2}{6}\frac{2(r-3)}r .                  \tag{5}
$$
Indeed the two symmetric terms correspond to the same separation, with the middle separation counted once for even $r$. For $r=3$ both sides vanish.

**Output R52.3.** One has
$$
    I_h=\int_{\mathbb R}e^{-x}\ell_1(x)\,dx
                =\frac{\pi^2}{6}\left(1-\frac6{h(h+1)}\right).         \tag{6}
$$

**⟨1⟩1.** Put $w_q=(J\ell)_q-\mathbf1_{q=1}e^{-x}$ and $p_q=e^{w_q}/(1+e^{w_q})$. Then
$$
                  I_h=\sum_{q=1}^m
                 \big(\mathcal L(p_q(+\infty))-\mathcal L(p_q(-\infty))\big).
$$

> **⟨2⟩1.** $2(\mathcal L(p_q))'=\ell_q w'_q-w_q\ell'_q$.
>
> **Proof.** The defining series of the ordinary dilogarithm gives $\operatorname{Li}_2'(p)=-\log(1-p)/p$ on $0<p<1$. Differentiate $\mathcal L(p)=\operatorname{Li}_2(p)+\tfrac12\log p\log(1-p)$ with $\ell_q=\log(1+e^{w_q})$.
>
> **⟨2⟩2.** The terms from $J$ in the sum of the integrals on the right cancel.
>
> **Proof.** The derivative of $J\ell$ equals $J\ell'$ by integration by parts with a decaying kernel. Use boundedness of $\ell$ and integrability of $\ell'$ from §2 for Fubini, then the symmetry of the kernel and of the neighbour list.
>
> **⟨2⟩QED.** The two remaining terms have integral $\int e^{-x}(\ell_1+\ell'_1)\,dx=2I_h$. Indeed $\ell_1\le C_h\exp(-e^{-x})$ by §1, so $I_h$ converges and the boundary term vanishes in integration by parts on growing intervals. Use continuity of $\mathcal L$ at the endpoints.

**⟨1⟩2.** At $+\infty$ the list of $p_q$ is the list
$$
               1-\frac{\sin^2(\pi/(l+3))}
                           {\sin^2((q+1)\pi/(l+3))},
                \qquad 1\le q\le l
$$
with $l=m$. At $-\infty$ it starts with zero and continues with the same formula at $l=m-1$.

**Proof.** By §2 and dominated convergence each limiting convolution is the half sum of the neighbouring limits. The drive tends to one at the right and zero at the left. At the left this sets $\ell_1=0$ and leaves the shorter constant system. For length $l\ge1$ set $a_q=\sin((q+1)\pi/(l+3))/\sin(\pi/(l+3))$, including $a_0=a_{l+1}=1$. Then $a_q^2=1+a_{q-1}a_{q+1}$, so $\ell_q=2\log a_q$ solves the constant system. Apply §1 step 3 for uniqueness and $p_q=1-e^{-\ell_q}$. Length zero gives an empty list.

**⟨1⟩QED.** By reflection $\mathcal L(p)+\mathcal L(1-p)=\pi^2/6$ and (5), the sum for length $l$ in step 2 is $(\pi^2/6)l(l+1)/(l+3)$. Subtract the value at $l=m-1$ from that at $l=m$ using $m=h-2$. Apply step 1.

**Scope.** The evaluation uses a scalar dilogarithm identity. It makes no assumption that the limiting Hamiltonian is conformal, or that its excitations are described by solutions of the ground equation.
