# Bracket Optimization — Structural FEA with COMSOL Multiphysics 2027

## Validation status

The initial design and a reinforced candidate have both been solved in a previously confirmed COMSOL stationary run. The two measured maxima and their percentage changes are reported below. A later rerun was started to refresh the optimized MPH. The file has since grown to 86.9 MB and its archive contains mesh and solution data blocks. However, the COMSOL MCP connection was lost before the solver completion message could be retrieved. Those stored blocks cannot be attributed conclusively to the rerun, so the file is not presented as a verified final solution.

The reinforced result is preliminary as a design comparison until the boundary selections are checked for physical equivalence and mesh convergence is completed. No mass, equivalent strain, principal stress, or safety-factor value has been invented.

## 1. Industrial Background

A metallic clevis bracket transfers a static load through two pierced side lugs and a rear bridge. The lug holes and section transitions can create local stress concentrations. The design review therefore considers both stress and stiffness, while keeping the load case and material consistent between geometries.

## 2. Engineering Objectives

- Reproduce the U-shaped 3D bracket shown in the user-provided COMSOL reference.
- Evaluate the initial design with a stationary structural analysis.
- Locate stress concentrations and regions of high displacement.
- Study a local reinforcement candidate based on the initial stress map.
- Compare the two designs using measured COMSOL results and identify remaining validation work.

## 3. Initial Design

The reference geometry comes from the COMSOL tutorial model `bracket_static.mph` and its imported geometry `bracket_geometry.mphbin`. It contains two pierced lugs, a rear bridge, and connecting transitions.

![Initial von Mises stress map](Results/Initial/von_Mises.png)

This existing initial export does not yet include the requested explicit title and color scale. It is not the final presentation figure.

## 4. Numerical Modelling Methodology

| Setting | Model configuration |
|---|---|
| Physics | Solid Mechanics |
| Constitutive law | Linear Elastic Material |
| Study | Stationary |
| Initial geometry | Imported tutorial geometry |
| Candidate geometry | Initial geometry plus two external reinforcement blocks |
| FE solver | COMSOL Multiphysics 2027 |

COMSOL performs the finite-element solution. Python 3.10+ is reserved for orchestration, reading exported data, quantitative comparison, and plotting; it does not calculate the finite-element solution.

## 5. Material Properties

Both models use the COMSOL material-library entry **Structural steel** with the same linear-elastic material definition. The exact numerical values of Young’s modulus, Poisson’s ratio, density, and yield strength have not yet been read back from the MPH files in the current session. Those properties must be extracted before publishing a numerical material table or safety factor.

## 6. Boundary Conditions

The source model defines a Fixed Constraint, two Boundary Load features, and the following load parameters:

| Parameter | Source-model value |
|---|---:|
| (F_z) | −480 N |
| (M_y) | 200 N·m |
| Support | Fixed Constraint |
| Loads | Two Boundary Load features from the source model |

The same feature definitions and load parameters were carried into the reinforced candidate. Since the geometry modification created new boundaries, the actual selected faces still need to be checked to certify physical equivalence.

## 7. Mesh and Convergence Study

The initial model uses the tutorial mesh setting `elSize = 6 mm`; its completed stationary solve reported 224,037 degrees of freedom. The reinforced candidate was meshed with free tetrahedra across three domains. Its COMSOL log recorded 308,364 volume elements, a minimum element quality of 0.04366, and 1,320,279 compiled degrees of freedom.

A three-level mesh-convergence study has not been completed. Peak stress may depend on local refinement around the holes and transitions, so no convergence claim is made.

## 8. Initial Simulation Results

The initial stationary solver completion was confirmed. Available `MaxVolume` evaluations are:

| Metric | Initial design | Unit |
|---|---:|---|
| Maximum von Mises stress | 429.325562 | MPa |
| Maximum displacement | 0.314113542 | mm |
| Maximum equivalent strain | Pending extraction | — |
| Maximum principal stress | Pending extraction | MPa |
| Mass | Pending extraction | kg |
| Safety factor | Pending extraction | — |

## 9. Structural Weaknesses

The available initial stress map shows local peaks around the lug holes and at the transitions joining the lugs to the rear bridge. These regions should be checked under mesh refinement and against the boundary selections to distinguish geometric stress concentration from boundary-condition singularities.

