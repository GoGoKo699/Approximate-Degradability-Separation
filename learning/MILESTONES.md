# From a noisy ring to a separation theorem

The first 12 milestones connect a single use of a device to two ways of approximating degradability. The remaining 18 follow two arguments with different demands. One must find a simulator and certify its optimality. The other must exclude **every** nearby exactly degradable device. The last milestones bring those arguments together and mark the scope of the result.

Each question names an understanding target. **Needs** lists earlier milestones. The links lead to the [Watrous bridge](WATROUS_BRIDGE.md) or the scientific argument, where the detailed calculations live.

## Phase 1 · Background and preliminaries

### M01 · What does the receiver get?

Follow one particle around a ring. A shift moves it one site. A clock operation changes relative phases, which can affect interference even when the position probabilities stay fixed. These are the two errors the device can introduce.

**Needs** none · [Ring model][ring] · [Weyl operators][weyl]

### M02 · How can one input give two outputs?

An isometry preserves inner products while embedding the input into a larger space. Discarding one part by a partial trace gives the state available to the other part. This defines the receiver and environment without copying the input.

**Needs** M01 · [Channel representations][channels] · [Definitions][defs]

### M03 · Where do the error probabilities enter?

The coefficient of a branch in the joint state is a probability amplitude. Tracing out its label squares the amplitude and gives a mixture of operations. The corresponding weighted operators form the receiver's Kraus list.

**Needs** M02 · [Channel representations][channels] · [Three branches][ring]

### M04 · What would measuring the label lose?

The environment's diagonal entries give the same probabilities for every input. Off-diagonal entries retain overlaps between branch outputs. Interference between labels can reveal these overlaps and makes simulation a meaningful task.

**Needs** M03 · [Worked example][example] · [Complementary output][ring]

### M05 · How can a matrix certify a physical operation?

The Choi matrix packages the images of matrix units. Its positivity certifies complete positivity, including in the presence of a reference. A partial trace checks normalization. These two conditions will certify a proposed simulator.

**Needs** M02, M03 · [Watrous §2.2.2][channels] · [Simulator construction][reduce]

### M06 · Why follow observables backward?

A channel's adjoint sends output observables to input observables with the same expectations. Trace preservation becomes preservation of the identity. Applying this to individual matrix units exposes the overlaps that control recovery.

**Needs** M04, M05 · [Notation][channels] · [Multipliers][mult]

### M07 · Who can use an entangled reference?

A tester can retain a second system and measure it jointly with the output. The simulator receives only the receiver's system. The full diamond norm maximizes the trace norm difference over such tests and reaches two for perfect discrimination.

**Needs** M02, M05 · [Watrous §§3.3.1–3][norm] · [Definitions][defs]

### M08 · What counts as exact recovery?

One physical map must simulate the complementary channel on all inputs. It may consume the receiver's state. Embedding the environment in a larger space and decoding the embedding leave the optimal error unchanged.

**Needs** M04, M07 · [Definitions][defs]

### M09 · What is allowed to change?

Simulation error $`\eta`$ varies the recovery map for a fixed device. Distance $`\Delta`$ varies the device itself. Each comparison device must recover its own environment exactly, with no restriction on its Kraus rank.

**Needs** M08 · [Two optimizations][defs]

### M10 · Why let the dimension grow?

At fixed input and output dimensions, one can bound the environment dimension and take convergent subsequences of dilations and simulators. Vanishing error then gives an exact limit. A counterexample to a uniform bound must escape that compact setting.

**Needs** M03, M08, M09 · [Compactness argument][result]

### M11 · How can the order of two errors matter and also disappear?

Reversing clock and shift introduces one phase. Conjugation cancels a scalar phase against its complex conjugate. The matrices retain the phase, a distinction that will separate the two arguments.

**Needs** M01, M06 · [Watrous §4.1.2][weyl] · [Clock and shift][ring]

### M12 · What would settle the uniform question?

Keep the three branch probabilities fixed while the ring grows. A single increasingly accurate simulation gives the required upper bound on $`\eta`$. A positive lower bound on $`\Delta`$ must hold across the entire comparison class. Together they would rule out any dimension-independent bound tending to zero.

**Needs** M07, M09–M11 · [Separation theorem][result]

## Phase 2 · Narrative and innovation

### M13 · Which observables carry the record?

Each of the nine products $`W_i^\dagger W_j`$ acquires a scalar multiplier under the adjoint noise. The multipliers form a positive matrix with unit diagonal because they are inner products of weighted phase vectors. This turns the noise into entrywise multiplication on a three-level state.

**Needs** M06, M11, M12 · [Nine multipliers][mult]

### M14 · How does a three-level state specify a simulator?

Use its entries to weight the nine products. Block unitary conjugation proves positivity and trace one supplies normalization. Splitting the residual matrix into positive and negative parts gives a diamond error bound valid for every input.

**Needs** M05, M07, M13 · [Achievability][reduce]

### M15 · Could a more general simulator do better?

Extract a three-level state from the adjoint blocks of any simulator. A maximally entangled test and a controlled unitary recover its transpose. The test gives the matching lower bound, so optimizing over three-level states loses nothing.

**Needs** M07, M14 · [Converse][reduce]

### M16 · Why is the optimal state pure and unique?

Positivity prevents exact cancellation. The traceless residual has only one positive eigenvalue, whose variation picks out a unique maximizing direction for the flag. Convexity then rules out two distinct pure minimizers.

**Needs** M15 · [Finite optimum][pure]

### M17 · Does the state determine the entire optimal channel?

Purity confines the conjugated positive block matrix to one flag direction. The identity branch has weight above one half in the optimal flag, forcing the remaining factor to be the identity. This fixes the map for the chosen complement while allowing different implementations.

