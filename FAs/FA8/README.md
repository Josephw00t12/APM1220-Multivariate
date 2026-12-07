# APM1220 Formative Assessment 8
## Cluster Analysis: Hierarchical, Nonhierarchical, and Model-Based Clustering

**Authors:** Joseph Raphael Espiritu and Spike Patayon  
**Course:** APM1220 – Applied Multivariate Data Analysis  
**Environment:** Google Colab / Python

## Project overview

This project conducts exploratory cluster analysis on the UCI Wholesale Customers Dataset. The dataset contains 440 wholesale customers and eight variables: six numerical annual spending variables and two supplementary categorical variables.

The objective is to identify meaningful customer segments based on spending patterns across Fresh, Milk, Grocery, Frozen, Detergents_Paper, and Delicassen. `Channel` and `Region` are excluded from the clustering inputs and are used only to profile and interpret the resulting segments.

## Dataset

The dataset is attributed to:

Cardoso, M. (2013). *Wholesale customers* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5030X

The original compressed dataset is stored at `data/wholesale+customers.zip` in this repository. It can also be obtained from the [official UCI dataset page](https://archive.ics.uci.edu/dataset/292/wholesale+customers).

## Analysis workflow

1. **Data exploration and preparation:** descriptive statistics, distribution and skewness analysis, Pearson correlations, IQR outlier screening, `log1p()` transformation, and Z-score standardization.
2. **Hierarchical clustering:** Euclidean distances, Ward's linkage, Complete linkage, dendrograms, and silhouette comparisons.
3. **K-Means clustering:** K = 2–6, k-means++ initialization, 50 initializations per candidate K, WCSS, silhouette scores, centroids, and PCA visualization.
4. **Model-based clustering:** Gaussian mixture models with K = 1–8 and four covariance structures (full, tied, diagonal, and spherical), evaluated using BIC; component means, mixing proportions, and posterior membership probabilities are examined.
5. **Cluster interpretation and comparison:** original-scale spending profiles, Channel and Region composition, between-cluster variance ratios, Adjusted Rand Index (ARI), Normalized Mutual Information (NMI), and outlier/uncertainty diagnostics.

## Main results reported in the notebook

- **Ward's hierarchical clustering:** K = 2; cluster sizes 262 and 178; average silhouette score 0.2585.
- **Complete linkage:** K = 2; cluster sizes 402 and 38; average silhouette score 0.3220.
- **K-Means:** K = 2; cluster sizes 252 and 188; WCSS 1,844.0641; average silhouette score 0.2903.
- **Gaussian mixture model:** K = 3 with full covariance; BIC 6,268.9753; assigned cluster sizes 66, 224, and 150; model converged after 13 iterations.
- **GMM posterior diagnostics:** average maximum posterior membership probability 0.9227; 36 observations were flagged as potentially uncertain using a 0.70 threshold.
- **PCA visualization:** the first two components explain 71.27% of the variance (44.08% and 27.19%).

The notebook recommends K-Means as the primary operational segmentation for this analysis because its two clusters are relatively balanced and interpretable, while GMM is retained as a complementary probabilistic segmentation. These are exploratory findings based on the observed data and should not be interpreted as proof of future business performance.

## Repository contents

- `FA8_Espiritu_Patayon.ipynb` – executed source notebook (add the final notebook file separately).
- `FA8_Espiritu_Patayon.html` – rendered HTML report (add separately, if included in the submission).
- `FA8_Espiritu_Patayon.pdf` – rendered PDF report (add separately, if included in the submission).
- `data/wholesale+customers.zip` – original compressed dataset.
- `figures/` – PNG copies of the 15 figures rendered in the supplied notebook.
- `requirements.txt` – Python dependencies used by the analysis.

## Reproducing the analysis in Google Colab

1. Open `FA8_Espiritu_Patayon.ipynb` in Google Colab.
2. Upload `data/wholesale+customers.zip` to the Colab session so that the file is available at `/content/wholesale+customers.zip`, matching the dataset path in the notebook. If you choose another location, update the `pd.read_csv()` path accordingly.
3. Run the notebook cells from top to bottom.
4. Confirm that all tables and figures are generated and that the clustering model cells complete successfully.
5. Save or download the executed notebook. Export HTML or PDF separately for the rendered report.

The notebook uses a fixed random state for the clustering procedures to support reproducibility. Exact output details can vary slightly if package versions or runtime environments differ.

## References

Cardoso, M. (2013). *Wholesale customers* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5030X

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., del Río, J. F., Wiebe, M., Peterson, P., Gérard-Marchant, P., Sheppard, K., Reddy, T., Weckesser, W., Abbasi, H., Gohlke, C., & Oliphant, T. E. (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2
