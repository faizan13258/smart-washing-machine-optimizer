# Smart Washing Machine Decision & Resource Optimizer

## Final Project Report

**Project Domain:** Soft Computing  
**Project Type:** Educational decision-support prototype  
**Primary Techniques:** Artificial Neural Network (ANN), Fuzzy Logic and Fixed-Cycle Baseline

---

## 1. Abstract

The Smart Washing Machine Decision & Resource Optimizer is an educational prototype designed to recommend washing settings based on four input parameters: dirt level, laundry load, fabric type and water availability.

The system predicts four outputs: wash time, water consumption, detergent quantity and spin speed.

The project includes a multi-output Artificial Neural Network (ANN), a Mamdani Fuzzy Logic controller and a fixed-cycle lookup baseline. A Streamlit application provides a user interface for entering laundry details and viewing ANN predictions.

The project uses 10,000 simulated washing scenarios. The ANN achieves high evaluation scores against the simulated target values. These results demonstrate learning of the generated relationships and should not be interpreted as verified real-world washing performance.

## 2. Problem Statement

Different laundry conditions require different washing settings. A fixed washing cycle cannot represent every combination of dirt level, load size, fabric type and water availability.

The objective of this project is to develop a prototype that accepts these conditions and provides estimated washing recommendations.

The project explores soft computing techniques to handle varying input conditions and compare prediction methods with a fixed-cycle baseline.

## 3. Objectives

- Accept and validate washing-condition inputs.
- Prepare a reproducible dataset containing 10,000 scenarios.
- Develop a multi-output ANN prediction model.
- Develop a Mamdani Fuzzy Logic controller.
- Compare ANN predictions with a fixed-cycle lookup baseline.
- Provide a user-friendly Streamlit interface.
- Test input validation and fuzzy prediction behaviour.
- Document experimental results and project limitations.

## 4. Input and Output Specification

### Input parameters

| Parameter | Valid range or categories |
|---|---|
| Dirt level | 0–100 |
| Laundry load | 0.1–10 kg |
| Fabric type | Cotton, Synthetic, Delicate, Wool |
| Water availability | Low, Medium, High |

### Output parameters

| Output | Unit |
|---|---|
| Wash time | Minutes |
| Water consumption | Litres |
| Detergent quantity | Millilitres |
| Spin speed | RPM |

## 5. Dataset and Data Preparation

The project uses 10,000 generated washing scenarios.

The input dataset contains:
- Scenario ID
- Dirt level
- Laundry load
- Fabric type
- Water availability

Target outputs were generated using deterministic simulation rules. They are not measurements collected from physical washing machines.

### Data validation results

| Check | Result |
|---|---:|
| Total scenarios | 10,000 |
| Unique scenario IDs | 10,000 |
| Validation errors | 0 |
| Missing-value validation | PASS |
| Required columns | PASS |
| Supported input ranges and categories | PASS |

### Scenario statistics

| Parameter | Average | Minimum | Maximum |
|---|---:|---:|---:|
| Dirt level | 50.62 | 0 | 100 |
| Laundry load (kg) | 5.07 | 0.10 | 10.00 |

### Fabric distribution

| Fabric | Scenarios |
|---|---:|
| Cotton | 2,522 |
| Delicate | 2,424 |
| Synthetic | 2,499 |
| Wool | 2,555 |

### Water availability distribution

| Category | Scenarios |
|---|---:|
| High | 3,311 |
| Low | 3,367 |
| Medium | 3,322 |

### ANN data split

The dataset was divided into:
- Training: 7,000 scenarios (70%)
- Validation: 1,500 scenarios (15%)
- Testing: 1,500 scenarios (15%)

## 6. System Architecture

The project workflow is:

1. Generate washing scenarios.
2. Validate and prepare the dataset.
3. Train and evaluate the ANN.
4. Develop the fixed-cycle baseline.
5. Implement the Fuzzy Logic controller.
6. Generate washing recommendations.
7. Display ANN predictions through the Streamlit application.
8. Store evaluation results, graphs and documentation.

