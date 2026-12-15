# Review of the construction in `research/variable-bank.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied W42 and W43 as a brief. The referee tried to break each claim, proved what survived and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W19′](../fermi-width.md), [W30](../hopping-gap.md) with its review and the setting of [W31](../dimer-spectrum.md). Nothing in `archive/` was used. Only the first part of W43 is in scope. The index correction and the circuit layers belong to another study.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim of the brief | Verdict |
|---|---|
| $Q_\alpha$ unitary at every twist $0<\alpha\le1$, for every $N=4a<M=4b$ | **Correct.** Permuted direct sum of $1\times1$ and $2\times2$ unitary blocks. |
| Mixing columns disjoint, interior details fill the gap | **Correct.** In fact $h<\min(a,D)/4$, stronger than the brief's $h<\min(a,D)$. |
| Edge phase matches the interior constant $1$ at both ends | **Correct.** $e^{i\pi s_D}\cdot(-1)=1$ for either sign of $s_D$. |
| Filled to filled and vacant to vacant in each run | **Correct** at every $\alpha$. |
| Flat dilation for $\lvert j_F\rvert<3a/4$ with coefficient $1$ | **Correct**, in fact for $\lvert j_F\rvert\le a-h$. Runs meet at $k=\pm\pi/2$ with equal phase. |
| Contraction factor $(a/b)(a+h)/(a-h)<1$ | **Correct.** It equals $u(5-u)/(3+u)$ with $u=a/b$, below $1$ for $u<1$ and tending to $1$ as $u\to1$. |
| $c_R/c_{NS}=+1$ exactly with symmetric $g$ | **Correct** for every $D\ge1$. The brief's ledger is incomplete, see below. |
| Uniform kernel decay on the line, no common denominator | **Correct**, as $\exp(-c\lvert y-z\rvert^{1/s_0})$ with constants depending only on $s_0,\delta,C_r$. |
| Physical layout within $O(1)$ of $Mx/N$ and $O_\delta(1)$ of $Mu/2D$ | **Correct** with explicit offsets. |

## What was rederived

- *Grids.* For each $\alpha$ the windows $(-a,a]$, $(-b,b]$ and $[-D+h,D+h)$ contain exactly $2a$, $2b$ and $2D$ points of $\mathbb Z+\alpha$. No class is counted twice and none is missed, on the integer and the half-integer grid alike.
- *Signs of $q$ and $\gamma$.* With $e^n_j(y)=n^{-1/2}e^{2\pi ijy/n}$ and $\eta=e^{2\pi i\alpha}$, the W31 relation $s_\gamma u_\kappa=e^{-i\kappa}u_\kappa$ iff $e^{i\kappa n}=\gamma^{-1}$ gives $\gamma=\bar\eta$. W11 and W30 use the opposite exponent, so their momenta are the negatives of these.
- *References.* W31's $\Omega^-_n=\Gamma(h^{\rm shift})\Omega^+_n$ is the increasing wedge over $j\in(-n/4,n/4]\cap\mathbb Z$, because $h^{\rm shift}e^n_j=e^n_{j+1/2}$ on $0,\dots,n-1$. The upper zero mode $j=a$ is routed to $b$ and the lower zero mode $j=3a$ in run $1$ to $3b$, which is vacant.
- *Phase.* The detail determinant in the window $(-D,D]$ is $e^{i\pi(\alpha-D)(2D-1)}\det V_{2D}$, so its ratio between the two twists is $e^{-i\pi(2D-1)/2}=i(-1)^D$ after conjugation, as the brief says. The column permutation has sign $(-1)^m$ with $m$ the number of grid points in $(0,h)$. The blocks contribute $e^{i\pi s_D(m+[\alpha=1]/2)}$. The product $(-1)^me^{i\pi s_Dm}$ is $1$ because $s_D=\pm1$. The result $c_1/c_{1/2}=(-1)^De^{i\pi(1+s_D)/2}=1$ holds for all $D$.
- *Kernel.* Over all twists the coarse amplitudes assemble into two windows $W_\pm$ on the real line, with $W_-(j)=W_+(j+2a)$ and $W_+^2+W_-^2=1$ on the circle. The detail amplitudes assemble into one window $V$ whose output index equals the detail index after a shift of the detail index by $2D$, which changes no plane wave on integer sites. All three windows are products of two rescaled transitions with disjoint supports.
- *Gevrey bound.* The six derivative profiles $\Phi',\Psi',E',E_2'$ with $s_D=\pm1$ lie in the class of W19′ §3.1 by its product and analytic-function rules, and W19′ §3.4 converts this into the stretched exponential bound on their Fourier transforms. The rescaling enters only through $h/M=u(1-u)/16$.
- *Layout.* Merging with ties retained first gives cells $c_i=i+\lceil Di/a\rceil$ and $c'_l=l+\lfloor al/D\rfloor+1$, a bijection onto the $b$ cells of a period. The offsets are $c_i-bi/a\in[0,1)$ and $c'_l-bl/D\in(0,1]$.

