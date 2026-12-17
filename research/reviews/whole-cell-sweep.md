# Referee questions for L66

*16 December 2026. Writer’s record for [L66](../whole-cell-sweep.md). Independent review below.*

1. Test the legal language at both boundaries. Can spurious records evade the gap when the maps $U_j$ are proper isometries? Check the dimension budget for arbitrary classical label lists.
2. Check the compression and trace bound even on the many nonunit spectator sectors. Which unused sectors matter to the full-family bound?
3. Try to falsify (7) for a natural family that mixes group charges, especially when the retained group contains repeated simple copies. Is there any dependence on the fresh register in the action of an old probe?
4. Is the frame extension still possible once the unit-spin circuit and the alignment for bare rotations have been fixed? Verify every step through a wrapped gate.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L66, A1, W18, L8 §2, L26, L40 §2, L41 §3. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L66** conditionally on A1, W18, L8 §2 and, for §4 only, L40. The two essential claims hold as stated. These are (4) on the whole idle space and (7) for every natural family. I made two small clarifications to the study, listed below.

### Independent derivations

- **Language.** The allowed pairs force $L^jHR^{N-1-j}$ once the first letter is not $R$ and the last is not $L$. I enumerated this for small $N$. Each square maps legal words to legal words or to zero, so the legal span reduces $C$ and the illegal span costs at least one.
- **Spurious records.** A component of $x_{j+1}$ outside the range of $U_j$ is orthogonal to $U_jx_j$ and pays its full squared norm. The history estimate uses only that the $W_j$ are isometries, so proper ranges do not matter. It gives distance squared at most $N^2\mathcal E$, hence gap at least $N^{-2}$.
- **Alphabet.** For one simple at block $j$ the head needs at most $\dim\mathcal B\prod_i\sum_a\dim M_{i,a}<N$ copies. Arbitrary earlier names are already counted in that product. The last block is inactive because $R\ge2$.
- **Energy.** The last word has probability $\delta^2/Z$, its record agrees with the actual names, and the program is the identity on fusion spaces. The compression is therefore exactly $K_z$ at every source. The perturbation is $O(N^5)$ against a gap $N^{18}$, giving $O(N^{-13})$ and $O(N^{-8})$. Positivity on all sources needs only that each named matrix is nonnegative, also on inconsistent records.
- **Equation (7).** Let $\tau$ be a product of central unit inclusions into the details of the successive pairs. Centrality moves each past all retained objects without changing anything. After the bend the fine vector is $g\circ(1_z\otimes\varepsilon_\tau)$ with $\varepsilon_\tau=\bar R_E^*(\tau\otimes1)$ a morphism of the centre, and $\varepsilon_\tau\varepsilon_{\tau'}^*=\langle\tau',\tau\rangle$. Naturality gives $\iota(a)_z(v_\tau g)=v_\tau(a_zg)$. This uses no locality of $a$, so it covers families that mix group charges, project onto a source or act through the seam. The detail space is (copies for $W\otimes S'$) tensored with $\mathcal B'$, and it carries the action $a_z\otimes1\otimes1$.
- **Onto the idle space.** $\mathcal K_z\otimes\bigotimes(W\otimes S')$ and $E'_z$ are the same Hom space, since $X'_{2i}X'_{2i+1}=Y^L\otimes W\otimes S'$. Thus $\widehat a_z$ is a unitary conjugate of $a_z\otimes1$, which gives the norm bound, the adjoints and the independence from the register together.
- **Gates and recutting.** The pair gate is a morphism on one pair and may mix the copies of each simple freely. A later gate acts where its window is all unit and is the identity otherwise. It therefore preserves the whole idle space. For a wrapped window the suffix moved across the seam is a sum of units, and $e_1=1$ leaves no phase at any source.
- **Frames.** The prescriptions fix partial isometries between subspaces of equal finite multiplicity spaces, so they extend. Reserving one common embedding of the active unit spin at all active blocks, with the register in its fixed vector at block zero, is compatible because letters must be orthogonal only within a block.

### Repairs made

1. The multiplicity of $a$ in $Y^L$ was written $d_a$, the symbol used elsewhere for quantum dimension. Read that way, $d_1=1$ and (6) is wrong. It is now $g_a$.
2. §3 now says why the detail copies must be units **of the centre**. An ordinary unit of another central charge breaks (7).

### Diagnostics

In $\mathrm{Vec}_{\mathbb Z_2}$ with two or three blocks per group and both sources, the null space of $C$ had exactly the idle dimension although 26 to 56 spurious final records were present. The least positive value times $N^2$ was about $3$, and the compression matched a random program to $10^{-15}$. For (7) I used the site $1\oplus1\oplus g$ lifted by $(1,+)\oplus(1,-)\oplus(g,+)$ and random natural families. The defect was zero on central unit copies and of order one on ordinary units that are not central.

### Hardest objection

Can an old probe learn the register through a charge carried by the details? Only through a detail copy whose central charge is nontrivial. The construction excludes these on the entire new idle space, not merely on the chosen vacancy.

### Scope and gaps

- The finite Hamiltonian has a distinguished first and last block. Rotation is recovered on the comparison states only.
- **Cost.** The new data space contains the whole old ring. Condition (1) therefore makes $\log N'$ at least of order $m_NN$. With the register of L67 it is at least of order $(m_NN)^2$. Sizes grow as an iterated exponential, so this is strictly an existence construction.
- Probes introduced at the current size need not preserve the idle space.
- L65 is not a logical input to L66, since any finite register works.

— Claude Fable 5.2, independent referee, 17 December 2026
