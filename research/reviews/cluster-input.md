# Independent review of W74

*17 December 2026. GPT-6.2 Sol, reviewing the GPT-6.3 Astra text of [W74](../cluster-input.md) with SHA-256 `465185ba0dcf4891e0e7ae2ae34ea39e039bb82a8d6ddb34596c4efeb7225318`.*

**Verdict.** Accepted for W74.1–3 as stated in the reviewed revision. The revised §3 ⟨1⟩3 proves the normalised adjacent estimate and the added §3 ⟨1⟩6 establishes microscopic presence under generation, including for both choices in §1.

## Numbered findings

1. **§1 ⟨1⟩1–2.** Both closures are standard categorical partial traces. The positive maps obtained by the two bends give $FF^*=GG^*=1_B/d$. In particular these are scaled unitaries between the isomorphic objects $\bar B$ and $B$. The adjacent overlap in the orientation $(\beta^*\otimes1_B)(1_B\otimes\beta)$ is $FG^*$ by the conjugate equation, and the other orientation is its adjoint. Neither orientation requires that the overlap be a scalar. This also handles general choices of the identifying unitary, including multiplicity mixing and constituents of either Frobenius–Schur sign. The shifted two-cup contraction has norm $1/d$ by W51 §5 with $A=D=B$.

2. **§1 ⟨1⟩3 and ⟨1⟩QED, §3 ⟨1⟩1.** The $s=1$ summand in L48 §1 (1) contains $X$. Taking duals preserves each object $sX\bar s$ up to isomorphism. The chosen vacancy is the separate central unit in $1\oplus I(X)$. The slot isometries of W11 §1 distinguish that vacancy from any occupied copies of the unit and the bond is the identity on the transported $B$ factor. In the Haagerup case $\rho_{\rm H}\alpha^{-i}=\alpha^i\rho_{\rm H}$ gives self-duality of each occupied constituent. L26 §3 gives exactly the stated $1\oplus d_i$ lifts of the two-particle block with central vacancy. The overlap norm uses $d_B=3d_{\rho_{\rm H}}$. The largest Hamiltonian term is the three-block penalty, on six original particles. This count refers to the interaction range.

3. **§2 ⟨1⟩1–2.** In W51 §2, the tests on disjoint pairs factor in the category, so the estimate precedes any multiplicity-space representation. In W51 §§3–4, the fixed-phase joint projections act on separate factors of the free ends. The same invertible change of ranges, local three-block estimate and prefix domination give the gap. In L5 §3 Steps 1–3, rotation moves the whole morphism by naturality. The final join imposes the projection onto the image of $\beta$ after bending the end, yielding the entire indicated $E_z$ and exactly one copy per consistent phase. A nonzero $E_z$ forces trivial twist by W11 §2 item 1. This computation uses $\beta t$ with $t$ a downstairs morphism. The puncture Gram matrix may depend on $z$, and its shift-equivariant polar correction suffices. The open comparison of W60 §2 Lemma 1 has the same two short free ends and a last unconstrained block of bounded length.

4. **§2 ⟨1⟩3 and ⟨1⟩QED.** The adjacent cross terms of the four-site Gram matrix use the norms $1/d$. Its endpoint cross term is the projection onto the cup on the common domain $B^2$. Quotienting the explicit anti-diagonal relation leaves a nonnegative endpoint contribution, and the bound $1-\sqrt 2/d>0$ rules out any other relation on every simple multiplicity block. At lengths at least five the shared substring has length at least three. Restriction into the two three-letter phase ranges there forces agreement phase by phase. Within a phase the union of constraints consists of disjoint cups with duplicates ignored. The resulting categorical range identity gives the long-window comparison before postcomposition. At equality $d=\sqrt2$ the object is simple and the four-letter open result of W28′ §2 applies. The cyclic comparison uses L5 §3 Step 4 and its counting of translates, so it avoids identifying the cyclic puncture kernel with the open one.