## Flaws and corrections to the brief

- *Phase ledger.* The brief compares with a sharp step and tracks the detail determinant and $\sum g$. It omits the sign of the column permutation and the count of positive mixing columns. These two omissions cancel each other exactly, since $e^{i\pi m(1+s_D)}=1$. So the stated answer is right, but not for the stated reason, and no condition on the position of $h$ relative to the grid is needed.
- *Asymptotic step.* The earlier claim that $\sum g$ changes by $\frac12+O(h^{-\infty})$ is superseded. With $g(-j)=1-g(j)$ the sums are exactly $a$ and $a+\frac12$, and nothing is approximate.
- *Typo.* The brief's real-space variable for retained columns should read $y/M-x/N$, not $x/M-y/N$.
- *Run $1$ routing.* In run $1$ the routed images are $j+D$ on $(a,2a-h]$ and $(j-N)-D$ modulo $M$ on $[2a+h,3a]$. The study states this explicitly. A first draft of the routing proof had the wrong branch in run $1$, and the referee corrected it before writing.
- *Constants.* Uniformity is genuine but the onset of decay is at about $16/u(1-u)$ sites, roughly $64$ at ratio two, times the Gevrey constant. Any later choice of block length must exceed this by a fixed factor.
- *Gevrey range.* The bound holds for every $s_0>1$. The restriction $s_0<2$ only matters if blocks of length $(\log N)^2$ are to give superpolynomial errors, which is the second part of W43.

## Attempts to break it

- *Grid points at $\pm h$.* Both endpoint conventions give the same vector, since $t\in\{0,\pi/2\}$ there and the edge phase is $1$. Tested at $(4,8),(8,16),(2,4),(6,12)$.
- *Small sizes.* At $a=1,b=2$ one has $h=\frac18$, so the only mixing column is $j=0$ on the periodic grid. The construction and the phase identity hold unchanged.
- *Wrong $s_D$ or asymmetric cutoff.* Taking $s_D=+1$ for even $D$ gave $c_1/c_{1/2}=-1$ at $(7,9)$. Shifting the cutoff to $G(x-0.3)$ gave phases $e^{0.40\pi i}$ and $e^{0.11\pi i}$. Both hypotheses are needed.
- *Coprime sizes.* At $(29,47)$ and $(101,208)$ the minimal period is the whole ring. The kernel bound uses only $x/N-y/M$ and $h/M$, so no arithmetic enters, and the numerical decay was the same as at $(1,2)$.
- *Ratio near $1$ or large.* The factor $\rho(u)$ tends to $1$ and $u(1-u)\to0$. Uniformity fails there as expected, and the study excludes it.
- *Physical order of filled details.* A filled pair is an even element, so its position among coarse slots costs no sign. Reversing the two slots of one pair would cost $-1$, and the layout keeps them in order.

## Diagnostics, not proofs

The checks listed in the study were run in double precision with $s_0=\frac32$. They include unitarity at four twists, the phase identity at thirteen size pairs, agreement of the closed formula for $c_\alpha$, a ring of six periods assembled from the fibres against the line kernel, and the decay profile to $800$ sites. The scripts are not committed.

## Not checked

- Any categorical lift, the dimer words of W20 and W27, and the gate lift of W18 at the seam.
- The index of $Q$, the shift on vacant details and any circuit approximation. These are the second part of W43.
- W44, composition of different routes and any comparison across scales.
- Optimal constants, and whether a larger $h$ would shorten the onset of decay.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W42, W43 first part | For every $N=4a<M=4b$ and every twist, an explicit one-body unitary from coarse plus $2D$ filled and $2D$ vacant details to the fine ring maps fills to fills, routes every mode with $\lvert j_F\rvert\le a-h$ to the same Fermi label with coefficient $1$, and gives the Neveu–Schwarz and Ramond references the same phase. Integrated over twists it is a unitary on $\ell^2(\mathbb Z)$ with entries bounded by $C\exp(-c\lvert y-z\rvert^{1/s_0})$, uniformly for $1+\delta\le M/N\le C_r$. | Free one-body bank, symmetric Gevrey cutoff with $s_0>1$, $s_D=(-1)^{D+1}$, fixed layout by merging. No index, circuit, categorical lift or dynamics. | W19′, W31 | proposed | [study](../variable-bank.md), this review |

