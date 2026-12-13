# Feature Engineering & Scaling

Feature engineering and scaling are important parts of preparing real-world data for machine learning. Raw datasets often contain numerical columns measured in different units and categorical columns stored as text. Most machine learning algorithms need these inputs to be represented in a suitable numerical form.

This practice focuses on three common preprocessing techniques: normalization, standardization, and categorical encoding. It also demonstrates how to combine these steps in a scikit-learn pipeline so that transformations are learned from the training data rather than the test data.

## Learning objectives

By completing this practice, you will be able to:

- Explain why numerical features may need to be scaled.
- Differentiate Min-Max normalization from standardization.
- Apply `MinMaxScaler` and `StandardScaler` using scikit-learn.
- Explain when one-hot encoding is suitable.
- Understand the appropriate use of label encoding.
- Build a preprocessing workflow for numerical and categorical columns.
- Avoid data leakage by splitting the dataset before fitting preprocessing steps.

## Concepts covered

### 1. Why feature scaling matters

Consider a dataset with `study_hours`, `attendance_pct`, and `previous_score`. These columns have different ranges and units. Some algorithms use distances, gradients, or regularization and can be influenced by the magnitude of the input features.

For example, distance-based algorithms such as K-Nearest Neighbors and algorithms such as Support Vector Machines can be sensitive to feature scale. Logistic regression and other gradient-based methods can also benefit from sensible scaling. Tree-based models, such as decision trees and random forests, generally do not require scaling because their splits depend on feature thresholds rather than distances between feature values.

Scaling is not automatically required for every model. It should be selected based on the algorithm and the characteristics of the dataset.

### 2. Normalization (Min-Max scaling)

Normalization commonly refers to rescaling values to a fixed range, often 0 to 1. Scikit-learn's `MinMaxScaler` performs this transformation separately for each feature.

The smallest observed value in a feature is mapped to 0 and the largest to 1. Other values are placed proportionally between them.

**When it can be useful:**
- When a model or workflow benefits from a bounded feature range.
- When features need to share a comparable scale.
- When using methods such as K-Nearest Neighbors or neural networks, depending on the data and model setup.

**Limitation:** Min-Max scaling depends on the observed minimum and maximum. Extreme values can compress the majority of observations into a narrow part of the range. New values outside the training range can also transform to values below 0 or above 1.

### 3. Standardization

Standardization transforms a feature by centering it around its mean and scaling it by its standard deviation. With `StandardScaler`, the training data for each feature will have a mean close to 0 and a standard deviation close to 1 (using the population-style calculation used by scikit-learn).

Standardization does not force values into a fixed range. Values can be negative or greater than 1.

**When it can be useful:**
- For logistic regression and linear models with regularization.
- For Support Vector Machines.
- For Principal Component Analysis.
- For other algorithms that are sensitive to feature magnitude.

Standardization is not a universal solution to outliers. Since the mean and standard deviation are affected by extreme values, robust scaling methods may be worth investigating when outliers are substantial.

### 4. Normalization vs. standardization

| Aspect | Min-Max normalization | Standardization |
|---|---|---|
| Scikit-learn class | `MinMaxScaler` | `StandardScaler` |
| Typical result | Values in a selected range, often 0–1 | Mean near 0 and standard deviation near 1 |
| Fixed range | Yes, for the fitted data range | No |
| Sensitivity to outliers | High | Can also be affected |
| Common use | When a bounded range is useful | When centered, comparable feature scales are useful |

Neither technique is always better. Test the approach that makes sense for the data and the algorithm.

### 5. Encoding categorical variables

Categorical variables contain labels such as city, product type, department, or course. Most scikit-learn estimators expect numerical input, so categories need to be represented appropriately.

#### One-hot encoding

One-hot encoding creates a separate binary column for each category. For example, a `city` column with Pune, Mumbai, and Delhi becomes three columns. A row is marked with 1 for its city and 0 for the other cities.

Use one-hot encoding for nominal categories, where there is no meaningful ranking between values. Examples include city, colour, course name, or payment method.

In scikit-learn, use `OneHotEncoder`. Setting `handle_unknown="ignore"` allows the transformer to handle a category that was not present during training.

#### Label encoding

Label encoding maps each distinct label to an integer. For example, a target containing `No` and `Yes` can be represented as 0 and 1.

It is commonly useful for encoding a classification target (`y`). However, assigning arbitrary integers to nominal input features can introduce a misleading sense of order. For example, coding Pune as 0, Mumbai as 1, and Delhi as 2 does not mean Delhi is greater than Mumbai or Pune.

