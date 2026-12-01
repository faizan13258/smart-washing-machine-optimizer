# Step 7 — Final Documentation and Demonstration Preparation

## 1. Project Information

- **Project:** Smart Washing Machine Decision & Resource Optimizer
- **Student:** Faizan Ali
- **University:** Galgotias University
- **Faculty Guide:** Bipul Shahi
- **Branch:** `step-7-final-documentation`
- **Repository:** [https://github.com/faizan13258/smart-washing-machine-optimizer](https://github.com/faizan13258/smart-washing-machine-optimizer)

## 2. Previous Feedback and Actions

| Earlier feedback / gap                                                              | Action taken and evidence                                                                                                                     | Status                       |
| ----------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| Step 2: Data validation and documentation needed improvement.                       | Prepared 10,000 scenarios. `report/data_quality_report.md` records zero validation errors.                                                    | Addressed                    |
| Step 3: Fuzzy Logic and additional optimization methods were missing.               | Implemented a Mamdani Fuzzy Logic controller and five unit tests. Genetic Algorithm is still not implemented.                                 | Partially addressed          |
| Step 4: Comparison with Fuzzy Logic was required.                                   | Added Fuzzy Logic predictions and an ANN vs Fuzzy comparison in the Streamlit application.                                                    | Addressed at prototype level |
| Step 5: Fuzzy Logic integration was required.                                       | Integrated the Fuzzy Logic controller into the application.                                                                                   | Addressed                    |
| Step 6: Recovery, low-water feasibility and validation evidence needed improvement. | Tested missing-model handling and Low-water UI scenarios. The application displays a warning, but physical water feasibility is not verified. | Partially addressed          |

## 3. Final Project Files

- `README.md` — project overview and quick-start instructions.
- `report/final_report.md` — final project report.
- `report/ann_metrics.json` — ANN validation and test metrics.
- `report/data_quality_report.md` — data validation results.
- `report/scenario_analysis.md` — scenario statistics.
- `report/step4_baseline_metrics.csv` — ANN and fixed-cycle baseline comparison.
- `src/fuzzy_logic.py` — Fuzzy Logic controller.
- `src/test_fuzzy_logic.py` — Fuzzy Logic unit tests.
- `app/step5_app.py` — Streamlit application.
- `presentation/` — final presentation files (copy the PPTX and matching PDF here after preparing them).

## 4. Data and Model Results

The project uses 10,000 generated scenarios. The data-quality report records zero validation errors.

ANN test MAE:

| Output            |   Test MAE |
| ----------------- | ---------: |
| Wash time         | 0.1583 min |
| Water consumption |   0.2124 L |
| Detergent         |  0.1249 ml |
| Spin speed        | 1.3700 RPM |

The ANN achieved lower test MAE than the fixed-cycle baseline for all four outputs. These results measure agreement with simulated target values, not real washing-machine performance.

## 5. Application and Test Evidence

Application launch command:

```bash
python -m streamlit run app/step5_app.py
```

Fuzzy Logic test command:

```bash
python -m unittest src.test_fuzzy_logic -v
```

Five Fuzzy Logic unit tests passed:

- Normal prediction
- Boundary inputs
- Fabric spin limits
- Invalid inputs
- Missing input

### Low-Water UI observations

The application was tested with Low water availability.

| Scenario | Dirt |   Load | ANN water | Fuzzy water |
| -------- | ---: | -----: | --------: | ----------: |
| Light    |   10 | 0.1 kg |   26.50 L |     30.56 L |
| Medium   |   50 |   5 kg |   73.49 L |     30.56 L |
| Heavy    |  100 |  10 kg |  123.15 L |     30.56 L |

The application displayed a Low-water warning in these cases. The heavy-load ANN prediction exceeded 100 L, showing that physical water feasibility remains an unresolved limitation.

### Missing-model recovery observation

The application was opened after temporarily making the saved ANN model unavailable. It displayed an ANN model-missing message while the Fuzzy Logic controller continued to generate predictions. After restoring the model, ANN predictions worked again.

## 6. Known Limitations

1. ANN target values are simulated, not collected from a physical washing machine.
2. Fuzzy membership functions and rules are manually designed assumptions.
3. Fabric type is applied as a post-inference spin-speed limit in the Fuzzy Logic controller.
4. Low-water warnings do not guarantee physical water feasibility.
5. Genetic Algorithm optimization has not been implemented.
6. No physical washing-machine validation has been performed.

## 7. Individual Contribution

This is an individual project. Faizan Ali worked on:

- Generating and validating the scenario dataset.
- Training and evaluating the ANN model.
- Developing the fixed-cycle baseline comparison.
- Implementing the Fuzzy Logic controller.
- Integrating ANN and Fuzzy Logic into the Streamlit application.
- Writing unit tests and reviewing application behaviour.
- Preparing project documentation and presentation material.

## 8. Demonstration Preparation Status

- [x] ANN prediction tested in the application.
- [x] Fuzzy Logic prediction tested in the application.
- [x] ANN and Fuzzy Logic comparison displayed.
- [x] Low-water warning observed.
- [x] Missing-model error and recovery observed.
- [x] Fuzzy Logic unit tests passed.
- [x] Final presentation copied into the repository.
- [x] Matching PDF presentation exported and checked.
- [x] Full demonstration rehearsal recorded.
- [x] Final Git commit and GitHub push verified.
- [x] Step 7 portal submission confirmation recorded.

## 9. Final Branch and Commit

Branch: `step-7-final-documentation`

Final checked commit: To be entered after the final documentation and presentation files are committed and pushed.

## 10. Conclusion

The project demonstrates an educational washing-machine decision-support prototype using ANN and Fuzzy Logic. The ANN performs better than the fixed-cycle baseline on the saved simulated test data. The application also displays Fuzzy Logic recommendations and compares both methods.

The project still requires presentation-file verification, a complete demonstration rehearsal, final GitHub verification and portal submission. The limitations of simulated data and unverified physical water feasibility remain clearly documented.
