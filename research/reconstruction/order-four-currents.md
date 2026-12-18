# Can torus current traces distinguish the three character vectors?

*18 December 2026. PR37, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-currents.md) · [Exact calculation](../../scripts/order_four_moments.py).*

**Answer for a unitary chiral realisation.** Only $x=0$ survives this test. The vacuum has four currents, generating $\mathfrak{sl}_2$ at level four and one Heisenberg current. The obstruction uses the traces of squared current zero modes on individual graded pieces. The ordinary characters of [PR35](order-four-characters.md) pass the [coefficient tests](order-four-positivity.md) at all three values of $x$.

## 1. Quadratic identities from weight two

**Inputs.** Let $V$ be a simple, rational, $C_2$-cofinite, self-contragredient unitary VOA of CFT type at $c=8$ with positive conformal weights on the non-vacuum simples. Use unitarisable modules, so the real space of Hermitian currents has positive metric and Hermitian zero modes on all the modules. Assume that the ribbon data and the **labelled Zhu representation** are those of PR35 (1), with $S$ of Grossman–Izumi and $T=e^{-2\pi i/3}\Theta$. This specifies the action even on differences of labels whose ordinary characters agree.

Use the following conventions and inputs from Möller, *A Cyclic Orbifold Theory for Holomorphic Vertex Operator Algebras and Applications*.

