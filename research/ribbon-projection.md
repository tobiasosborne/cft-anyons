# A test for a family fixed independently of the continuum braid

*A110. Proposed companion to [A70.3, equation (3)](charged-spectators.md).*

**Question.** Suppose we fix the microscopic ribbons before extracting any states. Can the products of their weak physical limits lose the finite exchange relation?

**Idea.** Insert a small positive heat between the letters. It cuts off intermediate states that escape in energy. Alternatively, vary the time of just one ribbon. A uniform bound on the resulting exchange error controls the physical error even for weak limits. Section 3 gives an example where the order of limits matters.

## 1. The two paths and the physical projection

**Inputs.** Let $i,m,n,o',o$ denote the source, the two intermediate spaces, and the two final spaces in a fixed ordered exchange. Include all intermediate fusion channels in their direct sums. A stage index $k$ is implicit on the following uniformly bounded matrices of norm at most $M\ge1$:
$$
 A:i\to m,\quad B:m\to o,\quad E:i\to n,\quad D:n\to o',\quad
 C:o'\to o,\qquad BA=CDE .                                             \tag{1}
$$
In the application $A,D$ are the same left ribbon with two spectators, $B,E$ the right one, and $C=K(c_{r,p}\otimes1_q)$ including the change of tree. The finite crossing $C$ is unitary. Let $\Lambda_j$ denote a partial isometry from a fixed physical space into space $j$ at stage $k$, with initial projections increasing strongly to one, and $\Pi_j=\Lambda_j\Lambda_j^*$. Assume $C\Lambda_{o'}=\Lambda_o c$ and $C^*\Lambda_o=\Lambda_{o'}c^*$ for a fixed unitary $c$. Lowercase $a,b,d,e$ denote weak operator limits of the four physical compressions, along one common sequence.

