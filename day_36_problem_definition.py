
import pandas as pd
import os

# Display current project folder
print("Customer Churn Prediction Project")

# Check Excel dataset file
file_name = "Customer_Churn_Prediction_Dataset_and_Guide.xlsx"

if os.path.exists(file_name):
    print("Dataset file found!")

    # Read customer data
    df = pd.read_excel(file_name, sheet_name="Customer_Data")

    print("Dataset loaded successfully!")
    print("Number of rows and columns:", df.shape)

    print("\nFirst 5 records:")
    print(df.head())

else:
    print("Dataset file not found. Check the file location.")

# Day 36 - Task 1: Understand the Business Scenario

print("\n--- BUSINESS SCENARIO ---")

print("A telecommunications company has thousands of customers.")
print("Some customers continue using the services,")
print("while others discontinue their subscriptions.")

print("The company wants to identify customers")
print("who are more likely to leave.")

print("\n--- IMPORTANT TERMS ---")

print("1. Customer Retention:")
print("Keeping existing customers using company services.")

print("\n2. Customer Churn:")
print("When a customer stops using a company's service.")

print("\n3. Customer Behavior:")
print("How customers use and interact with company services.")

print("\n4. Churn Prediction:")
print("Predicting whether a customer is likely to leave.")

print("\n5. Customer Retention Strategies:")
print("Actions taken to encourage customers to stay.")

# Day 36 - Task 2: Problem Statement

print("\n--- PROBLEM STATEMENT ---")

problem_statement = """
The company is experiencing customer churn and wants
to identify customers who may discontinue its services.

The objective is to analyze historical customer data,
identify patterns associated with churn, and develop
machine learning models that predict whether a customer
is likely to leave.
"""

print(problem_statement)

# Day 36 - Task 3: Define Business Objectives

print("\n--- BUSINESS OBJECTIVES ---")

objectives = [
    "1. Understand historical customer churn.",
    "2. Identify patterns in customer behavior.",
    "3. Examine factors associated with churn.",
    "4. Develop a machine learning classification model.",
    "5. Evaluate and compare multiple models.",
    "6. Identify important predictive features.",
    "7. Suggest data-driven customer-retention strategies."
]

for objective in objectives:
    print(objective)
    
# Day 36 - Task 4: Define Input and Output

print("\n--- INPUT AND OUTPUT DEFINITION ---")

# Display all dataset columns
print("\nInput Features (Customer Information):")

for column in df.columns:
    if column.lower() != "churn":
        print("-", column)

# Define target variable
print("\nOutput (Target Variable):")

if "Churn" in df.columns:
    print("Churn - Predict whether a customer leaves the company.")
elif "churn" in df.columns:
    print("churn - Predict whether a customer leaves the company.")
else:
    print("Churn column not found. Check the dataset column names.")

print("\nInput: Customer information")
print("Output: Customer churn status")


# Day 36 - Task 5: Define the Machine Learning Problem

print("\n--- MACHINE LEARNING PROBLEM DEFINITION ---")

print("\n1. Supervised Learning:")
print("The model learns from historical customer data with known outcomes.")

print("\n2. Binary Classification:")
print("The model predicts one of two classes: Yes or No.")

print("\n3. Features:")
print("Customer information used to make predictions.")

print("\n4. Target:")
print("Churn - whether the customer left the company.")

print("\n--- PROBLEM TYPE ---")
print("Supervised Binary Classification")


# Day 36 - Task 6: Define Project Success Criteria

print("\n--- PROJECT SUCCESS CRITERIA ---")

criteria = [
    "1. Recall: Identify customers who are likely to leave.",
    "2. Precision: Check how many predicted churners actually churn.",
    "3. F1-score: Balance precision and recall.",
    "4. ROC-AUC: Measure how well the model distinguishes two classes.",
    "5. Practical Usefulness: Help the company retain customers."
]

for criterion in criteria:
    print(criterion)

print("\nProject success will be evaluated using")
print("Recall, Precision, F1-score, ROC-AUC,")
print("and practical business usefulness.")
