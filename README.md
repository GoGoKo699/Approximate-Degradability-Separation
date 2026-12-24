# Approximate degradability without a nearby degradable channel

**If a receiver can reproduce what the environment saw almost perfectly, must the device be close to one that permits perfect reconstruction?** No dimension-independent guarantee of this kind is possible.

Consider a particle on a ring of $`d`$ sites. With probability 90% nothing happens. With probability 5% the particle shifts forward by one site, and with probability 5% it acquires a position-dependent phase. The environment retains a coherent record of all three alternatives. Its probabilities are easy to reproduce. The challenge is to reproduce the interference between them, including correlations with any outside reference.

## Two errors, two different limits

Use the full diamond norm and hold the noise probabilities fixed. The receiver and input spaces both have dimension $`d\ge 8`$.

| Quantity | Result |
|---|---|
| Best error simulating the environment from the receiver | $`0.009(2\pi/d)^2+O(d^{-4})`$ |
| Distance to **every** exactly degradable channel on the same spaces | At least $`1/400`$, regardless of its Kraus rank |
| Size of the environment being simulated | Three levels for every dimension |

The simulator's error tends to zero. The distance to the entire exact class stays positive. This answers the dimension-independent version of the converse question in [Sutter et al., Appendix A](https://arxiv.org/pdf/1412.0980). In fixed dimensions compactness gives a different answer.

### How the receiver succeeds

An optimization over arbitrary recovery channels reduces exactly to choosing a three-level state. The optimum is pure and gives a unique channel for the specified complement. Prepare a flag, condition the clock and shift on its value, discard the receiver and return the flag. Adjusting phases removes the first-order error. Adjusting the amplitudes as well attains the sharp leading coefficient.

For $`d=2^n`$ the [explicit circuit](science/circuit.md) uses the supplied receiver once, two flag qubits and $`n-1`$ clean carries. Beyond flag preparation it uses $`n`$ controlled phases, $`n`$ CNOTs and $`2(n-1)`$ Toffolis with ideal logical gates. The [closed-form adjusted flag](science/recovery.md#the-sharp-coefficient) avoids solving the finite optimization.

### Why a nearby exact device is impossible

The clock and shift commute up to a phase of $`2\pi/d`$. Any sufficiently close exact device would supply two commuting matrices close to them. A determinant traces one full turn for the clock and shift, and zero turns for a commuting pair. The proof controls the whole deformation between the pairs, including nonunitary matrices.

## Read the results

| Question | Route |
|---|---|
| What exactly is being compared? | [Scientific overview](science/README.md) and [model](science/model.md) |
| Why is a three-level optimization enough? | [Optimal recovery and coefficient](science/recovery.md) |
| Which channels allow exact reconstruction? | [Kraus criterion and boundary examples](science/criterion.md) |
| How does topology rule out all nearby exact models? | [Uniform distance bound](science/distance.md) |
| What can we infer about communication? | [Quantum and private capacity bounds](science/communication.md) |
| What comes from earlier work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn and reproduce

Start with the [30 milestones](learning/MILESTONES.md) and [bridge to Watrous](learning/WATROUS_BRIDGE.md). The [reading guide](llms.txt) lists routes for more focused questions.

Run the finite checks with Python and NumPy from the repository root.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The last line should read `All checks passed.` The [verification guide](verification/README.md) explains the numerical brackets, reference-system tests and winding calculation. The proofs establish the dimension-uniform claims. The optimal distance constant and exact capacities remain undetermined.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
