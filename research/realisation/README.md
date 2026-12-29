# Realisation without a lattice

*Opened on 29 December 2026 by decision of the project owner.*

**Question.** Does every unitary fusion category arise from a rational conformal field theory, by a proof that takes no continuum limit of lattice models?

The [fixed-point programme](../../PLAN.md#fixed-point-first) attacks the same correspondence through a lattice and a scaling limit. This line collects every other approach. The two lines are separate. The lattice line keeps its handoff, its register rows and its review queue.

- [The conjecture](conjecture.md) states UR0, its stronger and weaker forms, what the repository already holds and what is only expected.
- [The standing brief](BRIEF.md) binds every prover on this line.
- Each direction below has a card with its angle, its hard point and a decisive first question.

## Status

UR0 is open. Pairs on directions 1 to 7 were launched on 29 December 2026 at 14:27 UTC. Direction 8 is held. The usage limit stopped thirteen of the fourteen provers in the middle of their work. Their last files were written between 14:51 and 15:02 UTC. Only the Opus prover of direction 3 finished and reported. No prover has been resumed. The drafts are committed as they stood at the cutoff, about 125,000 words in 86 files, and are recorded together as URD, proposed and unreviewed. Some files and some cross-reviews are incomplete. Nothing in the direction folders has a status. A claim enters the [register](../README.md#realisation-without-a-lattice) only on a signed review by a different model than its author.

**Read the [digest](digest/README.md) first.** A single Opus 5.6 reader wrote it on the same day from the drafts as committed. It has one page per direction and consolidated lists of 29 definitions, 43 claimed results, 37 open statements, 32 obstructions and 32 points of tension, each with a pointer into the drafts. It adds eleven compositions of its own, ranks the directions and proposes an order of review. It checked no proof line by line, opened no external source and changes no status. It is proposed like the drafts it describes.

## Directions

| No | Direction | Leading question | Card |
|---|---|---|---|
| 1 | A category acting on a holomorphic net | Is there a host net and a construction, uniform in the category, of a local covariant action with the right fixed points? | [card](01-holomorphic-host/README.md) |
| 2 | The net from the subfactor by modular theory | Which vector makes the modular groups of the subfactor data act geometrically? | [card](02-modular-geometry/README.md) |
| 3 | Explicit subalgebras of lattice vertex algebras | What in Arhancet's construction does not depend on the Haagerup category? | [card](03-explicit-subalgebras/README.md) |
| 4 | Moves, Witt classes and the smallest sufficient statement | What is the weakest statement equivalent to the full conjecture, and which analytic move is missing? | [card](04-closure-and-reduction/README.md) |
| 5 | Correlators from monodromy, then positivity | Can a positive state on a categorical field algebra be shown to exist without constructing the theory first? | [card](05-correlators-and-positivity/README.md) |
| 6 | Extended field theory and bicommutant categories | Does the bicommutant category of a fusion category determine a conformal net? | [card](06-extended-field-theory/README.md) |
| 7 | Genus, mass formula and a local to global principle | Is there an analogue of the existence theorem for lattices with a given discriminant form? | [card](07-genus-and-arithmetic/README.md) |
| 8 | Dynamics built in the continuum | Can wedge algebras or endomorphism semigroups be written for an arbitrary category, with a conformal short-distance limit? | [card](08-continuum-dynamics/README.md) |

A card is a starting angle. It does not confine the prover, as the [brief](BRIEF.md#freedom) explains.

## How the work is organised

Each direction is worked by one pair, a Fable 5.2 prover and an Opus 5.6 prover. They know of each other, attack the same direction independently and compete for the most powerful and elegant proof of the full conjecture. Each referees the other, which supplies the review by a different model that the project requires.

```
NN-direction/
  README.md   the card, owned by the coordinator
  fable/      written only by the Fable prover of this pair
  opus/       written only by the Opus prover of this pair
digest/       the digest of the first wave, by a single reader
```

Each prover keeps `README.md` in its own area as a ledger with its strongest current statement, the files that prove it, the gaps and its verdict on the buddy's claims. The coordinator integrates, updates this guide and the register, and commits.
