# Entity Attribute Distribution Visualization with Non-linear Scaling

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Matplotlib](https://img.shields.io/badge/matplotlib-3.5%2B-orange)

## 📌 Project Overview
This repository provides a top-tier academic visualization script designed to handle highly skewed cross-sectional data (e.g., entity counts with extreme right-tail outliers). By implementing a customized piecewise non-linear scale (`matplotlib.ticker`), it elegantly compresses extreme values while preserving linear visual interpretability for the majority of the distribution. 



## 🛠 Environmental Requirements
- Python 3.8+
- Matplotlib
- Pandas
- Numpy
- Openpyxl (for reading Excel datasets)

## 🚀 Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/academic-nonlinear-vis.git](https://github.com/your-username/academic-nonlinear-vis.git)
   cd academic-nonlinear-vis
Install the required dependencies:

Bash
pip install -r requirements.txt
📊 Usage Guide
Place your raw dataset (data.xlsx) in the root directory. Ensure it contains the columns X_firm, Z_status, and Y_count.

Run the visualization script:

Bash
python src/visualization_scale.py
The script will output publication-ready figures in both standard and vector formats:

Fig_Distribution_NonLinear.png (for quick preview, 300 DPI)

Fig_Distribution_NonLinear.svg (for lossless academic paper embedding)

🔬 Methodology & Implementation Notes
When dealing with economic or corporate micro-data, distributions are frequently heavily skewed (e.g., Zipf's law or Pareto distributions). Standard linear scales render the majority of observations illegible, while logarithmic scales often obscure absolute additive differences.

This script maps the data space to the visual coordinate space using a piecewise linear transformation:

[0, 400] translates to a 1:1 visual ratio.

[400, 1200] is compressed by a factor of 2.

[1200, 2400] is compressed by a factor of 3.

This guarantees both visual parity for standard observations and bounded representation for extreme outliers, adhering to the strict aesthetic guidelines of leading economic and financial journals (grayscale palette, uncluttered gridlines, and bold, readable typography).


```text
# requirements.txt
pandas>=1.3.0
matplotlib>=3.5.0
numpy>=1.21.0
openpyxl>=3.0.0
Plaintext
# .gitignore
# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
macOS/

# Python specific
__pycache__/
*.py[cod]
*$py.class
*.so

# Data sets (Prevent data leakage)
*.csv
*.xlsx
*.xls
*.dta
*.sas7bdat
data/
raw_data/
temp/

# Output figures
*.png
*.pdf
*.svg
*.eps

# IDEs
.idea/
.vscode/
*.swp
*.swo