---

# Second reading of W42 and the first part of W43

*Referee Sonnet 5.5, 15 December 2026, a different model from the author. Read were AGENTS, the README, the overview, the register, W19′ §3, W31 in full, W32 and W32′ in full, W20, W23, the part of W35 that W44 uses and the live files [variable-bank](../variable-bank.md), [variable-circuit](../variable-circuit.md) and [variable-tower](../variable-tower.md). Nothing in `archive/` was used, nothing was delegated, staged or committed, and only the four permitted files were edited. The scripts are scratch and uncommitted. They were written afresh from the definitions in the study and not from the first reader's checks.*

## Verdict

**No error remains in the statements of W42 and the first part of W43 for the stated range.** One proof step was incomplete and is repaired in the study. Everything else was rederived by hand or reproduced numerically. The qualifications are listed at the end and are not cosmetic. Whether a second reading by a model that is also a Claude model suffices for acceptance under AGENTS is for the register and not for this note.

| Item | Verdict |
|---|---|
| W42 item 1, unitarity and block structure | **Correct.** The five index sets partition $(-b,b]$ at every $\alpha$, endpoints included. |
| W42 item 2, fills | **Correct.** |
| W42 item 3, routing and contraction | **Correct.** Run 1 branch checked by hand and numerically. $\rho(u)$ is a true upper bound, not sharp. |
| W42 item 4, one phase | **Correct for every $D\ge1$.** Proof had one omitted inversion count, now added. |
| W42 item 5, physical order | **Correct.** |
| W43 item 1 | **Correct** with the coordinate of each projection now stated. |
| W43 item 2, kernel | **Correct.** Reproduced against the fibre integral. |
| W43 item 3, decay | **Correct.** Constants follow from the stated norm, nothing depends on $\gcd(a,b)$. |

## What was rederived and reproduced

