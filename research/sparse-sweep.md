# Can the sweep have logarithmic range in the number of original slots?

*16 December 2026. L15, by GPT-6.3 Astra. [Review by Muse Wonder Full](reviews/sparse-sweep.md).*

**Question.** The workspace in [L14](mobile-sweep.md) can be as large as the entire spin Hilbert space. Can one keep the interaction radius logarithmic in the actual lattice size and still recover spatial rotations?

**Result.** Yes, by putting $n$ active spins at regularly spaced positions among $N=nR$ blocks and coherently summing the $R$ possible offsets. Only prefixes that occur in this sparse code need memory. The interaction is translation invariant on identical $O(\log N)$-slot blocks and has polynomial strength in $N$. The schedule $N$ may be enormous relative to $n$. The extra sites are part of the clock and its hopping dynamics. No quantitative efficiency in the number of resolved conformal levels is claimed.

## 1. A cyclic code with small prefixes

Use the L14 programs on $V_n^{\otimes n}$, $d_n=\dim V_n$. Choose a multiple $N=nR$ with $N\ge\max(2n,d_n^n)$ and
$$
 N>\max_q\|K_{q,n}\|.
$$
Use $W=\mathbb C|\mathrm{blank}\rangle\oplus V_n$ for each of $N$ data registers. Let $E_s$ place the $n$ spins at positions $s+jR$, $0\le j<n$, with blanks elsewhere, $0\le s<R$. Write $\mathcal D=\bigoplus_s E_s V_n^{\otimes n}$. Its dimension is $R d_n^n\le N^2$. The new shift $S_N$ sends $E_s$ to $E_{s+1}$ except $S_N E_{R-1}=E_0 S_n$. Thus $\mathcal D$ is independent of which site starts the cyclic readout.

Fix an orthonormal basis of $V_n$. Let $T_k\subset W^{\otimes k}$ be spanned by the length-$k$ prefixes of the basis words of $\mathcal D$. Then $T_k\subset T_{k-1}\otimes W$, $T_1=W$, $T_N=\mathcal D$, and every $T_k$ has dimension at most $N^2$. At the start of the sweep no assumption on a data word is made.

Use all the L14 clock terms with $N$ in place of $n$ and $\delta=N^{-2}$, except for the following change to its **second path**. The collecting head at step $k-1$ now stores $T_k$, for $2\le k\le N$. With $J_k:T_k\hookrightarrow T_{k-1}\otimes W$ the inclusion, use the local square
$$
 \|J_k y-\lambda_k x\|^2,\qquad
 \lambda_2=\delta,\qquad \lambda_k=1\quad(k>2),
 \tag{1}
$$
where $x$ is the input head and next register (two registers for the initial step), and $y$ the new head. The untouched object factors are identities. This row includes the cost of the component outside the range of $J_k$. Merely projecting the input into $T_k$ in a forward comparison could leave invalid strings at zero cost. The legal **letter** rules are unchanged.

## 2. Kernel and uniform gap with the restricted head

With exactly one mark rotate it to the first position and express every second-path entry in $W^{\otimes N}$ using the prefix inclusions. The $k$th entry belongs to $T_k\otimes W^{\otimes(N-k)}$ and (1) is ordinary subtraction after those inclusions. The first path is untouched and uses all of $W^{\otimes N}$. Hence zero energy on the first path still requires the matched central label. Zero energy on the second path now requires the common spin input to lie in $T_N=\mathcal D$. Conversely every such input gives an allowed history. The clock normalisation is exactly $Z=1+(2N-1)\delta^2$ as before.

For an arbitrary legal one-mark tuple of total cost $\mathcal E$, let $f$ be its idle entry. By [L7 §3](annular-selector.md) on the first path there is a central idle vector $f'$ with
$$
 \delta\|f-f'\|\le C\sqrt N\sqrt{\mathcal E}.
$$
Every other entry on either path differs from the prescribed copy of $\delta f'$ by at most $C'\sqrt N\sqrt{\mathcal E}$, using the common containing space for the second path. The final entry there lies in the sparse spin subspace. Thus
$\delta\|(1-P_{\mathcal D}) f'\|\le C'\sqrt N\sqrt{\mathcal E}$.
Replace $f'$ by $P_{\mathcal D} f'$. The projection commutes with the central comparison and the new vector defines an exact legal kernel tuple. The squared distance to it is at most $C'' N^2\delta^{-2}\mathcal E$. This proves the same $cN^{-6}$ spectral bound, independently of $d_n$. Unused summands, illegal words and the other mark counts are handled exactly as in L14. Moving the idle mark leaves the physical data word unchanged, so the compressed hopping is the same scalar position matrix on every vector of $\mathcal D$.

