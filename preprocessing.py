# ==========================================
# DAY 42: ENCODING AND SCALING
# FILE: preprocessing.py
# ==========================================

import pandas as pd
import os

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder


# STEP 1: LOAD DATASET

file_path = "cleaned_customer_churn.csv"

df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)


# STEP 2: SEPARATE FEATURES AND TARGET

X = df.drop(columns=["Churn"])
y = df["Churn"]

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)


# STEP 3: IDENTIFY NUMERICAL AND CATEGORICAL FEATURES

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns

categorical_features = X.select_dtypes(
    include=["object", "category", "bool"]
).columns

print("\nNumerical Features:", list(numeric_features))
print("Categorical Features:", list(categorical_features))


# STEP 4: NUMERICAL PIPELINE

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])


# STEP 5: CATEGORICAL PIPELINE

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


# STEP 6: COLUMN TRANSFORMER

preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])


# STEP 7: APPLY PREPROCESSING

X_processed = preprocessor.fit_transform(X)

print("\nPreprocessing Completed Successfully!")
print("Original Shape:", X.shape)
print("Processed Shape:", X_processed.shape)