# Customer Segmentation

Customer Segmentation is a small Python machine-learning project that groups mall customers by annual income and spending behavior using K-means clustering. The project loads a local CSV dataset, encodes the customer's gender, removes the customer identifier, clusters the annual-income/spending-score pairs, and displays the resulting segments in a scatter plot.

The repository contains an executable example script rather than a reusable library or web application. Running `main.py` opens a Matplotlib window containing four customer clusters and their centroids.

## Features

- Loads mall-customer data from a CSV file with pandas.
- Encodes `Gender` as numeric values.
- Removes `CustomerID` before model input.
- Uses K-means clustering with `k-means++` initialization.
- Creates four clusters with a fixed random state for reproducible initialization.
- Produces a color-coded scatter plot of customers and cluster centroids.
- Includes commented alternatives for exploratory data analysis, an elbow plot, feature scaling, and a five-cluster experiment.

## Project Structure

```text
customer_segmentation/
|-- Mall_Customers.csv    # 200 customer records
|-- main.py               # Data loading, clustering, and visualization script
|-- requirements.txt      # Python package dependencies
|-- .venv/                # Optional local virtual environment
`-- README.md             # Project documentation
```

The `.venv` directory is environment-specific and normally should not be committed to source control.

## Dataset

The dataset is [Mall_Customers.csv](Mall_Customers.csv). It contains 200 rows and five columns:

| Column | Description | Data type | Example |
|---|---|---|---|
| `CustomerID` | Unique integer identifier for a customer | Integer | `1` |
| `Gender` | Customer gender | Text | `Male`, `Female` |
| `Age` | Customer age in years | Integer | `19` |
| `Annual Income (k$)` | Annual income in thousands of dollars | Integer | `15` |
| `Spending Score (1-100)` | Mall-assigned spending score from 1 to 100 | Integer | `39` |

Summary statistics:

| Feature | Minimum | Mean | Maximum |
|---|---:|---:|---:|
| Age | 18 | 38.85 | 70 |
| Annual Income (k$) | 15 | 60.56 | 137 |
| Spending Score (1-100) | 1 | 50.20 | 99 |

The current dataset has no code in the script that performs missing-value imputation or outlier removal. The repository has no tests or separate data-validation module.

## How It Works

The data-processing and clustering pipeline in [main.py](main.py) is:

1. Import pandas, NumPy, Matplotlib, seaborn, and scikit-learn.
2. Read `Mall_Customers.csv`.
3. Map `Gender` to numeric values: `Male` becomes `0` and `Female` becomes `1`.
4. Drop `CustomerID` to leave the model-ready columns.
5. Select columns 2 and 3 with `x.iloc[:, [2, 3]]`. With the transformed column order, these are:
   - Annual Income (`Annual Income (k$)`) as the horizontal value.
   - Spending Score (`Spending Score (1-100)`) as the vertical value.
6. Fit `KMeans(n_clusters=4, init="k-means++", random_state=2)`.
7. Predict a cluster label for each customer.
8. Plot each cluster in a separate color and plot cluster centers in cyan.

The script does not persist assignments back to a CSV or save the trained model. It also does not print cluster membership in its current active code.

## Clustering Method

K-means partitions observations by minimizing within-cluster variation. The implementation uses scikit-learn's `KMeans` estimator with:

- `n_clusters=4`
- `init="k-means++"` for well-separated initial cluster centers
- `random_state=2` for repeatable initialization

The active implementation operates on raw, unscaled annual-income and spending-score values. Because these two values use the same general plotting scale but have different units and distributions, scaling may be evaluated in future work. The script contains a `StandardScaler` import and commented code for a scaled experiment, but scaling is not enabled in the active pipeline.

The commented elbow-plot block computes WCSS for 1 through 10 clusters. This provides a way to investigate whether four clusters is a suitable value, although the elbow method is not executed by the current script.

## Installation

### Prerequisites

- Windows or another operating environment capable of running Matplotlib GUI applications
- Python 3.13 or a compatible Python 3 release
- `pip`
- A graphical desktop session for the plot window

The repository's existing `.venv` was created with Python 3.13.7. A new virtual environment is recommended rather than installing dependencies globally.

### Windows

From the repository root:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation, activate it from Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The active script currently contains a Windows-specific absolute CSV path. Linux and macOS users must change it to a portable path as described below before running.

## Running the Project

On Windows, from the repository root:

```powershell
python main.py
```

A Matplotlib window named `Figure 1` will open. It shows:

- Four customer clusters in green, red, orange, and blue.
- Cyan cluster centroids.
- A title of `Customer Segmentation`.
- Axis labels for spending score and annual income.

Use the window's close button or the Matplotlib GUI controls to close the plot.

## Configuration and Customization

### Change the Dataset Path

The CSV is currently opened with this absolute Windows path:

```python
dataframe = pd.read_csv("D:\\customer_segmentation\\Mall_Customers.csv")
```

For portability, use a path relative to the repository or the script:

```python
from pathlib import Path

