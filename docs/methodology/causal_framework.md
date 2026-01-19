## Problem Setting
We model disease as dysregulated signal propagation over a protein–protein interaction graph.

## Graph Construction
Nodes represent proteins; edges represent curated biochemical interactions.

## Node Semantics
Node features encode pathway activation and phosphoprotein activity.

## Model
We use a message-passing GNN to model signal flow.

## Causal Assumptions
- Graph structure approximates biological mechanisms
- Edge masking corresponds to pathway inhibition
- Interventions simulate biochemical perturbations

## Interventions
We implement do-operators by masking edges during inference.

## Validation
Hypotheses are validated via phosphoproteomic assays.