Assume $h_j\ge0$ at the finite stages, and nonnegative physical Hamiltonians $H_j$ with complete energy bases and trace-class heat at every positive time. Assume $H_{o'}c^*=c^*H_o$, as when the energies repeat on multiplicities and the change of tree acts only there. Use a common energy subtraction. For each of these five spaces and fixed $t>0$ assume
$$
          \|e^{-t h_j}-\Lambda_j e^{-tH_j}\Lambda_j^*\|_1\to0,          \tag{2}
$$
where the subscript $1$ denotes trace norm. Use energy cutoffs for the initial projections commuting with $H_j$. The result also applies to an extraction in energy coordinates satisfying these assumptions.

**Output.** For any fixed $\beta>0$ and $\tau>0$ form the original two paths with intermediate heat,
$$
 X_k(\tau)= B e^{-\tau h_m}A-C D e^{-\tau h_n}E,\qquad
 L_k(\tau)=\|e^{-\beta h_o/2}X_k(\tau)e^{-\beta h_i/2}\|_2^2,            \tag{3}
$$
where the norm is Hilbert–Schmidt. Then
$$
      ba=cde\quad\Longleftrightarrow\quad
           \lim_{\tau\downarrow0}\lim_{k\to\infty}L_k(\tau)=0 .          \tag{4}
$$
This criterion uses only finite data in the diagnostic. It tests equality of the two limiting paths. Faithfulness and the DHR meaning of their labels must be checked separately. For strongly convergent compressed letters those paths are exactly the limits of the words with intermediate physical projections.

**⟨1⟩1.** With literal intermediate projections the discrepancy from (1) is exactly
$$
 \Lambda_o^*(B\Pi_m A-CD\Pi_n E)\Lambda_i
 =\Lambda_o^*\big[CD(1-\Pi_n)E-B(1-\Pi_m)A\big]\Lambda_i .             \tag{5}
$$

**Proof.** Subtract (1). The left side is the difference of the two products of compressed letters because central precomposition respects comparisons. Strong convergence of the single compressions passes to their bounded products. Weak convergence alone need not.

**⟨1⟩2.** At fixed $\tau>0$ the limit of (3) is
$$
   \|e^{-\beta H_o/2}(b e^{-\tau H_m}a-cd e^{-\tau H_n}e)
        e^{-\beta H_i/2}\|_2^2 .
$$

**Proof.** The compressed middle expression converges weakly to the one displayed. Replacing either intermediate heat costs at most $M^3$ times the corresponding error of (2) in operator norm. Truncate the physical intermediate heat to a finite set of energy lines. Each entry then converges by the weak hypotheses and finite summation. The omitted error in each path is bounded by $M^3$ times the largest omitted heat eigenvalue, tending to zero by trace class. For the two outer half-heats, the inequality $\|F\|_2\le\|F\|_1$ and contractivity give a Hilbert–Schmidt replacement error at most $2M^3$ times the sum of their trace-norm errors. In comparison coordinates the squared norm now sums squared entries with weights $e^{-\beta(E_u+E_v)}$ for outgoing and incoming energy lines $u,v$. Initial projections can be dropped because the compressed expression already has those supports. Each squared entry is at most $4M^6$ and the double sum of weights is finite. Truncation on both external sides gives the claimed limit.

**⟨1⟩3. QED.**

**Proof.** The intermediate physical heats tend strongly to identity by finite energy truncation and contractivity. The same summable external weights now give the weighted norm squared of $ba-cde$. Every weight is strictly positive, so vanishing is equivalent to equality on the whole Hilbert space. Taking $\tau$ to zero first gives zero at every finite stage by (1), independently of the answer.

## 2. A sufficient local estimate and a converse obstruction

**Inputs.** §1. For real $s$ evolve just the left ribbon on its two spectator inputs:
$$
 A(s)=e^{is h_m}A e^{-is h_i},\quad
 D(s)=e^{is h_{o'}}D e^{-is h_n},\quad
 Z_k(s)=B A(s)-C D(s) E .                                              \tag{6}
$$

**Output.** For every $T>0$,
$$
 \|ba-cde\|\ \le\ \liminf_{k\to\infty}\ \sup_{|s|\le T}\|Z_k(s)\| .     \tag{7}
$$
Consequently a short-time collar estimate for the given coupons forces projected crossing, without replacing them by fitted or averaged representatives. Any nonzero physical error therefore obstructs such an estimate for every fixed positive time window.

**⟨1⟩1.** For a fixed continuous function $f$ on $[0,\infty)$ tending to zero at infinity,
$$
 \|f(h_j)-\Lambda_j f(H_j)\Lambda_j^*\|\longrightarrow0 .
$$

**Proof.** Set $g(x)=f(-\log x)$ on $(0,1]$ and $g(0)=0$. Approximate it uniformly by the binomial polynomials $\sum_{l=0}^n g(l/n){n\choose l}x^l(1-x)^{n-l}$, all zero at zero. Indeed the binomial mean of $l/n$ is $x$ and its variance $x(1-x)/n$ by summing $n$ independent Bernoulli variables. The error is at most the maximum variation of $g$ on distances at most $\delta$ plus $2\|g\|_\infty/(4n\delta^2)$, by the second moment bound. Let $n$ increase then $\delta\downarrow0$. At each fixed polynomial, (2) at time one and telescoping powers of contractions give convergence. Powers of the comparison heat are comparisons of powers because the initial projections commute with energy. Uniform approximation completes the proof.

**⟨1⟩2.** For fixed input and output physical energy eigenvectors $\xi,\zeta$ of energies $u,v$ and fixed $0<t\le T$, averaging $\langle\Lambda_o\zeta,Z_k(s)\Lambda_i\xi\rangle$ on $[-t,t]$ with density $1/(2t)$ gives the limit
$$
 \left\langle \zeta,\left[b f_{t,u}(H_m)a
                     -c d f_{t,v}(H_n)e\right]\xi\right\rangle,\qquad
 f_{t,u}(x)=\frac{\sin(t(x-u))}{t(x-u)},                               \tag{8}
$$
with value one at $x=u$.

**Proof.** On $\Lambda_i\xi$ the norm of $(e^{-h_i}-e^{-u})\Lambda_i\xi$ tends to zero by (2) and exhaustion. Outside $|x-u|<\delta$ the distance $|e^{-x}-e^{-u}|$ for $x\ge0$ is at least $e^{-u}(1-e^{-\delta})>0$. Hence the outside spectral mass tends to zero. Inside, the difference between the two time phases is bounded by $T\delta$. This proves replacement of $e^{-is h_i}$ by $e^{-isu}$ on that input uniformly for $|s|\le T$ after $\delta\downarrow0$. On $C^*\Lambda_o\zeta=\Lambda_{o'}c^*\zeta$ the same assertion needs the outgoing crossing to preserve energy. This is the energy intertwining hypothesis.

Integrating the two interior phases gives (8) by the elementary integral of $e^{is(x-u)}$ and its conjugate. For $t>0$ the multiplier is continuous, bounded by one and tends to zero at infinity. Apply step 1 on each intermediate space and the finite-rank truncation of §1 step 2. This only uses weak convergence of the original compressed coupons. In (8) as displayed one takes $H_{o'}c^*=c^*H_o$, the categorical case.

**⟨1⟩3. QED.**

**Proof.** Sum step 2 for finite linear combinations of physical energy eigenvectors on the two external sides. The absolute value of each averaged total pairing is bounded by the product of the two original vector norms times the supremum in (7). Take the lower limit in $k$. Now send $t\downarrow0$. The multipliers converge strongly to identity by finite truncation, on both intermediate spaces. Thus every such pairing of $ba-cde$ has this bound. Density and boundedness give (7).

**Hand checks.** A constant Hamiltonian zero makes both relative-time factors identity, and (1) forces zero discrepancy. With an escaping level of energy $k$ at fixed $t>0$, the multiplier at $u=0$ has modulus at most $1/(tk)$, whereas at $t=0$ it is one.

## 3. A two-site obstruction

**Inputs.** In $\mathbb Z_2$-graded Hilbert spaces take charges $p=(a_p,b_p)\in G=\mathbb Z_2^2$. The charge line has grade $a_p$ and passes a vector of grade $x$ with sign $(-1)^{b_p x}$. These signs commute with every grade-preserving map and multiply on tensor products by addition of grades. They multiply under fusion of charges by addition of the second bits.

A site has two spare letters $s_x$ of grades $x=0,1$ and letters $(q,j)$ of grade $a_q$ for $q\in G$. The coordinate $j$ is a singleton or an unordered pair of elements of $G$. On two sites take the puncture space for $q$ to be the subspace of total grade $a_q$. The coupon for $p$ shifts $s_x$ to $s_{x+a_p}$ and $(q,j)$ to $(q+p,j)$. Its ribbon on either site first passes the prefix to its left with the sign above, then applies the coupon. Write $T^p$ on the left and $U^p$ on the right, with incoming puncture implicit.

For each $q$ define
$$
 \psi_q=8^{-1/2}\sum_{j\ni q}\big(|(q,j),s_0\rangle+|s_0,(q,j)\rangle\big),
 \qquad P_q=|\psi_q\rangle\langle\psi_q|,\qquad h_{q,k}=k(1-P_q)
$$
for integers $k\ge1$. Use comparison $1\mapsto\psi_q$ from a single zero-energy line per puncture.

**Output.** All single ribbons have nonzero compressions. With $p=(1,0)$ on the left and $r=(0,1)$ on the right, the norm of the physical exchange error is $1/32$ for every incoming $q$, despite exact finite exchange.

**⟨1⟩1.** The inputs of §1 hold with $A,D=T^p$, $B,E=U^r$ on their respective spectators, and $C=c=(-1)^{b_r a_p}$ times identity.

**Proof.** Each shift changes total grade by the first bit and permutes the basis up to signs. Two shifts at the same site add their labels since neither changes its own prefix. Thus the ribbons are unitary with adjoint given by the same label on the shifted puncture. Acting first on the left changes the right prefix grade by $a_p$, giving exactly the scalar in (1). Both orders end in the same puncture $q+p+r$. There are four coordinates containing $q$, so the eight distinct terms give a unit vector of the required grade. The finite heat differs from $P_q$ by $e^{-tk}(1-P_q)$, of trace norm $e^{-tk}$ times a fixed finite rank. All compressed letters are constant in $k$.

**⟨1⟩2.** Each ribbon of nonzero charge $p$ has compressed entry $1/8$ on every spectator.

**Proof.** Acting on the spare leaves the mark label $q$ unchanged, orthogonal to the required mark $q+p$. Acting on the mark sees an empty prefix or $s_0$ and has positive sign. Exactly one coordinate contains both labels, the pair $\{q,q+p\}$. This gives one contribution of $1/8$. The zero charge acts identically.

**⟨1⟩3. QED.**

**Proof.** For the stated charges both products are $1/64$ by step 2 and the sign is negative by step 1. Their signed difference is $1/32$. In (3) each intermediate heat equals $P+e^{-k\tau}(1-P)$ for its own projection $P$. The identity part cancels by (1), so the entry between the physical lines is $(1-e^{-k\tau})/32$. This gives zero with $\tau$ sent to zero first and $1/32$ in the opposite order.

**Diagnostic.** [Exact basis checks](../tests/test_ribbon_projection.py) exercise the finite identities and all four spectators.

**GAP.** The example uses puncture-dependent penalties on a fixed word. It gives no counterexample for one common finite-range interaction in PR0. For a proposed interaction, the next test is a uniform estimate on (6) at positive spatial clearance. Even a vanishing error leaves nonzero survival and identification with physical charge transporters to be established.