For input features, choose an encoder that matches the meaning of the categories. Use ordinal encoding only when the categories genuinely have an order, and define that order explicitly.

## Dataset used

The notebook creates a small example student dataset directly in Python, so no external CSV download is required.

| Column | Description | Type |
|---|---|---|
| `study_hours` | Hours spent studying | Numerical |
| `attendance_pct` | Attendance percentage | Numerical |
| `previous_score` | Previous assessment score | Numerical |
| `city` | Student's city | Categorical |
| `course` | Course selected | Categorical |
| `passed` | Whether the student passed | Target |

This is a teaching dataset designed to demonstrate preprocessing. It is intentionally small and should not be used to draw real-world conclusions about student performance or model quality.

## Programs and notebook workflow

All exercises and solutions are provided in **`Feature_Engineering_and_Scaling.ipynb`**.

The notebook follows this sequence:

1. **Import libraries:** Load pandas, NumPy, Matplotlib, and the required scikit-learn tools.
2. **Create the dataset:** Build a small DataFrame containing numerical features, categorical features, and a target.
3. **Inspect feature ranges:** Use descriptive statistics and box plots to understand the original numerical scales.
4. **Apply Min-Max scaling:** Transform numerical features and inspect the resulting values.
5. **Apply standardization:** Transform numerical features and check the resulting means and standard deviations.
6. **Apply one-hot encoding:** Convert the `city` and `course` columns into binary indicator columns.
7. **Apply label encoding:** Convert the target labels into numerical class codes and inspect the mapping.
8. **Build a preprocessing pipeline:** Impute missing numerical values, scale numerical columns, impute categorical values, and one-hot encode categories.
9. **Train and evaluate a model:** Fit logistic regression using a train/test split and evaluate its predictions.
10. **Complete practice exercises:** Work through scaling, encoding, and scaler-comparison exercises before reviewing the solutions.

## Why the pipeline matters

A common mistake is to scale or encode the complete dataset before splitting it into training and test sets. This can allow information from the test set to influence preprocessing.

A safer workflow is:

1. Separate input features and target.
2. Split the data into training and test sets.
3. Fit imputers, scalers, and encoders using the training data only.
4. Apply the learned transformations to the test data.
5. Train the model on the transformed training data and evaluate it on the transformed test data.

The notebook uses `ColumnTransformer` to apply different preprocessing steps to numerical and categorical columns. These transformations are combined with the classifier in a scikit-learn `Pipeline`, making the workflow easier to reproduce and reducing the risk of leakage.

## Libraries used

- **Python** - programming language.
- **Pandas** - dataset creation and manipulation.
- **NumPy** - numerical operations.
- **Matplotlib** - visual inspection of feature distributions.
- **Scikit-learn** - scaling, encoding, splitting, preprocessing pipelines, classification, and evaluation.
- **Jupyter Notebook** - interactive environment for running code and documenting results.

Install the dependencies if they are not already available:

```bash
pip install numpy pandas matplotlib scikit-learn jupyter
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open `Feature_Engineering_and_Scaling.ipynb` and run the cells from top to bottom.

## Practice exercises

The notebook includes these exercises with solutions:

1. Normalize all numerical columns and verify their minimum and maximum values.
2. Standardize the numerical columns and inspect their means and standard deviations.
3. One-hot encode the city column and count the generated columns.
4. Label-encode the target and print the class mapping.
5. Replace `StandardScaler` with `MinMaxScaler` in the model pipeline and compare test accuracy on the same split.

Try each exercise yourself before running its solution. The example dataset is very small, so model accuracy can change substantially with the split. The purpose of the comparison is to understand the workflow, not to identify a universally best scaler.

## Key takeaways

- Scaling helps when an algorithm is sensitive to the magnitude of numerical features.
- Min-Max scaling maps values to a chosen range, often 0 to 1.
- Standardization centers features around 0 and scales them to unit variance.
- One-hot encoding is a useful default for nominal input categories.
- Label encoding is often suitable for target labels, but arbitrary integer codes can mislead a model when used for nominal input features.
- Fit preprocessing steps on training data only.
- A scikit-learn `Pipeline` and `ColumnTransformer` make preprocessing workflows more consistent and easier to maintain.

## Suggested next practice

Try this workflow on a real dataset with a mix of numerical and categorical columns. Compare model performance using a suitable validation strategy, and write down why you selected each preprocessing method.

---

**Practice topic:** Feature Engineering & Scaling  
**Part of:** Python & Machine Learning Journey