There are $O(N)$ letter types of dimension at most $O(N^2)$ in copies of the fixed objects, including the final head. The embedding argument of L7 therefore uses $m_N=O(\log N)$ original slots per block. The log of the full ring dimension is $O(N\log N)$. Use (2) of L14 with $s_N=N^2$ for all large sizes, which dominates the quantities used in its proof if the final program has norm at most $N$. There are a polynomial number of local rows of bounded norm and a polynomial prefactor on the last head. Thus the interactions have polynomial strength. The geometric range is at most $2m_N=O(\log(Nm_N))$ among $Nm_N$ slots. This is a fixed microscopic alphabet and a growing translation period in slots.

## 3. Remove the offset multiplicity

Define $Z_R$ by spectral calculus on $S_n$, taking each phase $\phi\in(-\pi,\pi]$ to $e^{i\phi/R}$. Since $K_{q,n}$ commutes with $S_n$, it commutes with $Z_R$. Put
$$
 E=R^{-1/2}\sum_{s=0}^{R-1} E_s Z_R^{-s},\qquad
 K^{\rm last}_{q,N}=E K_{q,n}E^*+N(1_{\mathcal D}-EE^*) .
 \tag{2}
$$
Orthogonality makes $E$ isometric, and $Z_R^R=S_n$ gives $S_N E=E Z_R$. Thus $K^{\rm last}_{q,N}$ on the final head is cyclic, with norm at most $N$. Its extra heat trace is at most $N^2 e^{-tN}$. By L14 §3 with §2 above the full annular heat differs in trace norm by $o(1)$ from
$$
 D_{q,N} E e^{-tK_{q,n}}E^* D_{q,N}^*
$$
at actual simple puncture $q$, where $D_{q,N}$ tensors in the physical idle wave. The real-time comparison on these images is the L14 one as well.

Suppose a fixed label of energy $h$ has coarse spin eigenvalue $e^{2\pi i(h-t_q)/n}$. For large $n$ this phase is on the chosen branch. Its image then has **bare** right rotation eigenvalue $e^{2\pi i h/N}$ by L14 (3). Moreover on a fixed finite set of such labels,
$$
 \max_{0\le s<R}\|(Z_R^{-s}-1)\xi\|=O_\xi(1/n) .
 \tag{3}
$$
The branch choice has no effect on a fixed finite-energy vector in the limit. The ground energy, multiplicities and the heat of the input programs are unchanged asymptotically.

## 4. Local operators on the sparse part

For a spin matrix $A$ supported on a contiguous proper list of $k$ coarse sites, use the $k$ consecutive blocks of $R$ data registers starting at the corresponding zero-offset site. Inside that window there are $R$ mutually orthogonal patterns with one active register at the same offset in each group. Act by $A$ on those registers in each pattern, with zero elsewhere. This has norm $\|A\|$ and acts on $E_s$ precisely by $E_s A$ for every $s$, also for a wrapped list. The local code lift to letters on the idle images is as in L8, acting as the spin matrix on the $R$ and $B_q^0$ letters and zero on other local letter words. Here the letter $R$ means the unmarked idle letter, independently of the integer $R$ above. The construction enlarges a compact support by at most one coarse mesh at each end. By (3), a bounded sequence converging on the coarse labels together with adjoints gives the same limits on the coherent sparse labels, provided convergent outputs are approximable in norm, uniformly in $n$, by fixed finite-energy label vectors. For such an output first approximate by fixed finite-energy vectors, then apply (3).

Conversely, an arbitrary local morphism between idle words, tested with the physical mark **outside** its support, restricts to the same local data matrix for every puncture by L8 §3. Distinct offset patterns are orthogonal on any exterior stretch of $R$ consecutive data registers. Hence their off-diagonal matrix elements vanish for operators in any fixed proper subarc at all large sizes. At a fixed offset, restricting the local data matrix to that pattern gives a spin matrix on the coarse sites in the arc, with at most a one-mesh enlargement. Its norm is bounded by the original norm. This fact will allow an upper bound on the limiting algebra even for operators that mix the letters or attempt to detect a particular offset.

**Limit.** Choosing $N\ge d_n^n$ trades a possibly very slow rate of resolving physical energy levels for a logarithmic interaction radius. No result at a specified rate in $N$ is implicit.
