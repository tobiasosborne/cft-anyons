# Review of `research/all-scales.md`

*Referee: Opus 5.5, 14 December 2026. The argument for W15 came from GPT-6.3 Astra as a brief. The referee rederived each step and wrote the study. Consulted: [lift.md](../lift.md) (Lemma B, Lemma C, W7), [generator.md](../generator.md) (K11), [fock.md](../fock.md) (K6, K7). Nothing in `archive/` was used.*

## Verdict

| Item | Verdict |
|---|---|
| W15 (1) positions as ordered minors | **Accepted.** Lemma B on a contiguous block of $2k$ slots, plus a vacancy insertion that preserves order, gives $\Gamma^{\rm ord}(G_{N+1,N})$ with no sign. |
| W15 (2) composition | **Accepted, but it is definitional.** On one fixed chain of single steps, both laws follow from associativity. The content lies in (1), (3) and (4). No rebracketing or change of schedule is claimed. |
| W15 (3) intertwining | **Accepted.** It uses only centrality of the vacancy on $R=Y^{\otimes|R|}$. |
| W15 (4) support | **Accepted with corrections.** The hull does not grow. The explicit constants are $|\ell|\le\min(1,2k/N)$ per boundary and $|S_M(H)|\le2M|H|+k\le4kM/N+k$ for one leaf. |
| W15 (5) details | **Accepted with a correction.** For $N\ge k$ there are *at least* $k$ vanishing moments, not exactly $k$. For $N<k$ there are exactly $N$, and locality is lost. |
| W15 (6) approximation | **Accepted.** |
| W15 (7) Fock limit | **Accepted**, as in W7 (c), with multiplicity spaces $\mathrm{Hom}(z,B^{\otimes p})$. |

Overall: **accepted as a kinematic result on the stated schedule**, with the corrections below already in the study.

## What was checked

- **Schedule arithmetic.** With $N=km+i$ and $2^j\le m<2^{j+1}$, breadth-first left-to-right splitting leaves $2(m-2^j)$ short leaves on the left and $2^{j+1}-m$ long ones, so the leaves number $m$. The first pass stated that every leaf length lies in $(1/(2m),1/m]$. This is wrong, see the third review. The conclusion (1) stands.
- **Step structure.** $V_{N+1}=V_N\oplus\mathbb C d$ holds at every step, including the final one, because $Q_P$ is a change of orthonormal basis of one $2k$-dimensional space. The intermediate steps need no rotation at all: the new slot simply carries $d^P_{i+1}$. The brief's "keep a local orthonormal basis" is satisfied trivially.
- **Block lift.** Lemma B needs a slot interval. $D_N$ consists of the $k$ scaling slots, the $k-1$ old details and the new slot, so it is contiguous precisely because the new slot goes *immediately after* the block. With the slot inserted anywhere else the block would be interleaved, and a shuffle with signs or crossings inside the block would be needed.
- **Crossing.** In the three cases ($A$ left of, right of, or across the insertion point), the case across uses $e_{A_RR'}=(1\otimes e_{R'})(e_{A_R}\otimes1)$ and interchange. Naturality is used only in the passed-over object, as in K7. This is the one-detail case of the shuffle in Lemma C. The brief's label "W10" did not appear in the register at that time, so the study cites Lemma C and K7. W10 is now registered ([anyon-bank.md](../anyon-bank.md)) and its general minors are what $\Gamma^{\rm ord}$ is here. The study does not rely on it.
- **Support induction.** The three positions of the split leaf $P$ relative to $H$ were checked. The partially split leaf behaves as one leaf, because its later details are inserted inside its own run of slots.
- **Taylor bound.** $V_N$ contains the piecewise polynomials of degree $<k$ on the leaves, with $P$ counted unsplit. This needs $N\ge k$. For $N<k$ the study states the separate root bound.
- **Fock limit.** The argument is that of W7 (c), applied to a chain of finite spaces. Well-definedness of $\rho$ is easier than in K7′, since the levels form a chain.
- **Example.** The SymPy computation of $Q$, $G_{5,3}$ and the minors was redone. The study's first draft sent the right leaf to the wrong slots in the example sentence, and this was corrected.
- **Numerics.** A scratch build for $k=1,2,3$ up to $M=20,30,40$ confirmed one-particle support, the count bound, the moment counts and the Taylor bound. It was not committed and is not part of the proof.

## Corrections to the brief

