# APM1220 – Summative Assessment 2
## Applied Multivariate Data Analysis

**Researchers:** Joseph Raphael M. Espiritu and Spike Lee-Roy V. Patayon

This repository contains the notebook, dataset, and report outputs for APM1220 Summative Assessment 2. The project applies supervised classification and unsupervised multivariate methods to the UCI Bank Marketing dataset.

## Research objective

The project examines customer, campaign, and socioeconomic characteristics associated with whether a client subscribed to a bank term deposit. The same real-world dataset is used across the assessment wherever appropriate.

## Dataset

- **Dataset:** UCI Bank Marketing – `bank-additional-full.csv`
- **Observations:** 41,188
- **Columns:** 21 (20 input variables and the binary target `y`)
- **Period:** May 2008 to November 2010
- **Outcome:** `y` — whether the client subscribed to a term deposit (`yes` / `no`)
- **Source:** [UCI Machine Learning Repository – Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **Dataset DOI:** https://doi.org/10.24432/C5K306
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

The `dataset/` folder contains the exact `bank-additional-full.csv` file used by the notebook. The file is distributed under the license stated by UCI. Please retain the attribution below when reusing it.

### Dataset attribution

Moro, S., Rita, P., & Cortez, P. (2014). *Bank Marketing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306.

## Analyses included

| Assessment part | Methods and outputs |
|---|---|
| I. Dataset exploration and preparation | Dataset description, variable identification, descriptive statistics, visualizations, missing/unknown-value and unusual-value checks, preprocessing |
| II. Discrimination and classification | LDA, QDA, Box's M-test, confusion matrices, accuracy and classification error |
| III. Logistic regression and alternative classifiers | Binary logistic regression, coefficients, odds ratios, confidence intervals, likelihood-ratio testing, diagnostics, CART, test-set comparison, precision, recall, specificity, F1-score and balanced accuracy |
| IV. Hierarchical clustering | Euclidean distance, complete/average/Ward linkage, dendrograms and cluster profiles |
| V. Nonhierarchical and model-based clustering | K-means, elbow/WCSS, initialization, Gaussian mixture models, AIC/BIC |
| VI. Multidimensional scaling | Classical metric MDS, nonmetric MDS, stress comparisons and ordination plots |
| VII. Correspondence analysis | `job` × `poutcome` contingency table, profiles, chi-square test, inertia and correspondence plot |
| VIII. Integrated discussion | Comparison of supervised and unsupervised findings, limitations, applications and reproducibility |

## Repository structure

```text
.
├── SA2_Espiritu_Patayon.ipynb
├── README.md
├── requirements.txt
├── .gitignore
├── dataset/
│   ├── bank-additional-full.csv
│   └── README.md
├── scripts/
│   └── download_dataset.py
└── reports/
    ├── SA2_Espiritu_Patayon.html
    └── README.md
```

## Software and packages

- Python 3.10 or later
- Jupyter Notebook / JupyterLab / Google Colab
- NumPy
- pandas
- Matplotlib
- Seaborn
- SciPy
- scikit-learn
- statsmodels
- nbconvert (for HTML export)

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Reproducing the analysis

1. Clone or download this repository.
2. Install the dependencies with `python -m pip install -r requirements.txt`.
3. Confirm that `dataset/bank-additional-full.csv` exists. The dataset is included in this repository. If it is missing, run:

   ```bash
   python scripts/download_dataset.py
   ```

4. Open `SA2_Espiritu_Patayon.ipynb` in Jupyter or upload it to Google Colab.
5. In Colab, upload the dataset into a folder named `dataset`, or clone the repository so the notebook and `dataset/` folder share the same root.
6. Run all cells from top to bottom in a fresh kernel/runtime.
7. Review the generated tables, figures, and interpretations. Save the notebook after a successful execution.
8. Export the executed notebook to HTML:

   ```bash
   jupyter nbconvert --to html SA2_Espiritu_Patayon.ipynb --output SA2_Espiritu_Patayon.html
   ```

9. For a PDF copy, open the HTML report in Chrome or Edge, press **Ctrl+P**, select **Save as PDF**, and inspect page breaks and figure readability.

## Important methodological notes

- The classification models use a stratified 80% training / 20% test split with `random_state=42`.
- The same held-out test observations are used to compare LDA, QDA, logistic regression, and CART.
- The classification target is imbalanced. Accuracy is therefore reported together with precision, recall/sensitivity, specificity, F1-score, and balanced accuracy. A majority-class baseline is included for context.
- The clustering and MDS analyses use reproducible sampling where pairwise distance calculations would otherwise be computationally expensive. The notebook documents the sample size and random seed.
- Clusters are unsupervised groupings and should not be interpreted as predicted subscription classes.
- The UCI dataset is ordered chronologically. The notebook's random stratified split is retained to match the assessment workflow; results should not be interpreted as a time-forward deployment evaluation.
- The notebook must be freshly executed before submission. Previously saved cell outputs are not proof that the current environment can reproduce every result.

## Citation

If you use this dataset, cite:

> Moro, S., Rita, P., & Cortez, P. (2014). *Bank Marketing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306.

Dataset source and license details: [UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing).
