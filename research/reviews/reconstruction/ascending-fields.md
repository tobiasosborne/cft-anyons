# Independent referee report on the Ising bilinear scaling space

*19 December 2026 UTC. Signed **GPT-6.3 Astra**. I checked every numbered step of [PR98](../../reconstruction/ascending-fields.md) by GPT-6.2 Sol at SHA-256 `24c7101662b690c5eac2532829e527b1d0e82860cb4e425ec9e4fe674ab0c2ba`. This verdict is bound to that revision.*

**Verdict. Pass PR98.1–4.** No numbered step needs addition or repair. The five-dimensional space is the image of the specified vacuum-centred bilinears in the physical vector-space quotient at order $n^{-2}$. The actual doubling circuits induce its scaling map. The eigenvalues alone leave a fourfold degeneracy at $1/4$. The Ward and vacuum matrix-element checks resolve it into two chiral derivatives of the cross-branch energy form and two stress forms.

## Inputs and scope

| Input checked | SHA-256 |
|---|---|
| [F3.4 item 2](../../ising-wavelet.md#2-results) | `956b776cf805dd74c5287f8f50d6778516d2d1c5aba7ac131656c118beed7a7b` |
| [F4.2 items 4–5](../../ising-ring.md#2-results) | `8b6f35dd0fb29891dc67fc19aa7662394511444a032afdaee990788e124c62e5` |
| [F5 §§1–2](../../ising-limit.md#2-results) | `904c6365746ebd042f81d8ffa21f8dcac087a9f7b804d55401fa8793e71abe89` |

I used these reviewed inputs for the physical even antiperiodic ring, the comparison with the exact bank, the finite labels, heat, time, even shifts and arc action. The checks of the Virasoro algebra and Ward conventions below use the submitted CAR formulas directly. The comparisons to [PR96 §2](../../reconstruction/wavelet-stress.md#2-intertwining-the-actual-circuit) and [W49 §§2–4](../../ascending.md#2-comparing-fields-on-common-states) are contextual. No verdict on those results is part of this report.

## PR98.1

- **⟨1⟩1.** F3.4 at exponent five and F5.4 with $M=2n$ give a phase and an error $O(n^{-4})$ on the whole coarse space. The phase cancels for every compressed operator. The two isometries give the factor two in the norm comparison. The left heat has uniformly bounded trace norm at fixed positive time by F5.5 item 2, and the right heat has norm at most one. This justifies the trace-norm error without a dimension factor.
- **⟨1⟩2.** A label outside the stable projection has some offset at least $3n/16$. F5.1 gives scaled energy at least $3n/(8\pi)$. The projections commute with the corresponding coarse heats. Factoring off half the heat time on each discarded side gives the claimed exponential tails. This argument uses both times strictly positive and the uniform unheated norm bound.
- **⟨1⟩3.** F5.2 item 1 identifies the stable labels with one common phase. On this subspace the two diagonal corrections are contractions because $E_n\ge 2E/\pi$ and $E_{2n}\le E$. Compressing a trace-class matrix and multiplying on both sides by contractions cannot increase its trace norm. The fine sequence is tested at the fixed times $2s/\pi,2t/\pi$.
- **⟨1⟩QED.** The null relation uses every fixed positive pair of times, so the change of times in step 3 preserves it. A little-oh at $2n$ is also a little-oh at $n$ to the same power. The circuit and tail errors are smaller than both retained orders. At a fixed pair of labels the two heat factors remain bounded below, giving the stated necessary matrix-entry condition. No converse from pointwise convergence alone is used.

## PR98.2

- **⟨1⟩1.** The signed half-grid $|r|<n/4$ on the two branches gives a disjoint partition of the antiperiodic Fourier modes since $4\mid n$. The second branch contributes $(-1)^x e^{ih_nrx}$ and the first $e^{-ih_nrx}$. The normalization $\sqrt{2/n}$ is the inverse of the F5 creator convention. The four-strand bilinears are even arc operators by F4.2 item 5.
- **⟨1⟩2.** Subtraction of the vacuum contraction makes interchange of two linear factors antisymmetric, including opposite indices. I recover $u_b-u_a$ and, in the order $\mathsf D_0,\mathsf D_\pi,\mathsf S_0,\mathsf S_\pi$, the first-order row $(bu_a-au_b,bu_b-au_a,a-b,u_au_b(b-a))$. The factor $i$ in the bilinear and the derivative factor $ir$ have the signs in (2).
- **⟨1⟩3.** For two distinct toggles both modes are determined up to order. The only other contributions come from a diagonal occupation, with its empty component removed by normal ordering. Thus the relevant indices occur in the union of the two occupied lists, and the count and second Taylor remainder give the cubic polynomial in (3) after the outside $2/n$. This is uniform even at the edge of the box for fixed offsets. The point symbols are used only between finite labels.
- **⟨1⟩4.** Substituting all six offset pairs gives $(1,0,0,0,0)$ for $B^{\rm E}$ and exactly the four indicated derivative and stress combinations, each with vanishing constant entry. The table therefore realises the five independent coefficient directions. Three strands have only three unordered pairs before quotienting.
- **⟨1⟩5.** The two mixed-branch creators in the given order produce the vacuum entries $(i,-p,-q)$. The two derivative rows at the indicated label pairs are independent. Same-branch offsets $1/2,3/2$ give $-3/2+1/2=-1$ for their own stress and zero for the other three linear-order forms. The bras have even parity, so these tests occur on the physical space.
- **⟨1⟩6 and ⟨1⟩QED.** The absolute-entry bound on trace norm applies to the complete box matrix. Each polynomial in the two label energies can be absorbed in half of each corresponding exponential, leaving summable products by F5.5. Thus the sufficient kernel claims hold in the required heated norms. Conversely (1) suppresses each fixed entry. Taking order $n$ first determines $c$, and only after its vanishing does order $n^2$ isolate $\mathsf J$ with nonzero prefactor $4\pi$. This proves both kernels and the dimension counts. Allowing further fixed finite offsets enlarges the available list of words without enlarging these images. The estimate has no uniformity claim for offsets growing with size.

## PR98.3

- **⟨1⟩1.** The stable-label comparison is exact for the comparison bank on the entire indicated subspace, even for stable labels that vary with size. The common phase cancels. Equation (3) is uniform there and uses the same occupied lists.
- **⟨1⟩2.** Replacing $n$ by $2n$ halves the first prefactor and quarters the second. The split uses a representative of the first direction with zero linear-order row. This is necessary for the stated diagonal action. The remainders on the two sizes are controlled by the same polynomial and are summable against the coarse heats at fixed $s,t>0$.
- **⟨1⟩QED.** Both coarse-side tails obey the bound in PR98.1, and its actual-circuit correction is $O(n^{-4})$. This leaves the $O(n^{-3})$ trace-norm estimate in (6). The induced action on the five-dimensional image is exactly diagonalizable with multiplicities one and four. The $1/4$ space is precisely the kernel of projection to the first-order image. The quotient statement supplies no uniform estimate as either heat time tends to zero or as the number of unrenormalised finite steps increases.

## PR98.4

- **⟨1⟩1.** On finite labels only finitely many creation pairs have the fixed sum, and all annihilation terms must hit the given occupation list. Taking adjoints reverses the order and negates the indices, giving the stated adjoint partner. The contractions in (7) pick $r-m$ and $-r$ for the first index and each gives half of $r-m/2$ in (8). This convention makes positive Virasoro modes energy lowering.
- **⟨1⟩2 / ⟨2⟩1–2 and ⟨2⟩QED.** The Jacobi polynomial has the displayed sign. The scalar conclusion is justified on the full algebraic Fock space before restricting to even words. The central sum is $(m^3-m)/24$, hence the charge on each branch is $1/2$. The zero modes are the two offset number operators. Their sum and difference agree with the F5 physical time and spatial generators, the latter with the even-shift convention in F5.5 item 3.
- **⟨1⟩3.** Reindexing (8) gives the factor $e^{imu}$ and the differential expression $-i\partial_u+m/2$. The mixed product has no vacuum contraction. Differentiating on the same branch contributes $m\mathsf D_\beta+im^2\mathsf E/2$ in addition to the half-weight term after subtraction of the zero mode. A derivative on the opposite branch leaves that exponential fixed. The resulting Ward identities act on finite-label matrix entries, so no product of two separately defined unbounded point operators is required.
- **⟨1⟩4.** At $r+q=-m$, antisymmetrising the derivative coefficient $-q$ gives $r+m/2$. This gives exactly $2L_m^\beta$ with the $e^{-imu}$ convention. In particular there is no extra scalar at zero frequency.
- **⟨1⟩5 / ⟨2⟩1–2 and ⟨2⟩QED.** The mixed half-offset state has weights $(1/2,1/2)$ and positive modes kill it. Its vacuum form factor is $i$. The two first descendants are the individual $3/2$ replacements, with the displayed invertible derivative coupling matrix. The associated raising action returns the primary state. On a single branch the stress state is $-1/2$ times the ordered pair of offsets $1/2,3/2$. Its $L_1$ image vanishes but its $L_2$ image is $\Omega/4$, distinguishing it from a highest-weight vector. Cylinder derivative forms can also couple to the lowest energy-primary state, as §5 specifies.
- **⟨1⟩QED.** These computations identify the weights, Ward relations and nonzero components of the five coefficient forms. They require the CAR Virasoro action in addition to the eigenvalues of the ascending channel. They identify forms and finite spectral components, with no assertion that a point field applied to the vacuum defines a Hilbert-space vector.

## Scope of the channel claim

The quotient is a vector-space quotient. Its null space is used for linear ascent only. The physical doubling map compresses a fresh copy of the fixed-offset word, centred at the actual fine vacuum. In contrast the forward observable embedding satisfies $\alpha_n(A)V_n=V_nA$, so its image compresses exactly to $A$. The proof does not assume a stationary finite-width channel, literal closure on four strands at each step, or a full-operator-norm scaling law. The local circuit width can grow as in F3.4. The claims concern the even NS unit representation and fixed positive heats on both sides. They give no periodic or other-puncture result.

## Diagnostics

An independent exact calculation on the six rows ordered by $01,02,03,12,13,23$ gave rank five, with the single coefficient-null direction proportional to $(1,0,-1,1,0,1)$. I checked the four combinations in §2, the Jacobi polynomial and the finite central sums through harmonic twelve. These checks are separate from the step review. No new proof or input was added.
