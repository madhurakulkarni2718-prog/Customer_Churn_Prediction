import pandas as pd

# Load Dataset
df = pd.read_csv("Customer_Churn_Prediction_Dataset_and_Guide.csv")

# Task 2 - Customer Tenure Group
df["Tenure_Group"] = pd.cut(
    df["TenureMonths"],
    bins=[-1, 12, 36, float("inf")],
    labels=["New", "Medium", "Long-term"]
)

# Task 3 - Spending Categories
df["Spending_Category"] = pd.cut(
    df["MonthlyCharges"],
    bins=[-float("inf"), 35, 65, float("inf")],
    labels=["Low Spending", "Medium Spending", "High Spending"]
)

# Task 4 - Average Usage
df["Average_Usage"] = df["AvgMonthlyDataUsageGB"]

# Number of Service Interactions
df["Number_of_Service_Interactions"] = df["SupportCallsLast90Days"]

# Task 5 - Engagement Score
service_columns = [
    "PhoneService",
    "MultipleLines",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
]

df["Engagement_Score"] = (
    df[service_columns].eq("Yes").sum(axis=1)
)

# Save Feature Engineered Data
df.to_csv("feature_engineered_data.csv", index=False)

print("Feature Engineering Completed Successfully!")
print(df.head())