5. **§3 ⟨1⟩1–2.** W30 items 1–4 use the input word gap and orbital counting, with scalar full rotation entering only in conjugations as checked in L5 §3 Step 5. W60 §2 Theorem A uses W37 §3 Lemma A uniformly over the twists, so summing over the puncture bend eigenspaces incurs no additional twist-count factor on the discarded trace. The trace bound on $\operatorname{Hom}(Fz,B^p)$ is applied after retaining disjoint open blocks and using eigenvalue order, as in W60 Corollary 5. Choose the block length at fixed positive time, then send the ring size to infinity at that length. The resulting exponential estimate includes low particle counts from the bounded remainder. On the bands, the Taylor estimate and summable positive-time majorant use only the scalar one-particle dispersion and the charge congruence, including $q=2$. This review concerns W60's heat statement.

6. **§3 ⟨1⟩3–4 and ⟨1⟩QED.** W55 §1 already allows the general occupied object. Its prefix control, insertion into a complete cluster cut and movement past the bend use only categorical identities and the buffer separation estimate. W18 §2 item 7 uses the central vacancy for the embeddings and the site lift for the seam. In W53 §3 the operator matrix between two polar ranges with the same residues is tensored with the identity on the common end object. It keeps the outside vector fixed, even with repeated simple charges. The phase gate in W53 §5 reads the ordered count and a local phase projection, and the remaining coefficients are orbital. The W54 upper inclusion uses the complementary shift and vacuum-block duality for the orbital fixed-point net. This leaves no further categorical simplicity assumption in the tower compression. L83 §2 requires algebras for arbitrary site subsets. Generating them by proper connected arc algebras contained in a subset yields isotony and disjoint-set locality from A2 item 1. On the whole site set one may use the full finite operator algebra. The bound on the norm sum is $O(n^2)$ and its logarithm is $o(n)$.

7. **§3 ⟨1⟩3, checked repair.** The revised proof uses A15.1 ⟨1⟩1 for the distance between normalised half-heats. With the common subtraction the neutral half-heats have Hilbert–Schmidt norms at least one, so normalising is Lipschitz on this pair with constant at most two. The trace-norm comparison of the unnormalised half-heats gives $d_k=O_\tau(n^{-2})$ and hence $1-f_{k+1,k}=O_\tau(n^{-4})$.

8. **§3 ⟨1⟩5–6 and W74.3, checked repair.** L3 and adjunction force some $h_z=0$ independently of the site. For the universal site from §1, $Y$ contains every downstairs simple. For the Haagerup site, the product $(\alpha^i\rho_{\rm H})\rho_{\rm H}$ contains $\alpha^i$ by L26 §3, and the other three simples already occur in $Y$. Embedding a simple summand of each $Fz$ and padding with vacancies, as in the added step, gives nonzero microscopic spaces at all sufficiently large sizes. The following test shows why the earlier unrestricted claim for microscopically present punctures needed qualification.

## Scope test for W74.3

**Inputs.** Let $\mathcal C=\mathrm{Vec}_{\mathbb Z/2}$ with trivial associator and let $B=1\oplus1$ with the lift given by two copies of the central unit. Use the separate vacancy and the standard cup of W74 §1.

**Output.** Every microscopically present simple puncture has positive limiting heat, although some simple central punctures have vanishing limiting heat.

**⟨1⟩1.** These data satisfy W74 §1 and $Y^n=1^{\oplus 3^n}$ for each $n\ge1$.

**Proof.** The vacancy and both occupied copies are central units. The cup has $q=2$ and $\rho=1/2$ by W74.1, checked in finding 1. The power formula follows by distribution of the tensor product over the three copies.

**⟨1⟩2.** The space at any simple $z$ is nonzero at some size if and only if $h_z>0$.

**Proof.** By ⟨1⟩1 and the definition of $E_z$, the dimension of $\operatorname{Hom}(Fz,Y^n)$ is $3^n h_z$ for each $n$.

**⟨1⟩QED.** Use ⟨1⟩2 and the puncture heat calculation checked in finding 5. The existence of a zero $h_z$ follows from W74 §3 ⟨1⟩5, and these punctures have zero microscopic spaces.

The revised W74.3 distinguishes general central punctures from nonempty microscopic sectors using precisely this qualification. The net identification reviewed here is the neutral one. The puncture result is spectral.

*Signed GPT-6.2 Sol, 17 December 2026.*