data_path = Path(__file__).resolve().parent / "Mall_Customers.csv"
dataframe = pd.read_csv(data_path)
```

This also allows the project to run when the repository is located outside `D:\customer_segmentation`.

### Change the Number of Clusters

Update `n_clusters` in [main.py](main.py):

```python
kmeans = KMeans(n_clusters=5, init="k-means++", random_state=2)
y = kmeans.fit_predict(x_analyse)
```

If the active number of clusters changes to five, retain a scatter call for every cluster label. The current plot has scatter calls for labels 0 through 4, although the active model creates only four clusters.

### Enable Feature Scaling

The file contains placeholders for `StandardScaler`:

```python
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)
```

When experimenting with scaling, fit and predict using the scaled `x` array, and plot either the scaled values or inverse-transform them before displaying. Scaling changes the numerical geometry and may change cluster assignment.

### Choose a Different Feature Pair

`x_analyse` selects its features by position:

```python
x_analyse = x.iloc[:, [2, 3]].values
```

After `CustomerID` is dropped and `Gender` is mapped, the remaining positions are:

- `0`: `Gender`
- `1`: `Age`
- `2`: `Annual Income (k$)`
- `3`: `Spending Score (1-100)`

Replace these indices to experiment with another pair, while updating the plot title and labels to reflect the chosen features.

## Dependencies

The main runtime libraries are pandas, NumPy, Matplotlib, seaborn, and scikit-learn. `requirements.txt` also pins transitive packages and supporting libraries used by the environment:

- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `scikit-learn`
- `scipy`
- `cloudpickle`
- `contourpy`
- `cycler`
- `fonttools`
- `joblib`
- `kiwisolver`
- `narwhals`
- `packaging`
- `pillow`
- `pyparsing`
- `python-dateutil`
- `threadpoolctl`
- `tzdata`

Install the complete pinned set with:

```powershell
python -m pip install -r requirements.txt
```

## Known Implementation Details

- The script prints no evaluation metrics such as silhouette score or within-cluster sum of squares.
- Data inspection calls and the elbow plot are present but commented out.
- `numpy` is imported but not used by the active code.
- `seaborn` is imported but only configured in commented-out elbow-plot code.
- The active plot has its axis labels reversed:
  - The plot uses annual income on the horizontal axis.
  - The plot uses spending score on the vertical axis.
  - `plt.xlabel("Spending_Score(1-100)")` labels the horizontal axis as spending score.
  - `plt.ylabel("Annual_Income(k$)")` labels the vertical axis as annual income.
- Gender is encoded before feature selection, but gender is not selected in `x_analyse`.
- The plot is interactive and has no image-export or CSV-export step.
- A five-cluster scatter block is included and harmless while the model uses four clusters, because no points have cluster label 4.
- The CSV path and Matplotlib backend assumptions make the script primarily Windows/desktop oriented.

## Suggested Improvements

- Replace the absolute dataset path with a `pathlib`-based relative path.
- Add missing-value and data-schema validation.
- Correct the scatter-plot axis labels.
- Select a cluster count using the elbow method or silhouette analysis.
- Scale features before K-means when comparing variables with different distributions or units.
- Attach cluster labels to a copy of the original dataframe and save the segmented data.
- Export the trained model and feature-preprocessing components with joblib.
- Parameterize cluster count, random state, and input columns through command-line arguments.
- Add unit tests for data loading, preprocessing, and cluster output shape.
- Add a `Cluster Profile` summary showing the average age, income, and spending score for each segment.

## Troubleshooting

### `FileNotFoundError`

Confirm that `Mall_Customers.csv` exists at the path used in `main.py`. The current path is hard-coded to `D:\customer_segmentation\Mall_Customers.csv`; update it or use the portable `pathlib` example above.

### No Plot Window Appears

Confirm that you are running in a graphical desktop session and not only through a headless terminal. Matplotlib may require a different backend in a remote or container environment.

### Package-Import Errors

Activate the virtual environment and reinstall dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

To verify imports:

```powershell
python -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('Dependencies OK')"
```

## License

No license file is included in this repository. Use or distribution of the project should be clarified with the repository owner.
