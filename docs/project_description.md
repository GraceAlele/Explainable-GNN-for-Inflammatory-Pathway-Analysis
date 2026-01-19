This project investigates how inflammatory signaling pathways causally disrupt cellular communication in endometriosis. Using protein–protein interaction networks as a biological Rosetta stone and foundational translation layer, we model pathway crosstalk with a graph neural network and apply explainable and causal methods to generate testable mechanistic hypotheses.


This project focuses on developing a Graph Neural Network (GNN) using protein-protein interaction (PPI) data as a biological Rosetta stone and foundational translation layer. The goal is to move beyond correlating biomarkers and actively model how inflammatory signals could causally disrupt cellular machinery. This methodological shift to a knowledge-grounded causal framework allows for generating testable hypotheses about disease etiology. Specifically, the model revealed a dysregulation where inflammation excessively amplifies crosstalk between the TNF and JAK-STAT pathways in stromal cells. In simpler terms, it found that common inflammatory signals cause two major communication networks inside uterine cells to become hyperactive.

The project emphasizes reproducibility and robustness, with modular pipelines, standardized data preprocessing steps, and careful attention to implementation details to avoid biasing downstream biological conclusions.




Conceptually:
- Nodes = proteins
- Edges = biochemical interactions
- Output = system-level inflammatory state

- data.x → protein features
- data.edge_index → PPI structure

- feature 0 → TNF pathway activity
- feature 1 → JAK-STAT activity
- feature 2 → NFκB activity