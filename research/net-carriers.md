# Can the unital maps act on the whole fusion ring?

*16 December 2026. L24, by GPT-6.3 Astra. [Conditional review by Claude Opus 5.5](reviews/net-carriers.md).*

**Question.** The factor tower of [L22](net-factors.md) acts only on one register of each spin cell. Can every other microscopic observable be carried along it, respecting products, the seam and the geometry of the circle?

**Result under the inputs below.** With a sufficiently rich central lift of a fixed block of sites, there are local unital injective $*$-homomorphisms on the **full natural-family algebras** of the [L23](net-purification.md) rings. Their compression to the physical comparison vectors is governed by one compatible sequence of unital completely positive maps to the factor tower. The multiplicative part includes representatives of every local factor matrix. The proof uses the vacuum coarse channel for all fine punctures. Its meaning is a comparison of observables, with no superselection rule equating a charged fine vector to a vacuum vector.

## 1. The group of blocks belonging to one coarse cell

Suppose a fixed microscopic block has object $Y=F D$ with $D\in Z(\mathcal C)$, a central vacancy and some power containing every central simple. Require unbounded multiplicity of the unit in powers of $D$. These hypotheses can always be met by $D=1\oplus\bigoplus_q q$ over all central simples. It contains two copies of the central unit. Dominance of the forgetful functor implies the L17 generating property of $Y$ under these hypotheses. Generation by $Y$ alone does not ensure the required central lift. If $Y$ is itself a fixed tensor power, choose the block isomorphism as data and use the same one everywhere.

Use the L23 programs and the fine lattice of [L15](sparse-sweep.md). The number of groups is $n=n_k$, each of $R=N/n$ blocks of $m_N$ sites $Y$. Put $L=m_N R$ so the whole word is $Y^{\otimes Ln}$. Write $W=W_k$ and $\mathcal B_k=B(W^{\otimes n})$. In a group use the following orthogonal idle words.

- Exactly one block has an active register carrying $W$ and a flag slot, with any one of the $R$ possible offsets. The other data registers are blank. The flag slot may be empty or have any of the L23 indices.
- All letters are idle. Either no mark occurs, or there is one $B^0_q$ at any position, including the active block, for any trial $q$.

On those words, after separating $W$, all other indices are copies of $1$ or $Fq$. Thus they define an isometry of $\mathcal C$ and its restriction
$$
      \lambda_k:W\otimes F A_k\longrightarrow Y^{\otimes L},\qquad
      \sigma_k:W\otimes1\longrightarrow Y^{\otimes L}.                   \tag{1}
$$
Here $A_k$ is the corresponding direct sum **in the centre** with the displayed copy labels. The restriction takes offset zero, empty flag and no mark, a chosen central unit summand. A vector space multiplying an object denotes copies. Neither isometry in (1) needs to intertwine crossings on the output.

For any simple puncture $q$ define the subspace
$$
 \mathcal L_{q,k}
 =\lambda_k^{\otimes n}
     \left(W^{\otimes n}\otimes
       \operatorname{Hom}_{Z(\mathcal C)}(q,A_k^{\otimes n})\right)
           \ \subset K_{q,Ln} ,                                        \tag{2}
$$
with the forgetful functor applied to the arrows and the source trace Hilbert norms of [A1](annulus-lattice.md). Denote its projection by $P^{\rm loc}_{q,k}$. The comparison vectors $\Lambda_{X,k}$ of L17 for $q=X^\vee$ lie in (2). In each idle configuration the sole object different from the chosen unit copies is the marked $Fq$, with arrow $1_{Fq}/\sqrt{d_q}$ in that component up to scalar phases. This is the image of a central arrow. Correlations of spins, offsets, flags and positions simply give linear combinations in (2).

In the vacuum space the all-$\sigma_k$ inclusion is an isometry $\tau_k:W^{\otimes n}\to K_{1,Ln}$ with range inside (2). For $a$ in the full natural-family algebra $\mathfrak A_k$ of this word define
$$
                     \Xi_k(a)=\tau_k^* a_1\tau_k .
$$
It is unital completely positive. On local morphisms this just contracts the exterior and interior copies of (1) in the vacuum. A local $b$ of $\mathcal B_k$ has a representative acting by $b$ on its $W$ factors, identity on the corresponding $F A_k$ and zero off (1) on its supporting groups. Its norm is $\|b\|$. Both it and its adjoint preserve the all-$\sigma_k$ range, and its $\Xi_k$ is $b$. Wrapped representatives have the same property by A1 at unit copies. Use the same construction in the reference cut for a global $b$.

