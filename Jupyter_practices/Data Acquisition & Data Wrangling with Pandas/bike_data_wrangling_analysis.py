# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# # -------------------------------
# # CONFIGURATION
# # -------------------------------

# DATASET_1 = "dataset_1.csv"
# DATASET_2 = "dataset_2.csv"
# DATASET_3 = "dataset_3.csv"

# OUTPUT_FILE = "cleaned_final_dataset_python.csv"

# plt.style.use("seaborn-v0_8")

# # -------------------------------
# # 1. DATA ACQUISITION
# # -------------------------------

# def load_datasets():
#     df1 = pd.read_csv(DATASET_1)
#     df2 = pd.read_csv(DATASET_2)
#     df3 = pd.read_csv(DATASET_3)
#     return df1, df2, df3


# # -------------------------------
# # 2. DATA WRANGLING
# # -------------------------------

# def basic_inspection(df, name):
#     print(f"\n===== {name} INFO =====")
#     print(df.info())
#     print("\nShape:", df.shape)
#     print("\nMissing Values:\n", df.isnull().sum())
#     print("\nUnique Values Per Column:")
#     for col in df.columns:
#         print(f"{col}: {df[col].nunique()}")


# def clean_dataset(df):
#     # Convert date column
#     if "date" in df.columns:
#         df["date"] = pd.to_datetime(df["date"], errors="coerce")

#     # Drop duplicate rows
#     df = df.drop_duplicates()

#     return df


# def merge_datasets(df1, df2):
#     if "date" in df1.columns and "date" in df2.columns:
#         merged = pd.merge(df1, df2, on="date", how="inner")
#         return merged
#     else:
#         raise ValueError("Common column 'date' not found for merging.")


# def concatenate_datasets(df_combined, df3):
#     final_df = pd.concat([df_combined, df3], ignore_index=True)
#     return final_df


# # -------------------------------
# # 3. DATA VALIDATION
# # -------------------------------

# def validate_count(df):
#     if {"casual", "registered", "count"}.issubset(df.columns):
#         df["calculated_count"] = df["casual"] + df["registered"]
#         mismatches = df[df["calculated_count"] != df["count"]]
#         print(f"\nCount mismatches found: {len(mismatches)}")
#     return df


# # -------------------------------
# # 4. MISSING VALUE HANDLING
# # -------------------------------

# def handle_missing_values(df):
#     numeric_cols = df.select_dtypes(include=np.number).columns
#     for col in numeric_cols:
#         df[col].fillna(df[col].median(), inplace=True)

#     df.dropna(inplace=True)
#     return df


# # -------------------------------
# # 5. OUTLIER REMOVAL (IQR METHOD)
# # -------------------------------

# def remove_outliers(df):
#     numeric_cols = df.select_dtypes(include=np.number).columns

#     for col in numeric_cols:
#         Q1 = df[col].quantile(0.25)
#         Q3 = df[col].quantile(0.75)
#         IQR = Q3 - Q1

#         lower = Q1 - 1.5 * IQR
#         upper = Q3 + 1.5 * IQR

#         df = df[(df[col] >= lower) & (df[col] <= upper)]

#     return df


# # -------------------------------
# # 6. STATISTICAL ANALYSIS
# # -------------------------------

# def central_tendency(df):
#     print("\n===== CENTRAL TENDENCY =====")
#     print("\nMean:\n", df.mean(numeric_only=True))
#     print("\nMedian:\n", df.median(numeric_only=True))
#     print("\nMode:\n", df.mode().iloc[0])


# def skewness_analysis(df):
#     print("\n===== SKEWNESS =====")
#     print(df.skew(numeric_only=True))


# def correlation_analysis(df):
#     print("\n===== CORRELATION MATRIX =====")
#     corr = df.corr(numeric_only=True)
#     print(corr)

#     plt.figure(figsize=(10, 8))
#     sns.heatmap(corr, annot=True, cmap="coolwarm")
#     plt.title("Correlation Matrix")
#     plt.tight_layout()
#     plt.show()


# # -------------------------------
# # 7. VISUALIZATION
# # -------------------------------

# def generate_plots(df):

#     # Rentals by Season
#     if "season" in df.columns:
#         plt.figure()
#         sns.boxplot(x="season", y="count", data=df)
#         plt.title("Total Rentals by Season")
#         plt.show()

#     # Temperature vs Count
#     if {"temp", "count"}.issubset(df.columns):
#         plt.figure()
#         sns.scatterplot(x="temp", y="count", data=df)
#         plt.title("Temperature vs Total Rentals")
#         plt.show()

#     # Distribution of Rentals
#     if "count" in df.columns:
#         plt.figure()
#         sns.histplot(df["count"], kde=True)
#         plt.title("Distribution of Total Rentals")
#         plt.show()

#     # Weather vs Rentals
#     if {"weather", "count"}.issubset(df.columns):
#         plt.figure()
#         sns.barplot(x="weather", y="count", data=df)
#         plt.title("Weather vs Average Rentals")
#         plt.show()


# # -------------------------------
# # MAIN EXECUTION
# # -------------------------------