* [Assumption N p. 32 and §1.5 pp. 35–36](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=32) for the invariant form and $L_1V_1=0$. Use Zhu's second vertex operation $Y[v,z]=Y(e^{z L_0}v,e^z-1)$ and [Theorem 1.8.1 p. 43 and Theorem 1.9.2 p. 45](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=43) for modularity of bracket-homogeneous traces and Verlinde's formula.
* [Proposition 3.3.4 pp. 86–87](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=86) and [Proposition 3.3.7 pp. 91–93](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=91) for the Frobenius–Schur indicator and symmetry of the module form. See also [Ng–Schauenburg, Proposition 6.1 p. 26](https://arxiv.org/pdf/0806.2493#page=26) for the normalisation.
* [§6, p. 167](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=167) for the invariant current metric, its affine level, reductivity and integrability.

Use zero-based indices $i$ and twist numerators $t_i$ from PR35. Let $J\in V_1$ be Hermitian, $J_1J=g\,\mathbf1$. On module $i$ put
$$
      B_i=\operatorname{Tr}_{M_i[\lambda_i]}J_0^2,\qquad
      \lambda_i=\begin{cases}1&t_i=0,\\ t_i/20&t_i\ne0.\end{cases}
$$
Brackets here denote the $L_0$ eigenspace. Missing grades give zero. In particular $B_0$ is the trace on $V_1$. Abbreviate $t=B_0$, $k'=B_1$, $a=B_{14}$, $b=B_{16}$, all quadratic forms on the current space. Use the character parameter $x$ of PR35 (3), and set $y=0$ there.

**Output PR37.1.** Each graded current representation preserves a nondegenerate symmetric complex bilinear form. In particular a one-dimensional grade has trivial zero modes, a two-dimensional grade has abelian image of dimension at most one, and
$$
 \begin{split}
 B_9 &=g,\\
 5B_{18}&=(5-3x)g-k'+12(a+b),\\
 5B_{19}&=(1+3x)g-t-12(a+b),\\
 10 B_{25}&=(1+x)g-t+k'-14(a+b).                                     \tag{1}
 \end{split}
$$

**⟨1⟩1.** All indicators are $+1$ and the stated symmetry claims follow.

> **⟨2⟩1.** Write $d'_i=S_{0i}$ and $v=S\Theta^2 d'$. Then $\nu=S(|v_i|^2/d'_i)_i$ is the vector of indicators and equals the constant one vector.
>
> **Proof.** Insert the real Verlinde formula into $\nu_j=\sum_{r,s}N_{rs}^j d'_r d'_s(\Theta_{rr}/\Theta_{ss})^2$, using the normalised $S$. To check the value, put $M=40S$ and $w_{ir}=\sum_{t_j\equiv r\bmod 10} M_{ij}M_{0j}$. With $c_r=4\cos(\pi r/5)$, the ten residue sums give
> $$
>            \sum_{r,s} w_{ir}w_{is}c_{r-s}
>                       =4\cdot40^2 M_{i0}\sum_j M_{ij}.
> $$
> These 26 identities in $\mathbb Z[\sqrt5]$ are checked by [check_indicators](../../scripts/order_four_moments.py). Divide by $4\cdot40^4$ and apply $S^2=1$.
>
> **⟨2⟩QED.** Apply Möller Proposition 3.3.7. Distinct homogeneous grades are orthogonal by invariance for $L_0$, hence the restriction to each is nondegenerate. For a current $L_1J=0$ makes $J_0$ skew for the bilinear form by the contragredient identity. The complex orthogonal Lie algebras in dimensions one and two have dimensions zero and one.

**⟨1⟩2.** The following column transforms at weight six for $S,\Theta$:
$$
 H_i=\eta^8\left(12\operatorname{Tr}_{M_i} J_0^2 q^{L_0-1/3}
                                       -g E_2\chi_i\right).          \tag{2}
$$

> **⟨2⟩1.** The bracket-weight-two vector $J[-1]J$ equals $J_{-1}J-g\mathbf1/12$.
>
> **Proof.** A weight-one primary is of bracket weight one, so its bracket $-1$ product with itself has weight two. In $Y[J,z]J$ the simple pole coefficient is zero by $[J,J]=0$, and $e^z/(e^z-1)^2$ has constant $-1/12$. The regular part contributes $J_{-1}J$.
>
> **⟨2⟩2.** Its trace is the parenthesised quantity divided by twelve.
>
> **Proof.** The zero mode of the normally ordered current square is $J_0^2+2\sum_{m\ge1} J_{-m}J_m$. On graded traces cyclicity and $[J_m,J_{-m}]=mg$ give $mgq^m/(1-q^m)$ times the ordinary character for the term before doubling. This calculation holds coefficientwise by moving between the finite homogeneous spaces. Include the vacuum subtraction from ⟨2⟩1 and use $E_2=1-24\sum_{m\ge1}m q^m/(1-q^m)$.
>
> **⟨2⟩QED.** Apply Zhu's theorem and multiply by $\eta^8$. This also gives holomorphy in the upper half-plane and nonnegative exponents at the cusp.

**⟨1⟩3.** There are 24 scalar linear equations on the 26 forms $B_i$.

> **⟨2⟩1.** Use the following twelve weight-four columns $D$ for $S,\Theta$. Take the eight homogeneous degree-eight pairs in [level_four_columns](../../scripts/order_four_moments.py), evaluated in the PR35 variables $u,v$. Add $I(A\otimes B),I(\mathcal P(L,R)),I(\mathcal P(L,R'))$ and $F(0,0)$ of PR35. Here $A,B$ denote the two polynomial triples there.
>
> **Proof.** For the eight finite arrays, the coefficients $C_{ir}$ in $u^{8-r}v^r$ have $5r\equiv t_i\bmod20$ on their support. They obey $40\sum_r C_{ir}H_{rj}=16\sum_p(40S_{ip})C_{pj}$ with the degree-eight binomial matrix of PR35.2 step 2. The cited function verifies both identities for each array. PR35.2 proves the other four transformations.
>
> **⟨2⟩2.** For each $D$ take $U$ to be $E_4D$ or $\nabla_6\nabla_4 D$ with positions permuted by
> $$
>       P=(11\ 13)(14\ 15)(16\ 17)(18\ 20)(19\ 21)(22\ 25)(23\ 24).
> $$
> Then the constant term of $H^{\mathsf t}U/\Delta$ is zero.
>
> **Proof.** The permutation commutes with $S$ and inverts $\Theta$, by the entries of PR35. Thus $U$ transforms by the dual representation at weight eight. The scalar is weakly holomorphic of weight two with no interior poles. Its differential is invariant. Integrate around the truncated standard fundamental domain. The two vertical edges cancel by translation and the two circular pieces cancel by inversion. The integral on the horizontal top is therefore zero, giving the constant coefficient.
>
> **⟨2⟩QED.** Write $u_i$ for the coefficient of $U_i$ at exponent $(-t_i\bmod20)/20$ and $u'_0$ for its vacuum coefficient at exponent one. Put $m_i=\dim M_i[\lambda_i]$. The only constant of $H$ is $-g$ at index zero. From (2) its coefficient at exponent $\lambda_i$ is $12 B_i-m_i g+32\delta_{i0}g$. Since $\Delta^{-1}=q^{-1}+24+\cdots$, the equations are
> $$
>                  12\sum_i u_i B_i=
>                g\left(u'_0-8u_0+\sum_i u_i m_i\right).              \tag{3}
> $$
> This gives two equations per column.

**⟨1⟩QED.** The values at positions $0,1,14,16$ are the four stated parameters. At 11 the grade is one-dimensional and at 23 empty, so $B_{11}=B_{23}=0$ by step 1 and PR35. In the remaining twenty positions equation (3) has rank twenty. For reproducibility [relations and traces](../../scripts/order_four_moments.py) form these rows over the rationals, using the constant and first coefficients only. For a component of $D$ with removed exponent $r/20$ and coefficients $(c,d)$ the derivative at weight $w$ sends these to $((3r-5w)c,(3r+60-5w)d+120wc)$. Substitute the affine values $m_i$ from PR35 and row-reduce with six right-hand columns $(g,xg,t,k',a,b)$. The augmented rank stays twenty. Rows $9,18,19,25$ give (1). This check requires neither independence of the twelve test forms nor an assumed dimension of the space of weight-six forms.

## 2. The surviving current algebra

**Inputs.** Keep §1. Use the ordinary complex Lie algebra of weight-one states, in the convention that a long root has squared length two. An $\mathfrak{sl}_2$ Cartan element $H$ with eigenvalues $1,-1$ in the defining representation has $g(H)=2\ell$ at level $\ell$ and adjoint trace $t(H)=8$ for an ideal. Use the standard finite-dimensional classification of complex reductive Lie algebras, in particular the only simple Lie algebra of dimension below eight is $\mathfrak{sl}_2$.

**Output PR37.2.** Only $x=0$ is possible. The current algebra has Lie algebra $\mathfrak{sl}_2\oplus\mathbb C$, the simple ideal is at level four, and the abelian direction has a normalisation $J$ with $g(J)=10$ and charges $+1,-1$ on the two states at label 19 and weight $2/5$. On the six states at position 1 and weight one, the simple ideal either acts trivially or by its irreducible of dimension five plus a singlet.

**⟨1⟩1.** For any $\mathfrak{sl}_2$ ideal and any tested grade, $B_i(H)/2$ is an even nonnegative integer.

**Proof.** In an irreducible of dimension $r$ the weights $r-1,r-3,\ldots,1-r$ give trace divided by two equal to $r(r^2-1)/6$. For odd $r$ the weights are even and occur in opposite pairs, giving an even number. For even $r$ the invariant form on that irreducible is alternating, as is seen by taking the $(r-1)$st symmetric power of the alternating doublet. Nondegeneracy and symmetry on the full grade force the multiplicity space of this summand to have a nondegenerate alternating form, hence even dimension. Use complete reducibility and §1.

**⟨1⟩2.** The case $x=2$ is impossible.

**Proof.** The eight-dimensional real space of Hermitian currents has a common nonzero vector acting by zero on the two two-dimensional grades at 14 and 16. Indeed each image lies in a complex orthogonal Lie algebra of dimension one, hence has real dimension at most two. At that vector $a=b=0$ and $g>0$. The $B_{18}$ identity reads $5B_{18}=-g-k'<0$, impossible for a squared Hermitian zero mode.

**⟨1⟩3.** The case $x=1$ is impossible.

> **⟨2⟩1.** The centre of the current Lie algebra has dimension at most one, and there is a simple ideal $\mathfrak{sl}_2$.
>
> **Proof.** Here $a=b=0$ by the two one-dimensional grades. On the centre $t=0$, so $10B_{25}=2g+k'$ is positive definite on its Hermitian real form. The grade has dimension two. Commuting Hermitian operators on it are simultaneously diagonalisable and traceless by the invariant form, leaving one real direction. Thus the centre has dimension at most one. The total dimension is six. Apply reductivity.
>
> **⟨2⟩2.** Any such ideal must have level two.
>
> **Proof.** The entire semisimple part acts trivially at 25 because the target Lie algebra is abelian. Hence $2g(H)-8+k'(H)=0$. This gives $\ell\le2$. By (1) at 9 and step 1, $\ell=B_9(H)/2$ is even and positive.
>
> **⟨2⟩QED.** Then $k'(H)=0$. The row at 18 gives $B_{18}(H)/2=4/5$, contrary to step 1.

**⟨1⟩4.** For $x=0$ the current algebra and the abelian charges have the stated form.

**Proof.** Now $a=b=0$ by absence, and $5B_{19}=g-t$. The grade at 19 has dimension two. The argument of step 3 substep 1 bounds the centre by one dimension. With total dimension four the algebra must be $\mathfrak{sl}_2\oplus\mathbb C$. The simple ideal acts trivially on this two-dimensional orthogonal space. Thus $g(H)=8$, giving level four. Choose the Hermitian abelian current with $g=10$. Its traceless action has squared trace two, giving eigenvalues $\pm1$.

**⟨1⟩QED.** At $H$ one has $g=t=8$. Hence $10B_{25}(H)=k'(H)$ and $k'(H)\le40$ by the row at 18. Step 1 makes $k'(H)/2$ a multiple of twenty by applying it at 25. Thus $k'(H)/2$ is zero or twenty. Among representations of dimension six the latter value requires $5+1$ by the sum-of-squares formula of step 1. Use steps 2–4.

**Scope.** These conditions restrict a VOA under the stated assumptions. They do not prove existence of a VOA, or impose a central charge of eight on the direct lattice experiment.
