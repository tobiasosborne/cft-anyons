# Can a local change of basis give the truncated resolvent comparison?

*PR144 · 22 December 2026 · GPT-6.3 Astra · Proposed, awaiting independent review*

**Yes for the permutation actions of [PR52](../group-transport.md) in $\operatorname{Rep}G$.** This includes every nonabelian finite group with any faithful permutation action on the layers. Its range-two interaction has a nonzero splitting into children whose tensor product has several simple outputs. We use its given sites and Hamiltonian. For any
$$
             0<\theta<\alpha<1,\qquad \sigma=(\alpha-\theta)/7
$$
and all sufficiently large $n=2m$ with $4\mid m$, [§8](#8-the-comparison) gives [PR139 (7)](../crossing-maps/crossing.md#4-adding-a-crossing-unitary-to-open-energy-blocks) with
$$
      q=\lceil n^\theta\rceil,\qquad
      d_n=O(n^{-\sigma/2}),\qquad \delta'_n=O(n^{-1-\theta}).
$$
The disjoint map $W$ retains low open energies on blocks of $q$ to $2q$ cells. The unitary $U$ on the retained ring consists of a bounded number of layers of word gates of width $O(n^\alpha)$ crossing those cuts. The synthesis is $V=WU$. No gate depends on the puncture. The same rates hold for the full inverse comparison [PR139 (1)](../crossing-maps/crossing.md#1-the-inequality-and-its-spectral-content).

**Idea.** One excited wavelet detail costs order $n$ in scaled energy. Discarding even one such excitation can cost order $1/n$ in inverse energy. Instead, use a small fraction of the existing coarse modes to record sparse patterns of excited details. The modes are disjoint packets within each block, concentrated in a narrow energy band. Increasing their number a little gives enough distinct configurations to do the recording. The energy bill is small either relative to the details being recorded or relative to a large packet number already present. The inverse cutoff pays for cases with too many of either. The implementation crosses the cuts by simulating the boundary part of a wavelet circuit inside the retained space.

This is a new comparison on an already solved family. [PR52](../group-transport.md) with the [PR65 §3 replacement](../free-preparation.md#3-passing-to-signed-permutations-and-the-word-chains) gives the four tests of PR1 independently. The result here does not extend the selection of interactions to new categories. The branching assertion concerns specified entries of the bond. The deletion cost and charged response in [PR122 §10](../clock/astra-followup.md#10-the-remaining-selection-conjecture-and-the-exact-missing-step) are separate.

## 1. An inverse estimate from a partial map

**Inputs.** Finite Hilbert spaces $H_f,H_c$, nonnegative self-adjoint $D_f,D_c$ on them, $G_j=(1+D_j)^{-1}$ for $j=f,c$, an isometry $V:H_c\to H_f$ and a contraction $T:H_f\to H_c$. Fix $e,\eta\ge0$, $\Lambda>0$ and let $\Pi=1_{[0,\Lambda]}(D_f)$. Assume
$$
 T^*(1+D_c)T\le(1+e)(1+D_f),\qquad
 \|(1-VT)G_f^{1/2}\Pi\|\le\eta.                                  \tag{1}
$$

**Output PR144.1.** For every $t>0$,
$$
 G_f\le (1+t)(1+e)\,V G_c V^*
        +\left((1+t^{-1})\eta^2+(1+\Lambda)^{-1}\right)1 .          \tag{2}
$$
This right side compressed by $V$ also bounds $(1+V^*D_f V)^{-1}$.

**⟨1⟩1.** For $X=G_f^{1/2}\Pi$ one has $TXX^*T^*\le(1+e)G_c$.

**Proof.** By (1), $\|(1+D_c)^{1/2}TX\|\le\sqrt{1+e}$. Multiply the resulting bound on the product with its adjoint on both sides by $G_c^{1/2}$.

**⟨1⟩2.** Inequality (2) holds.

**Proof.** Split $X=VTX+(1-VT)X$. For the squared norm of $X^*\xi$ use the sum of the two squared norms with factors $1+t,1+t^{-1}$ respectively. Apply step 1 and (1), and add $G_f-XX^*\le(1+\Lambda)^{-1}1$.

**⟨1⟩QED.** For $B>0$, the supremum of $2\operatorname{Re}\langle Vx,y\rangle-\langle y,By\rangle$ over all $y$ is $\langle x,V^*B^{-1}Vx\rangle$ by completing the square. Restriction to $y=Vz$ gives $\langle x,(V^*BV)^{-1}x\rangle$. Apply this to $B=1+D_f$ and step 2.

## 2. A fixed interaction and its branching

**Inputs.** A nontrivial finite group $G$ acting faithfully by permutations of $r$ coordinates. Use $\mathcal C=\operatorname{Rep}G$, $Y=(\mathbb C^2)^{\otimes r}$ with permutation of the factors, and [PR52 §1 (1)](../group-transport.md#1-the-energy-measurements) in the on-site Hadamard basis. Thus $Z$ is diagonal with entries $1,-1$, $X$ flips them, and
$$
 h=-\sum_{c=1}^r\left(X_c\otimes X_c+
                 (Z_c\otimes1+1\otimes Z_c)/2\right).
$$
Use the ring sum $S_l$ of [PR1 §1](../principle.md#1-the-underlying-data) on $K_l=\bigoplus_z\operatorname{Hom}(Fz,Y^l)$ with $z$ running over the simple central punctures. Denote by $e_l$ the unit minimum and put $D_l=l(S_l-e_l1)$, $G_l=(1+D_l)^{-1}$ when defined. All estimates below are uniform for sufficiently large multiples $l$ of four. Constants may depend on $G$, the action, the two exponents and the fixed smooth function of §4. They are independent of sizes, blocks, seams and punctures.

**Output PR144.2.** The site generates and contains the unit. We may check ring inequalities on
$$
      \mathscr H_l=\bigoplus_{d\in G}Y^{\otimes l},\qquad
              x_{j+l}=d x_j                                                \tag{3}
$$
for the spins, with common subtraction $e_l=-2r\csc(\pi/(2l))$. The ground is simple in the unit and the joint gap above zero in the $D_l$ units is at least $1/2$ at late sizes. For nonabelian $G$, with the all-zero bit vector as named vacancy, $h$ has a nonzero entry from vacancy and a nonunit simple $W_0$ to two nonunit simples $U_0,\bar U_0$ with $\dim U_0>1$. Their product has more than one simple output.

**⟨1⟩1.** The representation in (3) amplifies each puncture by the ordinary dimension of its source, and the same amplification applies to products of local equivariant isometries changing lengths and word gates, with consistent cuts.

**Proof.** By [F23.1 ⟨1⟩1–2](../../faithful-spins.md#1-the-punctures-and-the-full-turn), source grade $d^{-1}$ is evaluated at seam $d$. Evaluation carries postcomposition by an equivariant map to that map on spins tensored in the puncture decomposition with the identity on the source. Recuts act by the shifts of (3) by the same steps. These identifications compose. The simultaneous Hadamard commutes with permutations. The all-zero vector is invariant and some tensor power contains a free orbit of basis words by listing the cube vertices, so it contains the regular representation.

**⟨1⟩2.** A cycle of $d$ of length $s$ gives a periodic run of $sl$ spins. On spin parity $p=\pm1$ put $\varepsilon=-p$. Its scaled reference cost relative to $-2s\csc(\pi/(2l))$ is
$$
 C_{s,l,\varepsilon}=
 l\left(2s\csc(\pi/(2l))-2 f_\varepsilon(\pi/(2sl))\right),
 \quad f_-=\csc,\quad f_+=\cot.
$$
It is $\pi(s-1/s)/6+1_{\varepsilon=+1}\pi/(2s)+O_r(l^{-2})$. Positive mode costs are $4l\sin(\pi u/(sl))$ at the two branches of offsets $u$ of [F7.1](../../ising-punctures.md#1-the-dictionary-on-the-four-components).

**Proof.** Concatenate the spins along each permutation orbit as in [F23.1 ⟨1⟩4](../../faithful-spins.md#1-the-punctures-and-the-full-turn), using [F11.1 ⟨1⟩4](../../cube-rings.md#1-the-ring-with-every-seam). All cycle signs are positive. Apply [F6.1 ⟨1⟩2–4](../../ising-selection.md#1-four-rings-from-one-interaction) and F7.1 with the factor $l$ in place of $sl/(4\pi)$. Expand $\csc x=x^{-1}+x/6+O(x^3)$ and $\cot x=x^{-1}-x/3+O(x^3)$.

**⟨1⟩3.** The joint gap and the common subtraction are as stated.

**Proof.** A nonidentity permutation has a cycle of length at least two by faithfulness. This costs at least $\pi/4+O_r(l^{-2})$ even in the lower reference. All references are nonnegative for large $l$, with $C_{1,l,-}=0$ exactly. On the identity seam the product of the even antiperiodic ground vectors is unique and invariant by permutation of equal factors. The other reference costs tend to $\pi/2$, and the least positive antiperiodic increment tends to $2\pi$. Use steps 1–2.

**⟨1⟩4.** For nonabelian $G$ the stated splitting occurs.

> **⟨2⟩1.** Write $E$ for the one-bit subspace with basis $v_i$ and $F_2$ for the two-bit subspace with basis $w_{\{i,j\}}$. The component of $h$ from vacancy tensored with $E$ to $E\otimes F_2$ is
> $$
>            B u=-\sum_{i\ne j}u_j v_i\otimes w_{\{i,j\}}.
> $$
>
> **Proof.** The $Z$ terms preserve bits and each $X_i\otimes X_i$ flips coordinate $i$ at both sites. On the mixed input the omitted cases $i=j$ hop to $E$ tensored with vacancy.
>
> **⟨2⟩2.** There is a simple $U_0\subset E$ of dimension greater than one. Let $P$ project onto it and $\bar P$ be the conjugate projection in the indicated basis. With the equivariant map $L:F_2\to E$ defined by $Lw_{\{i,j\}}=v_i+v_j$, one has
> $$
>    (P\otimes\bar P)(1\otimes L)B u
>        = 2\sum_i u_i P v_i\otimes\overline{P v_i}
>       \qquad \left(\sum_i u_i=0\right).
> $$
>
> **Proof.** The action on $E$ is faithful. A sum of characters would give commuting matrices. For the identity, sum over all $i,j$ and subtract the diagonal. The unrestricted terms vanish by the zero sum and $P\sum_i v_i=0$.
>
> **⟨2⟩3.** The displayed map is nonzero on some nonunit simple in $E$.
>
> **Proof.** On differences $v_i-v_j$ vanishing would require every rank-one matrix $|P v_i\rangle\langle P v_i|$ to be the same, impossible since the vectors span $U_0$. To ensure a nonunit input, take differences within one orbit. For an orbit on which $P$ is nonzero its projected span is invariant and hence all of $U_0$. Its within-orbit differences are orthogonal to the invariant vectors in $E$. Decompose this difference space into simples.
>
> **⟨2⟩QED.** By ⟨2⟩3 a simple $W_0$ has nonzero image in $U_0\otimes\bar U_0$. The adjoint of $\bar P L$ on $\bar U_0$ is nonzero and embeds that simple up to scale in $F_2$. Thus ⟨2⟩1 has the claimed matrix component. The product also contains the unit by duality.

**⟨1⟩QED.** Steps 1–4 give the representation, gap and branching. In particular for every finite nonabelian $G$ the action on the coordinates indexed by $G$ by left multiplication qualifies.

## 3. Paying for occupied details on the spin ring

**Inputs.** Use §2, $n=2m$, $4\mid m$. In each successive group of four fine sites designate the first two as coarse and the other two as details. Let
$$
      \mathscr L=\bigoplus_{d\in G}
                (Y^{\otimes m}\otimes Y^{\otimes m}_{\rm det})
$$
denote this regrouping of the factors in (3), with the ordinary spin tensor permutation. Write $N$ for the sum of $(1-Z)/2$ on all detail bits. Operators of the coarse seam $d$ act on the first factor there, so $D_m$ on this space includes the coarse seam and the subtraction of §2. Use the actual real two-layer rotations of [F3.4](../../ising-wavelet.md#2-results) at strand counts $2m,2n$ with exponent $10$ and fixed Gevrey order $3/2$. Apply the inverse of their spin implementation, identical on all layers, then regroup to $\mathscr L$. Call the resulting unitary $A:\mathscr H_n\to\mathscr L$.

**Output PR144.3.** Before regrouping $A$ uses a bounded number of layers of equivariant word gates of width $O((\log n)^2)$ with the indicated seam recuts. On the full space
$$
        A^*(1+D_m+2mN)A\le (1+C n^{-2})(1+D_n).                       \tag{4}
$$
This compares with the ordinary coarse spin sum even in the presence of excited details.

**⟨1⟩1.** On each unfolded run of $s$ layers the same gates implement the inverse F3.4 circuit repeated with the short period. Its one-body error from the exact inverse bank for $2sm,2sn$ strands is at most $(2m)^{-10}$ in either real twist.

**Proof.** Use [F23.2 ⟨1⟩1](../../faithful-spins.md#2-carrying-rings-and-open-boundaries) and [F12.1 ⟨1⟩2–5 and QED](../../cube-wavelet.md#1-one-circuit). The equality of exact line banks in F12.1 ⟨1⟩4 uses $4\mid m$. The seam rule and gate estimates are for the rotations on all spins. Only the insertion in F12 fixes the detail state, and here no insertion has been made. [F7.2 ⟨1⟩2](../../ising-punctures.md#2-a-single-physical-step) supplies the signed Majorana implementation and the bounded number of sublayers after rounding to whole spins.

**⟨1⟩2.** On a run at fixed twist $\varepsilon$ let $H_{\rm skip}$ be the unscaled nearest-neighbour Majorana sum on the retained strands alone, skipping detail strands, with the same twist at the wrap. Write $N_s$ for the detail occupation of this run and $H_{\rm fine}$ for its unscaled fine sum. For the exact synthesis rotation $B$ in this run one has
$$
 m(H_{\rm skip}+2s\csc(\pi/(2m)))+4mN_s
 \le n B^*(H_{\rm fine}+2s\csc(\pi/(2n)))B+C_r n^{-2}1.               \tag{5}
$$
The operators on the left still use the interleaved Majoranas.

> **⟨2⟩1.** The exact rotation maps the retained positive modes and all detail creators to the fine positive mode space. The periodic zero plane is transported separately. Every retained offset $u<3sm/8$ maps to the identical fine offset on the same branch.
>
> **Proof.** By [F7.2 ⟨1⟩3](../../ising-punctures.md#2-a-single-physical-step), the real rotation transports the direct-sum covariance of the retained vacuum and the empty cups, including the periodic zero convention of [F4.1](../../ising-ring.md#2-results). Thus it transports the creator space by conjugation of the annihilator space, including the creators of the cups. The constant and alternating waves are transported separately by F4.1. The stated cutoff is the stable cutoff in F7.2. The reference input here is that of $H_{\rm skip}$ with empty cups by F7.2 ⟨1⟩1, and its detail number operator is $N_s$ since $i\gamma_{2j}\gamma_{2j+1}=Z_j$.
>
> **⟨2⟩2.** At the matched offsets the fine increment is at least the retained one. On the orthogonal remainder of the positive modes the least fine increment is at least $4m$.
>
> **Proof.** For the matched modes use $4l\sin(\pi u/(sl))$ from §2 and $\sin(2x)\le2\sin x$. All fine modes with smaller offsets than the cutoff are already filled by the matched basis vectors. On the rest use $4n\sin(3\pi/16)=8m\sin(3\pi/16)>4m$.
>
> **⟨2⟩3.** On the many-body space the excitation part of (5) holds without an error.
>
> **Proof.** Resolve by occupations of the matched modes, the periodic zero choice when present and the total number on the remaining positive modes. These spaces reduce both operators by ⟨2⟩1. For each such number $k$, the remaining excitation energy on the left is at most $4mk$ by the bound on each retained increment and the assigned detail cost. On the right it is at least $4mk$ by ⟨2⟩2. The matched contributions compare individually.
>
> **⟨2⟩QED.** The reference difference is $C_{s,m,\varepsilon}-C_{s,n,\varepsilon}=O_r(n^{-2})$ by PR144.2 step 2. This proves (5) before restriction to the physical parity.

**⟨1⟩3.** On spin parity $p$ of the whole run with $\varepsilon=-p$, the ordinary coarse spin sum $H_{\rm coarse}$ satisfies
$$
                         H_{\rm coarse}\le H_{\rm skip}+2N_s .
$$

> **⟨2⟩1.** A retained pair-flip term of $H_{\rm skip}$ is $-X_i X_j$ times the product of $Z$ on all details strictly between those consecutive retained spins, in cyclic order.
>
> **Proof.** The two prefix strings of F6.1 ⟨1⟩2 cancel up to those sites. At the wrap the extra factor is $-\varepsilon\prod Z$ over the whole run, equal to one on the given parity. The on-site terms are $-Z_i$ without strings.
>
> **⟨2⟩QED.** In each detail pattern a negative product changes one term of norm one by at most two. The gaps between consecutive retained sites are disjoint, so at most the number of flipped details can contribute. Sum the bounds on the reducing detail patterns. This estimate uses ordinary spin regrouping, with no fermionic permutation inserted.

**⟨1⟩4.** Replacing the exact rotation by the actual circuit in (5) costs $O_r(n^{-8})$ in norm.

**Proof.** Each of the $2sn$ fine bilinears is a product of Majoranas on two real unit vectors. A real Majorana has norm equal to the Euclidean vector norm by its square. Conjugation changes each vector between the two rotations by at most $(2m)^{-10}$ by step 1. Telescope the two factors, sum and multiply by $n$. The comparison takes place at fixed twist and then restricts to the actual parity, since both rotations are even.

**⟨1⟩QED.** Apply step 3 to (5), reducing the detail credit to $2m$ per occupation. Use step 4, conjugate into fine coordinates, sum the runs and add one identity. Their subtractions sum to the same $-e_l$ in every seam. Absorb the scalar error using $1+D_n\ge1$ from PR144.2.

## 4. Local packets of nearly equal energy

**Inputs.** Use §§2–3. Take a partition into larger blocks $B$ of $l_B\asymp n^\alpha$ coarse sites, each with its $l_B$ corresponding detail sites. Blocks start and end between groups of four fine sites and the chart cut lies between blocks. In each coarse block and each layer take
$$
 R=\lceil n^{3\sigma}\rceil,\quad M_B=\lfloor l_B/R\rfloor,\quad
 k=n^{-2\sigma},\quad w=n^{-5\sigma/2},\quad \lambda=4m\sin k .
$$
Use $M_B$ disjoint consecutive intervals of $R$ sites starting at the left of the block. The modes below use [F6.1 ⟨1⟩2](../../ising-selection.md#1-four-rings-from-one-interaction) and [F7 §1](../../ising-punctures.md#1-the-dictionary-on-the-four-components) for the **coarse** spins. For a unit vector $u$ on the Majorana positions with $u^{\mathsf T}u=0$, a mode creator is $\gamma(u)/\sqrt2$ and its number projection is the creator times its adjoint. An even polynomial on a block uses an even number of Majoranas in every monomial. Use a fixed nonzero real smooth function $\varphi$ supported in $(0,1)$.

**Output PR144.4.** There is one mode per interval, given by the same coefficients on every layer and independent of the seam. Even polynomials of the modes in any one block and layer are spin operators there. Write $N_{\rm p}$ for the sum of all packet number projections. On the coarse space (3) there is a nonnegative operator
$$
 \widehat D_m=L+\lambda N_{\rm p},\qquad L\ge0,\qquad
 (1-Cn^{-\sigma/2})(1+D_m)\le1+\widehat D_m
                 \le(1+Cn^{-\sigma/2})(1+D_m).                       \tag{6}
$$
Here $L$ commutes with the even packet algebra of each block and layer. This comparison operator is used only in the proof. In $\mathscr L$ it acts as the identity on the detail factor in the sense of tensor extension.

**⟨1⟩1.** On the $2R$ Majorana positions of an interval, the unit normalisation $v$ of $\varphi(j/(2R)) e^{ikj}$, $0\le j<2R$, has $|v^{\mathsf T}v|=O_b(n^{-b})$ for every fixed $b>0$. In the signed Fourier basis of any full run of $2sm$ positions, its norm outside the angular window $[k-w,k+w]$ is also $O_b(n^{-b})$.

> **⟨2⟩1.** For $f=\varphi$ or $\varphi^2$ and any positive integer $a$,
> $$
> \left|\sum_j f(j/(2R))e^{itj}\right|
>          \le C_{a,f}R(R|1-e^{it}|)^{-a},\qquad e^{it}\ne1 .
> $$
>
> **Proof.** Extend the samples by zero. Multiply by $(1-e^{it})^a$ and shift indices. Each $a$-th finite difference is at most $(2R)^{-a}\|f^{(a)}\|_\infty$ by repeated integration, with at most $2R+a$ nonzero entries.
>
> **⟨2⟩QED.** The squared normalising denominator is comparable to $R$ by the Riemann sum. For the bilinear square take $t=2k$. For an excluded Fourier angle $\xi$ take $t=k-\xi$ with circular distance at least $w$. The coefficient is bounded by $C_a\sqrt{R/(sm)}(Rw)^{-a}$. Summing squares costs at most $2sm$ times its square. Since $Rw\ge n^{\sigma/2}$ and $Rk\ge n^\sigma$, choose $a$ sufficiently large for each $b$. Translations only change Fourier phases.

**⟨1⟩2.** There are exactly isotropic unit vectors $u$ of that support within $O_b(n^{-b})$ of $v$ for every $b$. They and their conjugates over the disjoint intervals are orthonormal.

**Proof.** The real and imaginary parts of $\sqrt2 v$ have real Gram matrix $1+O_b(n^{-b})$ by step 1. Multiply these two columns by its inverse square root, then take their complex combination with coefficients $1/\sqrt2,i/\sqrt2$. This gives the claim, using the scalar bound on $x^{-1/2}$ near one. The resulting mode operators obey the canonical anticommutation relations on each run. Even products in one block and layer cancel all Jordan–Wigner prefixes before that block by F6.1 ⟨1⟩2. Thus they use the same local spin formula for every seam.

**⟨1⟩3.** On a run at fixed twist one can carry orthonormal vectors in the Fourier window to all the packet vectors $u$ by a real orthogonal matrix $O$ satisfying $\|O-1\|=O_b(n^{-b})$ for every $b$.

> **⟨2⟩1.** Project the packet columns onto the Fourier window and orthonormalise by the inverse square root of the Gram matrix. The resulting frame differs from the original in operator norm by $O_b(n^{-b})$.
>
> **Proof.** There are $O_r(n)$ columns, so the Hilbert–Schmidt error is smaller than every inverse power by steps 1–2. The Gram and inverse square root estimates follow as in step 2. The Fourier window lies strictly inside $(0,\pi)$ for large $n$. Its conjugate is disjoint, so the new frame and its conjugate together are orthonormal.
>
> **⟨2⟩2.** A real near-identity change of frame exists.
>
> **Proof.** Take the two real orthonormal frames $F,H$ of scaled real and imaginary parts for the new and original vectors respectively. Set $X=HF^{\mathsf T}+(1-HH^{\mathsf T})(1-FF^{\mathsf T})$. It is near the identity to the same orders by ⟨2⟩1. It sends $F$ to $H$ and $X^{\mathsf T}$ sends $H$ to $F$. Thus $O=X(X^{\mathsf T}X)^{-1/2}$ has the same action and bounds.
>
> **⟨2⟩QED.** Recombine each real pair. The orthogonal matrix has determinant one by proximity to the identity.

**⟨1⟩4.** On each run (6) holds with the appropriate run reference and packet list.

> **⟨2⟩1.** Replace the excitation costs in the Fourier window by $\lambda$. The resulting operator with identity added is between $1\pm Cn^{-\sigma/2}$ times the original with identity added.
>
> **Proof.** At angle $\xi$ in this window the creator of F7.1 costs $4m\sin\xi$. Here $|\sin\xi-\sin k|\le w$ and $\sin\xi\ge k/3$ eventually. Use $w/k=n^{-\sigma/2}$ and the nonnegative reference of PR144.2 step 2. All costs outside the window are unchanged.
>
> **⟨2⟩2.** Conjugate this modified operator by the even Gaussian implementing $O$ of step 3 on Majorana fields. The change is $O_b(n^{-b})$ in norm for every $b$.
>
> **Proof.** Use the real skew logarithm as in [F3.5, proof](../../ising-wavelet.md#3-proofs). The operator is a scalar plus $O_r(n)$ mode number projections of weights at most $4m$. Each changes by $O(\|O-1\|)$ by telescoping the two fields and bounding a complex field by the sum of the norms of its real and imaginary parts. Apply step 3 with exponent increased by three.
>
> **⟨2⟩3.** The conjugated operator splits as $\lambda$ times the packet count plus a nonnegative remainder commuting with the even packet algebras.
>
> **Proof.** Before conjugation choose an orthonormal basis of the window beginning with the projected frame in step 3. This leaves its sum of number operators unchanged because all weights there agree. After conjugation the corresponding first modes are the packets. The remaining number projections commute with packet monomials by disjoint canonical modes, and the reference is nonnegative. Work at fixed twist before restricting parity. The even packet polynomials preserve the selected run parity, so commutation survives the restriction.
>
> **⟨2⟩QED.** Use ⟨2⟩1–3 and absorb the scalar norm bound of ⟨2⟩2 with the added identity.

**⟨1⟩QED.** Sum step 4 over the bounded number of runs, using a single added identity and enlarging $C$ by a fixed factor. Take the direct sum over parity choices and seams. By step 2 the even local algebras are independent of these choices.

## 5. Recording sparse detail patterns

**Inputs.** Use §§3–4. In one block $B$ and one layer let $a$ be the number of occupied packets and $b$ the number of occupied detail bits. Set
$$
 a_*=\lfloor n^{\theta+3\sigma}\rfloor,\quad
 b_*=\lfloor n^{\theta+\sigma}\rfloor,\quad
 K=2\lceil n^\sigma/2\rceil .
$$
Let $P_B$ project onto $a\le a_*, b\le b_*$ in every layer there, and $P=\prod_B P_B$ on $\mathscr L$. Call these the allowed patterns. Per block the input for the encoding is $Y^{\otimes l_B}\otimes Y^{\otimes l_B}_{\rm det}$ and the output is $Y^{\otimes l_B}$.

**Output PR144.5.** There are equivariant partial isometries $J_B$ with $J_B^*J_B=P_B$. Their product in every seam gives $J:\mathscr L\to\mathscr H_m$. With $T=JA$,
$$
\begin{split}
 \operatorname{rank} P_B&\le 2^{r l_B-r M_B/2},\\
 T^*(1+D_m)T&\le (1+C n^{-\sigma/2})(1+D_n),\\
 \|(1-P)A G_n^{1/2}\|^2&\le C n^{-1-\theta-\sigma}.                 \tag{7}
\end{split}
$$

**⟨1⟩1.** In one block and layer a packet pattern has multiplicity $2^{l_B-M_B}$ before adjoining details, and the rank estimate holds.

**Proof.** The $M_B$ mode occupations commute. For each mode the sum of its creator and annihilator is a self-adjoint unitary flipping just its own occupation. Work on the whole spin block with Jordan–Wigner prefixes started there. All $2^{M_B}$ joint spaces have the same dimension. The number of allowed pairs of patterns is at most
$$
 \left(\sum_{a\le a_*}\binom{M_B}{a}\right)
 \left(\sum_{b\le b_*}\binom{l_B}{b}\right)
 \le \exp\big(O((1+a_*+b_*)\log n)\big)=2^{o(M_B)}
$$
since $M_B\asymp n^{\alpha-3\sigma}=n^{\theta+4\sigma}$. Multiply by the multiplicity and tensor over the $r$ layers.

**⟨1⟩2.** Fix an even integer $c>2/\sigma$. In one block and layer there is an injection from the allowed pairs of patterns into packet patterns of size
$$
 j(a,b)=
 \begin{cases}
 a,&b=0,\ a<K,\\
 a+2,&b=0,\ a\ge K,\\
 a+K+cb,&b>0 .
 \end{cases}                                                        \tag{8}
$$

> **⟨2⟩1.** At $j<K$ use the original pattern. For $K\le j\le a_*+K+c b_*+2$ define $x=j/(M_B-j+1)$. Then $x\le C n^{-\sigma}$ for all sufficiently large $n$.
>
> **Proof.** Only the first case in (8) can give $j<K$. For the other sizes use $M_B\asymp n^{\theta+4\sigma}$ and $a_*+K+c b_*+2=O(n^{\theta+3\sigma})$.
>
> **⟨2⟩2.** At a given $j\ge K$ in this range, the number of incoming pattern pairs divided by $\binom{M_B}{j}$ is at most
> $$
>                x^2+x^K\sum_{b=1}^{b_*}(l_B x^c)^b<1
> $$
> for large $n$.
>
> **Proof.** Each decrement of the top pattern size from $j$ down multiplies the binomial count by at most $x$. Apply this twice to the second case of (8) and $K+cb$ times to the third, ignoring any impossible inputs. At most $l_B^b$ detail choices have size $b$. Now $l_B x^c=O(n^{\alpha-c\sigma})=o(1)$.
>
> **⟨2⟩QED.** Use the injections guaranteed by the counts at each $j$, the same in all layers of this block. Each changes the packet number by an even integer.

**⟨1⟩3.** The injection is implemented by a partial isometry using only even packet polynomials on the coarse factor and detail bras on the other factor.

**Proof.** For each packet pattern, take its projector, a product of the occupation projections or their complements. Multiply on the left by the ordered product of the self-adjoint flips of step 1 on indices where input and assigned output differ. Their number is even by (8). This maps the full multiplicity space isometrically onto the output pattern space. Tensor with the bra of the specified detail pattern and sum over allowed pairs. Targets are orthogonal by step 2. Tensor the same operator over layers, giving equivariance under their permutation. By PR144.4 the even polynomials are local spin operators with the same expression on every seam.

**⟨1⟩4.** On $\mathscr L$ one has
$$
 J^*(1+\widehat D_m)J
       \le(1+C n^{-\sigma})(1+\widehat D_m+2m N).
$$

> **⟨2⟩1.** For every allowed pair,
> $$
>        \lambda j(a,b)\le(1+C n^{-\sigma})\lambda a+2m b .
> $$
>
> **Proof.** If $b=0$ and $a\ge K$, the increase is a fraction $2/a\le2/K$ of the original count. For $b>0$ the additional energy is at most $\lambda (K+c)b$, and $\lambda(K+c)/(2m)\le2 n^{-2\sigma}(K+c)=o(1)$. The unchanged case is immediate.
>
> **⟨2⟩2.** $J^*LJ=PL=LP$, and the pulled-back packet count equals the sum of (8) on allowed patterns and vanishes on the complement.
>
> **Proof.** By PR144.4, $L$ commutes with every coefficient of $J$ in the detail basis, and with the pattern projections. Thus $LJ=JL$ with detail extension on the input. Step 3 gives the occupation assertion by the orthogonal targets.
>
> **⟨2⟩QED.** Sum ⟨2⟩1 and use ⟨2⟩2, $L\ge0$ and $J^*J=P$.

**⟨1⟩5.** The second and third inequalities in (7) hold.

> **⟨2⟩1.** The form bound holds.
>
> **Proof.** Apply (6) on the output of $J$, then step 4, then (6) on the input with $2mN$ added. Conjugate by $A$ and use (4). The factors are bounded by $1+C n^{-\sigma/2}$ after enlarging $C$.
>
> **⟨2⟩2.** One has
> $$
>        1+\widehat D_m+2mN\ \ge\ c_1 n^{1+\theta+\sigma}(1-P)
> $$
> for a constant $c_1>0$.
>
> **Proof.** If some count exceeds its bound, the packet and detail energies together pay at least $\min(\lambda(a_*+1),2m(b_*+1))$. This is at least the indicated order by $\lambda=4m\sin(n^{-2\sigma})$ and $n=2m$. Use $L\ge0$.
>
> **⟨2⟩QED.** Conjugate ⟨2⟩2 by $A$, use (6) and (4) and sandwich by $G_n^{1/2}$ for the third inequality. The second is ⟨2⟩1.

**⟨1⟩QED.** Use steps 1, 3 and 5.

## 6. The open blocks and a growing spectral cutoff

**Inputs.** Use §§2–3. Put $q=\lceil n^\theta\rceil$ and split the fine ring into consecutive blocks $i$ of lengths $q_i\in[q,2q]$ divisible by four. Use lengths $q_i/2$ on the coarse side. Group consecutive $i$'s into the blocks $B$ of §4 with $2l_B=\sum_{i\subset B}q_i\asymp n^\alpha$. Such partitions exist for all sufficiently large $n$ under consideration. For the first split take $\lfloor n/(4\lceil q/4\rceil)\rfloor$ blocks and distribute the remaining groups of four as evenly as possible. For the grouping collect blocks until the length first reaches $n^\alpha$ and append any final shorter group to its predecessor. Use a common chart cut between groups.

Write $H_i$ for the open bond sum within $i$, $a_i=\min\operatorname{spec}H_i$ on its spin space. For $\delta>0$ put
$$
 R_i^0=1_{(-\infty,a_i+\delta q_i]}(H_i),\qquad
 R_B^0=\prod_{i\subset B}R_i^0,\qquad R^0=\prod_i R_i^0.
$$

**Output PR144.6.** There exists a fixed $\delta>0$ such that at every sufficiently large step the following hold.

1. $\operatorname{rank}R_i^0\le 2^{r q_i/8}$. There exist equivariant isometries $W_i:Y^{\otimes q_i/2}\to Y^{\otimes q_i}$ with $W_iW_i^*\ge R_i^0$ commuting with $H_i$ in the sense that $[W_iW_i^*,H_i]=0$.
2. With $\Lambda=\delta n q/2$ and $\Pi=1_{[0,\Lambda]}(D_n)$, there are $C,c_2>0$ with
$$
                     \|(1-R^0)\Pi\|\le C n e^{-c_2 q}.                \tag{9}
$$

**⟨1⟩1.** The rank bound holds for some fixed $\delta>0$.

> **⟨2⟩1.** On the untwisted spin ring of length $u=q_i$ and for fixed $t>0$,
> $$
>      \log\operatorname{Tr}\exp[-t(S_u-e_u)]
>                   \le r\log 3+C_0 r u/t
> $$
> with an absolute constant $C_0$.
>
> **Proof.** In one layer, on either branch of offsets $p>0$ from F7.1, the unscaled cost is at least $8p/u$ by concavity of sine. Bound the log of the unrestricted occupation product by the sum of $e^{-8tp/u}$, with at most two terms per offset on a positive integer or half-integer grid. Each grid sum is at most $u/(8t)$, by the geometric series and $2\sinh(x/2)\ge x$. The reference costs are nonnegative by PR144.2. Dropping the parity restrictions and keeping the periodic zero choice gives the prefactor at most three per layer. Multiply the layer traces.
>
> **⟨2⟩2.** $\log\operatorname{rank}R_i^0\le t(\delta u+2\|h\|)+r\log 3+C_0ru/t$.
>
> **Proof.** Joining the ring costs one bond of norm $\|h\|$, both for its ordered levels by min–max and for the minimum. Thus at least the indicated rank of periodic levels lie below or at $e_u+\delta u+2\|h\|$. Bound their number with ⟨2⟩1.
>
> **⟨2⟩QED.** First take $t$ large with $C_0/t<(\log2)/32$. Then fix $\delta>0$ with $t\delta<r(\log2)/32$. For large $u$ the constant terms fit in the remaining budget.

**⟨1⟩2.** The $W_i$ exist.

**Proof.** Set $d_Y=2^r$. By PR144.2 step 1, $Y^{\otimes u_0}$ contains a regular representation for some fixed $u_0$. Tensoring it with $Y^{\otimes (v-u_0)}$ gives $d_Y^{v-u_0}$ regular copies, by the basis change $|g\rangle\otimes x\mapsto |g\rangle\otimes g^{-1}x$. Every simple multiplicity in $Y^{\otimes v}$ is at least this large. At $v=q_i/2$ these multiplicities dominate the whole rank in step 1. They fit inside $Y^{\otimes q_i}$ by unit padding. In each simple multiplicity space extend the spectral subspace defining $R_i^0$ by eigenvectors of $H_i$ up to the required multiplicity. Identify the resulting subrepresentation isometrically with $Y^{\otimes q_i/2}$.

**⟨1⟩3.** Fix one seam and block. Delete the two incident bonds $M$ (their sum) from the ring, obtaining $H_0=S_n-M$. For some fixed $t_0>0$ one has $\|e^{t_0H_0} e^{-t_0 S_n}\|\le C_1$ uniformly.

> **⟨2⟩1.** $\|e^{tH_0} M e^{-tH_0}\|\le C_2$ for $0\le t\le t_0$.
>
> **Proof.** For either deleted bond the successive commutators with $H_0$ use only overlapping terms by [A2 §2](../../annulus-lattice.md#2-results). Before commutator $j$ the current interval has at most $j+1$ sites, hence at most $j+2$ choices. Each commutator costs at most $2\|h\|$ in norm per choice. Thus the series is bounded by $2\|h\|\sum_{j\ge0}\binom{j+2}{2}(2t\|h\|)^j$. Take $2t_0\|h\|<1$.
>
> **⟨2⟩QED.** For $F(t)=e^{tH_0}e^{-tS_n}$ one has $F'=-(e^{tH_0}Me^{-tH_0})F$ and $F(0)=1$. Iterating the integral equation gives $\|F(t_0)\|\le e^{C_2t_0}$.

**⟨1⟩4.** $\|(1-R_i^0)\Pi\|\le C e^{-c_2 q}$.

**Proof.** $H_0$ is the sum on the two disjoint open chains, so its minimum is the sum of their minima and is at least $e_n-2\|h\|$ by PR144.2 and the deleted norm. It commutes with $R_i^0$, and on $1-R_i^0$ its lower bound increases by $\delta q_i$. Insert $e^{-t_0H_0}F(t_0)e^{t_0 S_n}$ between $1-R_i^0$ and $\Pi$. The last factor on $\Pi$ has norm at most $\exp(t_0(e_n+\delta q/2))$. Use step 3 to obtain the bound with $c_2=t_0\delta/2$.

**⟨1⟩QED.** The estimate of step 4 is uniform over seams, including a cut in the complementary open chain. Telescope the product of the $R_i^0$ over at most $n$ blocks for (9). Steps 1–2 give item 1.

## 7. A circuit on the retained sites

**Inputs.** Use the partitions and any $W_i$ of PR144.6 and put $W_B=\bigotimes_{i\subset B}W_i$, $W=\bigotimes_B W_B$. Use the actual unitary $A$ of PR144.3, the projections $P_B,P$ and the maps $J_B,J,T$ of PR144.5. All these maps act in the seam representation (3) or its regrouping $\mathscr L$.

**Output PR144.7.** There is an equivariant circuit on the coarse ring, acting with the appropriate recuts in every seam and denoted by $U$, of at most five layers of word gates on at most two consecutive blocks $B$ each. For $V=WU$,
$$
              \|(1-VT)\xi\|
                  \le \|(1-P)A\xi\|+3\|(1-R^0)\xi\|
                       \qquad(\xi\in\mathscr H_n).                    \tag{10}
$$

**⟨1⟩1.** One can write $A=A_{\rm int} A_\partial$, where $A_\partial$ is a product of disjoint gates at the boundaries between the $B$'s, each using at most $C(\log n)^2$ sites on either side. $A_{\rm int}$ acts independently inside the $B$'s and includes the spin regrouping within each block.

**Proof.** In the constant-depth circuit of PR144.3 mark every gate that crosses a boundary. Working back toward the input also mark all earlier gates meeting the support of a later marked gate. The marked gates then move to the input by commuting only disjoint gates. The depth times the maximum width bounds the spread from each boundary. These windows are disjoint at late sizes. The remaining gates lie inside single blocks. Regard $\mathscr L$ as the tensor product of its block factors in each seam by the ordinary spin permutation.

**⟨1⟩2.** Within each fine $B$ let $E_B$ be the span obtained by applying all matrices on the two boundary windows to $\operatorname{ran}R_B^0$. It is $G$-invariant, stable under those matrices, and for large $n$ admits an equivariant isometry $S_B$ to the coarse block.

**Proof.** The boundary matrix algebra is preserved by conjugation by $G$, and $R_B^0$ is invariant. Stability follows by multiplication. Its span has dimension at most
$$
      2^{O_r((\log n)^2)}\prod_{i\subset B}\operatorname{rank}R_i^0
                 \le 2^{O_r((\log n)^2)+r l_B/4}.
$$
Each simple multiplicity of the coarse block is at least $2^{r(l_B-u_0)}$ by PR144.6 step 2. Compare these bounds since $l_B\asymp n^\alpha$.

**⟨1⟩3.** A first block layer followed by at most three layers across boundaries takes $W^*\xi$ to $(\bigotimes_B S_B)A_\partial\xi$ whenever $R^0\xi=\xi$.

> **⟨2⟩1.** There is a first block layer taking $W^*\xi$ to $(\bigotimes_B S_B)\xi$ on this domain.
>
> **Proof.** $W_B^*$ restricts to an equivariant isometry on $\operatorname{ran}R_B^0$ by PR144.6. Match this isometry to $S_B$ on that subspace by a coarse block unitary. This extends equivariantly since the two images are isomorphic subrepresentations of the same block, leaving equal multiplicities in their orthogonal complements.
>
> **⟨2⟩2.** Each boundary gate on the fine ring is implemented on the encoded spaces of the two neighboring coarse blocks.
>
> **Proof.** In the unwrapped chart the gate acts on $E_B\otimes E_{B'}$ unitarily by step 2, using stability for both the gate and its adjoint. Conjugate this restriction by $S_B\otimes S_{B'}$ and extend by identity on the orthogonal complement. This is equivariant. At the seam the change to the unwrapped chart applies the permutation on a whole block across the cut, which intertwines through its $S_B$ and preserves $E_B$. Thus recutting the coarse gate implements the actual recut fine gate.
>
> **⟨2⟩QED.** The encoded subspaces remain invariant throughout ⟨2⟩2. Color the cycle edges in at most three colors and apply each color in one layer. On these subspaces the fine boundary gates commute by disjoint windows, giving the claimed action after ⟨2⟩1.

**⟨1⟩4.** There is a last block layer taking the result of step 3 to $\widetilde J A\xi$, for an extension $\widetilde J$ of $J$ from the allowed subspace, with
$$
                      \|\widetilde J\|\le1,\qquad
                      \widetilde J P=J.
$$

> **⟨2⟩1.** Let $F_B=A_{{\rm int},B}E_B$ in the regrouped block. The map $J_B$ on $\operatorname{ran}P_B$ extends isometrically and equivariantly to $\operatorname{ran}P_B+F_B$.
>
> **Proof.** This sum has dimension at most
> $$
>            2^{r l_B-r M_B/2}+2^{O_r((\log n)^2)+r l_B/4}
>                         <2^{r(l_B-u_0)}
> $$
> eventually by PR144.5 and step 2. All subspaces are invariant. By the multiplicity bound in step 2 one may embed the orthogonal increment $(1-P_B)F_B$ into the complement of the already assigned image separately in every simple.
>
> **⟨2⟩2.** Denote this extension, zero on its remaining orthogonal complement, by $\widetilde J_B$. A coarse block unitary takes $S_B x$ to $\widetilde J_B A_{{\rm int},B} x$ for $x\in E_B$.
>
> **Proof.** Both displayed maps are equivariant isometries on $E_B$ by ⟨2⟩1. Use the same extension in the coarse block as in step 3 / ⟨2⟩1.
>
> **⟨2⟩QED.** Take the product $\widetilde J$ and the layer of the unitaries of ⟨2⟩2. The boundary output is in the product of the $E_B$'s by step 3. Apply step 1 and ⟨2⟩1.

**⟨1⟩5.** Let the circuit in steps 3–4 be $U^*$. On the range of $R^0$ one has $\|(1-VT)\xi\|\le\|(1-P)A\xi\|$.

**Proof.** There $VV^*\xi=WW^*\xi=\xi$ and $V^*\xi=\widetilde J A\xi$. Thus $(1-VT)\xi=V\widetilde J(1-P)A\xi$. Use step 4.

**⟨1⟩QED.** Apply step 5 to $R^0\xi$, subtracting $(1-R^0)\xi$ inside its right side at cost at most $\|(1-R^0)\xi\|$. On the remaining input use $\|1-VT\|\le2$. This gives (10), and taking adjoints preserves the layer and width bounds.

## 8. The comparison

**Inputs.** Use the data of §2 on every edge $m\to n=2m$ with $4\mid m$ and $m$ sufficiently large. Fix $0<\theta<\alpha<1$, $\sigma=(\alpha-\theta)/7$. Use $q$, the two partitions and $W_i$ of §6 and the word circuit of §7. Use the true energy $D_l=l(S_l-e_l1)$ with no further adjustment.

**Output PR144.8.** The resulting isometries $V=WU:K_m\to K_n$ preserve every puncture. There are constants $C_d,C_\delta>0$ such that with $d_n=C_d n^{-\sigma/2}$ and $\delta'_n=C_\delta n^{-1-\theta}$,
$$
\begin{split}
      G_n&\le(1+d_n)(V G_m V^*+\delta'_n1),\\
      (1+V^*D_nV)^{-1}&\le(1+d_n)(G_m+\delta'_n1).                    \tag{11}
\end{split}
$$
The second line is [PR139 (7)](../crossing-maps/crossing.md#4-adding-a-crossing-unitary-to-open-energy-blocks). The one-step angular collars are $O(n^{\alpha-1})$. On every complete doubling chain from a sufficiently large multiple of four the base margin [PR139 (4)](../crossing-maps/crossing.md#3-gap-and-heat-for-the-category-rings) holds with $g_0=1/2$. Consequently PR139.3 and PR139.5 apply, giving a uniform joint gap, log heat bounded by $C s^{-1/\theta}$ for $0<s\le1$ and one limiting joint word net with time on the chain. For this class the order $n^{-1-\theta}$ in the **first** line cannot be improved with bounded multiplicative losses and the same $W$.

**⟨1⟩1.** Equations (1) hold on the amplified spaces with $T=JA$, $e=C n^{-\sigma/2}$, $\Lambda=\delta n q/2$ and $\eta^2=C' n^{-1-\theta-\sigma}$.

**Proof.** The form bound is PR144.5. Apply (10) to $G_n^{1/2}\Pi\xi$, and use PR144.5 for the first term. For the other use (9), since $\Pi$ commutes with the contractive $G_n^{1/2}$. The term $C n e^{-c_2 q}$ decays faster than any power for fixed $\theta>0$.

**⟨1⟩2.** Both assertions of (11) hold on the indicated joint spaces.

**Proof.** In PR144.1 take $t=n^{-\sigma/2}$. The multiplicative loss is $O(n^{-\sigma/2})$ and the scalar remainder is at most $C(n^{-1-\theta-\sigma/2}+n^{-1-\theta})$. This proves both inequalities in the representation (3). By PR144.2 step 1, the block isometries and recut word gates making up $V$ act on each source by a multiplicity-space isometry tensored with identity. Restrict to one copy of each multiplicity space. Neither $L$ nor any Fourier comparison operator is required to define the gates on punctures.

**⟨1⟩3.** The locality test [PR139 (8)](../crossing-maps/crossing.md#5-locality-gives-one-net-on-the-whole-chain) holds.

> **⟨2⟩1.** When the $C n^{\alpha-1}$ neighborhood of an open set $O$ is proper, the pullback by $V$ of its generated word algebra lies in the algebra of this neighborhood, for a sufficiently large fixed $C$.
>
> **⟨3⟩1.** Through $W$ one needs an enlargement of at most $2q/n$ per end of each component.
>
> **Proof.** First take a finite product before compressing by $W$. Pad all the words to the open blocks they meet. Merge intersecting or adjacent covers into consecutive runs and multiply inside each run. Each proper run compresses by its own product of block isometries, so disjoint runs give a product of words in the enlarged open set. Exterior isometries cancel. Aligned fine and coarse block endpoints have equal angular positions since $q_i$ goes to $q_i/2$. The covers cannot fill the circle by the clearance in ⟨2⟩1. The cancellations across a recut use [A1–A2 §2](../../annulus-lattice.md#2-results). Extend by linearity and finite-dimensional closure.
>
> **⟨3⟩QED.** Conjugating by the circuit of PR144.7 preserves products and enlarges each end by at most two larger block lengths per layer in coarse units. These are $O(n^\alpha/m)$ in angular units. Combine with ⟨3⟩1.
>
> **⟨2⟩2.** At every sufficiently large size the global word algebra on $K_l$ contains all puncture-diagonal matrices. Split the circle into three consecutive blocks $A_0,B_0,C_0$, each containing a regular representation by PR144.6 step 2.
>
> **⟨3⟩1.** In a spin fibre, the commutants of the equivariant word actions on the two nonwrapping pairs $A_0B_0,B_0C_0$ are respectively the span of $g_{A_0}\otimes g_{B_0}\otimes X$ and the span of $Y'\otimes g_{B_0}\otimes g_{C_0}$ over $g\in G$ and arbitrary end matrices $X,Y'$.
>
> **Proof.** The equivariant endomorphisms are the commutant of the simultaneous group matrices. Their commutant is the group span by the finite-dimensional double commutant identity, since this span is a unital star algebra. Tensor by the unused factor.
>
> **⟨3⟩2.** An operator from seam $d$ to seam $d'$ commuting with both nonwrapping pair actions has form $\sum_g c_g\,g_{A_0}\otimes g_{B_0}\otimes g_{C_0}$.
>
> **Proof.** Compare coefficients of the independent $g_{B_0}$ in ⟨3⟩1. Independence follows from the regular representation, and both pair actions are identical in the two seams.
>
> **⟨3⟩3.** For each nonzero coefficient, also intertwining the wrapping pair forces $d'g=gd$.
>
> **Proof.** In a chart starting at $C_0$ the wrapped $A_0$ spins have been acted on by $d$ at the input and $d'$ at the output by (3). Independence on $B_0$ separates the coefficients. On $C_0 A_0$ this leaves $g_{C_0}\otimes(d'gd^{-1})_{A_0}$ commuting with the equivariant pair algebra. This operator must be a linear combination of $h_{C_0}\otimes h_{A_0}$ by the same commutant argument. Independence on both factors gives $d'gd^{-1}=g$.
>
> **⟨3⟩QED.** Thus the joint commutant of the three pair actions on (3) is exactly the span of seam projections times simultaneous group actions in F23.1. The reverse inclusion holds by covariance. Its commutant is all puncture-diagonal matrices with identity on the amplification factors by F23.1. Taking double commutants and removing the amplification proves ⟨2⟩2.
>
> **⟨2⟩QED.** If $O\Subset U_{\rm open}$ with $U_{\rm open}$ proper, the geometric sum of the collars from a given size to all successors is $O(n^{\alpha-1})$ in that starting size. The enlarged set therefore fits in $U_{\rm open}$ eventually, so iterate ⟨2⟩1. For the full-circle target use ⟨2⟩2 and puncture preservation. All pullbacks are contractive. Thus even before the energy compressions the required distances vanish.

**⟨1⟩4.** There is a nonvacuous base test on each doubling chain.

**Proof.** For the first size $n_0$ use PR144.2 step 3. The product and sum in PR139.3 can be bounded by
$$
    R_0=\exp\left(\frac{C_d n_0^{-\sigma/2}}{2^{\sigma/2}-1}\right),
     \qquad
    S_0=\frac{C_\delta n_0^{-1-\theta}}{2^{1+\theta}-1}.
$$
Thus $R_0(2/3+S_0)\to2/3<1$ as $n_0\to\infty$ through multiples of four. In particular the comparison yields a strictly positive gap on each such sufficiently late chain by PR139.3. Apply the same result for the claimed heat bound, PR139.2 for norm convergence of the inverses, and PR139.5 with step 3 for the word net.

**⟨1⟩5.** The additive order in the full inverse estimate is sharp for this range.

**Proof.** In each simple of a fine block the fraction retained by $W_i$ is at most $2^{r q_i/2}/2^{r(q_i-u_0)}$ by PR144.6 step 2. Thus [PR139.7](../crossing-maps/crossing.md#7-the-cost-of-omitting-states-on-a-short-interval) applies with $c_0=1/2$, $\ell=q_i\le 2q$, interaction range two and bounded $1+d_n$, independently of $U$. It gives a lower bound of order $1/(n q)$ for the scalar tolerance in the first line of (11).

**⟨1⟩QED.** Steps 2–5 establish the outputs.

## Scope

- The gate widths are sublinear, with an arbitrarily small fixed excess in the exponent over the open block width. There is no complexity estimate for an individual block unitary. The packet code is nonlinear on occupation patterns and the construction uses no extra factor in $Y$.
- [PR133 SC2](../rg/synthesis-check.md#2-matched-blocks-give-a-compact-test-on-the-two-axis-recursion), with its [repair](../../reviews/reconstruction/rg/dilation/repairs.md), compares optimisations over products of block maps. Here the gates between neighboring retained blocks are part of the implementation. Under the independently known PR1 inputs of PR52 and PR65, [PR139.5a](../crossing-maps/crossing.md#distance-from-a-product-at-a-cut) applies to (11). The compositions must separate from product pullbacks at a persistent cut in the full tensor norm of that test. The obstruction of [PR126 P3–P5](../rg/physical.md#3-lifting-through-an-arbitrary-sequence-of-changing-block-partitions) is respected.
- With the gap and heat bounds, [PR137.4](../charged-recovery/survival.md#5-every-charge-survives-with-a-local-preparation) applies on each such schedule. The comparison itself proves neither preparation (I), the mode bound (II), nor the one-speed test (III). No comparison of marked operations or convergence across different chains is asserted.
- The input is a faithful **permutation** action on the layers. A sign acting on a layer can read the parity of details, which (8) need not retain. The proof does not treat arbitrary signed actions, the descents and changes of category in PR69 or a general branching Hamiltonian. For other models the missing estimates include a local analysis with an energy credit as in (4) and enough local, nearly equal-cost modes for the encoding.

