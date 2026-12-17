# Can all twelve Haagerup punctures carry defects of the same full theory?

*16 December 2026. HJ21, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/haagerup-defects.md).*

**Question.** The [full diagonal construction](haagerup-diagonal.md) uses just the neutral ring. Can we keep its bulk conformal field theory and give each of the other eleven holes a physical meaning, including operators which change the hole?

**Result under the inputs below.** Yes conditionally, with **one pinned seam**. The trivial source gives the whole diagonal vacuum net. For any source the arcs away from the seam give the same diagonal net in its corresponding line representation. All eleven nontrivial sources exhibit the same obstruction to bare lattice rotations. Each has exactly **27 different phases** under one physical spatial turn.

## 1. The tower and its interpretation

Use the chiral input of [HJ4](haagerup-annulus.md), including the external results there, with an orientation-compatible unitary braided identification of the twelve sectors with $Z(\mathcal H_3)$. Fix this identification when comparing the actual arrows on both sides. Take the canonical extension $B$ of [L31](net-diagonal.md). Write $0$ for the central unit, $H_i$ for the chiral Hilbert spaces, $D_i$ for their conformal Hamiltonians and $N_{iz}^j=[i\otimes z:j]$. In the actual incoming source convention the line representation of [L51](diagonal-solitons.md) has space, time generator and spatial generator
$$
 \mathcal H_z=\bigoplus_{i,j} \mathbb C^{N_{iz}^j}\otimes H_j\otimes\overline{H_i},
 \qquad H=D_j+\overline{D_i},\qquad P=D_j-\overline{D_i}                 \tag{1}
$$
on the displayed summands, with tensor identities suppressed. The first chiral action is $\pi_i\rho_z$ on the $x+t$ ray, and the conjugate representation on the $x-t$ ray retains $i$. These are representations on the cut. Both chiral actions extend normally to their circles, which is the hypothesis on the comparison class in the L51 classification. Only the vacuum representation extends to the whole diagonal circle. For $z=0$ the pairs match once each. Every source is self-dual here, so using the outgoing **name** $z^\vee$ gives the same table. The tensor order in the incoming convention remains fixed.

The hypotheses of [L52](defect-matrices.md) now follow. The vacuum properties are [L32 §1](net-full-limit.md) and single-interval duality from L51. The identifications with the vacuum to the right of each prefix, and irreducibility on the line, are also L51. Sector heat is trace class for $t>0$ since
$$
 \operatorname{Tr}_{\mathcal H_z} e^{-tH}
       =\sum_{ij} N_{iz}^j\,\operatorname{Tr}e^{-tD_j}\operatorname{Tr}e^{-tD_i}.
$$
Use any one of the six lifts $D=\mathbf1\oplus d_l$ of $Y=\rho^2$ in [L26 §3](central-blocks.md). Its cube has all central simples and its square has two copies of the central unit. On
$$
        \mathcal K_{z,k}=\operatorname{Hom}_{\mathcal H_3}
              (Fz,\rho^{\otimes 2m_N N})
$$
use the **same** rule [L53 (1)](defect-ring.md), with probe $1\oplus\rho$, the common purification of L52 and the marked block at zero. The probe generates because $\rho^2$ contains every $r_i$ and $\rho r_i$ contains $g_{-i}$. The pin selects the sole mark at zero. The across-cut comparison in L7 selects $q=z$ from the trial labels by their half-braidings, including when $Fq\cong Fz$. The only exceptional coupling relative to the cyclic sum and a constant is $-2N^{20}M_0$. The range is at most $4m_N=O(\log N)$ pure sites. $N$ runs through a sparse sequence. The group maps, gates and Hamiltonians differ from the cyclic construction of HJ8, even at the vacuum.

