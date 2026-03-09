import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/competitor_benchmark.csv")


df = pd.read_csv("data/competitor_benchmark.csv")

# Remove commas and convert to numeric
df["discounted price (PKR)"] = (
    df["discounted price (PKR)"]
    .astype(str)
    .str.replace(",", "")
    .astype(float)
)

df["original price (PKR)"] = (
    df["original price (PKR)"]
    .astype(str)
    .str.replace(",", "")
    .astype(float)
)

df["discount %"] = (
    df["discount %"]
    .astype(str)
    .str.replace(",", "")
    .str.replace("%", "")
    .astype(float)
)

st.title("Competitor Benchmarking Dashboard")

# # -------------------
# # KPI Metrics
# # -------------------

# st.subheader("Overview Metrics")

# col1, col2, col3, col4 = st.columns(4)

# col1.metric("Avg Price", f"{df['original price (PKR)'].mean():.0f} PKR")
# col2.metric("Max Price", f"{df['original price (PKR)'].max():.0f} PKR")
# col3.metric("Min Price", f"{df['original price (PKR)'].min():.0f} PKR")
# col4.metric("Avg Discount %", f"{df['discount %'].mean():.1f}%")

# # -------------------
# # Price Comparison
# # -------------------

# st.subheader("Average Price by Brand")

# avg_price = df.groupby("brand")["original price (PKR)"].mean()

# st.bar_chart(avg_price)

# # -------------------
# # Price Distribution
# # -------------------

# st.subheader("Price Distribution")

# fig, ax = plt.subplots()

# ax.hist(df["original price (PKR)"], bins=10)

# ax.set_xlabel("Original Price (PKR)")
# ax.set_ylabel("Number of Products")

# st.pyplot(fig)

# # -------------------
# # Discount Comparison
# # -------------------

# st.subheader("Average Discount % by Brand")

# avg_discount = df.groupby("brand")["discount %"].mean()

# st.bar_chart(avg_discount)

# # -------------------
# # Scatter Plot
# # -------------------

# st.subheader("Price vs Discount %")

# fig2, ax2 = plt.subplots()

# ax2.scatter(df["discounted price (PKR)"], df["discount %"])

# ax2.set_xlabel("Price (PKR)")
# ax2.set_ylabel("Discount %")

# st.pyplot(fig2)

# price_range = st.slider(
#     "Price Range",
#     int(df["original price (PKR)"].min()),
#     int(df["original price (PKR)"].max()),
# )

# filtered_df = df[df["original price (PKR)"] <= price_range]

# brand_filter = st.selectbox("Select Brand", df["brand"].unique())

# filtered_df = df[df["brand"] == brand_filter]

# # -------------------
# # Data Table
# # -------------------

# st.subheader("Product Data")

# -------------------
# Filters
# -------------------

st.sidebar.subheader("Filters")

# Brand filter
brand_options = df["brand"].unique().tolist()
selected_brand = st.sidebar.multiselect(
    "Select Brand(s)", brand_options, default=brand_options)

# Price range filter
min_price = int(df["original price (PKR)"].min())
max_price = int(df["original price (PKR)"].max())
price_range = st.sidebar.slider(
    "Discounted Price Range (PKR)", min_price, max_price, (min_price, max_price))

# Apply filters
filtered_df = df[
    (df["brand"].isin(selected_brand)) &
    (df["original price (PKR)"] >= price_range[0]) &
    (df["original price (PKR)"] <= price_range[1])
]

# -------------------
# KPI Metrics
# -------------------

st.subheader("Overview Metrics")
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Avg Price", f"{filtered_df['original price (PKR)'].mean():.0f} PKR")
col2.metric(
    "Max Price", f"{filtered_df['original price (PKR)'].max():.0f} PKR")
col3.metric(
    "Min Price", f"{filtered_df['original price (PKR)'].min():.0f} PKR")
col4.metric("Avg Discount %", f"{filtered_df['discount %'].mean():.1f}%")

# -------------------
# Price Comparison
# -------------------

st.subheader("Average Price by Brand")
avg_price = filtered_df.groupby("brand")["original price (PKR)"].mean()
st.bar_chart(avg_price)

# -------------------
# Price Distribution
# -------------------

st.subheader("Price Distribution")
fig, ax = plt.subplots()
ax.hist(filtered_df["original price (PKR)"], bins=10)
ax.set_xlabel("original price (PKR)")
ax.set_ylabel("Number of Products")
st.pyplot(fig)

# -------------------
# Discount Comparison
# -------------------

st.subheader("Average Discount % by Brand")
avg_discount = filtered_df.groupby("brand")["discount %"].mean()
st.bar_chart(avg_discount)

# -------------------
# Scatter Plot
# -------------------

st.subheader("Price vs Discount %")
fig2, ax2 = plt.subplots()
ax2.scatter(filtered_df["discounted price (PKR)"], filtered_df["discount %"])
ax2.set_xlabel("Price (PKR)")
ax2.set_ylabel("Discount %")
st.pyplot(fig2)

# -------------------
# Data Table
# -------------------

st.subheader("Product Data")
st.dataframe(filtered_df)
