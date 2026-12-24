# Related work and attribution

## The question

[Sutter, Scholz, Winter and Renner](https://arxiv.org/pdf/1412.0980) distinguish a small error in simulating the environment (Definition 3.1) from a small distance to an exactly degradable channel (Definition A.1). Proposition A.5 gives the implication from proximity to simulation. They ask about a converse. We take a converse to mean a bound that tends to zero with the simulation error uniformly in dimension. The [separation](../science/model.md) rules this out even with a three-dimensional environment, while allowing arbitrary environment sizes for the competitors. The fixed-dimension compactness argument explains the qualification.

## Exact structure

[Cubitt, Ruskai and Smith](https://arxiv.org/pdf/0802.1360), Section 6, Theorem 13 and Corollaries 14–16, already rule out degradability for the relevant noncommuting generalized Pauli mixtures. They also study the three-term mixture in dimension three. Exact failure for each member of a sequence leaves open whether the closest exact channel approaches it.

[Wolf and Pérez-García](https://arxiv.org/pdf/quant-ph/0607070) study channels with a small environment and give a positivity criterion for twisted diagonal Kraus representations around Eq. (11). Our [ratio criterion](../science/criterion.md) assumes an invertible Kraus operator and retains a possibly singular positive weight. It does not require the relative matrices to admit a common eigenbasis. The nearby channels in our proof need not be Weyl mixtures, diagonalizable or of bounded Kraus rank.

## The two limiting regimes

[Lee and Hsieh](https://arxiv.org/html/2612.28146v1), Theorems 1 and 2, give a uniform quadratic bound in distance to identity and an optimal commutator coefficient as the weight of a **fixed** noise channel tends to zero. Here the weight stays at 0.10. The diamond distance to identity is exactly 0.20, as seen by using half a maximally entangled state to distinguish the orthogonal Weyl branches and applying convexity for the reverse bound. The earlier fixed-ray expansion does not justify interchanging the limits. The [three-level reduction](../science/recovery.md) controls the growing dimension directly and also gives the unique optimum for each stated dimension.

## Where the winding enters

The almost commuting clock and shift pair comes from Voiculescu. We use the elementary determinant argument of [Exel and Loring](https://doi.org/10.2307/2047274). [Kretschmann, Schlingemann and Werner](https://arxiv.org/pdf/0710.2495), Theorem 1, supply the common-environment continuity bound. The [distance proof](../science/distance.md) combines these established tools with the ratio criterion. The key step is extracting a commuting pair from any sufficiently close degradable channel and controlling its distance without assuming normality.

[Quantum Noise Masking](https://github.com/GoGoKo699/Quantum-Noise-Masking/blob/7bd2f1f98750747657bdd4a31a5a31af7b62d8ae/science/weyl_separation.md) uses the same matrix obstruction and common dilation idea for a different task. A two-share isometry hides the action of a specified channel from local observers. Its exact comparison class is Schur noise in some basis, and its distance convention includes a factor of one half. Here a receiver must simulate the complementary channel, including coherences with a reference. Even nonunital amplitude damping can be degradable, so distance from the Schur class alone would not prove the present statement.

## Communication and study

The [rate bounds](../science/communication.md) apply the regularized coding formulas reviewed in Section 2 of Sutter et al. and the entropy comparison method of their Theorem 3.4. [Winter’s Lemma 2](https://arxiv.org/pdf/1507.07775) controls each replacement of a flag. Keeping the simulation probabilities fixed permits a direct comparison with the maximally mixed input by relative entropy. These bounds leave the exact capacities open.

[Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) supplies the channel, norm and discrete Weyl foundations for the [learning bridge](../learning/WATROUS_BRIDGE.md). The [bibliography](references.bib) gives the versions used. These comparisons identify the ingredients and scope of the argument without claiming an exhaustive priority search.
