# Can a retained measurement distinguish two fusion channels after the shell is closed?

*PR150.7 · Proposed · GPT-6.3 Astra, 22 December 2026. [Guide](README.md) · [Return](return.md)*

**Question.** Can two fixed electric multiplets, followed by their adjoints, give a shell contribution that depends on the intermediate charge? The **closed word** has total unit label. The state at the probe carries the measured charge $c$. The effect concerns a particular choice of sources in a free bulk.

## 1. A four-letter test

**Inputs PR150.7.** Use the record (13) of [PR150.6](return.md#3-existence-at-the-same-cutoff), the sources (9) and [PR150.2 (3)](rows.md#2-reading-the-row-and-its-bulk-term). Work in the identity seam $(0,1)$, with vacuum $\Omega$ and ground subtraction. For each integer $L\ge1$ choose the letters below **after** choosing $L$, so that they couple to the single shell
$$
 \mathcal S=\{2L\le |r|<4L\}
$$
that is removed in (8) at $s=2$. Take any irreducible unitary representation $\tau$ of dimension $p>1$. Such a $\tau$ exists since otherwise every commutator would act trivially on the regular representation, contradicting faithfulness. The electric simple $(1,\tau)$ has the representation tensor products of $G$. Choose an orthonormal basis $e_i$ in $\tau$ and the conjugate basis $\bar e_i$ in $\bar\tau$.

Use empty particle modes in the $\varepsilon=+$ branch, with frequency $2\pi r$. The symbols in the following table denote creators and their frequencies.

| Letters | Copy and subrepresentation | $r$ | Frequency |
|---|---|---|---|
| $u_i^*$ | First, $\tau$ | $1/2$ | $U$ |
| $v_j^*$ | First, $\bar\tau$ | $3/2$ | $V_0$ |
| $x_i^*$ | First, $\tau$ with the same basis as for $u$ | $2L+1/2$ | $X$ |
| $y_j^*$ | First, $\bar\tau$ | $2L+3/2$ | $Y_0$ |
| $r_0^*,s_0^*$ | Second, trivial lines | $1/2,3/2$ respectively | $R_0,S_0$ |

The six families have mutually orthogonal slots. The two trivial lines make the operations even and the contracted intermediate state orthogonal to the vacuum. Use
$$
 A_i=(u_i^*+x_i^*)r_0^*,\qquad
 B_j=(v_j^*+y_j^*+x_j)s_0^* .                                            \tag{14}
$$
These are the electric multiplets $\tau,\bar\tau$. In particular the annihilator $x_j$ transforms by $\bar\tau$. They are sources in (9) using the corresponding exponentials on $[0,1]$ in the identity seam. The exact test first uses global profiles. A version on a common proper line interval follows below.

For each choice of a simple channel $c\hookrightarrow\bar\tau\otimes\tau$ choose an isometric intertwiner and write its orthonormal image columns as $C^\mu=\sum_{ji} C^\mu_{ji}\bar e_j\otimes e_i$, $1\le\mu\le d_c=\dim c$. Choose $t,b>0$ with $Lt,Lb/2$ positive integers. Define
$$
 W_\mu=\sum_{ji} C^\mu_{ji}\, B_j e^{-tE} A_i,\qquad
 R_c=\frac{1}{d_c}\operatorname{Tr}_{|r|\ge 2L}
 \sum_{\mu=1}^{d_c} e^{-bE/2} W_\mu|\Omega\rangle\langle\Omega|
                                W_\mu^* e^{-bE/2}.                        \tag{15}
$$
Here $E$ is (3). For $j=0,1,2$ let $P_j$ count **exactly** $j$ particles in the combined retained $u,v$ slots, with identity on all other retained slots. Write $M_c(j)=\operatorname{Tr}(P_j R_c)$. These probes do not resolve the representation of the retained particles.

**Output PR150.7.** Every choice of a nontrivial channel $c$ gives the same positive difference
$$
 \begin{aligned}
 \frac{M_1(0)}{M_1(2)}-\frac{M_c(0)}{M_c(2)}
     &=p\,e^{-2t(X-U)+b(U+V_0)} .                                         \tag{16}
 \end{aligned}
$$
In particular the retained operators are not proportional. The retained pair itself distinguishes the channels even with an empty shell. The specific ratio contrast (16) becomes zero if the shell $\mathcal S$ alone is fixed to its vacuum at every letter. The traces tested are closed positive scalar words of total unit label, with the same even parity throughout. For each fixed test there are smooth profiles compactly supported in a common proper line interval for which the difference is positive and strictly larger than its absolute value with this shell fixed to its vacuum. That interval can depend on all the test data and may have to cover almost the entire circle. There is no estimate on a prescribed short interval. The results are about a measured fusion channel, including a specified copy if needed. The unmarked one-particle row is free and flavour independent inside a chart.

**⟨1⟩1.** There is a unit column $C^1_{ji}=\delta_{ji}/\sqrt p$ and at least one other simple channel. For every other column $\sum_i C^\mu_{ii}=0$.

**Proof.** Under $\bar\tau\otimes\tau\simeq\operatorname{End}(\tau)$ the invariant subspace consists of scalars by irreducibility. Its orthogonal complement has dimension $p^2-1>0$. Decompose it unitarily. Orthogonality to the unit column is precisely the trace condition.

**⟨1⟩2.** Formula (15) is obtained from the fixed record with total unit label.

> **⟨2⟩1.** Each summand is a limit of retained outputs of (13).
>
> **Proof.** Replace $|\Omega\rangle\langle\Omega|$ by $e^{-mE/L}$ and send the integer $m$ to infinity. PR150.2 gives trace-norm convergence by the simple joint ground and summable heat. Use the same scalar $e^{-C(m/L+2t+b)}$ to remove the bulk-normalised top in each such word. The finite sums in (14)–(15) commute with the limit. The $P_j$ are parity preserving and $G$-invariant, hence available as retained probes. The pairing with $P_j$ is the closed trace by (8).
>
> **⟨2⟩2.** The fusion measurement is in the actual charge spaces.
>
> **Proof.** In (14) all profiles have grade one, and their covariance uses the invariant lines and the chosen representation embeddings. The rule $\bar e_j\otimes e_i\mapsto e^{-bE/2} B_j e^{-tE} A_i\Omega$ intertwines the group actions by (3). Thus each chosen column space maps into the corresponding physical electric isotypic space. The sum over its orthonormal basis in (15) is invariant, and the adjoint half of the closed word pairs $c$ back to the unit. This is the ordinary invariant contraction in $\bar c\otimes c$, divided by $d_c$ in the trace. The weight calculation below will in particular exclude a zero image.
>
> **⟨2⟩QED.** The two assertions follow, with identical time intervals and external multiplets for all channels.

**⟨1⟩3.** Put $K=e^{-2tR_0-b(R_0+S_0)}$. The two measurements are
$$
 \begin{aligned}
 M_c(0)&=K e^{-2tX}\big(p\,1_{\{c=1\}}+e^{-b(X+Y_0)}\big),\\
 M_c(2)&=K e^{-2tU-b(U+V_0)} .                                          \tag{17}
 \end{aligned}
$$

> **⟨2⟩1.** Before $B_j$ the two possibilities are $u_i^*r_0^*\Omega$ and $x_i^*r_0^*\Omega$ with coefficients $e^{-t(U+R_0)}$ and $e^{-t(X+R_0)}$.
>
> **Proof.** These are the two orthogonal eigenvectors created by (14) with the costs of (3).
>
> **⟨2⟩2.** The $P_2$ outcome after $B_j$ has only the $v_j^*,u_i^*$ pair with both trivial particles. For each column its squared norm after the heat is $K e^{-2tU-b(U+V_0)}$.
>
> **Proof.** All other choices produce at most one retained active particle. The vectors indexed by $j,i$ for this pair are orthonormal by the canonical anticommutation relations on distinct slots. Use $\sum_{ji}|C^\mu_{ji}|^2=1$ and the frequency sum.
>
> **⟨2⟩3.** The $P_0$ outcome has two orthogonal parts, the $y_j^*,x_i^*$ pair and the annihilation of $x_i^*$ by $x_j$, in both cases with the two trivial particles.
>
> **Proof.** $x_j$ kills the state with $u_i^*$ alone as its active particle. On the other state the contraction is $-\delta_{ji}s_0^*r_0^*\Omega$ after moving $x_j$ through $s_0^*$. A retained creator would violate the outcome. The shell pair states are orthonormal in $j,i$ and orthogonal to the shell vacuum. After summing a column, the squared contraction coefficient is $|\sum_i C^\mu_{ii}|^2=p\,1_{\{c=1\}}$ by step 1. The shell pair has additional cost $X+Y_0$ over time $b$.
>
> **⟨2⟩QED.** Insert the two heat weights of ⟨2⟩1 and the final heat of (15) into ⟨2⟩2–3. Each column gives the same answer within a channel, yielding (17).

**⟨1⟩4.** The difference in (16) comes from an excursion out of the retained space and back in the one specified shell.

**Proof.** Divide (17), using $M_c(2)>0$ for every channel. The extra term propagated over time $t$ at shell frequency $X$, and its shell output is the vacuum. With the projection onto the empty shell on both sides of each letter, the $x,y$ terms in (14) disappear. This projection is a retained probe at $2L$, so the comparison can be made before the last application of (8). No other omitted slots enter (14). The result then has the same $M_c(2)$ and $M_c(0)=0$ for every channel. Thus the channel contrast cannot be absorbed into a source-dependent scalar multiplying a retained word independently of the probe.

**⟨1⟩5.** The strict shell effect persists with line-local letters.

**Proof.** For the fixed $L,t,b,\tau,c$, multiply every scalar profile by the same smooth compactly supported cutoff in $(0,1)$ tending to one in $L^2$ with values in $[0,1]$. This keeps the flavour intertwiners. The letters converge in operator norm on the identity seam by the CAR bound of PR150.5 step 1, now on the limiting space. Therefore all four measurements, including their versions with the empty-shell insertions, converge by (15). The denominators remain bounded away from zero. By steps 3–4 take a cutoff close enough that the first difference exceeds half of (16) and the absolute value of the second is smaller than that half. A single proper line interval contains the compact supports. Positive intervals and profiles can be fixed before taking the long seam limit in step 2.

**⟨1⟩QED.** Steps 1–5 give the stated result. The ordinary fermion contraction supplies the return amplitude. It is the projection onto the unique invariant line of $\bar\tau\otimes\tau$ that lets this return occur in exactly one channel. In a one-dimensional representation the orthogonal channel needed in (16) does not exist.

## 2. Scope

The annihilator matching the shell creator is put into (14). Irreducibility makes the contraction coefficient a function of the selected charge. Only the identity seam is used. Neither noncommuting twists nor propagation through other fluxes enter (16). The calculation does not generate an interaction among free modes.

The [controls C1–3](../../reviews/reconstruction/branching-return/channels-opus.md#proposed-additions), with their [separate check](../../reviews/reconstruction/branching-return/channels-author.md), set limits on this interpretation. Neutral letters with two trivial flavours reproduce the same number at $p=2$. A tensor factor on which all represented charges cost zero reproduces (17), at the price of an infinitely degenerate vacuum. The simple joint ground, gap and positive nonidentity seam offsets of PR150.2 independently exclude such a cost-free factor here. Formula (16) alone tests neither that exclusion nor the intrinsic origin of the flavour indices.

Keep the Fourier letters built at $L_0$ fixed. The empty-shell insertions at every $L\ge L_0+1$ then have no effect on (15), by C3. More generally, for fixed bounded sources, fixed probes and fixed positive total aspect, the change in the word from those insertions tends to zero in trace norm. Rebuilding (14) at each $L$ instead gives $p e^{-8\pi Lt+4\pi b}$ by (16), which vanishes for fixed positive $t,b$ along compatible integer intervals. This is a measurement at one chosen cutoff.
