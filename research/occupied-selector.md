# Can one trip around an occupied ring check its charge?

*18 December 2026. L91, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** The ring of [L7](annular-selector.md) is a workspace for the test. Can a local Hamiltonian check the charge while keeping *every* original state of an occupied ring?

**Idea.** To write a clean answer [L90](coherent-loops.md) amplifies the return amplitude. To check a guess we can leave most of the probe unrecombined. Penalise just the returns giving a forbidden answer. A nonzero amplitude suffices. This takes one traversal.

## 1. A local history

**Inputs.** Use [A1](annulus-lattice.md) and L90 §1. The ordered active word is $X=Y_1\cdots Y_N$, $N\ge3$, from a fixed finite alphabet in a unitary fusion category $\mathcal C$. The simple puncture $z\in Z(\mathcal C)$ is unknown. Put $K=K_z(X)$. Use one marked block before block 1, finite auxiliary summands and $0<\delta\le1$. Let $\mathcal S$ be any subset of the simple labels to retain. Alternatively replicate an ordinary guess $q$ by orthogonal copies of each letter, using $\mathcal S=\{q\}$ in that copy. Write $d_{\max}=\max_z d_z$.

**Output L91.1.** There is a positive nearest-neighbour selector $S_N$ whose terms are independent of $z$, of uniformly bounded norm with a bounded number per bond. There is one legal path of $N+1$ layouts per allowed guess, or just one without guesses. On it the form is
$$
 \|u_1-\delta W_1 u_0\|^2+
 \sum_{t=2}^{N}\|u_t-W_tu_{t-1}\|^2+
 \|\Pi_{\mathcal S}u_N\|^2,\qquad
 \Pi_{\mathcal S}=\sum_{q\notin\mathcal S}J_qJ_q^*.                     \tag{1}
$$
Here $u_0\in K$, $W_1$ is isometric and $W_t$ is unitary for $2\le t\le N$ between the respective layouts. The $J_q$ are isometries from $K$ with orthogonal images in the last layout. Put $T_0=1$, $T_t=W_t\cdots W_1$. Then
$$
                 J_q^* T_N=\frac{\delta_{qz}}{d_z}\,1_K.               \tag{2}
$$
The legal paths reduce $S_N$. The bound on their orthogonal complement is one.

**⟨1⟩1.** A nearest-neighbour grammar gives exactly the words
$$
            M_0 D^N,\qquad M E^{t-1} H D^{N-t}\quad(1\le t\le N).     \tag{3}
$$
At site $i$ the distinct letters $D,E$ are copies of $Y_i$. The head $H$ contains $\mathfrak B=\bigoplus_p B_p$ just before $Y_i$ if $i<N$ and just after $Y_N$ if $i=N$. The mark has $M_0=1$ and $M=\mathfrak A=\bigoplus_p A_p$. The mark and head carry the full product of sums. No remote constraint on their probe labels is imposed.

**Proof.** Allow the ordinary pairs $DD,EE,EH,HD$. Require $D$ at both ends for $M_0$, and first letter $E$ or $H$ and last letter $D$ or $H$ for $M$. A head separates a constant $E$ trail from a constant $D$ trail, and no second head is possible. Without a head the trail is constant, forcing $M_0$. With guesses require equal guesses on each bond. Unit penalties for forbidden pairs and unused single-block summands commute by A1, so any other word costs at least one.

**⟨1⟩2.** There are adjacent transitions and a last-bond projection giving (1).

