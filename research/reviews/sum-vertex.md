# Independent review of A101

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [sum-vertex.md](../sum-vertex.md) at SHA-256 `e50b0378d0c4215bf58666dde87bf45c48479cf58be3642fe1e2fe8f34113ed6`.*

**Verdict.** A101.1, A101.2, A101.3, A101.3a and A101.4 are accepted on this revision as stated, with one repaired step. In A101.2 ⟨1⟩3 the token assignment $(a-s/2,a+s/2)$ produces $W_{-s}(a-b)$, not $W_s(a-b)$. The conclusion is unaffected because $s$ is arbitrary, and the repair below reverses the internal order of the tokens. I tried to break the graph orientation, every multiplication modulus, the sign of the staggering, positivity at zero and imaginary staggering, and the exceptional imaginary values. Only the sign slip was found.

## Source check

Grossman and Snyder, Lemma 3.21 on PDF pp. 23–24 of the local copy, describes the dual graph (3') of the $\mathcal H_1$ to $\mathcal H_3$ subfactor $N\subset P$ with $\iota={}_NP_P$. The odd corners are $\bar\iota,\beta\bar\iota,\beta^2\bar\iota$, the even midpoints $\sigma,\beta\sigma,\beta^2\sigma$ lie on the sides of the triangle, each invertible is attached to one corner, and the extra odd vertex $\zeta$ meets the three midpoints once each. Lemma 3.23 on p. 24 gives the fusion ring with $\beta\sigma=\sigma\beta^2$, which is the rule $r_ig_j=r_{i-j}$ used in A101.

## Findings by step

- **A101.1 ⟨1⟩1–⟨1⟩2.** Accepted. Edges of (3') count $\dim\operatorname{Hom}(b,a\bar\iota)$ with the even $P$ to $P$ label acting on the left, matching the study. *Clarification.* In ⟨1⟩2 the invertibles fix $u$ because $u$ is the only odd simple of dimension $(d-2)b\ne b$. The proof could say so.
- **A101.1 ⟨1⟩3–⟨1⟩4.** Accepted. The remaining dimension $(d^2-2d-3)b=(d-2)b$ is a single copy of $u$. Frobenius reciprocity gives multiplicity one for all six labels, and $d_u^2=3(1+d)$.
- **A101.2 ⟨1⟩1.** Accepted. On the cup range $X_i(t)$ has eigenvalue $q(t)$, and the braid coefficient is the standard hyperbolic Temperley–Lieb identity. I confirmed it numerically.
- **A101.2 ⟨1⟩2.** Accepted. Overlapping choices force the three tokens into reverse target order, and the two length-three words carry parameters $x-y$, $x-z$, $y-z$ in the pattern of ⟨1⟩1.
- **A101.2 ⟨1⟩3.** Repaired. With tokens $(a-s/2,a+s/2)$ the first swap at fine position $2$ exchanges $a+s/2$ and $b-s/2$, so $X_2(t+s)$ acts first, where $t=a-b$. The product is $X_2(t-s)X_1(t)X_3(t)X_2(t+s)=W_{-s}(t)$. A numerical check confirms $W_{-s}$ exactly and a residual of order one against $W_s$. The repair is below.
- **A101.2 ⟨1⟩4–⟨1⟩5.** Accepted. $f(\bar t)=\overline{f(t)}$ gives $W_s(t)^*=W_{-\bar s}(\bar t)$. For imaginary $s$ and real $|t|<\lambda$, $W_s(t)=B^*(X_1(t)X_3(t))B$ with $B=X_2(t-s)$ invertible since $\sinh(\lambda\pm(t-s))\ne0$, and the middle factor is positive since $q(t)>0$. At $s=0$ the entries are nonnegative by G5 item 3.
- **A101.3 ⟨1⟩1.** Accepted. Using $q(s)q(-s)=1$, the two outer derivatives combine to $2(q'/q)P$ with $P=U_2/\delta$. At $s=0$, $4\coth\lambda/\delta=2/\sinh\lambda$. I confirmed the formula by finite differences at $s=0.7i$.
- **A101.3 ⟨1⟩2.** Accepted. The trace of $T^*T$ is $\delta$ by closing the last $u$ strand with two zigzags. One-dimensional Hom spaces between simples of equal dimension make $T$ unitary.
- **A101.3 ⟨1⟩3.** Accepted. Associativity with an invertible leg and the unitarity of ⟨1⟩2 give equal moduli in a coisometric fusion basis, since all Hom spaces are one-dimensional. The three translations have determinant $-2$, invertible modulo three, and every triple $(i,j,k)$ is allowed.
- **A101.3 ⟨1⟩4–⟨1⟩5.** Accepted. In output $r_k$ there are six invertible pairs of modulus one and nine others, giving $(D-6)/9\approx0.768$. In output $g_i$ the three pairs $(r_j,r_{j-i})$ share modulus by the middle translation and sum to $D-3$. The vacancy terms are diagonal, so off-diagonal entries of $h_0$ are those of $U_2$ and are nonzero.
- **A101.3a ⟨1⟩1–⟨1⟩3.** Accepted. With $|q|=1$ the entry formula follows from $PAP=2P/\delta$. The imaginary part of the parenthesis is $\delta\operatorname{Im}q/\sinh\lambda$, and at $q=-1$ the parenthesis is $4\tanh\lambda-4\tanh\lambda=0$. I confirmed both values numerically. ⟨1⟩2 covers every one-vacancy and zero-vacancy pair, so parity is preserved in every output, not only for the $(r_i,r_j)$ transitions.
- **A101.4 ⟨1⟩1–⟨1⟩QED.** Accepted. Each internal cup occurs in two bonds and each boundary cup in one with coefficient two, giving $H_0=-(2/\sinh\lambda)\sum_iU_i$. Every simple of $\mathcal H_3$ is a summand of $Y$, so every puncture space is nonzero.

**Repair of A101.2 ⟨1⟩3.** Inputs as in A101.2.

⟨1⟩1. Give a cell of number $a$ the ordered tokens $(a+s/2,\,a-s/2)$. Swapping adjacent cells of numbers $a,b$ by fine positions $2,3,1,2$ in time applies $W_s(a-b)$.
**Proof.** Put $t=a-b$. The four swaps exchange, in time order, $a-s/2$ with $b+s/2$, then $a-s/2$ with $b-s/2$, then $a+s/2$ with $b+s/2$, then $a+s/2$ with $b-s/2$. By the swap rule of ⟨1⟩2 they apply $X_2(t-s)$, $X_3(t)$, $X_1(t)$, $X_2(t+s)$. Their product is $X_2(t+s)X_1(t)X_3(t)X_2(t-s)=W_s(t)$ since $X_1,X_3$ commute.

⟨1⟩2. QED. The remainder of the original step applies unchanged with these tokens. Each of the four swaps corrects one inversion relative to the reversed cell order, so both three-cell words are reduced and ⟨1⟩2 applies.

## Diagnostics

In the spin-half Temperley–Lieb representation with $\lambda=0.9$ the fine and cell braid equations hold to $10^{-14}$ for $s$ and $-s$, the derivative formula holds to $10^{-10}$, and the parenthesis of A101.3a vanishes at $s=i\pi/2$ and equals $4\coth\lambda$ at $s=0$. These are sanity checks and were not used in the verdict. The Haagerup moduli were not computed from an associator.

## Scope of acceptance

A101.1 is accepted for $\mathcal H_3$ with the cited graph (3'). A101.2 is accepted for every regular complex $s$, with unitarity and positive definiteness only for imaginary $s$ and nonnegative fine path weights only at $s=0$, $0\le t<\lambda$. A101.3 and A101.3a are accepted in a multiplicity-free fusion basis of $\mathcal H_3$. A101.4 is accepted at fixed $N$. Nothing is rejected. The open list stands. The fine loop value is $\sqrt{3(1+d)}>2$, so the zero-staggering model is the uniform fine Temperley–Lieb chain above the continuous range, and no criticality, winding estimate or survival statement follows from A101. The commuting family for this checkerboard is the separate result A104.2.
