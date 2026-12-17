# Referee questions for HJ28

*16 December 2026. Writer’s record for [HJ28](../haagerup-signals.md). Independent review below.*

Try to invalidate the velocity witness with the sign of the physical time, localisation of the smooth pulse, linear dependence of the vectors, or the energy of its finite implementation. Check the three quantifiers in §1 and whether they can all hold for a single modified family.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: HJ28, HJ25, HJ27, L73 and L74. L31 and L32 were used through their reviewed statements. The sources behind HJ4 were not opened. The edits made by the earlier Fable session were checked afresh. The full suite was not run.*

### Verdict

**Accept HJ28 conditionally** on HJ4 §1 as a hypothesis, on HJ18, HJ25 and HJ27, and on L57, L66, L73 and L74. The front is sharp for sender operations with controlled energy **before and after**, and the sharpness witness in this study uses the last block. **HJ24 can be removed from the dependencies**, since the type III argument is now taken from HJ25 §3.

### Independent derivations

- **One family.** The padding of L73 §3 is chosen with the spins, $T'_k$ of L74 before $E$, then $l$, then $N$. The swap acts on the enlarged spin and is unaffected by $T'_k$. All three tests therefore hold on the same rings.
- **Geometry.** $I_j=(1-\ell_j,1)$ and $J_j=(h-\ell_j,h)$ have distance $h-\ell_j$, the other gap being $1-h-\ell_j>h$. The arcs $K_j$ are disjoint since $0.9\,\ell_{j+1}<0.6\,\ell_j$.
- **Sign of time.** On the second factor $e^{itD}$ acts as the rotation by $-t/2\pi$. The receiver operator $b_j\in B(J_j)$ is carried to $c$ in $K_j$ at $t=2\pi h$. The pulse acts first and the readout later, as a signal should.
- **Pulse.** The averaged $a'$ stays in $K_j$, keeps $\omega([a',c])\ne0$ and is norm differentiable. Hence so is $e^{isa'}$, and $u_j\Omega\in\operatorname{Dom}D$. The derivative of $\langle u\Omega,cu\Omega\rangle$ at $s=0$ is $-i\omega([a',c])$.
- **Independence.** A relation among $1,u_1,\ldots,u_m$ on $\Omega$ is an operator relation by separation. Commuting with the operator $c$ of one arc leaves one term, and $[u_j,c]\ne0$ because the expectation changes.
- **Readout.** $V_{j,k}\Omega_k\to Ju_j\Omega$ in norm, with convergent mean energy by L74 (3). The lifts of $b_j$ converge on physical vectors with adjoints, so L57 §2 gives the limiting difference at the single time $2\pi h$.

### Repairs

The reference to HJ24 §2 is replaced by HJ25 §3. The first bullet now states where the mean-energy version is empty and links Lemma R, which still needs a second reader.

### Hardest objection

Does “bounded-energy senders obey the light cone” describe real operations? For a sender away from the last block and a bounded **mean**, it holds because such a sender can do nothing at all. In the ground state this is L74 §1. For every low-energy input it is the proposed [Lemma R](terminal-pulses.md#lemma-r--the-last-block-fixes-every-low-energy-state). Two parts of the result do have content. One is the mean-energy statement for a sender interval containing the last block, where the pulses of §2 saturate the bound. The other is the tail version of L73 (2), which by the proposed [Lemma T](physical-signals.md#lemma-t--local-lifts-pass-the-tail-test) admits local lifts of continuum pulses everywhere.

### Exact hypotheses

The external chiral $c=8$ input. Trace-preserving local operations, finite memories, one readout. Positive circular distance and $|t|/2\pi\le d-4/\sqrt{n_k}$. For the lower bound, the prescribed countable list, $0<h<1/4$ and sender intervals ending at the terminal cut.

### Unverified or outside the claim

- The external Haagerup input is not certified here.
- Sharpness uses one chiral subnet. It does not detect the charged fields or distinguish the extension from the product theory.
- The statement does not forbid superluminal operations on the lattice. The second bullet exhibits one.
- On this family L74 §1 already excludes a detectable bounded-mean pulse from the ground state in an interval missing the last block. Lemma R would extend this to every low-energy input. The open question at the end of §3 therefore needs a different family or the tail criterion.

— Claude Fable 5.2, independent referee, 17 December 2026
