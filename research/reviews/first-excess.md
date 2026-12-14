# Review of `research/first-excess.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of G1 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [probe.md](../probe.md), [field.md](../field.md) and [two-edges.md](../two-edges.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G1 | **Accepted with corrections**, for a unitary rigid C$^*$ tensor category or two shadings of a unitary rigid C$^*$ 2-category with simple units, a simple $u$, standard solutions and the categorical trace. The only hypothesis on lengths is $A_{r-2}=T_{r-2}$. |

## What was checked

- **Cups.** Deleting letters $i,i+1$ of an alternating word leaves the alternating word of length $r-2$ with the same first letter, so every $v_i$ has domain $X_{r-2}$. $v_i^*v_i=1$ and $v_iv_i^*=U_i/d$.
- **Transport.** $U_{i+1}v_i=v_{i+1}$ and $U_{i-1}v_i=v_{i-1}$ follow from one zigzag. With standard solutions there is no scalar. With other normalised solutions a phase appears, which is harmless.
- **Corners.** $v_1b=(1\otimes b)v_1$ by interchange and $1\otimes U_k=U_{k+2}$, so $e_iA_re_j\subset T_r$. No general claim that planar diagrams are cap words is needed.
- **Support.** $p=q(S)S=Sq(S)$ by finite functional calculus, with $q$ allowed a constant term. This needs $T_r$ unital, which the study now states.
- **Centre.** $f_rU_i=U_if_r=0$ makes $f_r$ central and minimal in $T_r$. The orthogonal decomposition of $A_r\ominus T_r$ was checked entry by entry.
- **Expectation.** $pZp\in T_r\cap T_r^\perp$ uses $pWp\in T_r$. The coefficient of $f_r$ in $E(Z^*Z)$ is $\mathrm{Tr}(f_rZ^*Z)/\mathrm{Tr}f_r$ by bimodularity. The bound uses $pZ^*Zp=pZ^*f_rZp$ and $f_rZpZ^*f_r\le f_rZZ^*f_r$.
- **Half-$E_8$.** $n_y=n_t=1$, $m_y=6$, $m_t=1$ give $(12-1)+(2-1)-1=11$. For the probe of H18, $pZ=0$ and $c(Z)=d^{-2}(1-d^{-2})$, in agreement with $E(Z^2)$ in H19. The real count $1+10$ agrees with H18 item 2.

## Corrections to the brief

1. *Hypothesis.* The proof uses only $A_{r-2}=T_{r-2}$. "First even" is a way of meeting it and is kept as a remark. Odd excess below $r$ is irrelevant.
2. *Planar composition.* Replaced by the transport identity $v_i=w_iv_1$ and interchange at the left end.
3. *Non-selfadjoint $Z$.* The brief said "use $Z$ or $Z^*$". The study proves $c(Z)+c(Z^*)\ge\mathrm{Tr}(Z^*Z)/\mathrm{Tr}f_r$, which contains the selfadjoint factor $1/2$.
4. *Count.* The multiplicity formula $\sum_c(2m_cn_c-n_c^2)-1$ is added.
5. *Unital.* $T_r$ is defined as the unital algebra. Otherwise $q(S)$ need not lie in it.

## Attempts to break it

- *$r=2$.* $A_0=\mathbb C=T_0$, and G1 gives $A_2=\mathbb Cf_2\oplus\mathbb Ce_1$ when $u\bar u$ has two summands, as it should.
- *Failure of the hypothesis.* At $r=7$ for $E_8$ the hypothesis fails because $A_5\ne T_5$, and the formula overcounts the cap dimension ($465$ against $429$). The hypothesis is therefore needed.
- *Phases.* Frobenius–Schur signs and non-standard phases only rescale $v_i$ by a unit scalar and never leave $T_r$.
- *Trace.* Faithfulness and traciality of $\mathrm{Tr}$ are used. A non-tracial weight would break the bimodular expectation.

## Diagnostics, not proofs

Integer arithmetic on the $E_8$ graph with $n_c$ read from $F(V_r)$. Excess $0,0,0,0,1,11$ for $r=1,\dots,6$ and cap dimensions $1,2,5,14,42,132$. The algebras themselves were not built.

## Not checked

- The general vacuum compression through $E$ and the positivity of $\langle(f_r)_q\rangle$ outside half-$E_8$. The study keeps them as a stated consequence, not a result.
- Page references for standard solutions and the categorical trace.
- Any continuum, energy or sector claim. None is made.

## Integration check

The coordinator checked the two corner products and the trace estimate, including the factor of two for self-adjoint directions. When there is no excess the top projection can be zero. The inequality for a nonzero extra observable uses the opposite case. The note now spells out positivity of the finite-dimensional trace projection.

The [separate G7 review](fork.md) checked that Steps 1–6 hold for every nonzero $u$ with the stated standard solutions. The units are still required to be simple. This is now the scope in the study.
