# Dataset

This folder contains `bank-additional-full.csv`, the full UCI Bank Marketing dataset used in the assessment notebook.

- 41,188 observations
- 20 input variables and 1 binary target (`y`)
- May 2008–November 2010
- CSV delimiter: semicolon (`;`)

## Source and attribution

Moro, S., Rita, P., & Cortez, P. (2014). *Bank Marketing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306.

Source page: https://archive.ics.uci.edu/dataset/222/bank+marketing

License: Creative Commons Attribution 4.0 International (CC BY 4.0). Retain the attribution when redistributing or adapting the dataset.

The notebook loads this file using `pd.read_csv(..., sep=";")`.