## 7. Artificial Neural Network

A multi-output Artificial Neural Network was developed using Scikit-learn's MLPRegressor.

### Configuration

| Setting | Value |
|---|---|
| Model | MLPRegressor |
| Hidden layers | 64, 32 neurons |
| Activation | ReLU |
| Optimizer | Adam |
| Random state | 42 |
| Training samples | 7,000 |
| Validation samples | 1,500 |
| Test samples | 1,500 |

The model predicts all four washing outputs from the four input features. Preprocessing and target scaling are stored with the trained model.

### ANN test results

| Output | MAE | RMSE | R² |
|---|---:|---:|---:|
| Wash time | 0.1583 | 0.2013 | 0.999888 |
| Water consumption | 0.2124 | 0.2663 | 0.999894 |
| Detergent | 0.1249 | 0.1559 | 0.999925 |
| Spin speed | 1.3700 | 1.7166 | 0.999890 |

MAE and RMSE are expressed in each output's respective unit.

The high R² values indicate that the ANN closely learned the simulated target relationships. They do not establish real-world accuracy because the target values are generated by deterministic rules.

## 8. Fixed-Cycle Baseline Comparison

A fixed-cycle lookup method was implemented as a reference baseline.

The ANN and baseline were evaluated on the same validation and test records.

### Test-set comparison

| Output | ANN MAE | Baseline MAE |
|---|---:|---:|
| Wash time | 0.1583 | 5.1815 |
| Water consumption | 0.2124 | 7.7712 |
| Detergent | 0.1249 | 4.9293 |
| Spin speed | 1.3700 | 11.1037 |

The ANN has a lower test MAE than the fixed-cycle lookup baseline for all four outputs in this simulated evaluation.

This comparison measures agreement with simulated target values. It does not prove actual water, energy or detergent savings on a physical washing machine.

Detailed evidence is available in:
- `report/step4_baseline_metrics.csv`
- `report/step4_comparison.csv`
- `results/step4_baseline_vs_ann.png`

## 9. Fuzzy Logic Controller

A Mamdani Fuzzy Logic controller was implemented using Scikit-Fuzzy.

### Inputs
- Dirt level
- Laundry load
- Water availability

### Outputs
- Wash time
- Water consumption
- Detergent quantity
- Spin speed

The controller uses triangular membership functions and a rule base covering combinations of three dirt levels, three load levels and three water-availability levels, resulting in 27 rules.

Fabric type is handled through a post-inference spin-speed cap:
- Cotton: 1200 RPM
- Synthetic: 900 RPM
- Delicate: 700 RPM
- Wool: 600 RPM

The water categories are represented internally using design values: Low = 20, Medium = 60 and High = 100.

These membership functions, category mappings and limits are design assumptions for the educational prototype, not experimentally calibrated machine settings.

### Fuzzy Logic testing

Five unit tests were executed successfully:

1. Normal prediction
2. Boundary inputs
3. Fabric-specific spin limits
4. Invalid inputs
5. Missing inputs

**Observed result:** 5 tests passed.

A Scikit-Fuzzy deprecation warning was observed during testing. It did not cause the tests to fail.

## 10. Streamlit Application

The Streamlit application is available at `app/step5_app.py`.

It provides:
- Dirt-level input
- Laundry-load input
- Fabric selection
- Water-availability selection
- ANN-based washing predictions
- Four output metric displays
- Prediction details in tabular form
- CSV download functionality

The interface also displays a notice explaining that predictions are based on simulated training targets.

### Run instructions

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the application from the repository root:

```bash
python -m streamlit run app/step5_app.py
```

The terminal displays the local application address.

### Run Fuzzy Logic tests

```bash
python -m unittest src.test_fuzzy_logic -v
```

## 11. Project Results and Evidence

The repository contains the following evidence:

| Evidence | File |
|---|---|
| ANN metrics | `results/ann_metrics.csv` |
| ANN test predictions | `results/ann_test_predictions.csv` |
| ANN validation predictions | `results/ann_validation_predictions.csv` |
| ANN loss curve | `results/ann_loss_curve.png` |
| ANN output prediction graphs | `results/ann_*_prediction.png` |
| Baseline comparison graph | `results/step4_baseline_vs_ann.png` |
| Data quality report | `report/data_quality_report.md` |
| Scenario analysis | `report/scenario_analysis.md` |
| Fuzzy Logic tests | `src/test_fuzzy_logic.py` |
| Saved ANN model | `models/washing_machine_ann.joblib` |

## 12. Limitations

1. The dataset contains simulated scenarios and generated target values, not real washing-machine observations.
2. ANN performance metrics measure agreement with generated targets and cannot establish physical-machine performance.
3. Fuzzy membership functions and rules are manually designed and require expert or experimental validation.
4. The Fuzzy Logic controller does not yet have a documented quantitative comparison against the ANN and fixed-cycle baseline.
5. Fabric type affects the Fuzzy Logic spin-speed cap, rather than directly participating in its fuzzy inference rules.
6. A complete Genetic Algorithm optimization implementation is not currently available. Therefore, chromosome encoding, fitness optimization, selection, crossover, mutation and optimization results are not claimed as completed.
7. Energy consumption, cleaning quality, fabric damage and real-world resource savings have not been experimentally measured.

## 13. Future Scope

- Implement and validate a complete Genetic Algorithm optimizer.
- Define and justify an optimization fitness function with washing-quality and fabric-safety constraints.
- Compare ANN, Fuzzy Logic, baseline and optimized recommendations using common scenarios.
- Obtain real washing-machine data for calibration and evaluation.
- Add energy-consumption estimation.
- Improve visual comparison and reporting in the application.
- Perform hardware-based validation before making real-world performance claims.

## 14. Conclusion

The project demonstrates an educational washing-decision prototype using ANN, Fuzzy Logic and a fixed-cycle baseline.

The ANN achieved high scores against the generated simulated targets and showed lower test MAE than the fixed-cycle baseline across all four outputs. The Fuzzy Logic controller was implemented and passed five unit tests. A Streamlit interface supports ANN-based predictions and CSV export.

The project provides a foundation for further work in optimization and real-world validation. A complete Genetic Algorithm and physical-machine testing remain open tasks.

## 15. References and Tools

- Python documentation: https://docs.python.org/3/
- NumPy: https://numpy.org/
- Pandas: https://pandas.pydata.org/
- Scikit-learn: https://scikit-learn.org/
- Scikit-Fuzzy: https://scikit-fuzzy.readthedocs.io/
- Streamlit: https://docs.streamlit.io/
- Matplotlib: https://matplotlib.org/

Project-specific dataset generation, preprocessing, model code, metrics and test evidence are maintained in this repository.

---

**Report note:** This report describes the implementation and evidence available in the project repository. Features or experiments not implemented or observed are explicitly identified as pending or limited.

------

## Low-Water Testing and Recovery Validation

Three low-water scenarios were tested through the Streamlit application.

| Scenario | Dirt | Load (kg) | ANN Status | Fuzzy Status |
|---|---:|---:|---|---|
| Light load | 10 | 0.1 | PASS | PASS |
| Medium load | 50 | 5 | PASS | PASS |
| Heavy load | 100 | 10 | PASS | PASS |

Both controllers generated predictions successfully in all three cases.

A missing-model recovery test was also performed. After temporarily renaming the saved ANN model, the application displayed an appropriate error message, continued to run the Fuzzy Logic controller, and reported that ANN comparison was unavailable. The ANN model was subsequently restored successfully.

**Limitation:** Low-water warnings are displayed, but physical water feasibility is not verified. In the heavy-load test, the ANN predicted 123.15 L of water despite Low water availability. These outputs are based on simulated training targets and design assumptions.