On the full unital observable limit, the supports of observation-scale heat in the GNS spaces carry (1), with trace-norm heat convergence at the observation size. On any arc compactly in the line the common physical algebra is $\{\bigoplus_z\pi_z(x):x\in B(I)\}$. At the vacuum it extends over the whole circle by L53. The [charged prefix maps](defect-fields.md) realise every bounded intertwiner of the exterior of a prefix between two specified representations, after weak closure. The given representatives allow products on the supported vectors without a fresh energy cutoff between them. Their relative phases enter the shared Gram matrix and the labelled refinement gates. They retain the overlaps of the supplied central fusion arrows. Labelling a lattice strand by $q$ and an incoming source by $z$ uses $w\to qz$ for the output $w$. The one-sided extension in L51 carries these chiral arrows to the splittings of the corresponding compositions of solitons. A resolved local operator between Hilbert spaces intertwines the exterior of the prefix. The corresponding splitting is an arrow of endomorphisms of the line net.

This is an existence statement with the given continuum input. [HJ7](haagerup-names.md) explains the finite labelling search, which requires unitary data. L51 §6 proposes a computable choice of compatible tensorator given algebraic reference tables and the promised equivalence. The [explicit site crossings](haagerup-lift.md) would supply the paired site alone. No computation of all twelve sector transporters on the rings is asserted here. For the numerical invariants in §§2–3 one can even exchange the names $a,c_0$, since the fusion coefficients and the top table have this symmetry.

## 2. Finite check on the whole defect spectrum