# def main():
#     df1, df2, df3 = load_datasets()

#     basic_inspection(df1, "Dataset 1")
#     basic_inspection(df2, "Dataset 2")
#     basic_inspection(df3, "Dataset 3")

#     df1 = clean_dataset(df1)
#     df2 = clean_dataset(df2)
#     df3 = clean_dataset(df3)

#     combined = merge_datasets(df1, df2)
#     final_df = concatenate_datasets(combined, df3)

#     final_df = validate_count(final_df)
#     final_df = handle_missing_values(final_df)
#     final_df = remove_outliers(final_df)

#     central_tendency(final_df)
#     skewness_analysis(final_df)
#     correlation_analysis(final_df)

#     generate_plots(final_df)

#     final_df.to_csv(OUTPUT_FILE, index=False)
#     print(f"\nCleaned dataset saved as: {OUTPUT_FILE}")


# if __name__ == "__main__":
#     main()


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

DATASET_1 = "dataset_1.csv"
DATASET_2 = "dataset_2.csv"
DATASET_3 = "dataset_3.csv"

OUTPUT_FILE = "cleaned_final_dataset_python.csv"

plt.style.use("seaborn-v0_8")


# ---------------------------
# LOAD DATA
# ---------------------------

def load_data():
    df1 = pd.read_csv(DATASET_1)
    df2 = pd.read_csv(DATASET_2)
    df3 = pd.read_csv(DATASET_3)
    return df1, df2, df3


# ---------------------------
# CLEANING
# ---------------------------

def clean_data(df):
    df = df.drop_duplicates()

    if "dteday" in df.columns:
        df["dteday"] = pd.to_datetime(df["dteday"], errors="coerce")

    return df


# ---------------------------
# MERGE USING 'instant'
# ---------------------------

def merge_datasets(df1, df2):
    if "instant" in df1.columns and "instant" in df2.columns:
        merged = pd.merge(df1, df2, on="instant", how="inner")
        return merged
    else:
        raise ValueError("Common column 'instant' not found for merging.")


# ---------------------------
# CONCATENATE DATASET 3
# ---------------------------

def concatenate_data(df_combined, df3):
    final_df = pd.concat([df_combined, df3], ignore_index=True)
    return final_df


# ---------------------------
# VALIDATE cnt = casual + registered
# ---------------------------

def validate_data(df):
    if {"casual", "registered", "cnt"}.issubset(df.columns):
        df["calculated_cnt"] = df["casual"] + df["registered"]
        mismatch = df[df["calculated_cnt"] != df["cnt"]]
        print(f"\nCount mismatches found: {len(mismatch)}")
    return df


# ---------------------------
# HANDLE MISSING VALUES
# ---------------------------

def handle_missing(df):
    numeric_cols = df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        df[col].fillna(df[col].median(), inplace=True)
    return df


# ---------------------------
# REMOVE OUTLIERS
# ---------------------------

def remove_outliers(df):
    numeric_cols = df.select_dtypes(include=np.number).columns

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        df = df[(df[col] >= lower) & (df[col] <= upper)]

    return df


# ---------------------------
# STATISTICS
# ---------------------------

def central_tendency(df):
    print("\n===== CENTRAL TENDENCY =====")
    print("Mean:\n", df.mean(numeric_only=True))
    print("\nMedian:\n", df.median(numeric_only=True))
    print("\nMode:\n", df.mode().iloc[0])


def skewness(df):
    print("\n===== SKEWNESS =====")
    print(df.skew(numeric_only=True))


def correlation(df):
    print("\n===== CORRELATION MATRIX =====")
    corr = df.corr(numeric_only=True)
    print(corr)

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap="coolwarm")
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.show()


# ---------------------------
# VISUALIZATION
# ---------------------------

def plots(df):

    if "season" in df.columns:
        plt.figure()
        sns.boxplot(x="season", y="cnt", data=df)
        plt.title("Rentals by Season")
        plt.show()

    if {"temp", "cnt"}.issubset(df.columns):
        plt.figure()
        sns.scatterplot(x="temp", y="cnt", data=df)
        plt.title("Temperature vs Rentals")
        plt.show()

    if "cnt" in df.columns:
        plt.figure()
        sns.histplot(df["cnt"], kde=True)
        plt.title("Distribution of Rentals")
        plt.show()

    if {"weathersit", "cnt"}.issubset(df.columns):
        plt.figure()
        sns.barplot(x="weathersit", y="cnt", data=df)
        plt.title("Weather vs Rentals")
        plt.show()


# ---------------------------
# MAIN
# ---------------------------

def main():
    df1, df2, df3 = load_data()

    df1 = clean_data(df1)
    df2 = clean_data(df2)
    df3 = clean_data(df3)

    combined = merge_datasets(df1, df2)
    final_df = concatenate_data(combined, df3)

    final_df = validate_data(final_df)
    final_df = handle_missing(final_df)
    final_df = remove_outliers(final_df)

    central_tendency(final_df)
    skewness(final_df)
    correlation(final_df)
    plots(final_df)

    final_df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nCleaned dataset saved as {OUTPUT_FILE}")


if __name__ == "__main__":
    main()