
'''import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Extract main category
df["main_category"] = df["category"].str.split("|").str[0]

# Count products by category
category_counts = df["main_category"].value_counts().head(10)

# Create chart
plt.figure(figsize=(10, 6))
category_counts.plot(kind="bar")

# Chart title and labels
plt.title("Top 10 Amazon Product Categories")
plt.xlabel("Product Category")
plt.ylabel("Number of Products")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Display chart
plt.show()



import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Create rating distribution
plt.figure(figsize=(8, 6))

sns.histplot(df["rating"].dropna(), bins=10, kde=True)

plt.title("Distribution of Amazon Product Ratings")
plt.xlabel("Product Rating")
plt.ylabel("Number of Products")

plt.tight_layout()

plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Create histogram
plt.figure(figsize=(8, 6))

plt.hist(df["discount_percentage"].dropna(), bins=15)

plt.title("Distribution of Amazon Product Discount Percentage")
plt.xlabel("Discount Percentage (%)")
plt.ylabel("Number of Products")

plt.tight_layout()
plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Create histogram
plt.figure(figsize=(8, 6))

plt.hist(df["discounted_price"].dropna(), bins=20)

plt.title("Distribution of Amazon Discounted Prices")
plt.xlabel("Discounted Price (₹)")
plt.ylabel("Number of Products")

plt.tight_layout()
plt.show()




import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Create histogram
plt.figure(figsize=(8, 6))

plt.hist(df["actual_price"].dropna(), bins=20)

plt.title("Distribution of Amazon Actual Prices")
plt.xlabel("Actual Price (₹)")
plt.ylabel("Number of Products")

plt.tight_layout()
plt.show()



import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Convert rating count to numeric
df["rating_count"] = pd.to_numeric(df["rating_count"], errors="coerce")

# Select top 10 products
top_products = df.sort_values(
    by="rating_count",
    ascending=False
).head(10)

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(
    top_products["product_name"].str.slice(0, 30),
    top_products["rating_count"]
)

plt.title("Top 10 Amazon Products by Rating Count")
plt.xlabel("Product Name")
plt.ylabel("Rating Count")

plt.xticks(rotation=90)
plt.tight_layout()
plt.show()



import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Create scatter plot
plt.figure(figsize=(8, 6))

plt.scatter(
    df["discounted_price"],
    df["rating"],
    alpha=0.6
)

plt.title("Product Rating vs Discounted Price")
plt.xlabel("Discounted Price (₹)")
plt.ylabel("Product Rating")

plt.tight_layout()
plt.show()



import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Filter products with at least 100 ratings
rated_products = df[df["rating_count"] >= 100]

# Select top 10 highest rated products
top_rated = rated_products.sort_values(
    by="rating",
    ascending=False
).head(10)

# Create bar chart
plt.figure(figsize=(10, 6))

plt.barh(
    top_rated["product_name"].str.slice(0, 30),
    top_rated["rating"]
)

plt.title("Top 10 Highest Rated Amazon Products")
plt.xlabel("Product Rating")
plt.ylabel("Product Name")

plt.tight_layout()
plt.show()



import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Extract main category
df["main_category"] = df["category"].str.split("|").str[0]

# Calculate average discount by category
avg_discount = df.groupby("main_category")["discount_percentage"].mean()

# Select top 10 categories
avg_discount = avg_discount.sort_values(ascending=False).head(10)

# Create bar chart
plt.figure(figsize=(10, 6))

avg_discount.plot(kind="bar")

plt.title("Average Discount by Amazon Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Discount Percentage (%)")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Extract main category
df["main_category"] = df["category"].str.split("|").str[0]

# Calculate average rating by category
avg_rating = df.groupby("main_category")["rating"].mean()

# Select top 10 categories
avg_rating = avg_rating.sort_values(ascending=False).head(10)

# Create bar chart
plt.figure(figsize=(10, 6))

avg_rating.plot(kind="bar")

plt.title("Average Amazon Product Rating by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Rating")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Create scatter plot
plt.figure(figsize=(8, 6))

plt.scatter(
    df["discount_percentage"],
    df["rating"],
    alpha=0.6
)

plt.title("Discount Percentage vs Amazon Product Rating")
plt.xlabel("Discount Percentage (%)")
plt.ylabel("Product Rating")

plt.tight_layout()
plt.show()'''


import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("amazon_cleaned.csv")

# Calculate discount amount
df["discount_amount"] = (
    df["actual_price"] - df["discounted_price"]
)

# Select top 10 products by discount amount
top_discount = df.sort_values(
    by="discount_amount",
    ascending=False
).head(10)

# Create bar chart
plt.figure(figsize=(10, 6))

plt.barh(
    top_discount["product_name"].str.slice(0, 30),
    top_discount["discount_amount"]
)

plt.title("Top 10 Amazon Products by Discount Amount")
plt.xlabel("Discount Amount (₹)")
plt.ylabel("Product Name")

plt.tight_layout()
plt.show()

