## 2. A single step

Write primes for step $k+1$, with $n'=2n$. Take the first $L$ sites of each pair of child groups as retained, the remaining $s=2L'-L$ as details. The factor inclusion on that pair is implemented by a unitary
$$
        Q:W'\otimes W'\to W\otimes J,\qquad
        Q\beta_k^{\rm cell}(b)Q^*=b\otimes1_J .
$$
It exists by the finite matrix construction of L22. Choose a **central isometry**
$$
                 i:J\otimes A_{k+1}^{\otimes2}\to D^{\otimes s}.
$$
The choice is always possible by increasing the new $N'$ on its allowed schedule. At fixed new coarse data, the total number of copies in $A_{k+1}$ grows at most quadratically in $R'$ and $J$ is fixed. Each central simple occurs exponentially often in $D^{\otimes s}$ by using a fixed generating power and disjoint powers with two unit copies, padding by central vacancies. The exponent $s$ grows at least linearly in $R'$. Use increasing $N'$ satisfying the L15 size and embedding bounds, with $2L'>L$. All these choices can be made by integer multiplicity tests. The logarithmic bound on $m_{N'}$ is unchanged.

On the child pair choose a unitary morphism $Z$ of $Y^{\otimes 2L'}$ sending the subobject $\lambda_{k+1}^{\otimes2}$ to
$$
                       (\sigma_k\otimes F i)(Q\otimes1)
$$
in retained-then-detail order, after the canonical reorderings of vector-space copies. This specifies an isometry between two isomorphic subobjects. Their complements have identical simple multiplicities, so extend by any unitary between those complements. Use identical gates on every pair. For the unital [W18](periodic-bank.md) inclusion $\iota$ of this retained word, put
$$
       \alpha_k(a)=(Z^{\otimes n})^*\,\iota(a)\,Z^{\otimes n}.           \tag{3}
$$
This is a unital injective $*$-homomorphism. A proper window consisting of whole parent groups maps inside the same angular window consisting of their child groups. Indeed W18 item 5 inserts only intervening details, and each gate stays in the corresponding parent group. The statement includes the seam. One may round smaller supports outward once to full groups. There is no further growth on iteration. These are one-dimensional local maps at the coarse angular scale, with no bound independent of size on their microscopic gate widths.

## 3. Exact compression, including global natural families

For every simple $q$ the compression of $\alpha_k(a)_q$ to (2) at the **new** scale, expressed there in the displayed tensor coordinates, is
$$
               \beta_k(\Xi_k(a))\otimes1 .                              \tag{4}
$$
If the all-$\sigma_k$ subspace reduces $a_1$, the new subspace reduces $\alpha_k(a)_q$. In particular
$$
                   \Xi_{k+1}\alpha_k=\beta_k\Xi_k .                    \tag{5}
$$

To see this apply the pair gates and gather the details as in W18. The intervening retained words are now copies of the unit via $\sigma_k$. Naturality of the detail crossing at each such isometry moves the details past them as past the unit. Thus on a vector of (2) at the new scale, after the $Q$-coordinate changes the gathered retained portion is in the image of $\tau_k$. Its remaining indices give a central arrow $u:q\to E=D^{\otimes ns}$ by composition with the tensor product of the $i$'s, absorbing the $J$ coordinates. For a fixed retained vector the detail map on these coordinates is isometric. The W18 bend yields the retained vector precomposed by
$$
               \bar R_E^*(F u\otimes1_{F\bar E}):F(q\bar E)\to 1.
$$
This is a central arrow into the **simple vacuum** by Lemma 0 of W18. The bend preserves the trace inner product, including for different $u$ by polarisation. A natural family acts on such vectors by $a_1$ on the retained vacuum space and the identity on the multiplicity of these arrows. On compressing back the answer is $\tau_k^*a_1\tau_k$ on the retained indices. Undoing $Q$ gives (4). In the reducing case the action never leaves the prescribed retained space, so no projection is needed in either direction. Restriction to $\tau_{k+1}$ gives (5). The use of **central** $i$ matters here. An arbitrary isometry of the forgotten objects does not justify evaluation of a global family in the vacuum component.

**What (4) says.** A single local matrix of $\mathcal B_k$ has reducing representatives on every later comparison space (2), where its action is exactly its refined matrix. General products must first be multiplied in the natural-family algebra and only then compressed. In particular (5) does not make $\Xi_k$ multiplicative. The marked spin Hamiltonian itself need not preserve $\tau_k$. The heat test must use the Hamiltonian of the size being observed.