Here are the integers used in (1). Set $A=\{a,c_0,c_1,c_2\}$, $d=(3+\sqrt{13})/2$, and write $N(x,y,z)=N_{xy}^z$, symmetric since every label is self-dual. Use [Evans and Gannon, (2.5a–b), p. 20](https://arxiv.org/pdf/1006.1326#page=20), the [matrix (3.2), p. 14](https://arxiv.org/pdf/2601.20012#page=14), [Gannon, Schopieray and Yadav, §§5.1–5.2, Theorem 5.1, pp. 15–16](https://arxiv.org/pdf/2609.25185v1#page=15) and the [chiral labels, Table 1, p. 60](https://hexagonmath.org/pdf/2611.00164v1#page=60). Order the last six by $h_{d_j}\equiv6j^2/13\bmod 1$. The order-thirteen metric group is cyclic and its generator may be chosen at $d_1$. Thus the normalised $d_i,d_j$ block of $S$ is $-2\cos(2\pi ij/13)/\sqrt{13}$.

* Use the unit rule and [L26 (2)](central-blocks.md). In particular $b^2$ contains every simple once, $b d_i$ contains every simple except $0,d_i$ once, and $x d_i$ for $x\in A$ contains every nonunit once.
* For $x,y,z\in A$, $N(b,x,y)=1+\delta_{xy}$. The value of $N(x,y,z)$ is one for **exactly two** distinct labels and two otherwise. In Verlinde the first two columns contribute $11/9$ and $13/9$ respectively. The other contributions are $1/9$ times the sum of pairwise or triple products of the appropriate rows of $3S_{AA}$. Each such row has three entries $-1$ and one $2$, with the $2$ in a different column for each row.
* $N(d_i,d_j,d_k)$ is one minus the number of occurrences of $\{\pm k\}$ among $i+j,i-j$ modulo 13. To see it, put $c(i)=\mathbf1+b-d_i$ in the fusion ring, writing $\mathbf1$ for the basis vector of the unit. Extend evenly in $i$ and use $c(0)=2\mathbf1$. At columns $0,b$ the characters of $c(i)$ and at the four $A$ columns are all two, and at $d_l$ they are $2\cos(2\pi il/13)$. Hence $c(i)c(j)=c(i+j)+c(i-j)$ by the cosine identity. Expand using the two $b$ products above.

Writing $M_z=(N_{iz}^j)_{ji}$, the same Verlinde identity gives $S M_z S^*=\operatorname{diag}(S_{zi}/S_{0i})$. It predicts which diagonal multipliers occur in the exchanged channel. The matrix identity alone does not construct an operator winding around the microscopic ring.

## 3. Full turns and the first levels

The fractional spins on the summands in (1) are $h_j-h_i$ modulo one. Let $D_*=\{2,5,6,7,8,11\}/13$ denote the six fractional weights of $d_i$. It is closed under negation. For **every** $z\ne0$ the spin set is
$$
    \tfrac1{13}\mathbb Z/\mathbb Z
       \ \sqcup\ \{\pm1/3\}
       \ \sqcup\ (D_*+1/3)
       \ \sqcup\ (D_*-1/3).                                            \tag{2}
$$
These are all possible differences from the chiral table. The $A,A$ pairs give zero and both thirds. Every mixed $A,d_i$ pair occurs. For any nonzero class $s$ modulo 13 choose $i,j$ with $6(i^2-j^2)=s$. Indeed $u=i+j$ may be any nonzero class with $v=i-j=s/(6u)$. Avoid $u=\pm v$ to keep $i,j$ nonzero, excluding at most four choices. When $z=d_k$ also avoid $u,v=\pm k$, excluding at most four more. Thus some choice among the twelve works. Forgetting the signs gives two distinct valid labels with nonzero multiplicity by §2. This proves (2). In particular all 27 phases are present and the least positive **integer** period in turns is 39. In the positive rotation convention of [A1](annulus-lattice.md), the bare full turn is $\theta_z$ on every vector of the ring at a fixed simple source. Multiplying it by a scalar phase preserves equality of its values on any two normalised comparison vectors. The different values in (2) therefore rule out full-turn convergence on (1). The pin breaks bare translation symmetry and gives a fixed comparison chart for the bulk and the prefix maps.

**How the turn and the loop are related.** Take the twists $\theta_i=T_{ii}/T_{00}$, cancelling any overall central-charge phase. With the convention of positive double braiding and quantum dimensions $d_i=S_{0i}/S_{00}$, the balancing identity gives
$
     \sum_j\frac{N_{iz}^j d_j}{d_i d_z}\frac{T_{jj}}{T_{ii}}
        =\frac{\theta_z}{d_z}\frac{S_{zi}}{S_{0i}} .                      \tag{3}
$
Indeed on channel $j$ the double braiding on $i\otimes z$ has eigenvalue $\theta_j/(\theta_i\theta_z)$. Closing both legs takes its quantum trace $\mathcal D S_{zi}$, with $\mathcal D=1/S_{00}$. The coefficients on the left sum to one by dimension multiplicativity. Thus at fixed $i,z$ the weighted centre of the turn phases is a rotated, normalised [loop measurement](neutral-loop.md). The weights are categorical. They are generally different from both uniform weights and thermal probabilities.

For clarity, these are the predicted lowest energies and ground multiplicities, with no central-charge subtraction. Each ordered pair contributes $N_{iz}^j r_jr_i$ at energy $h_j+h_i$, where $r$ is the [top dimension vector](haagerup-annulus.md). Take the minimum over allowed pairs and add ties.

| Source | Lowest energy | Multiplicity | Contributing pairs $(j,i)$ |
|---|---:|---:|---|
| $0$ | $0$ | 1 | $(0,0)$ |
| $b$ | $2/3$ | 18 | two copies of $(c_1,c_1)$ |
| $a,c_0$ separately | $2/3$ | 9 | $(c_1,c_1)$ |
| $c_1$ | $1/3$ | 6 | $(0,c_1),(c_1,0)$ |
| $c_2$ | $2/3$ | 63 | $(0,c_2),(c_1,c_1),(c_2,0)$ |
| $d_1$ | $6/13$ | 14 | $(0,d_1),(d_1,0)$ |
| $d_2,d_3$ separately | $2/3$ | 9 | $(c_1,c_1)$ |
| $d_4$ | $5/13$ | 10 | $(0,d_4),(d_4,0)$ |
| $d_5$ | $7/13$ | 26 | $(0,d_5),(d_5,0)$ |
| $d_6$ | $8/13$ | 28 | $(0,d_6),(d_6,0)$ |

**Diagnostics.** Run [`python3 -B -m scripts.haagerup_defects`](../scripts/haagerup_defects.py) for all twelve counts. [Tests](../tests/test_haagerup_defects.py) also compare with an independent floating-point $S$ matrix and check associativity over the integers. These are finite consequences of the input tables. They do not measure finite-size convergence.
