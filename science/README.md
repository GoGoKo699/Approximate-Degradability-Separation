# Scientific account

[Start with the channel and theorem](model.md). The reconstruction problem and the distance problem place the freedom in different hands. In the first problem the device is fixed and the receiver designs a simulator. In the second one may replace the device by any exactly degradable channel. A difficult example has to allow accurate simulation while excluding every such replacement.

## Reconstruction

The [optimization](recovery.md) uses a maximally entangled test input to compress any proposed simulator into a three-dimensional density. Every such density has an implementation whose worst-case error equals the compressed test. A simple eigenvalue then forces the minimizing state to be pure. A small phase correction and a second-order change in the flag give an explicit asymptotically optimal procedure. The [circuit](circuit.md) spells out its cost on a binary register.

## Distance

The [algebraic criterion](criterion.md) tests exact degradability whenever a Kraus representation has an invertible leading operator. Near our example, that operator has enough weight to force commutation of the remaining operators after normalization. The [winding argument](distance.md) now rules out the entire neighborhood. Merely showing that the original channel fails the exact test would leave the distance question unanswered.

## Consequence

The [communication bounds](communication.md) apply to independent uses even when their inputs are entangled. The maximally mixed input gives an achievable rate within a vanishing additive error of both capacities. One can use an operational simulation guarantee directly without replacing the device by a nearby exact channel.

[Attribution and comparisons](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md) · [Learning map](../learning/MILESTONES.md) · [Home](../README.md)