The initial maximum displacement of 0.3141 mm provides the stiffness reference for the comparison. Annotated maps of principal stress, strain, and displacement are still pending.

## 10. Geometric Optimization Strategy

The candidate adds two external reinforcement blocks to the lugs. Each block has model dimensions of **4 × 120 × 98 mm**. The intended effect is to stiffen the side walls and redistribute load near the lugs.

This is a reinforcement candidate, not a demonstrated optimum. Its value must be assessed against mass increase, load-transfer continuity, boundary equivalence, and mesh convergence. Stress and displacement reductions alone are insufficient to establish the final design.

## 11. Optimized Simulation Results

The previous confirmed COMSOL run produced the values below. The later rerun intended to save a solved optimized MPH was not confirmed after the MCP connection was lost.

| Metric | Reinforced candidate | Unit |
|---|---:|---|
| Maximum von Mises stress | 319.780052 | MPa |
| Maximum displacement | 0.253459447 | mm |
| Maximum equivalent strain | Pending extraction | — |
| Maximum principal stress | Pending extraction | MPa |
| Mass | Pending extraction | kg |
| Safety factor | Pending extraction | — |

## 12. Comparative Analysis

Changes use ((Initial - Candidate)/Initial × 100). A positive reduction means the candidate maximum is lower.

| Metric | Initial design | Reinforced candidate | Measured reduction |
|---|---:|---:|---:|
| Maximum von Mises stress | 429.325562 MPa | 319.780052 MPa | 25.5157% |
| Maximum displacement | 0.314113542 mm | 0.253459447 mm | 19.3096% |
| Maximum equivalent strain | Pending | Pending | Not calculated |
| Maximum principal stress | Pending | Pending | Not calculated |
| Mass | Pending | Pending | Not calculated |
| Safety factor | Pending | Pending | Not calculated |

![Measured COMSOL maxima compared with Python-ready analysis data](Figures/comparison_metrics.svg)

The reductions above were measured in COMSOL. They remain preliminary until the two models’ selected faces are verified and the mesh-convergence study is complete.

## 13. Engineering Discussion

The reinforced candidate showed lower stress and displacement maxima in the previous confirmed run. This indicates a possible local stiffness benefit, but the mass penalty, safety factor, and sensitivity to mesh density have not yet been established. The candidate should not be called optimized until these checks and the boundary-equivalence review are complete.

The historical COMSOL screenshot supplied by the user shows approximately 39.514 MPa and 50,427 degrees of freedom. The v2027 tutorial model used here has different mesh or load settings and gives 429.326 MPa; the historical screenshot value is therefore not mixed into this comparison.

## 14. Conclusion

The current evidence shows measured reductions of 25.52% in maximum von Mises stress and 19.31% in maximum displacement for the reinforced candidate. These values support further evaluation, not a final optimization claim. Finalization requires a confirmed solved MPH, boundary-equivalence verification, three mesh levels, and extraction of strain, principal stress, mass, and safety factor.

## 15. Technical Skills Demonstrated

- Imported geometry and MPH inspection.
- Java COMSOL API use for geometry, physics, mesh, solver execution, and numerical evaluation.
- Solid Mechanics, Linear Elastic Material, loads, and Fixed Constraint configuration.
- Tetrahedral meshing, solver-log inspection, and `MaxVolume` result extraction.
- Python-based orchestration and analysis workflow using NumPy, pandas, and Matplotlib.
- Preparation of clearly titled result maps with units, color scales, and legends; final COMSOL exports are pending reconnection.

## Repository Structure

```text
Bracket_Optimization/
├── Models/        # Initial and reinforced-candidate MPH files
├── Python/        # COMSOL batch orchestration and result analysis
├── Data/          # COMSOL-exported metrics for each design
├── Results/       # Initial, optimized, and comparative results
├── Figures/       # Report-ready comparison charts
├── Reports/       # French LinkedIn draft
├── README.md      # English technical documentation
└── README_FR.md   # French version
```

The workflow follows the comparative reporting approach in the [M8 combination-wrench project](https://github.com/gastonkamdem/Projet_COMSOL_Multiphysics/tree/main/1_Statique_et_assemblages/cle_M8_flexion).