1. *"Compose exactly."* On a fixed schedule this is automatic. The study says so and does not claim independence of the schedule or of bracketing.
2. *Constants.* "$O(k/N)$ per boundary" is $\le\min(1,2k/N)$. "$O(kM/N)$ fine slots" is $\le4kM/N+k$. The additive $k$ comes from one partially split descendant.
3. *Moments.* For $N\ge k$ every vector of $V_M\ominus V_N$ is orthogonal to $\mathbb P_{<k}$, and each basis detail has at least $k$ local vanishing moments. With Alpert's choice some details have more, as $d_1$ does in the example.
4. *Proper arcs.* The setting is the interval $[0,1]$, so "proper-arc support" is read as padding from slot intervals. Nothing about a circle is claimed.
5. *Label order.* $\Gamma^{\rm ord}$ orders particles by slot index, which inside a leaf is the polynomial degree, not position. The continuum identification with $L^2(\Delta_p)$ is the canonical unitary $\Lambda^pL^2\cong L^2(\Delta_p)$. The study states this as a limitation.
6. *Alpert.* The DOI was checked to resolve to SIAM, but the publisher page returned HTTP 403, so no page or theorem is cited. The reference is context only.

## Not checked

- The many-body identities were not tested numerically for any category. They rest on Lemma B and K11 as reviewed.
- Comparison with other schedules, other detail choices, boundary wavelets or periodic versions.
- Any dynamics, vacuum state, hopping operator or energy estimate.

## Second review

*Sonnet 5.5, 14 December 2026, independent of GPT-6.3 Astra and of the first referee. Read AGENTS, the study, this review, [lift.md](../lift.md) (Lemma B, Lemma C) and [W13](../crossing.md). Nothing in `archive/` was used.*

**Verdict.** W15.1–7 stand on the stated schedule and are kinematic. One error was found and repaired in the study, in the proof of (1) only.

- *Error.* The first draft and the first review said that every leaf has length in $(1/(2m),1/m]$. The long leaves have length $2^{-j}\in[1/m,2/m)$, for instance $m=3$ gives lengths $\tfrac14,\tfrac14,\tfrac12$ against $1/m=\tfrac13$. Bound (1) is true and now proved correctly: short leaves are $\ge1/(2m)\ge k/(2N)$, long leaves satisfy $2^{-j}<2k/N$ because $N<k(m+1)\le k2^{j+1}$, and $N<2k$ at $m=1$. Everything downstream (the leaf count $\le2M|H|/k$, the slot count $\le2M|H|+k$, the Taylor bound) uses only (1).
- *Composition.* Rechecked as definitional. $V_{M,N}$ and $\alpha_{M,N}$ are composites along one chain, so $V_{L,M}V_{M,N}=V_{L,N}$ and $\alpha_{L,M}\alpha_{M,N}=\alpha_{L,N}$ hold by associativity. The content is that each composite equals $\Gamma^{\rm ord}(\Phi_M^*\Phi_N)$ and intertwines, which uses $\Phi_{N+1}G_{N+1,N}=\Phi_N$ (a change of basis inside one $2k$-dimensional space at completed splits) and $\Phi_M^*\Phi_M=1$. No independence of schedule or bracketing is claimed.
- *Intertwining.* Rederived: $(1_L\otimes e_R)(1_L\otimes i\otimes1_R)=1\otimes i$ by centrality, then $(T\otimes1)(1\otimes i)=(1\otimes i)T$, then the same identity backwards. $\widehat R_N$ cancels against $\widehat R_N^*$ on the left of $V$.
- *Support.* The three positions of the split leaf $P$ relative to $H$ were redone, including the case $P$ the last leaf of $H$ with $A\subset L$: there $\beta(T)=T_A$ and conjugation by $\widehat R_N$ adds $D_N$, which lies in $A\cup\{\sigma_N\}=S_{N+1}(H)$. Contiguity of $D_N$ needs the new slot immediately after the block of $P$. The slot count $|S_M(H)|\le2M|H|+k$ follows from at most $2M|H|/k$ leaves, each of $k$ slots, plus the $i<k$ extra details of one partial leaf.
- *Other items.* Details are orthogonal to $\mathbb P_{<k}[0,1]\subset V_k\subset V_N$ and are lines added one per step (also at completed splits). The error bound sums leafwise Taylor remainders in $L^2$. The Fock limit is W7(c).
- *Diagnostic.* See the study, §6.
- *Scope kept.* Interval, one fixed schedule, kinematics only. No hopping, no vacuum, no local vacuum statement, no comparison with W9.
- *Not checked.* The many-body identities for any category, other schedules, boundary or periodic versions.
