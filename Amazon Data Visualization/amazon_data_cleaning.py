import pandas as pd

# Load dataset
df = pd.read_csv("amazon.csv")

# Display first 5 rows
print(df.head())

# Check dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Clean discounted price
df["discounted_price"] = (
    df["discounted_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Clean actual price
df["actual_price"] = (
    df["actual_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

print(df[["discounted_price", "actual_price"]].head())


# Clean discount percentage
df["discount_percentage"] = (
    df["discount_percentage"]
    .str.replace("%", "", regex=False)
    .astype(float)
)


# Clean rating
df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

# Clean rating count
df["rating_count"] = (
    df["rating_count"]
    .str.replace(",", "", regex=False)
)

df["rating_count"] = pd.to_numeric(
    df["rating_count"],
    errors="coerce"
)

print(df[["rating", "rating_count"]].head())


# Check missing values
print(df.isnull().sum())

# Remove rows with missing rating count
df = df.dropna(subset=["rating_count"])

print("Missing values after cleaning:")
print(df.isnull().sum())


# Check duplicate rows
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv("amazon_cleaned.csv", index=False)

print("Data cleaning completed!")
print("Cleaned dataset shape:", df.shape)























print(df["discount_percentage"].head())
