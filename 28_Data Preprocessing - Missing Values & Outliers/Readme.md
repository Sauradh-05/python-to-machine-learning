# Data Preprocessing - Missing Values & Outliers

This repository covers the fundamentals of **Data Preprocessing using Python, Pandas, and NumPy**.

Real-world datasets often contain missing values, inconsistent information, and unusually high or low observations. These issues can affect data analysis, statistical calculations, and machine learning model performance.

In this practice, I explored different techniques for identifying and handling missing values and detecting potential outliers. The programs use a Student Performance Dataset to demonstrate these concepts through practical Python implementations.

## 📚 Topics Covered

### 1. Understanding Missing Values

Missing values occur when certain observations are not available in a dataset. They can appear due to incomplete data collection, incorrect data entry, or problems during data storage.

Before handling missing values, it is important to identify how many values are missing and which columns are affected.

**Concepts Practised:**

- Identifying missing values using `isnull()` and `isna()`.
- Counting missing values using `sum()`.
- Understanding the impact of missing data.
- Checking missing-value distribution across columns.

### 2. Missing Value Imputation Techniques

Imputation is the process of replacing missing values with suitable estimated values instead of automatically removing incomplete records.

Different imputation techniques are useful for different types of data.

**Mean Imputation**

Mean imputation replaces missing numerical values with the average of the available observations. It is generally suitable for numerical data without significant skewness or extreme values.

**Median Imputation**

Median imputation replaces missing numerical values with the middle value of the dataset. It is often preferred when the data contains outliers or is skewed because the median is less affected by extreme observations.

**Mode Imputation**

Mode imputation replaces missing values with the most frequently occurring value. It is commonly used for categorical columns such as gender, department, or course type.

**Dropping Missing Values**

The `dropna()` method removes rows or columns containing missing values. This approach can be useful when only a small number of observations are incomplete, but excessive removal can result in valuable information being lost.

### 3. Understanding Outliers

Outliers are observations that differ considerably from the general pattern of a dataset.

For example, if most students score between 50 and 85 marks but one student has a recorded score of 250, that observation should be investigated.

Outliers can occur because of incorrect data entry, measurement errors, unusual events, or genuine variations in the data.

They can influence statistical measures such as mean and standard deviation and may affect machine learning algorithms that are sensitive to extreme values.

### 4. Outlier Detection Using the IQR Method

The Interquartile Range (IQR) method identifies potential outliers by examining the spread of the middle 50% of the observations.

It uses three important statistical measures:

- Q1 (First Quartile): The 25th percentile of the data.
- Q3 (Third Quartile): The 75th percentile of the data.
- IQR: The difference between Q3 and Q1.

The IQR is calculated as:

`IQR = Q3 - Q1`

The lower and upper boundaries are:

`Lower Bound = Q1 - 1.5 × IQR`

`Upper Bound = Q3 + 1.5 × IQR`

Observations outside these boundaries are flagged as potential outliers.

This technique is particularly useful when working with skewed numerical distributions because it relies on quartiles rather than the mean and standard deviation.

### 5. Outlier Detection Using the Z-Score Method

The Z-score method measures how far an observation is from the mean in terms of standard deviations.

It helps identify values that are unusually far from the average.

A commonly used threshold is:

- Z-score greater than +3: Potential upper outlier.
- Z-score less than -3: Potential lower outlier.
- Z-score between -3 and +3: Not flagged by this threshold.

The method is generally more suitable for approximately normally distributed numerical data.

Unlike the IQR method, the Z-score method uses the mean and standard deviation, making it more sensitive to extreme values.

### 6. Complete Data Preprocessing Workflow

The final practice combines missing-value imputation and outlier detection into a single preprocessing workflow.

The process includes checking missing values, selecting an appropriate imputation strategy, calculating IQR boundaries, identifying potential outliers, and creating a cleaned dataset.

This demonstrates how individual preprocessing techniques can be combined when preparing data for further analysis.

## 💻 Programs Overview

This repository contains four Python programs that demonstrate different techniques for handling missing values and detecting outliers.

**01. Missing Values Imputation – `01_missing_values_imputation.py`**

This program focuses on identifying and handling missing values in a dataset. It demonstrates how to use `isnull()` and `sum()` to identify missing entries and how to apply Mean, Median, and Mode Imputation. It also covers the `dropna()` method to understand how incomplete rows can be removed from a dataset.

**02. Outlier Detection Using IQR – `02_outliers_iqr_method.py`**

This program demonstrates how to detect potential outliers using the Interquartile Range method. It calculates Q1, Q3, and IQR, establishes the lower and upper boundaries, and identifies observations that fall outside these limits. It also demonstrates how to filter potential outliers from the dataset.

**03. Outlier Detection Using Z-Score – `03_outliers_zscore_method.py`**

This program explores the Z-Score method for identifying unusually high or low values. It calculates the mean and standard deviation of the dataset and uses them to calculate the Z-score for each observation. A commonly used threshold of ±3 is applied to flag potential outliers.

**04. Complete Data Preprocessing – `04_complete_preprocessing.py`**

This program combines missing-value handling and outlier detection into a single preprocessing workflow. It first identifies missing values and handles them using median imputation. After that, it applies the IQR method to detect potential outliers and creates a filtered dataset. This program helps understand how multiple preprocessing techniques can work together when preparing data for further analysis and machine learning.

## 🛠️ Technologies Used

- **Python:** Programming language used to implement preprocessing techniques.
- **Pandas:** Used for data manipulation, identifying missing values, and handling DataFrames.
- **NumPy:** Used for numerical operations and working with missing numerical values.

## ▶️ How to Run the Programs

**Step 1:** Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

**Step 2:** Navigate to the project directory.

```bash
cd Data-Preprocessing-Missing-Values-Outliers
```

**Step 3:** Install the required libraries.

```bash
pip install pandas numpy
```

**Step 4:** Run any Python program.

```bash
python 01_missing_values_imputation.py
```

You can run the remaining programs individually by changing the filename.

## 🎯 Learning Outcomes

After completing these practical exercises, I gained an understanding of:

- Identifying and analysing missing values in datasets.
- Selecting suitable imputation strategies for numerical and categorical data.
- Understanding the difference between mean, median, and mode imputation.
- Detecting potential outliers using the IQR method.
- Calculating Z-scores and understanding standard deviation.
- Combining preprocessing techniques into a practical data-cleaning workflow.
- Understanding why data preprocessing is an important step before machine learning.

## 💡 Key Takeaway

Data preprocessing is not just about removing missing values or deleting extreme observations. It is about understanding the dataset, identifying potential problems, and selecting appropriate techniques to make the data more reliable.

A well-prepared dataset provides a stronger foundation for Exploratory Data Analysis (EDA), statistical analysis, and Machine Learning.

---

**Python & Machine Learning Journey**

Learning Python, Statistics, Data Analysis, and Machine Learning through consistent practice and practical implementation.