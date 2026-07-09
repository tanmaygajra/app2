# Step 0: Install PySpark (Required for Google Colab environment)
!pip install pyspark

from pyspark.sql import SparkSession
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read the uploaded Excel file with Pandas and convert to Spark DataFrame
# Changed file name to match your uploaded file: "Data.xlsx"
spark = SparkSession.builder.appName("ColabBudgetAnalysis").getOrCreate()
df_pd_read = pd.read_excel("Data.xlsx")
df_spark = spark.createDataFrame(df_pd_read)

# Step 2: Convert to Pandas for visualization
df_pd = df_spark.toPandas()

# Step 3: Clean column names (strips any leading/trailing whitespaces)
df_pd.columns = df_pd.columns.str.strip()

# -------------------------------------------------------------------------
# IMPORTANT NOTE ON YOUR DATA STRUCTURE:
# Your uploaded CSV contains columns: ['source_file', 'page', 'text'].
# If you have pre-processed this data so that a 'Ministry' column exists,
# the code below will execute normally. If not, make sure to filter/rename 
# your columns to create the 'Ministry' column first.
# -------------------------------------------------------------------------

# Step 4: Set index and transpose
if 'Ministry' in df_pd.columns:
    df_pd.set_index('Ministry', inplace=True)
    df_transposed = df_pd.T  # Years become index

    # Step 5: Plot each ministry in its own subplot (5x2 grid)
    ministries = df_transposed.columns.tolist()
    years = df_transposed.index.tolist()

    fig, axes = plt.subplots(nrows=2, ncols=5, figsize=(24, 10), sharex=True)
    axes = axes.flatten()  # flatten 2D array to 1D

    for i, ministry in enumerate(ministries):
        if i >= len(axes): # Avoid index out of bounds if there are more than 10 ministries
            break
        ax = axes[i]
        ax.bar(years, df_transposed[ministry])
        ax.set_title(ministry, fontsize=10)
        ax.tick_params(axis='x', rotation=45)
        ax.set_ylabel('₹ in Crores')
        ax.grid(True)

    # Hide any remaining unused subplots
    for j in range(i + 1, len(axes)):
        fig.delaxes(axes[j])

    fig.suptitle("Ministry-wise Expenditure (Yearly)", fontsize=16)
    plt.tight_layout(rect=[0, 0, 1, 0.96])  # leave space for suptitle
    plt.show()
else:
    print("Columns found in your Excel file:", df_pd.columns.tolist())
    print("Please ensure your data contains a 'Ministry' column to proceed with transposing and plotting.")