> **⟨2⟩1.** For $M_0D\to MH$ use $\delta W_1=\delta I$, where
> $$
>          I=\sum_p (d_p/\mathcal D) I_p .
> $$
> On $HD\to EH$ transport $\mathfrak B$ to the right by the half-braiding of $\bigoplus_p\bar p$. On the last hop pass through $Y_{N-1}Y_N$ together. These give $T_N=VI$.
>
> **Proof.** The preparation is the isometry of L90.2 step 1 with just flag zero. Its image has matching probe labels. Hops are unitary on the full product of sums, and their product on matched labels is $V$ of L90 by multiplicativity. They use no data from the mark.
>
> **⟨2⟩2.** On $HM$ at the wrapped end take $J_q=\sum_p C_{qp}J_p^{\rm pair}$, with $J_p^{\rm pair}$ the individual pair insertions of L90 §1 (1). These maps from the active space are mutually orthogonal isometries and satisfy (2).
>
> **Proof.** Use the flag-zero identity in L90.2 step 1, or substitute L90.1 (2) and use row orthogonality of $C$. Before bending at the seam these are adjacent cup insertions after $Y_N$, by L90.2 step 3. Thus each range projection is local on $HM$, extended by zero on the unmatched label spaces.
>
> **⟨2⟩QED.** For a transition with local map $D'$ use the square of the row $(-D',1)$ on its two letter pairs, zero otherwise. Both directions preserve legality since a legal occurrence of either pair determines the clock position of the move in (3). Each square has norm at most two. The final projection of ⟨2⟩2 acts only on the last legal reading within (3).

**⟨1⟩QED.** Add the penalties of step 1 and the terms of step 2. Legal paths reduce the sum and positivity preserves the illegal-word lower bound.

## 2. Kernel and gap

**Inputs.** Use §1 with or without replicated guesses.

**Output L91.2.** On a path retaining $z$ the kernel is the image of the isometry
$$
       W_z k=\frac{(k,\delta T_1 k,\ldots,\delta T_N k)}
                            {\sqrt{1+N\delta^2}},\qquad k\in K .         \tag{4}
$$
For $z\notin\mathcal S$ that path has zero kernel. In particular with replicated guesses only $q=z$ contributes. In either version
$$
 S_N\ \ge\ g_N(1-P_{\ker S_N}),\qquad
 g_N=\frac{\delta^2}{(1+d_{\max})^2(N+1)^2}.                            \tag{5}
$$
The squared distance from $W_z k$ to the corresponding idle vector for unit $k$ is $2-2/\sqrt{1+N\delta^2}$. At $\delta=1$ when an accepted path has $K\ne0$, the first positive energy is at most $2-2\cos(\pi/(N+1))$.

**⟨1⟩1.** If the energy in (1) is $\mathcal E$, then
$$
       \|u_t-\delta T_tu_0\|\le\sqrt{t\mathcal E}\quad (1\le t\le N).
$$

**Proof.** Telescope with the intermediate unitaries and apply Cauchy–Schwarz. This gives (4) on a retained path because $\Pi_{\mathcal S}T_N=0$ by (2). The bound summed in square gives distance squared to this kernel at most $(N+1)^2\mathcal E$ by comparing with the history of the same initial value.

**⟨1⟩2.** On a rejected path $\delta\|u_0\|/d_z\le\sqrt{(N+1)\mathcal E}$.

**Proof.** By (2) the left side equals $\|\Pi_{\mathcal S}\delta T_Nu_0\|$. Apply the terminal projection to the telescope of step 1, include the terminal error and use Cauchy–Schwarz for all $N+1$ summands. Step 1 now bounds every $\|u_t\|$, including $t=0$, by $(1+d_{\max})\sqrt{(N+1)\mathcal E}/\delta$. Summing squares proves the rejected bound and zero kernel.

**⟨1⟩3.** For $\delta=1$ a retained path contains the free path Laplacian on $N+1$ vertices for each active vector.

**Proof.** For a unit vector $k\in K$ use $u_t=a_tT_tk$. The terminal projection kills the last vector and the form on these vectors is $\sum_{t=1}^N|a_t-a_{t-1}|^2$. The coefficients $a_t=\cos(\pi(t+1/2)/(N+1))$ have sum zero and give the claimed Rayleigh quotient by the cosine addition identity, including at the two free ends. This trial vector is orthogonal to the whole kernel by (4).

**⟨1⟩QED.** Combine steps 1–3 with the illegal-word bound. Orthogonality of the readings and isometry of the $T_t$ give the normalisation and distance.

**Scope.** The selector has a marked block and finite extra letters. The embedding into powers of a generating site with vacancy and unbounded unit multiplicity is the one in [L7 §2](annular-selector.md). A replicated guess can reveal the charge on any block. One fixed subset requires no guesses and has a common idle word. The unweighted clock has an inverse-square gap despite the one traversal. This scale concerns the selector alone, before rescaling its couplings.
