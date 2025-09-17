# ===============================================
# Data Analysis & Visualization Assignment
# ===============================================
# Objective:
# 1. Load and analyze a dataset using pandas
# 2. Create simple plots and charts with matplotlib
# 3. Provide insights from the analysis
# ===============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------------
# Task 1: Load and Explore the Dataset
# --------------------------------------
print(" Task 1: Load and Explore Dataset")

try:
    # Load dataset from CSV file (replace with your file name)
    df = pd.read_csv("your_dataset.csv")
    
    # Display first 5 rows
    print("\nFirst 5 rows of the dataset:")
    print(df.head())

    # Dataset structure
    print("\nDataset Info:")
    print(df.info())

    # Check missing values
    print("\nMissing values per column:")
    print(df.isnull().sum())

    # Clean data: drop rows with missing values
    df = df.dropna()

except FileNotFoundError:
    print(" Error: Dataset file not found. Please check the file path.")
    exit()
except Exception as e:
    print(f" An error occurred: {e}")
    exit()


# --------------------------------------
# Task 2: Basic Data Analysis
# --------------------------------------
print("\n Task 2: Basic Data Analysis")

# Basic statistics
print("\nStatistical Summary of Numerical Columns:")
print(df.describe())

# Example grouping (adjust column names to match dataset)
# Group by a categorical column and compute mean of a numerical column
if "Category" in df.columns and "Sales" in df.columns:
    grouped = df.groupby("Category")["Sales"].mean()
    print("\nAverage Sales per Category:")
    print(grouped)

# Observations
print("\nObservations:")
print("1. Dataset has", df.shape[0], "rows and", df.shape[1], "columns.")
print("2. Missing values were cleaned before analysis.")
print("3. Grouping shows different averages per category (if applicable).")


# --------------------------------------
# Task 3: Data Visualization
# --------------------------------------
print("\n Task 3: Data Visualization")

sns.set(style="whitegrid")  # Make plots look nicer

# 1. Line chart (example: trends over time)
if "Date" in df.columns and "Sales" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])
    df.set_index("Date")["Sales"].plot(figsize=(10,5), color="blue")
    plt.title("Line Chart: Sales Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.show()

# 2. Bar chart (example: average sales by category)
if "Category" in df.columns and "Sales" in df.columns:
    df.groupby("Category")["Sales"].mean().plot(kind="bar", color="orange", edgecolor="black")
    plt.title("Bar Chart: Average Sales by Category")
    plt.xlabel("Category")
    plt.ylabel("Average Sales")
    plt.show()

# 3. Histogram (distribution of a numerical column)
if "Sales" in df.columns:
    plt.hist(df["Sales"], bins=20, color="green", edgecolor="black")
    plt.title("Histogram: Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    plt.show()

# 4. Scatter plot (relationship between two numerical columns)
if "Sales" in df.columns and "Profit" in df.columns:
    plt.scatter(df["Sales"], df["Profit"], alpha=0.6, color="purple")
    plt.title("Scatter Plot: Sales vs Profit")
    plt.xlabel("Sales")
    plt.ylabel("Profit")
    plt.show()
