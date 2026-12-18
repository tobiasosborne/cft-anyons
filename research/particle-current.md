# Can a trivalent string end on a pure Haagerup particle and give a conserved current?

*18 December 2026. C2, proposed by GPT-6.3 Astra. Awaiting independent review.*

**Answer.** For a nontrivial twist, no nonscalar invertible bond works. At contour parameter different from one even a scalar invertible bond fails. The obstruction already occurs in the terms with the same incoming and outgoing fusion channel. It uses no Yang–Baxter equation.

## 1. Four placements

**Inputs.** Take $X=\rho=r_0$ in $\mathcal H_3$, with the real fusion bases of [HJ10 §2](haagerup-overlap.md), the self-dual cup $R$ and the four projections of [A94 §1](trivalent-faces.md). Write $B=\{\mathbf1,r_0,r_1,r_2\}$, $C=B\setminus\{\mathbf1\}$, and $P_a$ for the channel $a\in B$. Let $W=\sum_{a\in B}w_aP_a\in\mathrm{End}(X^2)$ with arbitrary complex weights. This includes every bond in [A95 §1](positive-heights.md).

Let $z$ be a nonunit simple of the unitary centre, $Z=Fz$, with half-braiding $e$ and twist $\theta_z$ in [A1 §§1–2](annulus-lattice.md). For $0\ne t:X\to ZX$ put
$$
 l=t\otimes1_X,\qquad r=(e_X^{-1}\otimes1_X)(1_X\otimes t).
$$
The test for $\mu\in\mathbb C$ is the morphism identity
$$
 (1_Z\otimes W)(l+\mu r)=(\mu l+r)W.                         \tag{1}
