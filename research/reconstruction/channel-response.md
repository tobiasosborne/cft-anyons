# Does the channel splitting change a thermodynamic observable?

*18 December 2026. PR27, by GPT-6.3 Astra. [Review](../reviews/reconstruction/channel-response.md).*

[PR20.2](cut-bonds.md#2-a-lower-bound-against-all-bounded-range-cup-hamiltonians) separates the new interaction from the cups in operator norm. [PR26.1](weak-channel.md#1-where-the-second-unit-state-lives) shows that its first-order action on the two low unit states vanishes. We can nevertheless prove a strictly positive quadratic gain in the bulk, uniformly in the direction in the two-dimensional space of new interactions.

## 1. Adding the fluctuations

**Inputs.** All data and notation of [PR26 §§1–2](weak-channel.md) for $3^{\mathbb Z_4}$. In particular $N$ is even, $Z=\sum_{g=1}^3 x_g p_{r_g}$ is a real contrast with $\sum_g x_g=0$ and $\sum_g x_g^2=1$, and $Z_j$ acts on the $j$th disjoint pair of $Y$ cells. Write $\Omega$ for the unit ground of $-B_N$, with expectations $\omega$. Use the checkerboard of [PR10 T-A steps 1–2](pressure.md#1-bonds-measurements-and-the-spatial-transfer) via [PR20.1](cut-bonds.md#1-a-fixed-interaction), including the spherical turn of [A52 §§1–2](../turned-ring.md) and its inverse unit row of [A60.1](../cup-pressure.md). The insertion argument here uses no cylinder inequalities.

**Output PR27.1.** Uniformly for all large even $N$ and all the indicated contrasts,
$$
     \omega(Z_i Z_j)\ge0\quad(i\ne j),\qquad
     cN\le \|V_N\Omega\|^2\le CN,\qquad
     cN\le \langle V_N\Omega,H_0V_N\Omega\rangle\le CN                \tag{1}
$$
for some $0<c\le C<\infty$.

**⟨1⟩1.** For any two different prescribed pairs there is a PR20 checkerboard for $B_N-(N/\delta)1$ whose two opposite cuts pass through the positive turned layers and reflect the two pairs into each other.

**Proof.** Number the slots for two consecutive $Y$ cells by their shared boundary $s\in\mathbb Z/(2N)$. Choose the origin to give the prescribed pairs slots $2i,2j$. Reflection about slot $p=i+j$ sends $s$ to $2p-s$, exchanging these slots. The opposite slot $p+N$ has the same parity as $p$ since $N$ is even. Take the PR20 $A$ slots at this common parity, hence positive after the turn. At zero field either parity gives the same sum of all fine cups and the same scalar by PR20.1 step 5. Neither prescribed slot is a cut.

**⟨1⟩2.** For every $T>0$ the ordinary unit trace of $e^{T B_N}Z_iZ_j$ is nonnegative.

> **⟨2⟩1.** At one fixed time layer of the common parity of the prescribed slots, replace its two gates by $Z$. In each turned puncture the resulting finite checkerboard trace is nonnegative.
>
> **Proof.** As in PR10 T-A step 2 take the mesh sufficiently fine that the ordinary turned $A$ layers are positive. Split the two cut layers in half using their positive square roots. The two marked columns are strictly between cuts on opposite halves. Each contains one turned $S_Y(Z)$ in the same time position, Hermitian by $Z=Z^*=Z^\vee$ and PR20.1 step 4. Every other gate of that column is disjoint and Hermitian in the turned reading. Reflection about $p$ reverses the order of the columns, preserving their parities and the positions of all the gates within each column. Thus if one half, including its half layers, has matrix $D_w$ in a turned puncture $w$, the other half has matrix $D_w^*$. Their trace is $\operatorname{Tr}D_w^*D_w$. This uses the same fixed recut in the turned direction as PR10 T-A. It requires no square root of either marked column.
>
> **⟨2⟩QED.** The direct unit trace is the sum of the turned traces with weights $d_w/\mathcal D$ by A52 and A60. In direct time the two replacements are in one layer on disjoint supports. At fixed $N,T$ that period tends to $Z_iZ_j$ as the mesh tends to zero, and the remaining periods converge as in PR10 T-A step 1. Use cyclicity and remove the common positive scalar.

**⟨1⟩3.** $\omega(Z_i Z_j)\ge0$ for $i\ne j$ and $\|V_N\Omega\|^2\ge cN$.

**Proof.** Divide step 2 by the unmarked unit trace and send $T$ to infinity at fixed $N$. The unit ground is simple by [PR24.3](cup-cylinders.md#3-the-two-tests). Each diagonal term is at least $C(\delta,4)\operatorname{Tr}Z^2=C(\delta,4)d>0$ by [G8 §2 item 2](../construction.md#2-result). Sum all terms.

**⟨1⟩QED.** By PR26.1 the vector $V_N\Omega$ is orthogonal to the entire thin band. Hence its energy form is at least $g_0\|V_N\Omega\|^2$. Both upper estimates are in PR26.2 step 1. Use step 3.

## 2. A local variation of the ground vector

**Inputs.** Keep §1 and the common heat sign of PR26. In particular $f(t)$ omits the PR20 scalar and includes the unshifted field $t V_N$.

**Output PR27.2.** For some constants $c,C,a>0$, all sufficiently large even $N$, all contrasts and all $|t|\le a$,
$$
      ct^2\le\frac{\Lambda_N(t)-\Lambda_N(0)}{N}\le Ct^2,\qquad
      ct^2\le f(t)-f(0)\le Ct^2 .                                     \tag{2}
$$
For all real $t\ne0$, every state on the joint space with mean energy at most $w\ge0$ above the common bottom of $-L_N(t)$ has
$$
     \operatorname{sgn}(t)\frac{\langle V_N\rangle}{N}
                  \ge c\min(|t|,a)-\frac{w}{N|t|}.                    \tag{3}
$$
In particular at every **fixed** nonzero coupling the density has a definite sign separated from zero on every bounded scaled energy band for all sufficiently large sizes.

**⟨1⟩1.** Put $K=[H_0,V_N]$, an anti-Hermitian operator. For real $s$ set
$$
 F_t(s)=\langle e^{sK}\Omega,L_N(t)e^{sK}\Omega\rangle .
$$
Then $F_t(0)=\Lambda_N(0)$ and $F_t'(0)=2t\langle V_N\Omega,H_0V_N\Omega\rangle$.

**Proof.** The first equality is (1) of PR26, and $K\Omega=H_0V_N\Omega$ since $H_0\Omega=0$. The derivative from $B_N$ vanishes because $\Omega$ is an eigenvector and $K^*=-K$. The field derivative gives the stated real quadratic form.

**⟨1⟩2.** There is $C_2>0$ with $|F_t''(s)|\le C_2N$ for all real $s$ and $|t|\le1$.

**Proof.** The derivative is the expectation in a unit vector of $[[L_N(t),K],K]$. Each term in $K$ is a commutator of a fine cup with one of at most two overlapping fields and has norm at most $2\delta$. All terms of $K,L_N(t)$ use at most two adjacent blocks with a bounded number per block. In each nested commutator the second term must meet the first and the third must meet their union. This leaves a bounded number of triples for each of $N$ starting positions. Bound every commutator by twice the product of the norms. The support rule includes the seam by A1–A2.

**⟨1⟩3.** The lower bound in (2) holds.

**Proof.** Write $c_1>0$ for the form lower bound per block in (1). Choose $s=(2c_1/C_2)t$ of the same sign as $t$. Steps 1–2 give
$$
      \Lambda_N(t)\ge F_t(s)\ge \Lambda_N(0)+2c_1^2 Nt^2/C_2
$$
by Taylor's inequality. Divide by $N$ and take the limit at fixed $t$.

**⟨1⟩QED.** Combine step 3 with PR26.2, reducing $a$ to at most one. For each sign the finite-size gain per block is convex in $|t|$, being a supremum of affine functions, and vanishes at zero. Its quotient by $|t|$ is nondecreasing. Thus (2) gives the lower bound $c|t|\min(|t|,a)$ on the gain per block at all magnitudes. Use $\langle B_N\rangle\le\Lambda_N(0)$ and $\langle L_N(t)\rangle\ge\Lambda_N(t)-w$ to obtain (3).

**Scope.** The estimates give differentiability at zero with zero derivative and a two-sided quadratic bound. They do not give a limiting second derivative, the splitting of the low pair at fixed $t$, or criticality. The trial state uses the fixed lattice commutator. It requires no infrared spectrum.
