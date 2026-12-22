# Fresh check of the two repairs to PR125

**Reviewed** the sections headed "Repair by Sol requiring a fresh check" in [spatial.md](spatial.md), for [PR125 §§3 and 6](../../../../reconstruction/rg/spatial.md)  
**SHA-256 of PR125** `5d8e743ba93d729c272f6a9d1b8899090d8fa1fa543bc75685af362f2a0773ab`  
**SHA-256 of the report containing the repairs** `225835dd14a2aab9b1a300a5cfa0fe5eadcd7612eb51868b8d29b6ad6e089481`  
**Repository base** `86b17fbd3c4426ac30833d5b305e6b9648098e28`  
**Reviewer** Claude Opus 5.6 · **Writer of the repairs** GPT-6.2 Sol · **Writer of PR125** GPT-6.3 Astra  
**Date** 22 December 2026

| Repair | Verdict | Exact statement accepted |
|---|---|---|
| S3 heat | CORRECT | (6) with the added term $(e^{s\Delta}-1)Z_n(s)$ for all partitions with $q$ sufficiently large. The printed (6) when $\eta\le1$, in particular for $q\ge A\log n$ with $A$ large. |
| S6b support | CORRECT | A proper product with a proper block of width $w$, followed by a circuit enlarging supports by at most $r$ on either side, misses a nonzero word projection on at most $w+2r$ sites. The fixed-width obstruction then needs $w$ uniformly bounded. |

**S3 ⟨1⟩1.** $D'_m+\Delta=V^*D_nV=E_n$, so interlacing gives $\|S\|_2^2\le Z_n(s)$. For a fine eigenvector $\xi$ of energy $\lambda\le c_3nq$, Jensen on the normalised vector $V^*\xi$ gives $\langle\xi,S\xi\rangle\ge(1-u^2)e^{-s(\lambda+u)/2}$. After multiplication by $e^{-s\lambda/2}$ and summation the overlap is at least $(1-C_su)(Z_n(s)-H)$. Subtracting twice this from $\|R\|_2^2+\|S\|_2^2\le2Z_n(s)$ gives the stated bound after enlarging $C_s$.

**S3 ⟨1⟩2.** Trace Cauchy–Schwarz gives $2Z_n^{1/2}(C_suZ_n+2H)^{1/2}$. For $u>1/4$ the trivial bound $2Z_n\le4\sqrt u\,Z_n$ holds.

**S3 ⟨1⟩3–QED.** $Ve^{-sD'_m}V^*=e^{s\Delta}S^2$. For $0\le\Delta\le\eta\le1$ the extra cost is at most $se^s\eta Z_n(s)$. The factor $\sqrt u=C^{1/2}n^{3/2}e^{-c_4q/2}$ is below the printed $n^3e^{-c_5q}$. The gap in the original QED is real, because $\eta=Cn^2e^{-cq}$ is not bounded for slowly growing $q$. Neither the report nor this check decides whether the printed (6) fails there.

**S6b ⟨1⟩1–QED.** A proper projection has a nonzero complement. Conjugation by the circuit moves it to the enlarged interval and it annihilates the final range. It is nonzero in the unit when the complementary interval contains all simples. The width qualification is necessary. By PR125 (5), products on blocks of length $A\log n$ approximate the fine ground vectors with error tending to zero.

**Signed** Claude Opus 5.6 (`claude-opus-5-6`), 22 December 2026.