$$
This is the four-placement convention of a contour with the string collected at the left. Read the bottom and left edges of a diamond as incoming, the right and top as outgoing, ordered bottom then left, right then top. Their coefficients are $1,\mu$ and $\mu,1$ respectively. See [Fendley, (40)–(44), pp. 12–13](https://arxiv.org/pdf/2008.02292v1#page=12). The inverse crossing moves the new string from the second slot past the first. We impose (1) before contraction with the environment. The scalar reduction in [C1 §§2–3](currents.md) uses braided input and is not assumed.

**Output C2.**

1. If $\mu\ne1$, then (1) forces $w_a=0$ for every $a\in C$.
2. If $\mu=1$ and the three weights on $C$ are not all equal, (1) holds exactly for the differences
   $$
   t=j\otimes1_X-e_X^{-1}(1_X\otimes j),\qquad j:\mathbf1\to Z.       \tag{2}
   $$
3. For $\theta_z\ne1$ and $W\ne0$, the only possibilities are scalar $W$ at $\mu=1$ and a multiple of $P_{\mathbf1}$ at $\mu^2=\theta_z$. The scalar case at one works for all $t$. For the pure projector the exact test is $L_X k=-\bar\mu k$ with $k=(t^*\otimes1_X)(1_Z\otimes R)$ and the bend of A1.

**⟨1⟩1.** Each nonunit simple $z$ has $[Z:X]=1$. Across these simples $\sum_z[Z:\mathbf1]=3$. For nontrivial twist $[Z:\mathbf1]=0$.

**Proof.** [L26 §3](central-blocks.md) gives one copy of each $r_i$ throughout and unit counts one for $b$, two for one further simple and zero otherwise. For the twist assertion apply A1 to a map $Z\to\mathbf1$ on a one-site word with site $\mathbf1$. The bend is the identity.

**⟨1⟩2.** Fix an isometry $h:X\to Z$ for each such $z$. The families
$$
 T_x=(h^*\otimes1_{xX})(e_x^{-1}\otimes1_X)(1_x\otimes t):xX\longrightarrow XxX
$$
over simple $x$ depend injectively on the direct sum of all the endpoints, adding their families.

**Proof.** Put $k=(t^*\otimes1_X)(1_Z\otimes R):Z\to X^2$. The adjoint $T_x^*$ bent by the same cup on its last leg is $(1_x\otimes k)e_x(h\otimes1_x)$. Up to a positive factor depending only on $x$ this is the component of the unitary embedding [L3 §2 item 1](tube-paths.md) with seam $X$ and word $X^2$. The chosen $h$ spans the seam multiplicity in step 1. Both cup bends are invertible by the conjugate equations.

**⟨1⟩3.** After this operation with the string collected at the left, (1) on input channel $a$ and output channel $b$ requires
$$
 \big(w_b(L_{ab}+\mu R_{ab})-w_a(\mu L_{ab}+R_{ab})\big)T=0,    \tag{3}
$$
where $L_{ab},R_{ab}$ are the explicit matrices of §2.

**Proof.** Tensor (1) on the left by $x$, pull the string across $x$ by $e_x^{-1}$ and project by $h^*$. The two terms become $T_x\otimes1_X$ and $T_{xX}$ by the half-braiding product rule. The definition of $T$ extends to direct sums by naturality. Projecting on the last pair on both sides gives the scalar weights in (3). Section 2 computes the two matrices.

**⟨1⟩4.** For $\mu\ne1$ the first assertion follows.

> **⟨2⟩1.** At most one $w_a$ on $C$ is nonzero.
>
> **Proof.** For each nonzero one, (3) at $a=b$ gives $(L_{aa}-R_{aa})T=0$. By §2 test I any two such equations give $T=0$, contradicting step 2.
>
> **⟨2⟩2. QED.** If the sole nonzero one is $w_a$, for each other $b\in C$ equation (3) gives $(R_{ab}+\mu L_{ab})T=(L_{ba}+\mu R_{ba})T=0$. Together with the diagonal equation this puts $(T,\mu T)$ in the zero kernel of §2 test II.

**⟨1⟩5.** At $\mu=1$ and with unequal weights on $C$, the solution space across all nonunit simples has dimension at most three.

**Proof.** One can select a weight class or its complement separating two labels in $C$. Up to complement it is $\{a\}$ or $\{\mathbf1,a\}$ for some $a\in C$. Between its two sides (3) forces $(L_{ij}+R_{ij})T=0$. Use §2 test III and step 2.

**⟨1⟩6.** The differences (2) exhaust this bound.

**Proof.** For (2), $l+r=j\otimes1_{X^2}-e_{X^2}^{-1}(1_{X^2}\otimes j)$ by cancellation. Naturality gives (1) at one for every $W$. If (2) vanishes, $j$ intertwines the half-braidings on $X$, hence on its powers by the product rule and on their summands by naturality. These include all simples since $X^2$ contains every $r_i$ and $r_i X$ contains $g_i$. Thus $j$ is a central map from the unit to a distinct simple and vanishes. Step 1 supplies three independent differences in total, so step 5 gives equality.

**⟨1⟩7.** For $\theta_z\ne1$, the pure unit projection gives (1) exactly when $L_X k=-\bar\mu k$, which requires $\mu^2=\theta_z$.

> **⟨2⟩1.** Both sides of (1) must vanish separately.
>
> **Proof.** Equality would give a common map supported on both the input unit and the output unit of $X^2$. This factors through a map $\mathbf1\to Z$, zero by step 1.
>
> **⟨2⟩2.** Vanishing of the left side is equivalent to $k+\bar\mu L_X^{-1}k=0$.
>
> **Proof.** Take adjoints and precompose by $1_Z\otimes R$. The first term is $k$. The second without its coefficient is
> $$
> r^*(1_Z\otimes R)=(1_X\otimes t^*)(e_X\otimes1_X)(1_Z\otimes R)
> =(1_X\otimes t^* e_X^{-1})(R\otimes1_Z).
> $$
> Here naturality at $R$ and the half-braiding product rule give the last equality. The A1 left bend applied to this expression gives $k$, since the initial cap removes the cup by zigzag and then $e_X^{-1}e_X=1$.
>
> **⟨2⟩3.** Vanishing of the right side is equivalent to $\bar\mu k+L_X k=0$.
>
> **Proof.** Precompose by $R$. For $f:Z\to X^2$ put $g_f=(R^*\otimes1_X)(1_X\otimes f)$ and use the conjugate-linear bijection
> $$
> H(f)=(f^*\otimes1_{X^2})(1_X\otimes R\otimes1_X)R.
> $$
> This is the nested cup identification by duality. Since $k^*=(1_Z\otimes R^*)(t\otimes1_X)$, the zigzag gives $H(k)=(t\otimes1_X)R=lR$ and
> $$
> (g_k^*\otimes1_X)R=(1_X\otimes k^*\otimes1_X)(R\otimes R)=(1_X\otimes t)R.
> $$
> By A1, $L_X k=(g_k e_X\otimes1_X)(1_Z\otimes R)$. In $H(L_X k)$ the cap from this adjoint cancels the inner cup, leaving $(e_X^{-1}\otimes1_X)(g_k^*\otimes1_X)R=rR$.
>
> **⟨2⟩4. QED.** The two conditions coincide by invertibility. Since $k\ne0$ and $L_X^2 k=\theta_z^{-1} k$ by A1, $\bar\mu^2=\theta_z^{-1}$. Use unitarity of the twist.

**⟨1⟩8. QED.** Steps 4–6 prove items 1–2. At one any scalar bond solves (1). When all nonunit weights agree, subtract that scalar at one and use step 7 for the remaining unit projection. For unequal nonunit weights steps 1 and 6 exclude a nontrivial twist. Away from one combine steps 4 and 7.

## 2. Rank certificate

**Inputs.** Use the fusion coefficients and associator $F(i,j,k;l,p,q)$ of HJ10 §2, zero on forbidden paths. Write $a\subset bc$ for a fusion summand. In the space of step 2 use coordinates $T[x,p,y]$ for $p\subset Xx$, $y\subset xX,pX$. For each $a,b\in B$ take rows indexed by $x,p,w$ with $p\subset Xx$ and $w\subset xa,pb$.

**Output.** The matrices in step 3 have the following actions, suppressing the row index,
$$
\begin{aligned}
 L_{ab}T&=\sum_y F(x,X,X;w,y,a) F(p,X,X;w,y,b) T[x,p,y],\\
 R_{ab}T&=\sum_{y,h} F(x,X,X;w,y,a) F(X,x,X;h,p,y)
              F(p,X,X;w,h,b) T[y,h,w].
\end{aligned}
$$
Use only allowed coordinates. With 36 columns the following vertical stacks have the indicated lower bounds on rank.

- I. For distinct $a,b\in C$ stack $L_{ii}-R_{ii}$ for $i=a,b$. Rank 36.
- II. For $a\in C$ use 72 columns. Start with $(L_{aa}-R_{aa},0)$ and append $(R_{ab},L_{ab})$ and $(L_{ba},R_{ba})$ for each $b\in C$ distinct from $a$. Rank 72.
- III. For a cut $\{a\}$ or $\{\mathbf1,a\}$ with $a\in C$, stack $L_{ij}+R_{ij}$ for ordered pairs separated by the cut. Rank at least 33.

**⟨1⟩1.** The displayed matrices implement the two operations.

**Proof.** Recouple $x(XX)_a$ to $(xX)_yX$. On the first placement $T_x$ replaces $(xX)_y$ by $((Xx)_pX)_y$. On the second placement $T_y$ replaces $(yX)_w$ by $((Xy)_hX)_w$, and $X(xX)_y$ recouples through $(Xx)_pX$ at $h$. In both cases finish by recoupling to $p(XX)_b$. The inverse changes use transposed entries because the gauge is real orthogonal.

**⟨1⟩2.** The coefficient ring admits reduction modulo 43 with $(\sqrt{13},\sqrt d,v)\mapsto(23,20,12)$ where $d=(3+\sqrt{13})/2$, $v^2=6(1+\sqrt{13})$.

**Proof.** Over $\mathbb Q(\sqrt{13})$ the square classes of $d,v^2$ are independent. Their norms and that of their product are $-1,-432,432$, all nonsquares. Thus adjoining the two square roots gives degree four over this field, since squaring $a+b\sqrt d$ lands in the field only if $ab=0$. There are no further relations beyond the three defining squares, by reduction to the eight basis monomials. The proposed residues satisfy the squares and the denominators $2,3,\sqrt d$ remain invertible.

**⟨1⟩3.** The modular ranks are 36, 72 and 33 respectively.

**Proof.** Here is the full finite computation in Python. Labels $0,1,2$ denote $g_i$ and $3,4,5$ denote $r_i$. The rank procedure subtracts earlier rows with unit leading entry until a new leading position occurs or the row vanishes. Thus each recorded position increases the span dimension by one.

```python
from itertools import product, combinations

S = range(6)
B = (0, 3, 4, 5)
C = B[1:]
A = ((36,19,21), (19,21,4), (21,4,19))

def fusion(i,j):
    if i < 3:
        return ((i+j)%3 + 3*(j//3),)
    if j < 3:
        return ((i-j)%3 + 3,)
    return ((i-j)%3, 3, 4, 5)

def F(i,j,k,l,p,q):
    if (p not in fusion(i,j) or q not in fusion(j,k)
        or l not in fusion(p,k) or l not in fusion(i,q)):
        return 0
    if min(i,j,k,l) < 3:
        return 1
    if min(p,q) < 3:
        return pow(20, -1-int(max(p,q)<3), 43)
    return A[(l-k+j-i)%3][(p+q-i-k)%3]

T = [(x,p,y) for x,p,y in product(S,repeat=3)
     if p in fusion(3,x) and y in fusion(x,3) and y in fusion(p,3)]
assert len(T) == 36

def rows(a,b):
    for x,p,w in product(S,repeat=3):
        if p not in fusion(3,x) or w not in fusion(x,a) or w not in fusion(p,b):
            continue
        L,R = [0]*36, [0]*36
        for y in fusion(x,3):
            u = F(x,3,3,w,y,a)
            if y in fusion(p,3):
                L[T.index((x,p,y))] += u*F(p,3,3,w,y,b)
            for h in fusion(p,3):
                v = u*F(3,x,3,h,p,y)*F(p,3,3,w,h,b)
                if v:
                    R[T.index((y,h,w))] += v
        yield L,R

def rank(data):
    piv = {}
    for row in data:
        for i in range(len(row)):
            c = row[i]%43
            if c and i in piv:
                row = [(x-c*y)%43 for x,y in zip(row,piv[i])]
            elif c:
                piv[i] = [x*pow(c,-1,43)%43 for x in row]
                break
    return len(piv)

def add(L,R,sign=1):
    return [x+sign*y for x,y in zip(L,R)]

for a,b in combinations(C,2):
    assert rank(add(L,R,-1) for i in (a,b) for L,R in rows(i,i)) == 36
for a in C:
    data = [add(L,R,-1)+[0]*36 for L,R in rows(a,a)]
    for b in C:
        if b != a:
            data.extend(R+L for L,R in rows(a,b))
            data.extend(L+R for L,R in rows(b,a))
    assert rank(data) == 72
    for cut in ({a}, {0,a}):
        assert rank(add(L,R) for i,j in product(B,repeat=2)
                    if (i in cut) != (j in cut) for L,R in rows(i,j)) == 33
```

**⟨1⟩4. QED.** A nonzero minor after the reduction in step 2 is nonzero in characteristic zero. Apply step 3 to the matrices of step 1.

## Scope

**Consequence.** A regular spectral family continuous at $W(0)=1$ has all four weights nonzero near zero. For a nontrivial twist, (1) there with nonzero endpoint requires $\mu=1$ and scalar weights, pointwise. Even if the endpoint varies, there is no nonconstant relative spectrum on that neighbourhood. This uses C2 items 1–3 and continuity only.

**Open.** At twist one and $\mu=1$ the pure cup commutation problem beyond (2) is left open, as is the singular pure cup case for trivial twist away from one. The result does not test a different endpoint on each edge, conservation only after contraction, or composite sites. It neither rules out Yang–Baxter solutions nor derives criticality from a local current.