- *Bank and phase.* An independent implementation of (B1) to (B3) with a Gevrey cutoff at $s_0=\frac32$ was unitary to $5\cdot10^{-13}$ at $\alpha=\frac12,1$ and $0.31$ for all $271$ pairs with $1\le a\le12$ and $a<b<\min(5a+3,40)$. It included $b=2a$, where $h$ lands on the grid, and $D$ odd and even. The wedge $\Omega_N\wedge\Delta$ went into the span of $\Omega_M$ to $10^{-12}$, $|c_\alpha|=1$, $c_1/c_{1/2}=1$ and the closed formula for $c_\alpha$ held, all to $5\cdot10^{-13}$. The phase was computed as a plain determinant in the order of item 4. Extreme ratios gave the same, namely $(1,10),(1,50),(2,101),(3,200)$ and the ratios near one $(50,51),(60,61),(100,101)$.
- *Both hypotheses are used.* With the wrong sign $s_D=(-1)^D$ the ratio was $-1$ at every size tried. A cutoff shifted by an absolute $0.3$ in $j$ gave ratios $\pm i$ at the small sizes and other phases at $(11,19)$ and $(5,12)$. These are not the first reader's numbers, since the shift convention differs, and they agree only in that the symmetry is needed.
- *Coordinates and branch cut.* Run $1$ routes $j\in(a,2a-h]$ to $j+D$ and $j\in[2a+h,3a]$ to $(j-N)-D$ modulo $M$. In Fermi coordinates the zero mode $j=a$ goes to $b$ and $j=3a$ goes to $3b$. The coefficient of every mode with $|j_F|<3a/4$ has modulus $1$, checked at $\alpha=\frac12,1,0.37$ for eight size pairs. The contraction, measured on all components of all coarse modes, was at most $0.51,0.78,0.43,0.98,0.65,0.75,0.50,0.67$ at $(5,12),(7,9),(30,90),(50,51),(11,19),(3,4),(1,2),(2,3)$, against $\rho(u)=0.56,0.87,0.47,0.99,0.72,0.85,0.64,0.79$.
- *Kernel.* The three line formulas of W43 item 2 were compared with $\int_0^1e^{2\pi i\alpha(m'-m)}(Q_\alpha)_{\bar y\bar x}\,d\alpha$ at random $x,y$, both coarse and both detail streams, at $(1,2),(3,4),(7,9),(5,12)$. The largest difference was $5\cdot10^{-14}$. This fixes the signs, the factor $(-1)^{\delta y}$, the relabelling of the detail index by $-2D$ and the support of the three windows. The proof that each is a product of two transitions is right because $2h<2a$ and $2h<2D$.
- *Decay and gcd.* The envelope of the kernel at distances $50,100,200,400$ is the same to three digits for $(1,2),(4,8),(6,12)$, as it must be, since only $u$ and $h/M$ enter. Coprime pairs $(5,11),(5,12),(7,9)$ decay alike. The constants of the Fourier lemma follow from the norm of W19′ §3.1. With $|f^{(n)}|\le|f|_R(n!)^{s_0}R^{-n}$ one gets $2|f|_R(n!)^{s_0}(2\pi R|\eta|)^{-n}$ and then $\kappa=\frac{s_0}e(2\pi R)^{1/s_0}$.
- *Layout.* In exact rationals for $1\le a<70$ and $a<b\le4a+3$, the merge has prefix discrepancy in $(-0.972,0.857)$, hence in $(-2,1)$, the cells are $c_i=i+\lceil Di/a\rceil$ and $c'_l=l+\lfloor al/D\rfloor+1$, the cells are a bijection and group $0$ is retained. The offsets used in the decay proof follow.
- *Physical order.* Filled slots $4c'_l+r$ and vacant $4c'_l+2+r$ for $r=0,1$ give an adjacent even pair, so no sign arises.

## The repair

In W42 item 4 the sign of the column permutation was computed from the detail columns alone. The coarse columns from $h+D$ upward precede all $2D$ detail columns and map above all detail rows, which adds $2D$ inversions for each of them. This is even, so $\operatorname{sgn}\pi=(-1)^m$ stands, and the study now says so. The determinant computed numerically agrees with the closed formula, which confirms the sign.

## Diagnostic on the index, not a result

On a ring of $L$ periods assembled from the fibres, with $QP_{\le c}Q^*-P_{\le c}$ summed over the half of the ring that holds one cut, the flow was $-1.98,-1.98,-1.93,-1.98,-1.87,-1.85$ at $(1,2),(2,3),(3,4),(2,5),(4,5),(5,6)$ and about $0$ at $(1,3),(3,5),(3,7)$. The winding of $\det Q_\alpha$ over $\alpha\in(0,1]$ was $2$ at the eight pairs tried with $D=1,3,5$ and $0$ at the four with $D=2,4$. So the index appears to be $-2$ for odd $D$ and $0$ for even $D$. Multiplying by $S_V^{2}$ along the vacant slots gave index at most $0.02$ in modulus, left every column off $V$ unchanged and kept unitarity. No proof is claimed. The consequence is that the circuit approximation of W43 is to the corrected unitary and cannot be to $Q$ for odd $D$. W44 input (C) was worded as if it were to $Q^\gamma$ and is repaired in its review.

A side remark on the second part of W43, which is outside this note. For a gate through the seam, $s_\gamma^k(q\oplus1)s_\gamma^{-k}$ equals $\Delta_\gamma q\Delta_\gamma^{-1}$ and is the fibre of the periodic copy at $\bar\gamma$ in the convention $X_\gamma=\sum_j\gamma^jX_{x,y+jM}$. A test at $\gamma=e^{0.7i}$ and an arc of four sites through the seam of a ring of seven agreed to $2\cdot10^{-16}$. W43 item 6 writes $\Delta_\gamma q\Delta_\gamma$ and $\Delta_\gamma^{-1}q\Delta_\gamma$ for this, which agree for $\gamma=\pm1$. Only $\gamma=\pm1$ is used, so nothing downstream changes.

## Qualifications

- *Free one-body statement only.* Nothing categorical, no dimer words and no dynamics were checked here.
- *Numerics.* The cutoff integral was interpolated on $2\cdot10^5$ points, so agreement to $10^{-13}$ is the floor. The exactness of the phase rests on the proof and not on the numbers. Fibres other than $\alpha=\frac12,1$ were checked for unitarity and for the kernel only.
- *Gevrey step.* That $\Phi,\Psi,E,E_2$ and their derivatives lie in the class of W19′ §3.1 follows from its product and analytic rules and was not rechecked beyond reading them. W19′ is registered as reviewed.
- *Constants.* The onset of decay is near $16/u(1-u)$ sites and the constants blow up at both ends of the ratio range. Nothing is claimed there.
- *Scope.* The part of W43 on the index and the two layers was read only at its interface with W44 and is not reviewed here.