**Needs** M05, M16 · [Channel uniqueness][pure]

### M18 · What would the receiver actually do?

Prepare the conjugated optimal amplitudes, control the three operations on the received system and discard that system. The surviving flag is the output. For rings whose size is a power of two, the circuit separates the cost of logical gates from the precision of rotations. Comparing a feasible state with a measurement bound checks accuracy without assuming an exact numerical optimizer.

**Needs** M14–M17 · [Circuit](../science/circuit.md) · [Bounds][pure] · [Finite checks](../verification/README.md)

### M19 · Why does phase adjustment help?

Using the original complement on the noisy output leaves a linear phase error. Rephasing the prepared flag cancels the mean phase for all three pairs. The remaining spread gives a quadratic upper bound at every stated dimension.

**Needs** M13, M14, M18 · [Phase correction][phase]

### M20 · How much error is unavoidable?

Test along the original amplitude vector after rephasing. The isolated top eigenvalue differs from its expectation there only at fourth order in the angle. This turns the weight outside that direction into a lower bound with the correct leading coefficient.

**Needs** M15, M18, M19 · [Lower bound][sharp]

### M21 · What attains the leading coefficient?

An amplitude adjustment cancels the off-diagonal blocks between the original direction and its orthogonal complement through third order. The trace norm then counts the leaked weight twice. The resulting coefficient is 0.009 in squared angle, with fourth-order remainder. Finite optimality is a separate claim.

**Needs** M19, M20 · [Matching construction][sharp] · [Finite optimum][pure]

### M22 · What algebra survives a change of input coordinates?

For a square channel with an invertible first Kraus operator, divide every branch on the right by that operator. The ratios survive a common input unitary. This change of variables lets the exact argument treat arbitrary nearby devices without requiring a physical inverse.

**Needs** M03, M09, M12 · [Exact criterion][criterion] · [Examples][limits]

### M23 · What does perfect agreement force?

Agreement on all matrix units equates two families of inner products. A zero squared difference then forces equality in each block. The resulting positive weight normalizes the ratios and annihilates their commutators. Its square root constructs a simulator in the reverse direction.

**Needs** M06, M08, M22 · [Necessity and sufficiency][criterion]

### M24 · When must the ratios commute?

If the first branch has probability strictly above one half on every input, the other branches give a contraction. The resulting series yields a strictly positive weight. The commutators must vanish, and commutation now suffices for exact recovery.

**Needs** M23 · [Dominant branch](../science/criterion.md#a-dominant-kraus-operator)

### M25 · What fails without strict dominance?

A three-dimensional symmetric dilation permits a singular weight that hides a nonzero commutator. In amplitude damping, commuting ratios can still fail positivity. These examples explain why the distance proof needs a quantitative dominance check.

**Needs** M23, M24 · [Two boundary examples][limits]

### M26 · How does channel distance constrain the ratios?

Continuity of dilations in a common environment aligns the first three Kraus operators even when more are present. At distance at most 1/400, dominance survives and the rescaled ratios must commute. Each lies within 0.292 of its corresponding clock or shift in operator norm.

**Needs** M07, M24, M25 · [Dilation estimate](../science/distance.md#from-channel-distance-to-two-commuting-matrices)

### M27 · How does a small phase produce a full turn?

Join the two ordered products by a line segment. Their determinants agree at the endpoints. Taking a determinant multiplies the scalar angle change by the dimension, so the resulting closed curve winds once clockwise around zero.

**Needs** M11, M26 · [Determinant curve][wind]

### M28 · Why can no nearby commuting pair erase the turn?

Interpolating to the candidate pair keeps the whole segment invertible by a singular value bound. Winding stays fixed, yet commuting endpoints give a constant curve. This excludes even nonnormal pairs. Dropping the shift gives a separate upper bound of 1/10 on the distance.

**Needs** M24, M26, M27 · [Winding obstruction][wind] · [Finite bounds](../science/distance.md#finite-bounds)

### M29 · What can accurate simulation tell us about communication?

For independent uses, replace one environment output at a time by its simulation. Each entropy estimate concerns a three-level flag. The resulting bounds place both unassisted quantum and private classical rates close to the coherent information of the maximally mixed input. This application needs only the phase correction.

**Needs** M07, M19 · [Communication rates](../science/communication.md)

### M30 · Which implication fails, and where?

For rings of at least eight sites, the simulation error falls quadratically in the inverse dimension while every exactly degradable device stays at least 1/400 away in full diamond norm. This rules out a dimension-independent converse even with three fixed branch probabilities. Fixed-size compactness survives. The sharp simulation coefficient and the communication bounds give additional information beyond the separation.

**Needs** M10, M12, M21, M28, M29 · [Theorem and scope][result] · [Research context](../references/RELATED_WORK.md)

[ring]: ../science/model.md#a-fixed-noise-strength
[defs]: ../science/model.md#operational-definitions
[result]: ../science/model.md#separation-theorem
[channels]: WATROUS_BRIDGE.md#channels-and-their-two-outputs
[norm]: WATROUS_BRIDGE.md#the-reference-in-a-channel-test
[weyl]: WATROUS_BRIDGE.md#clock-and-shift
[example]: WATROUS_BRIDGE.md#one-interference-measurement
[mult]: ../science/recovery.md#the-nine-multipliers
[reduce]: ../science/recovery.md#exact-reduction
[pure]: ../science/recovery.md#one-pure-flag-suffices-at-each-finite-dimension
[phase]: ../science/recovery.md#canceling-the-linear-error
[sharp]: ../science/recovery.md#the-sharp-coefficient
[criterion]: ../science/criterion.md#criterion
[limits]: ../science/criterion.md#why-both-qualifications-matter
[wind]: ../science/distance.md#winding-without-a-normality-assumption
