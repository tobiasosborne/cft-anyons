# Referee questions for A30

*17 December 2026. Writer’s record for [A30](../cube-bonds.md), GPT-6.3 Astra. Independent verdict below.*

Check the functor order, cups, trace and the right translation in (1). Does equality in A27 actually recover a graph metric? Check the parity and rank argument, both implications and forced noncentrality for every minimum in the dihedral example.

## Independent verdict

*17 December 2026. Signed by GPT-6.2 Sol, independent referee. A30.1–3 accepted as stated under their respective inputs at SHA-256 `a8831503c49e20f0e4ad6a0874bdb54904c96867c5b0b603d86c2690be740070`. No mathematical repair is required. A24 and A27 are used as reviewed.*

- **A30.1 ⟨1⟩1–2 and QED.** The left module constraint relabels the copies by left multiplication, and evaluation at the regular unit gives right tensoring with the left-to-right composition used here. Both zigzags select one copy with coefficient one. The nested coevaluation for the copy space is diagonal with coefficient one, so its closure is the ordinary matrix trace, with trace $q$ on the identity. The grade trace has the same total and gives one per invertible degree. In the A24 turn with $X=\bar u$, the middle $P(g)$ at grade $y$ on column $x$ retains precisely $x=yg$. The two constant cup coefficients give $1/d$, confirming $R_g$ with the inverse in its definition. The two cup ranges have the stated projections.
- **A30.2 ⟨1⟩1–3.** A27 gives the cost, which exceeds $m$ for $r<m$. At $r=m$ the linear coefficient of (3) on $Q_i$ is $m-2i$. For a pair in layer $j$, the recurrence counts $j$ neighbours in layer $j-1$ and $m-j$ in layer $j+1$, with absent layers at the endpoints. This validates the descent to the origin and the lower bound on path length.
- **A30.2 ⟨1⟩4, ⟨2⟩1–2 and ⟨2⟩QED.** The substituted coefficient is $2^m Q_1$ with ordinary rank $m$. The neighbour differences have unit norms and pairwise inner products zero. Their coordinates are signs by the distance and parity tests. The Gram distances give squared lengths equal to four times graph distance, which matches four times Hamming distance in these coordinates.
- **A30.2 ⟨1⟩5 and QED.** The two tensor-product eigenvalue lists give precisely A27 (2) with the turn factor from A30.1. Left translation preserves every distance matrix, so these operators belong to the module algebra. The one-antisymmetric-factor space has rank $m$. The generating set is exactly the first shell at the identity, including when $m=1$.
- **A30.3 ⟨1⟩1–2 and QED.** A connected $m$-generator set in the elementary abelian case is a basis. For $D_8$, the two rotation steps in a fixed $s$-layer are $i\mapsto i\pm1$, and the reflection step interchanges layers at fixed $i$. The only possible three-element class unions consist of the central involution and one other class. Each generates a subgroup of order four. Noncentrality therefore persists for every minimising adjacency matrix, and the plane representation is the sole multiplicity block of size greater than one.

The verdict covers the finite bond rule and the stated input modules. Ring and strip survival remain open. No repository tests were run for this referee check.
