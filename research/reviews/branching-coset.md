# T8 checks and limits

*15 December 2026. Writer’s record for the [open conjecture](../branching-coset.md). No independent review or acceptance is claimed.*

## What was checked

The input uses even depth four. By rigidity and self-duality of $b$, $\dim H_1^{(4)}=\dim\operatorname{End}(b^2)$. The last step is multiplicity-free on contributing blocks. These assumptions allow the two matrix actions of [T4](../tricritical-fib.md) to be read directly from the path spaces. They say nothing about survival at finite energy.

For Fibonacci, $a=b=\tau$ gives the $2$ by $3$ space of T4. For half-$E_8$, [H1](../half-e8.md#2-fusion-ring) gives $x^3=1+3x+3y+t$. The coefficients $N_{ix}^x$ in order $1,x,y,t$ are $1,1,1,0$. This gives the $3$ by $7$ space. The alternate $a=y$ has a repeated final channel. The [site lift](../generator.md) concerns $1\oplus x$.

I checked the charge arithmetic in both orders. With $c_m(k)=(m^2-1)k/(m+k)$ the expression $mR-c_m(R)-\sum_i(1+c_{r_i}(m))$ gives $7/10$ and $22/5$ respectively. This is the same as summing the row charges of the individual blocks and subtracting the diagonal charge. For the proposed weight-two test, the mode-one matrix in column order $11,12,13,22,23,33$ in the second case is
$$
\begin{pmatrix}8&3&3&0&0&0\\0&1&0&12&3&0\\0&0&1&0&3&12\end{pmatrix}.
$$
The two proposed matrices have nullities one and three. This checks only the arithmetic of the candidate singlets.

## What remains open

- Recheck the multiplet calculation in the full chiral current kernel. Identify the interval algebras and show that any extra fields are accounted for.
- Generalise the full-space spectral estimates, periodic-sector exclusion and common-phase argument. In particular the 21-slot case needs its own parity check.
- The continuum references in the study address algebraic cosets and diagonal inclusions. Their use as a lattice target is conjectural.
- The predicted net would be a vacuum product. No claim is made for all categorical inputs, sector recovery, the diagonal full CFT or uniqueness.
