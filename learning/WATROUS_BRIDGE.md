# From Watrous to the noisy ring

A receiver gets a particle after it passes through a noisy device. The environment keeps a record. How faithfully can the receiver reproduce that record, and how much would the device have to change to make this possible exactly?

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018), develops channel representations, reference-assisted tests and clock and shift operators in one set of conventions. The section and equation numbers below refer to the author's standard-layout manuscript. Use the three passages alongside the [milestones](MILESTONES.md).

## Channels and their two outputs

[Chapter 2, §2.2.2, Corollary 2.27](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=32) gives equivalent ways to recognize a channel. Here is how they fit the [model](../science/model.md).

| Watrous | Here | Meaning |
|---|---|---|
| $`\Phi`$ and its Kraus operators $`A_a`$ | $`N_d`$ and $`K_i=\sqrt{p_i}W_i`$ | The receiver gets a mixture of three operations. The exact criterion reserves $`A_i`$ for ratios. |
| Isometry $`A`$ in (2.130) | $`V`$ | Discarding the environment gives $`N_d`$. Discarding the receiver gives $`N_d^c`$. |
| Operator adjoint $`A^*`$ | $`A^\dagger`$ | For a map we keep the star. Its adjoint takes observables backward. |
| Choi operator $`J(\Phi)`$ in (2.65) | Matrix of blocks $`[\Phi(E_{ij})]`$ | The book places the output first. Displaying the input indices as block labels swaps the tensor factors and preserves positivity. |

The index order is worth checking. The matrix unit $`E_{ij}=|i\rangle\langle j|`$ probes entry $`ji`$ when traced against a state. Consequently

```math
(N_d^c)^*(E_{ij})=K_i^\dagger K_j,
\qquad [N_d^c(\rho)]_{ij}=\mathrm{Tr}(K_j^\dagger K_i\rho).
```

The same reversal explains why the [simulator](../science/recovery.md#exact-reduction) defined through its adjoint uses conjugated physical amplitudes for a pure flag.

## One interference measurement

Take eight sites. The device leaves the particle alone with probability $`q=0.90`$. The clock and the forward shift each occur with probability $`h=0.05`$. The three-level register that records these branches is called the flag. Start the particle at site 0 or site 4. The clock phase at these sites is respectively $`+1`$ or $`-1`$. The shift reaches an orthogonal site. Ignoring the flag, the receiver finds the original site with probability 0.95 and the next site with probability 0.05.

Now examine the environment in a separate test. Reading the branch labels gives the same probabilities for both inputs. Instead, project the flag onto $`(|0\rangle+|1\rangle)/\sqrt{2}`$. The first two branches end at the same site, so their amplitudes add or subtract before squaring. The probability of this outcome is

```math
\Pr(+\mid 0)=\frac{(\sqrt q+\sqrt h)^2}{2}\approx 0.687,
\qquad
\Pr(+\mid 4)=\frac{(\sqrt q-\sqrt h)^2}{2}\approx 0.263.
```

A simulator that samples the branch probabilities and outputs a basis label gives 0.475 both times. The example exposes the missing coherence. It only tests two inputs and one measurement.

## The reference in a channel test

[Chapter 3, §§3.3.1–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=41) explains why a tester may retain a second system. In Example 3.36 the Werner–Holevo channels give orthogonal outputs on a maximally entangled input, even though the unaided test in the example performs poorly.

The book's completely bounded trace norm is our full diamond norm. Theorem 3.51 permits pure joint inputs with an input-sized reference for Hermiticity-preserving maps, including channel differences. A normalized maximally entangled test of a channel with input size $`d`$ gives $`J(\Phi)/d`$. This explains the division by $`d`$ in the [recovery converse](../science/recovery.md#exact-reduction).

A particular test gives a lower bound. The proof also constructs simulators and bounds their error for every test. Agreement of those bounds makes the three-level optimization exact. The tester's reference remains unavailable to the simulator.

## Clock and shift

[Chapter 4, §4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf#page=12) uses $`n,\zeta,U,V`$ for our $`d,\omega,X,Z`$. The book's $`V`$ here is the clock. Our $`V`$ denotes the joint isometry. Equations (4.65)–(4.73) identify our branch order with $`W_{0,0},W_{0,1},W_{1,0}`$. Example 4.12 illustrates the order with two-dimensional Pauli matrices. The separation uses $`d\ge8`$.

Theorem 4.14 explains why Weyl operators are eigenoperators for mixtures of Weyl conjugations. For instance, $`X^\dagger Z X=\omega Z`$. Only the shift branch changes the clock observable, giving

```math
N_d^*(Z)=(1-h+h\omega)Z.
```

This is the first off-diagonal [multiplier](../science/recovery.md#the-nine-multipliers). The angle of $`\omega`$ shrinks as the ring grows. The [phase correction](../science/recovery.md#canceling-the-linear-error) removes the linear part of its effect on the simulated record.

## Where the project goes further

The [recovery proof](../science/recovery.md) derives the optimal simulator and the sharp leading error. The [exact criterion](../science/criterion.md) instead turns perfect recovery into constraints on Kraus ratios. To apply it to **all** nearby channels, the [distance proof](../science/distance.md) uses the continuity theorem of Kretschmann, Schlingemann and Werner. It then adapts the classical clock and shift winding argument to possibly nonnormal ratios. The determinant multiplies the shrinking angle by the growing dimension, retaining one full turn.

The [research references](../references/RELATED_WORK.md) identify the underlying question and prior results. The [communication bounds](../science/communication.md) are a separate application using entropy continuity and coding formulas. The [separation theorem](../science/model.md#separation-theorem) follows from the recovery and distance estimates alone.
