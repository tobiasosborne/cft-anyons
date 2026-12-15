# A prime screen for complements of the Haagerup affine pairs

*15 December 2026. HJ3. Written by Opus 5.5 from a proof idea of the coordinator, building on [HJ2](haagerup-majorana.md). GPT-6.3 Astra reviewed §§1–2 and added the low-weight test. Opus independently checked that test. [Reviews](reviews/haagerup-primes.md).*

**Question.** Suppose the Haagerup chiral theory is a conformal extension of $L_{k_1}\otimes L_{k_2}\otimes C$, with $(k_1,k_2)=(3,13)$ or $(1,39)$ and $C$ of the complementary central charge. Does the arithmetic of global dimensions, in particular the prime $13$, exclude complements built from unitary Virasoro minimal models?

**Answer in brief.** The prime test alone leaves one product of minimal models at levels $(3,13)$ and none at $(1,39)$. An independent low-weight test excludes even that last product under the hypotheses of [Arhancet, Theorem 8.5](https://arxiv.org/pdf/2611.01618v2#page=23). The two affine stresses use two of the four singlets in weight two. The entire complement has room for only two more.

## 1. Results

### Hypotheses

- **(E)** As in HJ2. $A$ is a simple CFT-type VOA extending $T=L_{k_1}\otimes L_{k_2}\otimes C'$ with the same conformal vector. Here $L_k$ is the simple affine $SU(2)_k$ VOA. $\operatorname{Rep}T$ is modular and $A$ is a connected étale algebra in it with $\operatorname{Rep}A\simeq(\operatorname{Rep}T)^0_A$.
- **(T)** $\operatorname{Rep}A\simeq Z(\mathcal H_3)$.
- **(C)** $C'$ is a tensor product of simple affine $SU(2)$ VOAs and unitary minimal models $M(m,m+1)$, $m\ge3$. If the actual complement $C$ is a conformal extension of such a $C'$, then $A$ extends $T$ by transitivity of conformal extension, so the screen applies to $C'$ provided (E) holds for the composite. Whether a given $C$ has such a $C'$ is not addressed.
- **(D)** Dimension data, as hypotheses. With $n=k+2$ and $\zeta_n=e^{2\pi i/n}$, $D^2(L_k)=\frac{n}{2\sin^2(\pi/n)}=\frac{2n}{|1-\zeta_n|^2}$. For the minimal model, $D^2(M(m,m+1))=\tfrac12D^2(L_{m-2})D^2(L_{m-1})$. This follows from $S_{00}$ of the Kac-table $S$-matrix and was compared numerically for $3\le m<20$ in the test file. $D^2$ is multiplicative. $\mathrm{FPdim}\,\mathcal H_3=3+3\delta^2=3\sqrt{13}\,\delta$ with $\delta=\frac{3+\sqrt{13}}2$, and $\mathrm{FPdim}\,Z(\mathcal H_3)=117\delta^2$.

### HJ3a. The divisibility

**Proposition.** Under (E), (T) and (D), $D^2(\operatorname{Rep}T)/117$ is an algebraic integer.

*Proof.* By [DMNO, Cor. 3.32](https://arxiv.org/pdf/1009.2117v2#page=15), as used in HJ2, $D^2(\operatorname{Rep}T)=117\delta^2\,\mathrm{FPdim}(A)^2$. $\mathrm{FPdim}(A)$ is the Perron–Frobenius eigenvalue of a non-negative integer matrix and so an algebraic integer. $\delta(\delta-3)=1$, so $\delta$ is a unit. $\square$

A square root of an algebraic integer is again integral. The condition here only tests divisibility, without testing membership in a specified field.

### HJ3b. Exact valuations

**Lemma.** Fix a prime $\ell$ and normalise $v_\ell(\ell)=1$ at any prime of $\overline{\mathbb Q}$ above $\ell$. Then
$$
v_\ell\,D^2(L_k)=v_\ell(2n)-\begin{cases}2/\varphi(\ell^a)&n=\ell^a,\\0&\text{otherwise,}\end{cases}
$$
and this value is the same at every prime above $\ell$.

*Proof.* For $(j,n)=1$ the quotient $(1-\zeta_n^j)/(1-\zeta_n)$ is an algebraic integer by the geometric series, and its inverse is too by using $j^{-1}$ modulo $n$. Thus all $\varphi(n)$ primitive factors have equal valuation. Their product is $\Phi_n(1)$ for the cyclotomic polynomial $\Phi_n$. Evaluating $(X^n-1)/(X-1)$ at one gives $n=\prod_{d\mid n,d>1}\Phi_d(1)$. Induction gives $\Phi_n(1)=\ell'$ for a prime power $n=(\ell')^a$, and one otherwise, since the proper prime-power divisors already account for $n$ in the second case. This gives the claimed valuation, including the conjugate factor. $\square$

Hence $117\mid D^2(\operatorname{Rep}T)$ is the pair of rational inequalities $v_3\ge2$, $v_{13}\ge1$ for the whole product. The affine pair contributes $(v_3,v_{13})=(1,0)$ at $(3,13)$, since $n=5,15$, and $(0,0)$ at $(1,39)$, since $n=3,41$. So the complement needs $v_3\ge1$, $v_{13}\ge1$ at $(3,13)$, and $v_3\ge2$, $v_{13}\ge1$ at $(1,39)$. Thus the complement dimension must be divisible by $39$ and $117$, respectively, in algebraic integers. For example $v_{13}D^2(L_{11})=5/6<1$, since $n=13$ is prime. A single $13$ in $2n$ is therefore not enough.

### HJ3c. Finite enumeration

Write $c(L_k)=3-\frac6{k+2}$ and $c(M(m,m+1))=1-\frac6{m(m+1)}$. A product of $a$ affine and $b$ Virasoro factors with total $c_C$ has positive defects summing to $3a+b-c_C$, with $a+\frac b2\le c_C<3a+b$. Listing defects in non-increasing order, the largest remaining one is at least the remainder divided by the number of remaining factors, which bounds its parameter. Every case is finite without a cutoff. The script [scripts/haagerup_primes.py](../scripts/haagerup_primes.py) does this in exact fractions. A brute-force solve of the last factor agrees for up to five factors with parameters up to $30$.

| complement class | $c_C=18/5$ at $(3,13)$ | $c_C=170/41$ at $(1,39)$ |
|---|---|---|
| affine $SU(2)$ only | $L_1L_{13}$ and $L_3L_3$ both give $v_{13}=0$. | none exist |
| minimal models only | $11$ products, **one survivor** | $3$ products, none survive |
| all, mixed included | $28$ products, the same single survivor | the same $3$ products |

At $(1,39)$ the three products are $\{3,4,15,15,40\}$, $\{3,5,8,9,40\}$ and $\{4,4,6,7,40\}$, listed by $m$. All have $v_{13}=0$. At $(3,13)$ ten of the eleven purely minimal products have $v_{13}=0$. The survivor is
$$
C_\ast=M(4,5)\otimes M(12,13)\otimes M(13,14)\otimes M(14,15),\qquad v_3=3,\ v_{13}=\tfrac53 .
$$
Its central charge is $\frac7{10}+3-\bigl(\frac1{26}+\frac3{91}+\frac1{35}\bigr)=\frac{18}5$. The $13$ comes from $n=13$ twice, $\frac56+\frac56$.

## 2. What the prime test misses

The remaining product even has potential slots for a horizontal $(1,7)$ at grade two. With the usual affine weights $h^{(k)}_a=a(a+2)/(4(k+2))$, the primary slot in the complement at $(3,13)$ is $2-3/20-21/20=4/5$. Allowing affine descendants, a necessary condition is a complement weight at most $2-h_a-h_b-n_a-n_b$ differing by an integer, with odd $a,b$ and $\lvert a-1\rvert\le2n_a$, $\lvert b-7\rvert\le2n_b$. Each negative affine mode changes a highest-weight label by at most two. The [exact fraction checks](../tests/test_haagerup_primes.py) find $4/5$ and $4/15$ in the complement spectrum at allowed slots. A weight match alone says nothing about the algebra structure.

## 3. The independent weight-two test

**HJ3d.** Assume the horizontal weight spaces in [Arhancet, Theorem 8.5 and Table 2, pp. 23–24](https://arxiv.org/pdf/2611.01618v2#page=23). To invoke the theorem one needs its hypotheses, including positivity, strong rationality, central charge eight, the target category and the inclusion in Proposition 4.1. In both listed cases the two affine ideals exhaust weight one and the row for the full weight-two space has exactly four copies of $(0,0)$. Suppose the affine pair and a commuting conformal complement embed as a tensor product with the stated total conformal vector.

Then the complement has zero weight-one space and weight-two dimension at most two. In particular **no** product in (C) and no conformal extension of one can serve as that complement.

*Proof.* A complement current gives a new weight-one vector independent of both affine factors. At weight two each affine Sugawara vector is a nonzero horizontal singlet, since its level and central charge are positive and the quadratic Casimir tensor is invariant. They are independent of each other and of the complement's weight-two vectors by the tensor grading. This leaves at most $4-2=2$ independent singlets from the complement. Each tensor factor of positive central charge contributes its own linearly independent stress vector, even in an extension. Thus at most two such factors fit. An affine factor would already fail at weight one. Two unitary minimal models have total charge below two, less than both $18/5$ and $170/41$. In particular $C_\ast$ would need at least six singlets in the full weight-two space. $\square$

The proof of HJ3d uses no modular dimension formula. Conversely the earlier arithmetic screen can be used without the weight-space assumptions.

## 4. Scope and next test

A candidate may have an indecomposable complement or a pair of commuting stresses with larger central charges. [Arhancet, Proposition 10.3 and Table 3, p. 29](https://arxiv.org/pdf/2611.01618v2#page=29) give pairs to test in the stated setting, including $182/95$ and $32/19$ for case (II). A splitting into Virasoro vectors alone would not give a rational tensor product decomposition. An alternative microscopic parent still needs to realise the required weight-two action and its operator products. No lattice limit or general obstruction to Haagerup is inferred.

## References

- [HJ2](haagerup-majorana.md) for the parent convention and assumptions on dimensions.
- [Davydov, Müger, Nikshych and Ostrik, Corollary 3.32, equation (25)](https://arxiv.org/pdf/1009.2117v2#page=15) for local modules.
- [Arhancet, Table 2](https://arxiv.org/pdf/2611.01618v2#page=24) for the full weight-two multiplicities.
